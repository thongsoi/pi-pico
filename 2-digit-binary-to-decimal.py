from machine import Pin
import time

# Use PULL_UP because button connects to GND when pressed
bit0 = Pin(0, Pin.IN, Pin.PULL_UP)  # LSB
bit1 = Pin(1, Pin.IN, Pin.PULL_UP)  # MSB

last_decimal = -1

print("2-bit Binary to Decimal Lab Started")
print("------------------------------------")

while True:
    time.sleep_ms(50)  # debounce
    
    # Invert logic because pressed = 0
    b0 = 1 - bit0.value()
    b1 = 1 - bit1.value()

    decimal = (b1 << 1) | b0

    if decimal != last_decimal:
        print("Binary =", str(b1) + str(b0),
              " -> decimal =", decimal)
        last_decimal = decimal