import random
import time
import os

HIGH_SCORE_FILE = "highscore.txt"

# -------------------------
# Utility Functions
# -------------------------

def slow(text):
    for ch in text:
        print(ch, end="", flush=True)
        time.sleep(0.02)
    print()

def choose_level():
    print("\nChoose Difficulty Level:")
    print("1. Easy (1-50, 10 tries)")
    print("2. Medium (1-100, 8 tries)")
    print("3. Hard (1-200, 6 tries)")
    
    choice = input("Enter choice: ")

    if choice == "1":
        return 50, 10
    elif choice == "2":
        return 100, 8
    elif choice == "3":
        return 200, 6
    else:
        print("Invalid! Default Easy selected.")
        return 50, 10

def load_highscore():
    if os.path.exists(HIGH_SCORE_FILE):
        with open(HIGH_SCORE_FILE, "r") as f:
            return int(f.read())
    return 0

def save_highscore(score):
    with open(HIGH_SCORE_FILE, "w") as f:
        f.write(str(score))

# -------------------------
# Shop System
# -------------------------

def shop(coins):
    print("\n🛒 SHOP")
    print("1. Extra Try (20 coins)")
    print("2. Hint (15 coins)")
    print("3. Exit")

    choice = input("Choose: ")

    if choice == "1" and coins >= 20:
        print("Extra Try Purchased!")
        return coins - 20, "try"
    elif choice == "2" and coins >= 15:
        print("Hint Purchased!")
        return coins - 15, "hint"
    else:
        print("Exiting shop.")
        return coins, None

# -------------------------
# SOLO MODE
# -------------------------

def solo_mode():
    max_num, tries = choose_level()
    number = random.randint(1, max_num)
    coins = 100
    achievements = []
    start = time.time()

    slow("\n🎮 SOLO MODE STARTED")

    while tries > 0 and coins > 0:
        print(f"\nTries: {tries} | Coins: {coins}")
        action = input("Enter guess / shop / risk: ")

        if action.lower() == "shop":
            coins, power = shop(coins)
            if power == "try":
                tries += 1
            elif power == "hint":
                print(f"Hint: Number is {'Even' if number%2==0 else 'Odd'}")
            continue

        if action.lower() == "risk":
            if random.choice([True, False]):
                coins *= 2
                print("🎲 You won gamble! Coins doubled!")
            else:
                coins //= 2
                print("💀 Gamble lost! Coins halved!")
            continue

        try:
            guess = int(action)
        except:
            print("Invalid input!")
            continue

        if guess == number:
            bonus = random.randint(20, 50)
            coins += bonus
            print(f"🎉 Correct! Bonus +{bonus} coins")
            if time.time() - start < 10:
                achievements.append("⚡ Fast Winner")
            break
        elif guess > number:
            print("Too High!")
        else:
            print("Too Low!")

        coins -= 10
        tries -= 1

        # Mystery Box
        if random.randint(1,4) == 2:
            reward = random.randint(5,15)
            coins += reward
            print(f"🎁 Mystery Reward +{reward} coins")

    print("\nGame Over")
    print("Secret Number:", number)
    print("Final Coins:", coins)

    if achievements:
        print("Achievements:", achievements)

    # Save High Score
    high = load_highscore()
    if coins > high:
        save_highscore(coins)
        print("🏆 New High Score!")

# -------------------------
# MULTIPLAYER MODE (2-4 Players)
# -------------------------

def multiplayer_mode():
    max_num, tries = choose_level()
    number = random.randint(1, max_num)

    num_players = int(input("Enter number of players (2-4): "))
    players = {}
    
    for i in range(num_players):
        name = input(f"Enter Player {i+1} name: ")
        players[name] = 100

    print("\n🎮 MULTIPLAYER MODE STARTED")

    while tries > 0:
        for name in players:
            if players[name] <= 0:
                continue

            print(f"\n{name}'s Turn | Coins: {players[name]}")
            guess = int(input("Enter guess: "))

            if guess == number:
                print(f"🎉 {name} guessed correctly!")
                players[name] += 50
                print(f"🏆 Winner: {name}")
                print("Final Scores:", players)
                return
            elif guess > number:
                print("Too High!")
            else:
                print("Too Low!")

            players[name] -= 10

        tries -= 1

    print("\nGame Over!")
    print("Correct Number:", number)
    print("Final Scores:", players)

    winner = max(players, key=players.get)
    print("🏆 Winner:", winner)

# -------------------------
# AI MODE
# -------------------------

def ai_mode():
    max_num, tries = choose_level()
    number = random.randint(1, max_num)

    player_coins = 100
    ai_coins = 100
    low = 1
    high = max_num

    print("\n🤖 PLAYER vs AI")

    while tries > 0:
        print(f"\nYour Coins: {player_coins} | AI Coins: {ai_coins}")

        guess = int(input("Your Guess: "))
        if guess == number:
            print("🎉 You Win!")
            return
        player_coins -= 10

        ai_guess = (low + high) // 2
        print("AI Guess:", ai_guess)

        if ai_guess == number:
            print("💀 AI Wins!")
            return
        elif ai_guess > number:
            high = ai_guess - 1
        else:
            low = ai_guess + 1

        ai_coins -= 10
        tries -= 1

    print("\nGame Over")
    print("Correct Number:", number)

# -------------------------
# MAIN MENU
# -------------------------

def main():
    slow("🔥 WELCOME TO ULTIMATE NUMBER GUESSING GAME 🔥")

    while True:
        print("\n1. Solo Mode")
        print("2. Multiplayer (2-4 Players)")
        print("3. Player vs AI")
        print("4. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            solo_mode()
        elif choice == "2":
            multiplayer_mode()
        elif choice == "3":
            ai_mode()
        elif choice == "4":
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
