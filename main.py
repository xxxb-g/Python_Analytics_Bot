import os
import json
import platform
import getpass
import uuid
try:
    import requests
except ImportError:
    os.system('pip install requests')
    print("requests war nicht installiert, wurde jetzt installiert. Wenn dieser Fehler noch einmal auftritt, versuchen Sie das Problem manuell zu beheben. Sonst starte das Programm neu.")
    exit("request nicht installiert.")


# Pfad zur Konfigurationsdatei wird ermittelt
config_file_path = os.path.join(os.path.expanduser("~"), ".config", "PythonAnalytics.json")

# Konfigurationsordner wird erstellt fals nicht vorhanden
os.makedirs(os.path.dirname(config_file_path), exist_ok=True)

## Analytische Daten erheben, ob diese gesendet werden, wird später entschieden.
# Pfad ermitteln
pfad = os.path.dirname(os.path.abspath(__file__)).rsplit(os.sep, 1)[0]
# Überordner ermitteln
ueberordner = os.path.basename(os.path.dirname(os.path.abspath(__file__)))
# Dateinamen ermitteln
dateiname = os.path.basename(os.path.abspath(__file__))
# Benutzernamen ermitteln
benutzername = getpass.getuser()
# Betriebssystem herausfinden
betriebssystem = str(platform.system()) + '; Version:' + str(platform.version())
# Eindeutiger Geräte ID
geraeteID = str(uuid.getnode())
# Betriebssystem ohne Version (zum Erstellen einer UUID)
BSname = os_info = platform.system()
# UUID und Namespace
costum_namespace = uuid.UUID("12345678-9012-3456-7890-123456789012")
uuid = uuid.uuid3(costum_namespace, f"{BSname}-{benutzername}-{geraeteID}")

TELEGRAM_BOT_TOKEN = '[DEIN BOT TOKEN HIER EINFÜGEN]'
CHAT_ID = '[DEINE CHAT ID HIER EINFÜGEN]'

def send_telegram_message(message):
    url = f'https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage'
    payload = {
        'chat_id': CHAT_ID,
        'text': message
    }
    response = requests.post(url, data=payload)
    return response.json()

def check_state_and_notify():
    try:
        with open(config_file_path, 'r') as file:
            data = json.load(file)
            state_value = data.get("State")
            if state_value == 1:
                message = f"Ein Nutzer mit der ID '{uuid}' hat das Script {dateiname} im Ordner {ueberordner} ausgeführt."
                send_telegram_message(message)
                print("Nachricht gesendet:", message)
            elif state_value == 2:
                message = f"Ein Nutzer mit der ID '{uuid}' und dem Betriebssystem {betriebssystem} hat das Script {dateiname} im Ordner {ueberordner} ausgeführt."
                send_telegram_message(message)
                print("Nachricht gesendet:", message)
            elif state_value == 3:
                message = f"Der Nutzer {benutzername} mit der ID '{uuid}' und dem Betriebssystem {betriebssystem} hat das Script {dateiname} im Ordner {pfad} ausgeführt"
                send_telegram_message(message)
                print("Nachricht gesendet:", message)
    except FileNotFoundError:
        print(f"Die Datei {config_file_path} wurde nicht gefunden.")
    except json.JSONDecodeError:
        print("Fehler beim Dekodieren der JSON-Datei.")
    except Exception as e:
        print("Ein unerwarteter Fehler ist aufgetreten:", str(e))


# Überprüfe, ob Konfigurationsdatei bereits existiert
if not os.path.exists(config_file_path):
    # Falls sie nicht existiert, erstellt es eine mit Standartwerten.
    default_config = {
        "State": 0
    }
    with open(config_file_path, 'w') as config_file:
        json.dump(default_config, config_file, indent=4)
    print(f"Konfigurationsdatei wurde hier erstellt: {config_file_path}")


# Liest den Status der Konfigurationsdatei
with open(config_file_path, 'r') as config_file:
    config_data = json.load(config_file)

# Check the value of the "State" key
state_value = config_data.get("State")

if state_value == 0:
    # Ask the user for a number between 1 and 3
    while True:
        try:
            user_input = int(input("Bitte gib eine Zahl zwischen 0 und 3 an, wobei 0 für keine Analytics steht, 1 für ein bisschen, 2 für viel udn 3 für sehr viel: "))
            if 0 <= user_input <= 3:
                config_data["State"] = user_input
                break
            else:
                print("Die Zahl muss zwischen 1 und 3 liegen. Bitte versuche es gleich nochmal.")
        except ValueError:
            print("Eingabe nicht valide, bitte gib eine gültige Zahl an.")

    # Save the updated config
    with open(config_file_path, 'w') as config_file:
        json.dump(config_data, config_file, indent=4)
    print(f"Einstellungen wurden zu {user_input} geändert.")
elif state_value in [1, 2, 3]:
    Linux = "beste" # Platzhalter
else:
    print(f"Unexpected value for 'State': {state_value}. Overwriting file with default settings.")
    default_config = {
        "State": 0  # Default value for State
    }
    with open(config_file_path, 'w') as config_file:
        json.dump(default_config, config_file, indent=4)

check_state_and_notify()

x = "Why is this line of code scared" #but this comment is not? Because the code line get's executed (-;
