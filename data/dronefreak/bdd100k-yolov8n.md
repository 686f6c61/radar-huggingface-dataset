# dronefreak/bdd100k-yolov8n

## Resumen

`dronefreak/bdd100k-yolov8n` es un detector de objetos YOLOv8n afinado por el usuario dronefreak sobre el conjunto de datos BDD100K, orientado a escenas de conduccion y vehiculos autonomos. Es un modelo de vision por computador de 3.023.198 parametros (unos 3,2 millones), pensado para detectar las diez clases de objetos de trafico definidas por BDD100K: persona, ciclista, coche, camion, autobus, tren, moto, bicicleta, semaforo y senal de trafico.

El modelo parte de los pesos preentrenados de Ultralytics YOLOv8 y se entrena con el pipeline DetectionBench del autor, con 50 epocas a 960 px de resolucion de entrada. Su interes practico reside en que es un detector extremadamente ligero (0,77 ms de latencia en TensorRT bf16 sobre una RTX 4070 SUPER, equivalente a 1294 FPS de red sin NMS) que permite despliegue en tiempo real en hardware de consumo, algo relevante para prototipos de conduccion autonoma, analisis de video de trafico y sistemas embebidos.

La ficha se publica en el Hub el 20 de septiembre de 2026 y se actualiza el 28 de diciembre de 2026, con 299 descargas acumuladas y licencia AGPL-3.0. A diferencia de los modelos generativos, este no es un modelo de lenguaje: no procesa texto ni mantiene conversaciones, y su evaluacion se limita a metricas de deteccion de objetos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (detector de objetos de una etapa, red neuronal convolucional de Ultralytics) |
| Parametros totales | 3.023.198 (3,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrenamiento 960 px) |
| Tipos de cuantizacion | no especificado por el autor; el modelo se distribuye en PyTorch (`best.pt`) y el benchmark de latencia emplea TensorRT bf16 |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | AGPL-3.0 (con restricciones adicionales de la licencia de datos BDD100K) |
| Formato de pesos | PyTorch (`best.pt`), safetensors en el Hub, exportable a TensorRT y otros formatos de Ultralytics |

Datos adicionales: el modelo se entrenó con 19,6 GFLOPs a 960 px, y el tamano del repositorio en el Hub es de 0,0 GB.

## Arquitectura y entrenamiento

La arquitectura es YOLOv8n, la variante "nano" de la familia YOLOv8 de Ultralytics: un detector de objetos de una sola etapa basado en una red convolucional ligera con cabeza de deteccion anclaje-libre. El autor parte de los pesos preentrenados de Ultralytics/YOLOv8 y los afina sobre el conjunto de datos `dronefreak/BDD100K` mediante su framework DetectionBench.

El entrenamiento se realizo durante 50 epocas con paciencia de 10, tamano de lote automatico, resolucion de entrada de 960 px, optimizador SGD con tasa de aprendizaje 0,01 y semilla 0. La evaluacion usa el validador de Ultralytics con umbral de confianza 0,001 e IoU 0,7; las metricas de precision y recall se reportan en el punto de mejor F1. Es importante senalar que el "test split" empleado no es el conjunto de test oficial de BDD100K (cuyas etiquetas no son publicas), sino el conjunto de validacion oficial de 10.000 imagenes, mas una particion del 15% del conjunto de entrenamiento oficial reservada para validacion.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion para las diez clases de BDD100K: person, rider, car, truck, bus, train, motor, bike, traffic light y traffic sign.
- Deteccion en tiempo real: latencia de 0,77 ms por imagen a 960 px en TensorRT bf16 sobre RTX 4070 SUPER (red sin NMS).
- Integracion directa con la libreria Ultralytics: `model.predict("image.jpg", conf=0.25)` tras descargar `best.pt` del Hub.
- Exportacion a TensorRT y otros formatos soportados por Ultralytics para despliegue en produccion.
- No soporta generacion de texto, razonamiento verbal, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision por computador de deteccion de objetos.
- La tarjeta del modelo incluye un video de demostracion con detecciones sobre clips de test de BDD100K.

## Casos de uso

