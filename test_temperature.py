# Kybernetischer PI-Regelkreis: Raumtemperaturregelung
import matplotlib.pyplot as plt

# Simulationsparameter
dt = 0.1  # Zeitschritt
T_end = 50  # Simulationsdauer in Sekunden

# Modellparameter
Kp = 1.0   # Proportionalanteil
Ki = 0.1   # Integralanteil

# Zieltemperatur
T_set = 22.0  # °C

# Anfangswerte
T_room = 15.0  # Starttemperatur
integral = 0.0

# Logger
time_data = []
temp_data = []
control_data = []

for t in range(int(T_end / dt)):
    # Regelabweichung
    error = T_set - T_room

    # Integration (aufaddieren über die Zeit)
    integral += error * dt

    # Reglerausgang (Stellgröße)
    control = Kp * error + Ki * integral

    # Einfache Modellierung: Temperatur steigt mit Steuerleistung
    T_room += (0.1 * control - 0.05 * (T_room - 15)) * dt

    # Loggen
    time_data.append(t * dt)
    temp_data.append(T_room)
    control_data.append(control)

# Plotten
plt.plot(time_data, temp_data, label="Raumtemperatur")
plt.axhline(T_set, color='r', linestyle='--', label="Zieltemperatur")
plt.xlabel("Zeit (s)")
plt.ylabel("Temperatur (°C)")
plt.legend()
plt.title("Kybernetischer Regelkreis: PI-Temperaturregelung")
plt.grid()
plt.show()
