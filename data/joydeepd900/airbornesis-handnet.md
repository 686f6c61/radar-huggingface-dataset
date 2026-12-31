# joydeepd900/airbornesis-handnet

## Resumen

Airbornesis-HandNet es un modelo ONNX cuantizado en INT8 de 3,54 MiB que resuelve la deteccion y el seguimiento de manos (21 puntos de referencia) junto con profundidad relativa, presencia, lateralidad y clasificacion de gestos en un unico pase. Lo desarrolla joydeepd900 como componente del proyecto Airbornesis, una aplicacion de escritorio orientada a replicar la experiencia de un touchpad mediante una webcam estandar, sin conexion y en CPU. Su relevancia inmediata reside en que sustituye a MediaPipe Lite como backend con una latencia live de 4,05 ms frente a 8,51 ms y un consumo de CPU del 3,15% en 12 nucleos, manteniendo una ventana de entrada reducida de 192x192 y un contrato de E/S estrictamente definido (simcc_x, simcc_y, rel_z, presence, handedness y action_logits).

El modelo esta pensado para pipelines de edge AI y aplicaciones de interaccion gestual en tiempo real donde el presupuesto de computo es minimo. No se ha publicado informacion sobre el numero de parametros totales, la longitud de contexto (no aplica a un modelo de vision) ni los idiomas soportados (no aplica). La licencia del artefacto es CC BY-SA 4.0, condicionada por la procedencia de HaGRIDv2, mientras que el codigo de la aplicacion Airbornesis se distribuye bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone MobileNetV4 Conv Small (inicializacion fresca mediante timm) con cabeceras de deteccion de puntos clave SimCC, profundidad relativa, presencia, lateralidad y clasificacion de gestos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | INT8 estatico mixto con QDQ (activaciones QUInt8, pesos QInt8, per_channel=True, percentile 99,95); cabeceras FP32 y Resize bilineal FP32 |
| Idiomas soportados | no disponibles |
| Licencia | CC BY-SA 4.0 (artefacto); Apache-2.0 (codigo de Airbornesis) |
| Formato de pesos | ONNX opset 17 (hand_net_int8.onnx, 3.708.139 bytes / 3,536 MiB) |

## Arquitectura y entrenamiento

El modelo es una red convolutional multitarea sobre un backbone MobileNetV4 Conv Small inicializado desde cero (sin pesos preentrenados), con una entrada RGB fija de 192x192 en formato NCHW y normalizacion ImageNet embebida en el grafo. Las cabeceras producen dos mapas de logits SimCC de 384 bins por eje (resolucion subpixel 2x sobre [0, 192)), una prediccion de profundidad relativa al punado z/224, un logit de presencia, un logit de lateralidad y 10 logits de accion ordenados (open_palm, fist, left_pinch, right_pinch, middle_pinch, scroll, zoom, pinky_swipe, index_swipe, no_hand). La decodificacion sugerida es argmax o soft-argmax local con radio 3 y tau 0,5, seguida de division por 2.

El entrenamiento combina etiquetas de HaGRIDv2 (con su licencia personalizada estilo CC BY-SA 4.0), pseudoetiquetas offline generadas por MediaPipe hand_landmarks_detector en FP16 con TTA de consistencia por flip en dos pases, y sesiones de webcam capturadas por el autor (s01–s05). No se emplearon pesos ni etiquetas de WiLoR o MANO. No se ha publicado informacion sobre el numero total de tokens o imagenes de entrenamiento, la composicion exacta del dataset ni el uso de RLHF/DPO (no aplica a un modelo de vision).

## Capacidades

- Deteccion de 21 puntos de referencia de la mano (SimCC 2D con resolucion subpixel 2x).
- Estimacion de profundidad relativa por punto (z restado respecto a la muneca, normalizado).
- Clasificacion de presencia de mano (umbral recomendado sigmoid(presence) >= 0,50).
- Clasificacion de lateralidad izquierda/derecha (polaridad selfie espejada).
- Clasificacion de 10 gestos: open_palm, fist, left_pinch, right_pinch, middle_pinch, scroll, zoom, pinky_swipe, index_swipe, no_hand.
- Ejecucion offline en CPU con ONNX Runtime 2.0.0-rc.15 sin dependencias de GPU.
- Compatible con pipelines de extraccion de caracteristicas de imagen (pipeline_tag: image-feature-extraction).
- No soporta tool calling, agentes, ni razonamiento multi-paso (no aplica a su naturaleza).
- No incluye vision general, audio ni modo thinking.

## Casos de uso

- Control gestual de touchpad virtual: el modelo emite 21 landmarks y profundidad relativa a 1,58 ms en CPU (batch 1), suficiente para alimentar un cursor y gestos de scroll/zoom sin retardo perceptible.
- Videollamadas con gestos de silencio o reacciones: la cabecera action_logits con 10 gestos y la lateralidad permiten disparar eventos en tiempo real con 4,05 ms de latencia live.
- Automatizacion de accesibilidad para usuarios con movilidad reducida: el bajo consumo (3,15% de CPU) permite ejecutarlo en continuo en portatiles modestos.
- Segmentacion previa para reconocimiento de lengua de signos: los 21 puntos con profundidad sirven como entrada a clasificadores de secuencias gestuales.
- Interaccion en quioscos o demos en navegador: al ser ONNX INT8 sin dependencias, se integra en inferencia en cliente (onnxruntime-web) para experiencias interactivas.
- Screening de higiene de manos: la deteccion de gestos como open_palm o fist permite clasificar fases de lavado en camaras fijas.
- Prototipado de fisioterapia de mano: la variacion frame-to-frame de las puntas (mediana 1,85–2,17 px) sirve para monitorizar rangos de movimiento.

