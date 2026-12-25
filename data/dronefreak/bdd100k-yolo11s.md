# dronefreak/bdd100k-yolo11s

## Resumen

bdd100k-yolo11s es un detector de objetos YOLO11s ajustado (fine-tuned) sobre el conjunto de datos BDD100K para escenas de conduccion autonoma, publicado por el usuario dronefreak bajo el paraguas de su proyecto DetectionBench. Parte de los pesos preentrenados Ultralytics/YOLO11 y se especializa en las 10 clases de deteccion 2D de BDD100K: persona, ciclista, coche, camion, autobus, tren, moto, bicicleta, semaforo y senal de trafico.

El modelo resuelve la tarea de deteccion de objetos en imagenes de trafico rodado a 960 px de resolucion de entrada, con un tamano compacto de 9,46 millones de parametros (9,5 M en la model card) y 48,8 GFLOPs. Su interes practico radica en la relacion precision/latencia: alcanza 1,61 ms por imagen (622 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER, lo que lo hace apto para prototipado rapido y despliegue en hardware consumer.

La relevancia actual del modelo es doble: por un lado, ofrece una receta reproducible y una evaluacion homogenea frente a otros detectores de la misma familia (YOLOv8, YOLOv10, YOLO26, RF-DETR) dentro del zoo de BDD100K de DetectionBench; por otro, su licencia AGPL-3.0 y la licencia no comercial de los datos BDD100K condicionan fuertemente su uso en produccion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (Ultralytics, deteccion de objetos de una etapa basada en CNN) |
| Parametros totales | 9.461.646 (9,5 M segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible de forma explicita; la evaluacion de latencia usa TensorRT en bf16 |
| Idiomas soportados | no disponible (modelo de vision; las imagenes de BDD100K proceden de escenas viales de EE. UU.) |
| Licencia | agpl-3.0 |
| Formato de pesos | safetensors en el repo del Hub; el ejemplo de uso descarga `best.pt` (PyTorch) via `hf_hub_download` |
| Libreria | ultralytics |
| Pipeline | object-detection |
| Tamano del repo | 0,1 GB |
| Modelo base | Ultralytics/YOLO11 |
| Dataset de ajuste | dronefreak/BDD100K |
| Computo por imagen | 48,8 GFLOPs a 960 px |

## Arquitectura y entrenamiento

El modelo es un YOLO11s de Ultralytics, un detector de objetos de una etapa con backbone y cuello convolucionales y una cabeza de prediccion anclada libre (anchor-free) con asignacion de etiquetas tipo task-aligned. Se parte de los pesos preentrenados de Ultralytics/YOLO11 y se ajusta sobre las anotaciones de deteccion 2D de BDD100K, que cubren 10 clases de trafico rodado.

La receta de entrenamiento documentada por el autor es: 50 epocas con paciencia de 10, batch automatico, resolucion de entrada de 960 px, optimizador SGD con learning rate 0.01 y semilla 0. Los resultados se miden con la funcion `val` de Ultralytics sobre el split de test (que en realidad es el split de validacion oficial de BDD100K, 10.000 imagenes) con confianza 0.001 e IoU 0.7; precision y recall se reportan en la confianza de mejor F1. No se menciona en la informacion disponible el uso de tecnicas adicionales como RLHF, DPO ni decodificacion especulativa, que tampoco aplican a un detector.

## Capacidades

- Deteccion de objetos 2D en imagenes de escenas de conduccion: persona, ciclista, coche, camion, autobus, tren, moto, bicicleta, semaforo y senal de trafico.
- Salida por caja delimitadora con clase y confianza; los resultados pueden visualizarse con `results[0].show()` de Ultralytics.
- Inferencia a 960 px de resolucion, adecuada para objetos pequenos como semaforos y senales (medianas de unos 16 px y 21 px a resolucion nativa 1280x720).
- Funciona con la API estandar de Ultralytics (`YOLO(...).predict(...)`), con umbral de confianza configurable (por ejemplo `conf=0.25`).
- Exportacion a formatos de despliegue compatibles con Ultralytics (TensorRT, entre otros); la latencia publicada se midio con TensorRT bf16.
- No incluye capacidades de generacion de texto, razonamiento, codigo, vision-lenguaje, tool calling ni agentes.

## Casos de uso

- Prototipado de sistemas ADAS en vehiculo o laboratorio: el modelo detecta coches, peatones, semaforos y senales a 622 FPS en una RTX 4070 SUPER, lo que permite ciclos de experimentacion iterativos con retroalimentacion en tiempo real sobre grabaciones de camara.
- Analisis de flotas y trafico a partir de video: procesar grabaciones de BDD100K o de camaras propias para contar vehiculos y peatones, detectar infracciones de semaforo y clasificar ocupacion de carriles, aprovechando el bajo coste computacional de 48,8 GFLOPs por imagen.
- Benchmark interno de detectores: el modelo forma parte del zoo de DetectionBench, que evalua YOLOv8, YOLOv10, YOLO26, YOLO11 y RF-DETR con la misma receta; sirve como linea base compacta (mAP@50 57,63) para comparar mejoras de arquitectura o hiperparametros.
- Investigacion academica en percepcion vial: con licencia AGPL-3.0 y datos BDD100K de uso no comercial, encaja en proyectos universitarios de deteccion de peatones y vehiculos con presupuesto de GPU limitado.
- Deteccion de senales y semaforos en imagenes de alta resolucion: las clases `traffic sign` (mAP@50 73,48) y `traffic light` (mAP@50 69,56) son las mejor resueltas tras `car` y `truck`, utiles en escenarios de asistencia a la conduccion centrados en senaletica.
- Integracion en pipelines de video con hardware embebido o consumer: al ser un modelo de 9,5 M de parametros en un repo de 0,1 GB, puede desplegarse en Jetson o GPUs de gama media para prefilter de eventos y luego escalar a un detector mayor solo en fotogramas con detecciones relevantes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model card (test split, 960 px, Ultralytics `val`, conf 0.001, IoU 0.7; precision y recall en mejor F1):

| Metrica | Valor |
|---|---:|
| mAP@50 | 57,63 |
| mAP@50-95 | 33,10 |
| Precision | 74,31 |
| Recall | 52,42 |
| Parametros | 9,5 M |
| FLOPs | 48,8 B a 960 px |
| Latencia | 1,61 ms (622 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS) |

Comparativa del zoo BDD100K de DetectionBench (mismas condiciones; latencia TensorRT bf16 en RTX 4070 SUPER, YOLO a 960 px, RF-DETR a 576 px, sin NMS para YOLOv8/v9/v11):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 | 3,71 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 | – |
| YOLO11m | 61,10 | 35,57 | 66,78 | 55,61 | 3,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 | 3,87 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 | 1,73 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 | 1,62 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 | – |
| YOLO11s (este modelo) | 57,63 | 33,10 | 74,31 | 52,42 | 1,61 |
| RF-DETR Nano | 56,90 | 31,58 | 80,68 | 64,78 | 2,10 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 | 0,91 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 | 1,38 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 | – |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 | 0,77 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 | 0,84 |

Resultados por clase de este modelo:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 68,04 | 35,42 |
| rider | 48,69 | 25,05 |
| car | 82,48 | 51,56 |
| truck | 67,33 | 49,54 |
| bus | 66,07 | 51,25 |
| train | 0,20 | 0,12 |
| motor | 48,18 | 24,03 |
| bike | 52,33 | 26,59 |
| traffic light | 69,56 | 27,52 |
| traffic sign | 73,48 | 39,89 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 9,5 M de parametros y 48,8 GFLOPs por imagen, la huella en memoria es pequena, pero el autor no publica cifras de VRAM.
- GPU medida por el autor: RTX 4070 SUPER con TensorRT bf16, batch 1, 1,61 ms por imagen (622 FPS) a 960 px, midiendo solo la red y sin NMS.
- GPU recomendadas: no hay recomendaciones explicitas; por las cifras publicadas, cualquier GPU NVIDIA moderna con soporte TensorRT (RTX 4070 SUPER y superiores) es suficiente. El modelo cabe en GPU consumer.
- Opciones de despliegue: API de Ultralytics en PyTorch (`YOLO(...).predict(...)`), exportacion TensorRT (formato usado para la latencia publicada) y, por compatibilidad con Ultralytics, otras opciones de exportacion de la libreria; no se documentan en la ficha vLLM, llama.cpp, Ollama ni TGI, que no aplican directamente a este detector.
- Latencia y throughput: 1,61 ms por imagen, 622 FPS, en RTX 4070 SUPER con TensorRT bf16, batch 1, sin NMS. La precision se midio en PyTorch, no sobre el motor bf16.

## Comparativa con modelos similares

Dentro del mismo zoo BDD100K de DetectionBench, el modelo se compara con:

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| bdd100k-yolo11s (este modelo) | 9,5 M | 57,63 | 33,10 | 1,61 | AGPL-3.0 | huggingface.co/dronefreak/bdd100k-yolo11s |
| YOLO11n | no disponible | 51,63 | 29,06 | 0,84 | Ultralytics (AGPL-3.0 o licencia comercial) | ecosistema Ultralytics/DetectionBench |
| YOLO26s | no disponible | 58,76 | 33,86 | 1,73 | no disponible | zoo DetectionBench |
| YOLOv8s | no disponible | 57,93 | 33,25 | 1,62 | Ultralytics | zoo DetectionBench |
| RF-DETR Nano | no disponible | 56,90 | 31,58 | 2,10 | no disponible | zoo DetectionBench |

Frente a YOLO11n, YOLO26s y YOLOv8s, el modelo ofrece un punto intermedio de precision y latencia muy cercano a YOLOv8s (57,93/33,25) y ligeramente por debajo de YOLO26s (58,76/33,86). RF-DETR Nano, pese a un mAP inferior, obtiene precision (80,68) y recall (64,78) sensiblemente mas altos en su convencion de mejor F1, con una latencia mayor.

## Limitaciones y advertencias

- Riesgo de alucinacion y errores de deteccion: los valores de precision (74,31) y recall (52,42) implican falsos positivos y, sobre todo, un ~48% de objetos no detectados segun la convencion de mejor F1.
- Clase `train` practicamente no funcional: mAP@50 de 0,20 y mAP@50-95 de 0,12, con solo unos 150 cajas en todo el dataset; la metrica es ruido.
- Desequilibrio severo de clases: `car` (55,4% de las cajas), `traffic sign` (18,6%) y `traffic light` (14,5%) dominan; `rider` (0,4%) y `motor` (0,2%) son raras y se evaluan sobre muy pocos ejemplos.
- Objetos pequenos: la caja mediana cubre solo el 0,09% del fotograma 1280x720 y los semaforos y senales tienen medianas de ~16 px y ~21 px a resolucion nativa; su rendimiento depende mucho de la resolucion de entrada.
- Solo deteccion 2D: se descartan las anotaciones de marcas viales y area transitable de BDD100K.
- Sin desglose por condiciones: los resultados se agregan sobre clima, hora del dia y escenas diferentes; la generalizacion fuera de escenas viales estadounidenses no se ha probado.
- No comparable con el leaderboard oficial de BDD100K: el split de test usado es el de validacion oficial (10.000 imagenes) porque el test oficial no tiene etiquetas publicas; se reserva un 15% con semilla del train oficial para validacion.
- Licencia AGPL-3.0 del modelo: obliga a liberar el codigo derivado bajo la misma licencia en caso de distribucion o uso en red, lo que limita su uso en productos cerrados.
- Licencia de datos BDD100K: redistribucion permitida solo para fines educativos, de investigacion y sin animo de lucro; el uso comercial requiere permiso separado del Office of Technology Licensing de UC Berkeley.
- Anotaciones con antiguedad de 2018 (release original de BDD100K), no la fecha de publicacion del paper en 2020, segun aclara el autor.
- Fechas recientes de creacion y actualizacion del repo (2026); no hay evidencia de validacion independiente mas alla de la evaluacion del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolo11s
- Dataset BDD100K usado: https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper de referencia (arXiv:2410.17725): https://arxiv.org/abs/2410.17725
- Modelo base Ultralytics/YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Demo en video del modelo: https://huggingface.co/dronefreak/bdd100k-yolo11s/resolve/main/assets/demo_banner.mp4
- Matriz de confusion: https://huggingface.co/dronefreak/bdd100k-yolo11s/resolve/main/confusion_matrix_normalized.png
