
import time

# --- DATA SETUP ---
# 1. Using a List to store the suspect names
suspects = ["Alice", "Bob", "Charlie"]

# 2. Using a Dictionary to store the suspects' alibis/clues
# The clues are designed so that the player can figure out who is lying.
suspect_statements = {
    "Alice": "I was in the library reading a book all night. The butler brought me tea at 9 PM.",
    "Bob": "I was walking alone in the garden. It was raining, but I didn't get wet... somehow.",
    "Charlie": "I was in the kitchen helping the chef prepare dinner."
}

# The hidden murderer
MURDERER = "Bob" 

# --- FUNCTIONS ---
def print_intro():
    """Displays the introduction to the game."""
    print("=======================================")
    print("      THE MANOR MURDER MYSTERY       ")
    print("=======================================")
    print("Lord Blackwood has been found dead in his study.")
    print("You are the lead detective. There are 3 suspects.")
    print("You must interrogate them and make your accusation.\n")

def interrogate():
    """Allows the player to ask a suspect for their statement."""
    print("\n--- Interrogation Room ---")
    print("Who would you like to interrogate?")
    
    # Loop through the list to display options
    for index, suspect in enumerate(suspects):
        print(f"{index + 1}. {suspect}")
        
    choice = input("Enter the number of the suspect (1-3) or 'b' to go back: ")
    
    if choice == '1':
        print(f"\nAlice says: '{suspect_statements['Alice']}'")
    elif choice == '2':
        print(f"\nBob says: '{suspect_statements['Bob']}'")
    elif choice == '3':
        print(f"\nCharlie says: '{suspect_statements['Charlie']}'")
    elif choice.lower() == 'b':
        return
    else:
        print("Invalid choice. Please try again.")
        
    time.sleep(2) # Pauses for 2 seconds so the player can read

def accuse():
    """Allows the player to make their final accusation."""
    print("\n--- Make an Accusation ---")
    print("WARNING: You only get one chance! Choose carefully.")
    
    for index, suspect in enumerate(suspects):
        print(f"{index + 1}. {suspect}")
        
    choice = input("Who is the murderer? Enter the number (1-3) or 'b' to go back: ")
    
    # Map the number to the suspect's name
    accused_person = ""
    if choice == '1':
        accused_person = "Alice"
    elif choice == '2':
        accused_person = "Bob"
    elif choice == '3':
        accused_person = "Charlie"
    elif choice.lower() == 'b':
        return False # Return False to keep playing
    else:
        print("Invalid choice.")
        return False
        
    # Check if they won or lost
    print(f"\nYou point your finger at {accused_person}...")
    time.sleep(2)
    
    if accused_person == MURDERER:
        print(f"CORRECT! {MURDERER} is the murderer!")
        print("Your logic was flawless. The rain clue gave him away.")
        print("You win!")
    else:
        print(f"WRONG! {accused_person} is innocent.")
        print(f"The real murderer was {MURDERER}. They escape into the night...")
        print("Game Over.")
        
    return True # Return True to end the game loop

def play_game():
    """The main game loop that ties everything together."""
    print_intro()
    
    game_over = False
    
    # The main menu loop
    while not game_over:
        print("\n--- Main Menu ---")
        print("1. Interrogate a suspect")
        print("2. Accuse a suspect")
        print("3. Quit game")
        
        choice = input("What would you like to do? (1/2/3): ")
        
        if choice == '1':
            interrogate()
        elif choice == '2':
            # accuse() returns True if an accusation was made, ending the loop
            game_over = accuse()
        elif choice == '3':
            print("Quitting game. Goodbye, Detective!")
            game_over = True
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

# --- START THE GAME ---
# This checks if the script is being run directly and starts the game
if __name__ == "__main__":
    play_game()