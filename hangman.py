import getpass

def draw_hangman(n_errors):
  s1 =   '---|\n'
  s2 =   '   0\n'
  s3 =   '  /' 
  s4 =   '|'
  s5 =   '\\\n'
  s6 =   '  /'
  s7 = ' \\'
  
  lst = [s1, s2, s3, s4, s5, s6, s7]
  lst_result = []
  
  print(''.join(lst[:n_errors]))

word = getpass.getpass(prompt='type your word:').upper()
list_word = list(word)
masked_word = ['-' for k in list_word]

error_list = []
print('Word has', len(masked_word), 'letters:', ''.join(masked_word))
while True:
    letter = input('guess the letter:').upper()
    if letter in list_word:
        masked_word = [j if j==letter else i for i,j in zip(masked_word, list_word)]
        print('Correct!')
        print('Word:', ''.join(masked_word))
        draw_hangman(len(error_list))
    else:
        error_list.append(letter)
        print('ERROR!')
        print('Word:', ''.join(masked_word))
        print('Errors:', ', '.join(error_list))
        draw_hangman(len(error_list))
    if len(error_list) == 7:
        print('ERROR!')
        print('You loose.  Correct word is:', word)
        draw_hangman(len(error_list))
        break
    if '-'not in masked_word:
        print('You win!')
        draw_hangman(len(error_list))
        break
    
        

