# Import library
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# Menyiapkan himpunan Fuzzy
suhu = ctrl.Antecedent(np.arange(0, 41), 'suhu')
kelembapan = ctrl.Antecedent(np.arange(0, 101), 'kelembapan')
kecepatan = ctrl.Consequent(np.arange(0, 101), 'kecepatan')

# Suhu (0–40°C)
suhu['Dingin'] = fuzz.trimf(suhu.universe, [0, 0, 20])
suhu['Sedang'] = fuzz.trimf(suhu.universe, [10, 20, 30])
suhu['Panas']  = fuzz.trimf(suhu.universe, [20, 40, 40])

# Kelembapan (0–100%)
kelembapan['Rendah']  = fuzz.trimf(kelembapan.universe, [0, 0, 50])
kelembapan['Sedang']  = fuzz.trimf(kelembapan.universe, [25, 50, 75])
kelembapan['Tinggi']  = fuzz.trimf(kelembapan.universe, [50, 100, 100])

# Kecepatan kipas (0–100)
kecepatan['Lambat']  = fuzz.trimf(kecepatan.universe, [0, 0, 50])
kecepatan['Sedang']  = fuzz.trimf(kecepatan.universe, [25, 50, 75])
kecepatan['Cepat']   = fuzz.trimf(kecepatan.universe, [50, 100, 100])

# Aturan Fuzzy (IF–THEN)
aturan1 = ctrl.Rule(suhu['Dingin'] & kelembapan['Rendah'], kecepatan['Lambat'])
aturan2 = ctrl.Rule(suhu['Sedang'] | kelembapan['Sedang'], kecepatan['Sedang'])
aturan3 = ctrl.Rule(suhu['Panas'] | kelembapan['Tinggi'],  kecepatan['Cepat'])

# Membuat sistem kontrol
engine = ctrl.ControlSystem([aturan1, aturan2, aturan3])
system = ctrl.ControlSystemSimulation(engine)

# Memasukkan nilai input
system.input['suhu'] = 30       # °C
system.input['kelembapan'] = 70 # %

# Menghitung output
system.compute()
print(f"Kecepatan kipas: {system.output['kecepatan']:.2f}")

# Menampilkan grafik output
kecepatan.view(sim=system)
input("Tekan ENTER untuk melanjutkan")