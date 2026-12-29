# dronefreak/bdd100k-yolov8m

## Resumen

bdd100k-yolov8m es un modelo de deteccion de objetos basado en YOLOv8m de Ultralytics, ajustado por el usuario dronefreak sobre el conjunto de datos BDD100K de escenas de conduccion. Resuelve la tarea de deteccion 2D de diez clases relevantes para conduccion autonoma: persona, ciclista, coche, camion, autobus, tren, moto, bicicleta, semaforo y senal de trafico.

El modelo parte de la arquitectura YOLOv8 en variante media, con 25,9 millones de parametros y pesos en formato safetensors y PyTorch (`best.pt`), evaluado a una resolucion de entrada de 960 px. El ajuste se realizo durante 50 epocas con SGD, batch 16 y paciencia de 10, siguiendo el recetario reproducible de DetectionBench del propio autor.

Es relevante porque ofrece un punto de referencia reproducible y comparativo dentro de una "zoo" de detectores (YOLOv8, YOLO11, YOLOv10, YOLO26 y RF-DETR) evaluados con la misma receta sobre BDD100K, lo que permite comparar familias de modelos en condiciones homogeneas. Su licencia AGPL-3.0 y las restricciones del dataset BDD100K condicionan su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (Ultralytics, detector de un solo estadio basado en CNN) |
| Parametros totales | 25.895.230 (25,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; resolucion de entrada 960 px) |
| Tipos de cuantizacion | No disponible explicitamente; el autor reporta latencia con TensorRT bf16 |
| Idiomas soportados | No aplicable (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (repositorio) y PyTorch `best.pt` (quick start) |

## Arquitectura y entrenamiento

YOLOv8m es un detector de objetos de un solo estadio con backbone CNN y cabezal de deteccion acoplado, de la familia Ultralytics YOLOv8. El modelo cuenta con 25,9 millones de parametros y un coste computacional de 177,5 GFLOPs a 960 px segun los metadatos del autor.

El ajuste fino se realizo sobre el conjunto BDD100K (dataset `dronefreak/BDD100K`) con 50 epocas, paciencia de 10, batch de 16, resolucion de 960 px, optimizador SGD con learning rate 0,01 y semilla 0. La evaluacion se hizo con `val` de Ultralytics (confianza 0,001, IoU 0,7). El autor advierte que el split denominado `test` corresponde a la validacion oficial de BDD100K (10.000 imagenes) mas un 15% reservado del train oficial, y no al test-server oficial, por lo que los resultados no son comparables con la leaderboard oficial.

## Capacidades

- Deteccion de objetos 2D en escenas de conduccion para 10 clases: person, rider, car, truck, bus, train, motor, bike, traffic light y traffic sign.
- Deteccion de semaforos y senales de trafico, aunque con menor rendimiento por su pequeno tamano en la imagen.
- Inferencia en tiempo real: 3,87 ms por imagen (258 FPS) con TensorRT bf16 en RTX 4070 SUPER (solo red, sin NMS).
- Soporte de inferencia mediante la libreria Ultralytics (`YOLO.predict`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente de vision).
- No cubre tareas de segmentacion de carriles ni area transitable: el autor indica que solo se conservan las etiquetas de deteccion 2D.

## Casos de uso

- Percepcion en vehiculos autonomos de investigacion: el modelo detecta coches, peatones, ciclistas y semaforos a 960 px con 60,89 mAP@50, adecuado para prototipos de percepcion en entornos academicos o de investigacion sobre conduccion.
- Sistemas avanzados de asistencia al conductor (ADAS): la deteccion de personas, ciclistas y semaforos permite construir alertas de colision o avisos de cambio de semaforo en tiempo real, aprovechando los 3,87 ms de latencia con TensorRT.
- Analisis de trafico y conteo de vehiculos: clasificacion y conteo de coches, camiones, autobuses y motos en grabaciones de camaras de trafico, gracias a su rendimiento superior en clases frecuentes (car con 84,22 mAP@50).
- Investigacion comparativa de detectores: el modelo forma parte de una zoo con la misma receta de evaluacion, util para benchmarkear YOLOv8m frente a YOLO11m, YOLOv10m, YOLO26m o RF-DETR en igualdad de condiciones.
- Deteccion de senales y semaforos en pipelines de vision: util en tareas de reconocimiento de senalizacion, aunque con precision limitada por el tamano reducido de los objetos (medianas de ~16 px para semaforos y ~21 px para senales).
- Prototipado rapido con Ultralytics: integracion directa con `ultralytics` y `huggingface_hub` para desplegar detectores en notebooks, demos o validaciones de modelos en entornos de investigacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) sobre el split `test` de BDD100K:

| Metrica | Valor |
|---|---:|
| mAP@50 | 60,89 % |
| mAP@50-95 | 35,47 % |
| Precision | 66,52 % |
| Recall | 55,42 % |
| Parametros | 25,9 M |
| FLOPs | 177,5 B @ 960 px |
| Latencia | 3,87 ms (258 FPS) |

