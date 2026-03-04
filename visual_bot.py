import tkinter as tk
from PIL import Image, ImageTk
import threading
import time

# How to run the project:
# pip install -r requirements.txt - для встановлення залежностей
# python visual_bot.py - для запуску програми

# --- НАЛАШТУВАННЯ ---
# Шляхи до картинок
IMG_NEUTRAL = "neutral.png"
IMG_HAPPY = "happy.png"
IMG_SAD = "sad.png"
IMG_ANGRY = "angry.png"
IMG_EVIL = "evil.png"
IMG_TSUNDERE = "tsundere.png"

# Глобальні змінні, щоб мати доступ до вікна та мітки з будь-якої функції
window = None
avatar_label = None
current_images = {} # Словник для зберігання завантажених картинок

def load_triggers(path):
    """Завантажує слова-тригери з txt файлу"""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return [line.strip().lower() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"[WARN] Файл не знайдено: {path}")
        return []
    
HAPPY_TRIGGERS = load_triggers("assets/happy_triggers.txt")
SAD_TRIGGERS = load_triggers("assets/sad_triggers.txt")
ANGRY_TRIGGERS = load_triggers("assets/angry_triggers.txt")
EVIL_TRIGGERS = load_triggers("assets/evil_triggers.txt")
TSUNDERE_TRIGGERS = load_triggers("assets/tsundere_triggers.txt")

# --- ФУНКЦІЯ 1: ОНОВЛЕННЯ ЕМОЦІЇ (ТА ФОНУ) ---
def set_emotion(mood):
    """Змінює картинку аватара та колір фону залежно від настрою."""
    if avatar_label is None: return # Якщо вікно ще не створено

    if mood == "happy":
        # Змінюємо картинку в мітці
        avatar_label.configure(image=current_images["happy"])
        # Змінюємо фон вікна (Додаткове завдання)
        window.configure(bg="#FFFACD") # Світло-жовтий
        print("[Аватар]: Ура! (Happy)")
        
    elif mood == "sad":
        avatar_label.configure(image=current_images["sad"])
        # Змінюємо фон вікна
        window.configure(bg="#E6E6FA") # Світло-фіолетовий/сумний
        print("[Аватар]: Ох... (Sad)")

    elif mood == "angry":
        avatar_label.configure(image=current_images["angry"])
        # Змінюємо фон вікна
        window.configure(bg="#9D162F") # Світло-фіолетовий/сумний
        print("[Аватар]: Ох! (Angry)")

    elif mood == "evil":
        avatar_label.configure(image=current_images["evil"])
        # Змінюємо фон вікна
        window.configure(bg="#781898") # Світло-фіолетовий/сумний
        print("[Аватар]: Охохооо... (Evil)")

    elif mood == "tsundere":
        avatar_label.configure(image=current_images["tsundere"])
        # Змінюємо фон вікна
        window.configure(bg="#B81E8A") # Світло-фіолетовий/сумний
        print("[Аватар]: Ой~ (Tsundere)")
        
    else: # neutral
        avatar_label.configure(image=current_images["neutral"])
        # Повертаємо стандартний фон
        window.configure(bg="white") # Або системний колір
        print("[Аватар]: Спокій. (Neutral)")

# --- ФУНКЦІЯ 2: ЗАПУСК ГРАФІЧНОГО ІНТЕРФЕЙСУ ---
def run_gui():
    """Створює вікно та завантажує картинки."""
    global window, avatar_label, current_images

    # 1. Створюємо головне вікно
    window = tk.Tk()
    window.title("Асистент")
    window.geometry("400x450") # Розмір вікна
    window.configure(bg="white") # Початковий фон

    # 2. Завантажуємо картинки через PIL
    # Важливо зберігати посилання на них, інакше Python їх видалить з пам'яті
    img_n = Image.open(f"avatars/{IMG_NEUTRAL}").resize((300, 300))
    current_images["neutral"] = ImageTk.PhotoImage(img_n)

    img_h = Image.open(f"avatars/{IMG_HAPPY}").resize((300, 300))
    current_images["happy"] = ImageTk.PhotoImage(img_h)

    img_a = Image.open(f"avatars/{IMG_ANGRY}").resize((300, 300))
    current_images["angry"] = ImageTk.PhotoImage(img_a)

    img_e = Image.open(f"avatars/{IMG_EVIL}").resize((300, 300))
    current_images["evil"] = ImageTk.PhotoImage(img_e)

    img_t = Image.open(f"avatars/{IMG_TSUNDERE}").resize((300, 300))
    current_images["tsundere"] = ImageTk.PhotoImage(img_t)

    img_s = Image.open(f"avatars/{IMG_SAD}").resize((300, 300))
    current_images["sad"] = ImageTk.PhotoImage(img_s)

    # 3. Створюємо віджет (Label) для відображення картинки
    # Початковий стан - нейтральний
    avatar_label = tk.Label(window, image=current_images["neutral"], bg="white")
    avatar_label.pack(pady=20) # pady - відступ зверху

    # 4. Запускаємо головний цикл вікна
    print("Вікно асистента запущено!")
    window.mainloop()

# --- ФУНКЦІЯ 3: ЛОГІКА ЧАТУ (Окремий потік) ---
def chat_logic():
    """Слухає консоль і змінює емоції."""
    # Даємо фору вікну, щоб воно встигло відкритися
    time.sleep(2) 
    print("\n--- ЧАТ АКТИВОВАНО ---")
    print("Пишіть слова-тригери: 'привіт', 'дякую', 'помилка', 'сум'.")
    print("Напишіть 'вихід' для завершення.")

    while True:
        user_input = input("Ви: ").lower()
        
        if user_input == "вихід":
            print("Завершення роботи...")
            # Якщо вікно існує, закриваємо його
            if window:
                window.quit() 
            break
            
        # --- ЛОГІКА ЗМІНИ ЕМОЦІЙ ---
        if any(trigger in user_input for trigger in HAPPY_TRIGGERS):
            set_emotion("happy")

        elif any(trigger in user_input for trigger in SAD_TRIGGERS):
            set_emotion("sad")

        elif any(trigger in user_input for trigger in ANGRY_TRIGGERS):
            set_emotion("angry")

        elif any(trigger in user_input for trigger in EVIL_TRIGGERS):
            set_emotion("evil")

        elif any(trigger in user_input for trigger in TSUNDERE_TRIGGERS):
            set_emotion("tsundere")

        else:
            # Якщо нічого особливого не сказали, повертаємо нейтральний вираз
            set_emotion("neutral")

# --- ЗАПУСК ПРОГРАМИ ---
if __name__ == "__main__":
    # 1. Запускаємо логіку чату в окремому фоновому потоці
    chat_thread = threading.Thread(target=chat_logic)
    chat_thread.daemon = True # Цей потік закриється разом із основною програмою
    chat_thread.start()

    # 2. Основний потік запускає вікно (GUI)
    # Цей рядок має бути останнім!
    run_gui()