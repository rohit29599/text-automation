print("Hello, I am building my Tax Automation tool!")
import pyautogui
import time

time.sleep(3)  # Gives you 3 seconds to hover over the button
print(pyautogui.position())  # Prints Point(x, y)
import pyautogui

pyautogui.click(x=500, y=300)  # Replace with your actual x, y coordinates
import pyautogui

button_pos = pyautogui.locateCenterOnScreen('create_button.png', confidence=0.8)
if button_pos:
    pyautogui.click(button_pos)