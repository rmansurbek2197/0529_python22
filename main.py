class Blackjack:
    def __init__(self):
        self.deck = [i for i in range(2, 12)] * 4
        self.deck.extend(['A'] * 4)
        self.player_hand = []
        self.dealer_hand = []

    def deal(self):
        import random
        self.player_hand = [random.choice(self.deck), random.choice(self.deck)]
        self.dealer_hand = [random.choice(self.deck), random.choice(self.deck)]

    def calculate_hand(self, hand):
        total = 0
        aces = 0
        for card in hand:
            if card == 'A':
                aces += 1
                total += 11
            else:
                total += card
        while total > 21 and aces:
            total -= 10
            aces -= 1
        return total

    def play(self):
        self.deal()
        print("Player's hand:", self.player_hand)
        print("Dealer's up card:", self.dealer_hand[0])
        while True:
            action = input("Do you want to 'hit' or 'stand'? ")
            if action == 'hit':
                self.player_hand.append(random.choice(self.deck))
                print("Player's hand:", self.player_hand)
                if self.calculate_hand(self.player_hand) > 21:
                    print("Player busts! Dealer wins!")
                    return
            elif action == 'stand':
                break
            else:
                print("Invalid input. Please enter 'hit' or 'stand'.")
        print("Dealer's hand:", self.dealer_hand)
        while self.calculate_hand(self.dealer_hand) < 17:
            self.dealer_hand.append(random.choice(self.deck))
            print("Dealer's hand:", self.dealer_hand)
        if self.calculate_hand(self.dealer_hand) > 21:
            print("Dealer busts! Player wins!")
        elif self.calculate_hand(self.dealer_hand) > self.calculate_hand(self.player_hand):
            print("Dealer wins!")
        elif self.calculate_hand(self.dealer_hand) < self.calculate_hand(self.player_hand):
            print("Player wins!")
        else:
            print("Push!")

def main():
    game = Blackjack()
    while True:
        game.play()
        play_again = input("Do you want to play again? (yes/no): ")
        if play_again.lower() != 'yes':
            break

if __name__ == "__main__":
    main()