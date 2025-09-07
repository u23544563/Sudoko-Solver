import numpy as np

rows = 9
cols = 9
zero_array = np.zeros((rows, cols), dtype=int)


for i in range(1,4):
    print('|', end="")
    for j in range(1,4):
        for k in range(1,4):
            print(zero_array[i][j], end="")
        print('|', end="")    
    print("")
