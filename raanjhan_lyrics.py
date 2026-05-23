import time
import sys
import os
import random

PAIN_RED = '\033[38;5;88m'        
LONGING_PURPLE = '\033[38;5;54m'   
DEEP_BLUE = '\033[38;5;24m'       
MIST_WHITE = '\033[38;5;251m'      
BOLD = '\033[1m'
RESET = '\033[0m'

def emotional_typing(text, color):
    for char in text:
        sys.stdout.write(f"{BOLD}{color}{char}{RESET}")
        sys.stdout.flush()
        time.sleep(0.08)  

def run_raanjhan_code():
    os.system('cls' if os.name == 'nt' else 'clear')
    
    print(f"\n {MIST_WHITE}  🌫️  Aise na jaao piya...{RESET}")
    time.sleep(1.8)
    print(f" {PAIN_RED}  💔 Raanjhan - Do Patti {RESET}\n")
    time.sleep(1.4)

    lyrics = [
        ("Aise na jaao, piya...", PAIN_RED),
        ("aise na jaao, piya...", PAIN_RED),
        ("Judi hain raahein saari tujhse meri...", LONGING_PURPLE),
        ("Jaa, Raanjhan, Raanjhan, Raanjhan...", DEEP_BLUE),
        ("Tu bhi kya yaad rakhega...", DEEP_BLUE),
        ("Jaa, Heer ne tainu chhod diya...", PAIN_RED)
    ]

    for line, color in lyrics:
        indent = " " * random.randint(3, 14)
        sys.stdout.write(indent)
        
        emotional_typing(line, color)
        
        if "aise na jaao" in line.lower():
            sys.stdout.write(" 💔")
        elif "raanjhan" in line.lower():
            sys.stdout.write(" 🥀")
        elif "heer" in line.lower():
            sys.stdout.write(" 🙏")
        else:
            sys.stdout.write(" 🌧️")
            
        print("\n")
        time.sleep(1.6)

    print(f"\n {BOLD}{LONGING_PURPLE}    [ Aise na jaao piya... Judi hain raahein 💔 ]{RESET}")
    print(f" {MIST_WHITE}    Heer ne tainu chhod diya... Raanjhan{RESET}\n")

if __name__ == "__main__":
    run_raanjhan_code()