## Benchmarks y rendimiento

| Metrica | HandNet INT8 | MediaPipe Lite (baseline) |
|---|---:|---:|
| Latencia offline CPU (t=1 / t=2 / t=4) | 1,58 / 1,12 / 0,95 ms | 4,90 / 3,34 / 2,69 ms (2,98x mas rapido a t=2) |
| Latencia live shadow (t=2, incluye warp NCHW 192) | 4,05 ms (p95 4,76) | 8,51 ms (p95 9,18) (2,10x mas rapido) |
| CPU de proceso en live (t=2, 12 nucleos) | 3,15% | no disponible |
| Concordancia live presence / handedness (n=200) | 100,0% / 97,0% | baseline |
| Delta tip frame a frame (med/p95 px, n=199) | pulgar 2,17/19,42; indice 1,85/29,39 | pulgar 2,54/28,41; indice 1,94/40,76 |
| hagrid_val (n=6.098) 2D / tip / PCK@5 / Hand | 2,63 / 3,02 px / 90,4% / 99,57% | no disponible |
| hardneg_val FPR (n=427) | 0,00% (0/427) | no disponible |
| s02_night_time (n=299) 2D / tip / pFPR / Hand | 4,68 / 5,38 px / 0,00% / 95,32% | no disponible |
| s05_mid_far (n=200) 2D / tip / pFPR / Hand / ActF1 | 4,16 / 5,32 px / 0,00% / 98,00% / 90,81% | no disponible |

## Requisitos de hardware

- Inferencia en CPU recomendada: latencia inferior a 2 ms por fotograma a batch 1, con 3,15% de CPU en un procesador de 12 nucleos durante captura live.
- GPU no requerida; el artefacto esta disenado para CPU y no se proporcionan tiempos de GPU.
- Cabe en cualquier equipo consumer, incluidos portatiles sin GPU dedicada; el modelo ocupa 3,536 MiB en disco.
- Opciones de despliegue: ONNX Runtime (CPU, probado con 2.0.0-rc.15), onnxruntime-web para navegador y cualquier runtime compatible con opset 17 e int8.
- Throughput estimado: ~632 fps a batch 1 en modo offline y ~247 fps en modo live shadow (4,05 ms), segun los datos aportados.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato/cuantizacion | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Airbornesis-HandNet | no disponible | 192x192 RGB | ONNX INT8 (3,54 MiB) | 21 landmarks, depth, presence, handedness, 10 gestos | CC BY-SA 4.0 | Hugging Face (joydeepd900/airbornesis-handnet) |
| Google MediaPipe Hands (hand_landmarker) | no disponible | variable | TFLite FP16 | 21 landmarks, handedness | Apache-2.0 | Google AI Edge |
| MediaPipe Lite (baseline comparado) | no disponible | variable | TFLite | 21 landmarks, handedness | Apache-2.0 | Google AI Edge |

No se dispone de datos publicados de otros modelos con cabecera combinada de gestos y profundidad para comparar directamente; la unica comparacion numerica proporcionada es frente a MediaPipe Lite.

## Limitaciones y advertencias

- No se han publicado sesgos conocidos; al entrenarse con HaGRIDv2 y sesiones de webcam del autor, el dominio puede estar sesgado hacia condiciones de iluminacion y distancia similares a las de captura (s02_night_time empeora a 4,68 px 2D frente a 2,63 px en hagrid_val).
- Riesgo de alucinacion: la cabecera presence sirve de compuerta; el autor advierte explicitamente de no filtrar por action_logits, pero un umbral incorrecto puede producir falsos positivos de mano inexistente.
- Limitacion de contexto: entrada fija de 192x192, por lo que manos lejanas (s05_mid_far con tip 5,32 px) reducen precision.
- La precision de lateralidad (97,0%) asume polaridad selfie espejada; en camaras no espejadas puede invertirse.
- Licencia CC BY-SA 4.0: exige atribucion y ShareAlike, y ademas arrastra las condiciones de HaGRIDv2 (atribucion de Kapitanov et al.); su uso comercial es posible pero con obligaciones de compartir bajo la misma licencia.
- No incluye pesos ni etiquetas de WiLoR o MANO, pero el usuario debe verificar la compatibilidad de su producto con la cadena de licencias (HaGRIDv2 + Apache-2.0 + autor).
- No dispone de idiomas ni de contexto textual; cualquier aplicacion que requiera razonamiento o conversacion debe combinarlo con otro modelo.

## Enlaces

- Hugging Face: https://huggingface.co/joydeepd900/airbornesis-handnet
- Repositorio Airbornesis: https://github.com/joydeepd900/Airbornesis
- HaGRIDv2: https://github.com/hukenovs/hagrid (licencia: https://github.com/hukenovs/hagrid/blob/master/license/en_us.pdf)
- MediaPipe hand_landmarker: https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker
- MobileNetV4 en timm: https://huggingface.co/timm/mobilenetv4_conv_small.e2400_r224_in1k
