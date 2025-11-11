import cv2
import mediapipe as mp


mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=2)
mp_draw = mp.solutions.drawing_utils


video = cv2.VideoCapture(0)

fingers=[]

while True:
    ret, image = video.read()
    if not ret:
        break

    image = cv2.flip(image, 1)


    rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb)


    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            
            tips=[4,8,12,16,20]
            fingers=[]
           

            if hand_landmarks.landmark[tips[0]].x < hand_landmarks.landmark[tips[0] - 1].x:
                fingers.append(1)
            else:
                fingers.append(0)


            for tip in tips[1:]:
                if hand_landmarks.landmark[tip].y<hand_landmarks.landmark[tip-2].y:
                    fingers.append(1)
                else:
                    fingers.append(0)

            total_open = fingers.count(1)
                
            if total_open == 5:
                text = "Hand is OPEN "
            elif total_open == 0:
                text = "Hand is CLOSED "
            else:
                text = f"Fingers open: {total_open}"


            cv2.putText(image, text, (30, 70), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)

            mp_draw.draw_landmarks(image, hand_landmarks, mp_hands.HAND_CONNECTIONS)

    cv2.imshow("Hand Tracking", image)


    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


video.release()
cv2.destroyAllWindows()