- Prototipado rapido de deteccion en escenas de trafico: gracias a sus 3,2 millones de parametros y 0,77 ms de latencia, se puede ejecutar en tiempo real en una GPU de consumo para validar hipotesis de deteccion de coches, personas y senales antes de pasar a modelos mayores.
- Analisis de video de trafico en camaras urbanas: el modelo procesa flujos de video de carretera a 960 px y permite contar vehiculos por clas (coche, camion, autobus, moto) sin infraestructura de GPU dedicada.
- Sistemas de asistencia a la conduccion en vehiculos de prototipo: deteccion de personas, ciclistas y motos con precision alta en coches (mAP@50 de 79,67), adecuada para alertas tempranas de obstaculos en bancos de pruebas academicos.
- Deteccion de senales y semaforos en investigacion de conduccion autonoma: clases `traffic light` (mAP@50 64,45) y `traffic sign` (mAP@50 67,55) utiles para estudios de reconocimiento de senalizacion a distintas resoluciones.
- Docencia y formacion en vision por computador: modelo pequeno y reproducible con receta documentada (50 epocas, SGD 0,01, 960 px) que sirve como ejemplo de fine-tuning de YOLOv8 sobre datasets reales.
- Comparativa de familias de detectores: el zoo de modelos BDD100K del mismo autor (YOLO26, YOLOv10, YOLO11, YOLOv8, YOLOv9, RF-DETR) permite usar este modelo como referencia de la variante mas ligera en estudios de trade-off precision/latencia.
- Despliegue en dispositivos con recursos limitados: al ser la variante "n" de YOLOv8, es apta para edge computing en conjuncion con TensorRT, siempre que se respete la licencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test descrito (conjunto de validacion oficial de BDD100K de 10.000 imagenes, medido en PyTorch a 960 px, validador de Ultralytics con conf 0,001 e IoU 0,7; precision y recall en el mejor F1):

