#!/usr/bin/env python3
"""
white Prank Tool — harmless local terminal pranks (non-financial)

Modes:
 - matrix      : matrix-style falling characters
 - takeover    : dramatic fake 'hacker takeover' sequence
 - lockdown    : fake lock screen with countdown (obvious prank)
 - rickroll    : prints ASCII rickroll chorus (funny harmless)
 - glitch      : random terminal garbage animation

USAGE:
  chmod +x kali_prank_tool.py
  ./white_prank_tool.py --type takeover --name "Sam" --duration 10

IMPORTANT:
 - This is intentionally harmless and obvious. Do not use to deceive, threaten, or scare people.
 - Always get consent from the person you prank.
"""

import sys, time, random, argparse, shutil, os, threading

CSI = "\x1b["
RESET = CSI + "0m"
BOLD = CSI + "1m"
RED = CSI + "31m"
GREEN = CSI + "32m"
YELLOW = CSI + "33m"
CYAN = CSI + "36m"
MAG = CSI + "35m"

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def consent_prompt(name):
    print(YELLOW + "WARNING: This is a harmfull tool for entertainment only." + RESET)
    print("Make sure the person knows it's a joke afterwards.")
    print("Type " + BOLD + "I CONSENT" + RESET + " to continue (or pass --no-confirm).")
    ans = input("> ").strip()
    return ans.upper() == "I CONSENT"

def banner(title):
    width = shutil.get_terminal_size((80, 20)).columns
    line = ("=" * width)[:width]
    print(BOLD + MAG + line)
    centered = title.center(width)
    print(centered)
    print(line + RESET)
    print()

# Mode: Matrix rain (text-only)
def matrix_rain(duration=8):
    cols = shutil.get_terminal_size((80, 20)).columns
    drops = [0] * cols
    chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789@#$%&*"
    end = time.time() + duration
    try:
        while time.time() < end:
            line = []
            for i in range(cols):
                if random.random() > 0.975:
                    drops[i] = 0
                if drops[i] > 0:
                    ch = random.choice(chars)
                    line.append(GREEN + ch + RESET)
                else:
                    line.append(" ")
                if random.random() > 0.98:
                    drops[i] += 1
            print("".join(line))
            time.sleep(0.08)
    except KeyboardInterrupt:
        pass

# Mode: Fake takeover
def fake_takeover(name, duration=10):
    stages = [
        f"Initialising remote hooks for {name}",
        "Enumerating system services",
        "Injecting friendly banner",
        "Escalating privileges (simulated)",
        "Opening secure channel (simulated)",
        "Deploying prank payload (simulated)"
    ]
    for s in stages:
        print(YELLOW + s + "..." + RESET)
        time.sleep(0.8 + random.random()*0.7)
        print(GREEN + "OK" + RESET)
        time.sleep(0.2)
    print()
    print(CYAN + BOLD + "WARNING: SIMULATED ROOT ACCESS GRANTED" + RESET)
    progress_bar(duration=3)
    for i in range(3):
        print(BOLD + f">>> You are briefly 'admin' of the session, {name} (SIMULATED) <<<" + RESET)
        time.sleep(0.7)
    print()
    print(YELLOW + "End of simulation. Reminder: nothing was changed." + RESET)
    time.sleep(1.2)

# Simple progress bar
def progress_bar(duration=3, width=30):
    start = time.time()
    while True:
        elapsed = time.time() - start
        frac = min(1.0, elapsed / duration)
        filled = int(width * frac)
        bar = "[" + "#" * filled + " " * (width - filled) + "]"
        pct = int(frac * 100)
        sys.stdout.write("\r" + CYAN + bar + RESET + " " + str(pct) + "%")
        sys.stdout.flush()
        if frac >= 1.0:
            break
        time.sleep(0.06)
    sys.stdout.write("\n")

# Mode: Lockdown (obvious)
def lockdown(countdown=10):
    clear()
    print(RED + BOLD + "SYSTEM LOCKDOWN (SIMULATED)" + RESET)
    print("This is a prank screen — nothing is actually locked.")
    for i in range(countdown, 0, -1):
        sys.stdout.write(RED + f"\rCountdown to simulated wipe: {i:2d} seconds " + RESET)
        sys.stdout.flush()
        time.sleep(1)
    print("\n" + GREEN + "SIMULATION COMPLETE: No changes made." + RESET)
    time.sleep(1.2)

# Mode: Rickroll (text-only chorus)
def rickroll():
    lyrics = [
        "We're no strangers to love",
        "You know the rules and so do I",
        "A full commitment's what I'm thinking of",
        "You wouldn't get this from any other guy",
        "",
        "I just wanna tell you how
