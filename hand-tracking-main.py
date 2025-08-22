
import cv2
import mediapipe as mp
import time

cap = cv2.VideoCapture(0)

mpHands=mp.solutions.hands #accesses mediapipe hand tracking module
hands=mpHands.Hands()#Hands()-->initialize default parameter(eg:tracking confidence)

mpDraw = mp.solutions.drawing_utils#provide helper function to draw hand landmarks and connection

pTime = 0#previous time
cTime = 0#current time (for frame rate calculation )

while True:
    success,img = cap.read()
    imgRGB = cv2.cvtColor(img,cv2.COLOR_BGR2RGB)#convert bgr-->rgb

    results = hands.process(imgRGB)#runs mediapipe hand detector and landmarks modle on rgb frame
    print(results.multi_hand_landmarks)#prints detected hand landmarks

    if results.multi_hand_landmarks:#this iterates over each detected hand,drawing landmarks and connection on the original bgr frame
        for handLms in results.multi_hand_landmarks:
            for id,lm in enumerate(handLms.landmark):
                h,w,c = img.shape
                cx,cy = int(lm.x*w),int(lm.y*h)
                print(id,cx,cy)
                #if id == 0:
                cv2.circle(img,(cx,cy),15,(255,0,255),cv2.FILLED)

            mpDraw.draw_landmarks(img,handLms,mpHands.HAND_CONNECTIONS)

    cTime = time.time()

    fps = 1/(cTime-pTime)
    pTime = cTime



    cv2.putText(img,str(int(fps)),(10,70),cv2.FONT_HERSHEY_PLAIN,3,(255,0,255),3)


    cv2.imshow("IMAGE",img)
    if cv2.waitKey(1)&0xFF==ord('q'):
        break



while True:
    success,img = cap.read()
    imgRGB = cv2.cvtColor(img,cv2.COLOR_BGR2RGB)#convert bgr-->rgb

    results = hands.process(imgRGB)#runs mediapipe hand detector and landmarks modle on rgb frame
    print(results.multi_hand_landmarks)#prints detected hand landmarks

    if results.multi_hand_landmarks:#this iterates over each detected hand,drawing landmarks and connection on the original bgr frame
        for handLms in results.multi_hand_landmarks:
            for id,lm in enumerate(handLms.landmark):
                h,w,c = img.shape
                cx,cy = int(lm.x*w),int(lm.y*h)
                print(id,cx,cy)
                #if id == 0:
                cv2.circle(img,(cx,cy),15,(255,0,255),cv2.FILLED)

            mpDraw.draw_landmarks(img,handLms,mpHands.HAND_CONNECTIONS)

    cTime = time.time()

    fps = 1/(cTime-pTime)
    pTime = cTime



    cv2.putText(img,str(int(fps)),(10,70),cv2.FONT_HERSHEY_PLAIN,3,(255,0,255),3)


    cv2.imshow("IMAGE",img)
    if cv2.waitKey(1)&0xFF==ord('q'):
        break
