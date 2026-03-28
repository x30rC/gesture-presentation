import keyboard
import pyautogui as pyu
import time

# Задержка между слайдами (в секундах)
COOLDOWN = 3.5
_last_time = 0  # глобальный таймер

def _can_switch():
    """
    Проверяет, прошло ли достаточно времени с последнего свайпа.
    """
    global _last_time
    now = time.time()
    if now - _last_time > COOLDOWN:
        _last_time = now
        return True
    return False

def next_slide():
    """Переключить на следующий слайд"""
    if _can_switch():
        try:
            keyboard.send("right")  # на всякий случай
            pyu.press("right")
            print("➡️ next slide")
        except Exception as e:
            print("Ошибка при переключении слайда:", e)

def prev_slide():
    """Переключить на предыдущий слайд"""
    if _can_switch():
        try:
            keyboard.send("left")
            pyu.press("left")
            print("⬅️ prev slide")
        except Exception as e:
            print("Ошибка при переключении слайда:", e)