| Metrica | Valor |
|---|---|
| mAP@50 | 51,67 % |
| mAP@50-95 | 29,09 % |
| Precision | 70,95 % |
| Recall | 46,59 % |
| Parametros | 3,2 M |
| FLOPs | 19,6 G a 960 px |
| Latencia | 0,77 ms (1294 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS |

Resultados por clase del mismo modelo (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| person | 61,65 | 30,82 |
| rider | 41,33 | 20,69 |
| car | 79,67 | 49,26 |
| truck | 61,86 | 44,77 |
| bus | 60,43 | 46,63 |
| train | 0,0 | 0,0 |
| motor | 37,35 | 17,59 |
| bike | 42,38 | 20,71 |
| traffic light | 64,45 | 24,58 |
| traffic sign | 67,55 | 35,87 |

Comparativa con otros modelos del mismo zoo BDD100K (todas las cifras declaradas por el autor; latencia en TensorRT bf16, batch 1, RTX 4070 SUPER; YOLO a 960 px, RF-DETR a 576 px; NMS no incluido para YOLOv8, v9, v10, v11 y v26):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 | 3,71 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 | no medido |
| YOLO11m | 61,10 | 35,57 | 66,78 | 55,61 | 3,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 | 3,87 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 | 1,73 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 | 1,62 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 | no medido |
| YOLO11s | 57,63 | 33,10 | 74,31 | 52,42 | 1,61 |
| RF-DETR Nano | 56,90 | 31,58 | 80,68 | 64,78 | 2,10 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 | 0,91 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 | 1,38 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 | no medido |
| **YOLOv8n (este modelo)** | **51,67** | **29,09** | **70,95** | **46,59** | **0,77** |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 | 0,84 |

## Requisitos de hardware

- VRAM estimada para inferencia: no publicada por el autor. Para un modelo de 3,2 millones de parametros en bf16 el peso ronda los 6-7 MB, por lo que la memoria necesaria viene dominada por las activaciones a 960 px de resolucion y por el tamano de lote.
- GPU recomendadas: la medicion oficial se realiza en una RTX 4070 SUPER con TensorRT bf16 y una latencia de 0,77 ms (batch 1, red sin NMS). Para los modelos de mayor tamano del zoo se usan igualmente GPUs de consumo; no se publican cifras para A100 o H100.
- Cabe en GPU de consumo: por tamano (3,2 M de parametros) es apto para tarjetas de gama media y baja; no se han publicado mediciones especificas para GTX, RTX 4090, Jetson ni otras consumer GPU.
- Opciones de despliegue: PyTorch/Ultralytics (`best.pt`), exportacion a TensorRT (formato empleado en el benchmark), y los formatos de exportacion que Ultralytics soporta. No hay datos de compatibilidad con llama.cpp, Ollama, vLLM o TGI, que no aplican a modelos de deteccion de esta familia.
- Latencia y throughput: 0,77 ms por imagen (1294 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS. No se publica latencia en PyTorch ni en entornos sin GPU.

## Comparativa con modelos similares

Alternativas directas de detector en la misma familia y escala nano, segun los datos del zoo del autor (todas afinadas sobre BDD100K con la misma receta):

| Modelo | Parametros | Contexto / entrada | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLOv8n (este modelo) | 3,2 M | 960 px | 51,67 | 29,09 | AGPL-3.0 + licencia de datos BDD100K | Hub de Hugging Face (`dronefreak/bdd100k-yolov8n`) |
| YOLO11n | no disponible | 960 px | 51,63 | 29,06 | no disponible | Zoo del autor |
| YOLO26n | no disponible | 960 px | 52,25 | 29,23 | no disponible | Zoo del autor |
| YOLOv9t | no disponible | 960 px | 52,04 | 29,46 | no disponible | Zoo del autor |
| YOLOv10n | no disponible | 960 px | 51,95 | 29,31 | no disponible | Zoo del autor |
| RF-DETR Nano | no disponible | 576 px | 56,90 | 31,58 | no disponible | Zoo del autor |

En la escala pequena o media destaca RF-DETR Nano por su precision/recall (80,68 / 64,78) a costa de una latencia de 2,10 ms, mas de 2,7 veces la de YOLOv8n. Los modelos de tamano "s" y "m" del zoo (YOLOv8s, YOLO26s, YOLOv8m, etc.) ganan entre 6 y 10 puntos de mAP@50 frente a este modelo, pero con latencias de 1,62 a 3,87 ms.

## Limitaciones y advertencias

- El modelo no es comparable con el leaderboard oficial de BDD100K: las etiquetas del test oficial no son publicas, y aqui el "test" es la validacion oficial (10.000 imagenes) mas un 15% del entrenamiento reservado para validacion.
- Fuerte desequilibrio de clases: coche (55,4% de las cajas), senal de trafico (18,6%) y semaforo (14,5%) dominan; rider (0,4%), motor (0,2%) y sobre todo train (unos 150 cajas en todo el dataset) son raros. La metrica de train es 0,0 y las de rider y motor se miden sobre muy pocos ejemplos, proximas al ruido.
- Objetos pequenos: la caja mediana ocupa solo el 0,09% de un fotograma de 1280x720, y los semaforos y senales tienen medianas de unos 16 y 21 px a resolucion nativa; su rendimiento depende criticamente de la resolucion de entrada.
- Solo etiquetas de deteccion: se descartan las anotaciones de marcas de carril y areas transitables de BDD100K; el modelo no cubre esas tareas.
- Condiciones no desglosadas: las imagenes abarcan distintas condiciones meteorologicas, de hora del dia y de escena, pero las metricas se agregan sobre todas ellas; la generalizacion fuera de las carreteras de EE. UU. que cubre BDD100K no se ha probado.
- Licencia: AGPL-3.0 para el modelo y restricciones adicionales de la licencia de datos de BDD100K, que permite redistribucion solo con fines educativos, de investigacion y sin animo de lucro con aviso; el uso comercial requiere permiso separado de UC Berkeley Office of Technology Licensing.
- Antiguedad de las etiquetas: las etiquetas de deteccion son de la version original de 2018 de BDD100K (no de la publicacion de 2020), obtenidas a traves de un espejo de Kaggle de dos saltos; la tarjeta del dataset explica por que no se pudo localizar o verificar una version posterior.
- Precision/recall con convencion propia: se reportan en el mejor F1 de cada framework y no son directamente comparables con las de otros frameworks; el exchange de latencia se midio en TensorRT bf16 pero la exactitud se midio en PyTorch.
- Riesgo de alucinacion en sentido estricto: no aplica a modelos de deteccion, pero si existe riesgo de falsos positivos y falsos negativos, especialmente en clases raras y objetos pequenos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolov8n
- Dataset BDD100K en el Hub: https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Video de demostracion: https://huggingface.co/dronefreak/bdd100k-yolov8n/resolve/main/assets/demo_banner.mp4
- Ultralytics (libreria y modelo base): https://github.com/ultralytics/ultralytics
- BDD100K (conjunto de datos): https://bdd-data.berkeley.edu/
