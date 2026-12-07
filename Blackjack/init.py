# 파일: init.py

import random
from Error import DeckError,ActionError
class Card:
    def __init__(self):
        self.cards = [(s,n) for s in range(2) for n in range(1,14)]
        random.shuffle(self.cards)
    @classmethod
    def crea(cls):
        return cls()
    def draw(self):
        if not self.cards:
            raise DeckError('남은 카드가 없습니다.')
        return self.cards.pop()
    
    
class Player:
    def __init__(self,cards):
        self.hand = [cards.draw(), cards.draw()]
        self.stop = False
    @classmethod
    def cre(cls,cards):
        return cls(cards)
        
    def act(self,choice,cards):
        if self.stop:
            raise ActionError('이미 스탑한 상태입니다.')
        if choice == 'hit':
            self.hand.append(cards.draw())
        elif choice == 'stand':
            self.stop = True
        else:
            raise ActionError('hit 또는 stand를 선택해야 합니다.')
            
    @staticmethod
    def vaild_act(choice):
        if choice == "hit" or choice == "stand":
            return True
        else:
            return False
           
    @staticmethod 
    def vaild_card(cards):
        if isinstance(cards, list):
            return True
        else:
            return False