Comparativa de la zoo del autor sobre el mismo split (los datos declarados por el autor):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 | 3,71 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 | – |
| YOLO11m | 61,1 | 35,57 | 66,78 | 55,61 | 3,61 |
| **YOLOv8m** | **60,89** | **35,47** | **66,52** | **55,42** | **3,87** |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 | 1,73 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 | 1,62 |
| RF-DETR Nano | 56,9 | 31,58 | 80,68 | 64,78 | 2,10 |

Latencia medida con TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (NMS no incluido); YOLO a 960 px y RF-DETR a 576 px. La precision y el recall corresponden a la confianza de mejor F1. La exactitud se midio en PyTorch, no en el motor bf16.

Resultados por clase (mAP@50 / mAP@50-95): person 72,57/38,71; rider 54,62/29,58; car 84,22/52,79; truck 70,4/51,88; bus 68,88/53,84; train 0,39/0,14; motor 52,6/27,01; bike 57,26/30,08; traffic light 71,82/28,89; traffic sign 76,16/41,77.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 25,9 M de parametros, la huella en FP32 ronda los 104 MB de pesos, y en bf16/FP16 alrededor de 52 MB, por lo que cabe comodamente en cualquier GPU consumer moderna.
- GPU recomendadas: por el dato del autor, RTX 4070 SUPER (3,87 ms con TensorRT bf16); en general es adecuado para RTX 30/40 Series, A100, H100 y similares.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer actual (y probablemente incluso en GPU integradas para uso no intensivo).
- Opciones de despliegue: libreria Ultralytics (PyTorch), exportacion a TensorRT (medida por el autor), y potencialmente ONNX o formatos soportados por Ultralytics (no declarados explicitamente en la informacion disponible).
- Latencia y throughput estimados: 3,87 ms/imagen, 258 FPS en RTX 4070 SUPER con TensorRT bf16, batch 1, solo red sin NMS.
- Nota: el repositorio ocupa 0,1 GB.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| YOLOv8m (este modelo) | 25,9 M | 60,89 | 35,47 | AGPL-3.0 | Hugging Face (dronefreak/bdd100k-yolov8m) |
| YOLO11m | no disponible | 61,1 | 35,57 | AGPL-3.0 (Ultralytics) | Zoo del autor |
| YOLOv10m | no disponible | 61,13 | 35,63 | AGPL-3.0 | Zoo del autor |
| YOLO26m | no disponible | 61,55 | 35,88 | no disponible | Zoo del autor |
| RF-DETR Nano | no disponible | 56,9 | 31,58 | no disponible | Zoo del autor |

Las cifras de la comparativa provienen de la misma zoo y receta de evaluacion del autor, por lo que son comparables entre si. Los parametros y licencias de los modelos alternativos no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- Resultados no verificados (`verified: false`): los benchmarks son declarados por el autor.
- No comparable con la leaderboard oficial de BDD100K: el split `test` usado es la validacion oficial (10.000 imagenes) mas un 15% del train oficial.
- Desbalance severo de clases: dominan car (55,4%), traffic sign (18,6%) y traffic light (14,5%), mientras que rider (0,4%), motor (0,2%) y especialmente train (~150 cajas en todo el dataset) son raras; el rendimiento en train es practicamente ruido (0,39 mAP@50).
- Objetos pequenos: la mediana de las cajas cubre solo 0,09% del fotograma a 1280x720; semaforos (~16 px) y senales (~21 px) son las clases mas dificiles y dependen fuertemente de la resolucion de entrada.
- Solo deteccion 2D: no se conservan las anotaciones de carriles ni de area transitable.
- Condiciones no desagregadas: los resultados agregan todas las condiciones meteorologicas, de iluminacion y de escena; la generalizacion fuera de las carreteras de EE. UU. de BDD100K no esta probada.
- Licencia AGPL-3.0 del codigo/modelo y restriccion no comercial de redistribucion del dataset BDD100K: el uso comercial puede requerir permiso adicional de la Oficina de Licencias Tecnologicas de UC Berkeley.
- Etiquetas con antiguedad de 2018, no de la publicacion de 2020, y obtenidas mediante un espejo intermedio en Kaggle, con posibles diferencias respecto a la version oficial.
- Riesgo de alucinacion: al ser un detector, el riesgo se traduce en falsos positivos o falsos negativos, especialmente en clases raras y objetos pequenos; el umbral de confianza (por ejemplo 0,25 en el quick start) debe ajustarse segun el caso de uso.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolov8m
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Modelo base: https://huggingface.co/Ultralytics/YOLOv8
- Demo banner (asset): https://huggingface.co/dronefreak/bdd100k-yolov8m/resolve/main/assets/demo_banner.mp4
