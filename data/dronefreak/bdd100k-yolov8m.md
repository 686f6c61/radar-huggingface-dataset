# dronefreak/bdd100k-yolov8m

## Resumen

`dronefreak/bdd100k-yolov8m` es un modelo de deteccion de objetos YOLOv8m (variante media de Ultralytics) ajustado finamente sobre el conjunto de datos BDD100K, orientado a escenas de conduccion autonoma. Lo publica el usuario dronefreak como parte de un zoo de modelos de deteccion entrenados con una receta comun denominada DetectionBench, que permite comparar familias YOLO y DETR bajo el mismo protocolo de evaluacion.

El modelo resuelve la tarea de deteccion 2D de diez clases relevantes para conduccion: persona, ciclista, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico. Con 25,9 millones de parametros y 177,5 GFLOPs a 960 px, se situa en el rango medio de la familia YOLOv8, ofreciendo un equilibrio entre precision y coste computacional para despliegue en entornos con GPU moderada.

Su relevancia actual radica en que proporciona una linea base reproducible y comparable con otras variantes (YOLOv8s, YOLOv10m, YOLO11m, YOLO26m, RF-DETR Nano) sobre el mismo split y las mismas metricas, algo poco frecuente en modelos de deteccion publicados de forma aislada. La licencia AGPL-3.0 y las restricciones del dataset BDD100K condicionan su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 (detector de objetos de una etapa, red troncal CSPDarknet y cabeza desacoplada) |
| Parametros totales | 25.895.230 (~25,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada de entrenamiento 960 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors/`.pt` de Ultralytics; cuantizacion INT8/FP16 posible via exportacion de Ultralytics, no documentada por el autor) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | agpl-3.0 |
| Formato de pesos | safetensors (repo) y `best.pt` (Ultralytics PyTorch) |

Otros datos tecnicos: FLOPs 177,5 B a 960 px; tamano del repositorio 0,1 GB; modelo base Ultralytics/YOLOv8; libreria `ultralytics`; pipeline `object-detection`.

## Arquitectura y entrenamiento

El modelo es un YOLOv8m estandar de Ultralytics, un detector de una etapa con red troncal CSPDarknet, modulo C2f, cuello PAN-FPN y cabeza desacoplada con prediccion anchor-free. La salida son cajas delimitadoras con clase y confianza para las diez clases de BDD100K. No incorpora mecanismos de atencion lineal, decodificacion especulativa ni componentes MoE; es una CNN pura de deteccion.

El ajuste fino se realizo con la receta DetectionBench sobre el dataset `dronefreak/BDD100K`: 50 epocas, paciencia 10, batch 16, resolucion de entrada 960 px, optimizador SGD con learning rate 0,01 y semilla 0. La evaluacion se hace con `val` de Ultralytics a 960 px, confianza 0,001 e IoU 0,7. El split denominado `test` corresponde al conjunto de validacion oficial de BDD100K (10.000 imagenes) mas un 15% reservado del train oficial con semilla fija, porque el test oficial no tiene etiquetas publicas. Las anotaciones de carriles y area transitable se descartan, por lo que el modelo cubre solo deteccion 2D de objetos.

## Capacidades

- Deteccion de objetos 2D en imagenes de escenas de conduccion para diez clases: person, rider, car, truck, bus, train, motor, bike, traffic light y traffic sign.
- Localizacion con cajas delimitadoras y puntuaciones de confianza por clase.
- Funcionamiento en resoluciones variables; el autor advierte que el rendimiento en objetos pequenos (semafaros y senales) depende fuertemente de la resolucion de entrada.
- Inferencia en GPU y CPU mediante la libreria `ultralytics` (PyTorch).
- Exportacion a formatos alternativos de Ultralytics (ONNX, TensorRT, OpenVINO, etc.) aunque no documentada explicitamente por el autor.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas o multimodales mas alla de la vision.

## Casos de uso

- Deteccion de vehiculos y peatones en sistemas ADAS: el modelo identifica coches, camiones, autobuses, motocicletas y personas en imagenes de camara frontal, con mAP@50 de 84,22 en `car` y 72,57 en `person`, adecuado para modulos de percepcion en prototipos de asistencia a la conduccion.
- Analisis de trafico urbano en video: al procesar fotogramas sucesivos con `model.predict`, se pueden contar vehiculos y peatones por interseccion; la clase `car` domina el dataset (55,4% de las cajas) y concentra la mayor precision.
- Deteccion de senales y semaforos para investigacion en conduccion autonoma: con mAP@50 de 76,16 en `traffic sign` y 71,82 en `traffic light`, sirve como linea base para estudios de reconocimiento de senalizacion, siempre que se controle la resolucion de entrada por el pequeno tamano de estos objetos.
- Benchmarking academico reproducible: al compartir receta y split con el resto del zoo de DetectionBench, permite comparar arquitecturas YOLO y DETR en igualdad de condiciones, algo util para articulos y tesis sobre detectores en BDD100K.
- Etiquetado asistido (pre-anotacion) de nuevos datasets de conduccion: las detecciones con confianza alta pueden servir como propuestas iniciales para anotadores humanos, acelerando la creacion de conjuntos propios en dominios similares.
- Prototipos de vigilancia de flotas o analisis de imagenes de trafico en entornos de investigacion: el modelo cabe en GPU de consumo (25,9 M de parametros) y puede ejecutarse en tiempo real en tarjetas como RTX 3060 o superiores, util para pruebas de concepto no comerciales.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` (validacion oficial de BDD100K + 15% del train) a 960 px, con `val` de Ultralytics (conf 0,001, IoU 0,7); precision y recall al mejor F1. No verificados por terceros.

| Metrica | Valor |
|---|---:|
| mAP@50 | 60,89 |
| mAP@50-95 | 35,47 |
| Precision | 66,52 |
| Recall | 55,42 |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 72,57 | 38,71 |
| rider | 54,62 | 29,58 |
| car | 84,22 | 52,79 |
| truck | 70,40 | 51,88 |
| bus | 68,88 | 53,84 |
| train | 0,39 | 0,14 |
| motor | 52,60 | 27,01 |
| bike | 57,26 | 30,08 |
| traffic light | 71,82 | 28,89 |
| traffic sign | 76,16 | 41,77 |

Comparativa dentro del zoo DetectionBench (mismo split y receta):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 |
| YOLO11m | 61,10 | 35,57 | 66,78 | 55,61 |
| **YOLOv8m** | **60,89** | **35,47** | **66,52** | **55,42** |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 |
| YOLO11s | 57,63 | 33,10 | 74,31 | 52,42 |
| RF-DETR Nano | 56,90 | 31,58 | 80,68 | 64,78 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 25,9 M de parametros en FP32 los pesos ocupan unos 100 MB, y a 960 px la activacion domina el consumo. En FP16 se puede ejecutar con comodidad en GPUs de 6-8 GB.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 6-8 GB de VRAM para inferencia a 960 px; para entrenamiento se recomienda 16 GB o mas (batch 16 a 960 px).
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; tambien en CPU, aunque con latencia mayor.
- Opciones de despliegue: `ultralytics` (PyTorch), exportacion a ONNX, TensorRT, OpenVINO o TFLite mediante las utilidades de Ultralytics; no hay soporte documentado para vLLM, llama.cpp ni TGI (no son aplicables a un detector CNN).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| YOLOv8m BDD100K (este) | 25,9 M | 960 px | 60,89 | 35,47 | AGPL-3.0 | Hugging Face (dronefreak) |
| YOLO11m BDD100K | no disponible | 960 px | 61,10 | 35,57 | AGPL-3.0 (Ultralytics) | Zoo DetectionBench |
| YOLOv10m BDD100K | no disponible | 960 px | 61,13 | 35,63 | AGPL-3.0 (Ultralytics) | Zoo DetectionBench |
| YOLO26m BDD100K | no disponible | 960 px | 61,55 | 35,88 | no disponible | Zoo DetectionBench |
| RF-DETR Nano BDD100K | no disponible | 960 px | 56,90 | 31,58 | no disponible | Zoo DetectionBench |

Dentro del zoo, YOLOv8m queda por detras de YOLO11m, YOLOv10m y YOLO26m en mAP, pero por delante de todas las variantes `s` y `n` de las mismas familias y de RF-DETR Nano. La precision de YOLOv8m (66,52) es inferior a la de YOLO26m y YOLOv10m, pero similar a la de YOLO11m.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `car` (55,4%), `traffic sign` (18,6%) y `traffic light` (14,5%) dominan las cajas; `rider` (0,4%), `motor` (0,2%) y especialmente `train` (~150 cajas en todo el dataset) son raros, y la metrica de `train` (mAP@50 de 0,39) es practicamente ruido.
- Objetos pequenos: la caja mediana cubre solo el 0,09% del fotograma 1280x720; semafaros y senales tienen medianas de ~16 px y ~21 px a resolucion nativa, por lo que su rendimiento depende criticamente de la resolucion de entrada.
- No comparable con el leaderboard oficial de BDD100K: el split `test` usado es la validacion oficial mas un 15% del train, no el test oficial (sin etiquetas publicas).
- Solo deteccion 2D: se descartan las anotaciones de carriles y area transitable de BDD100K.
- Condiciones no desglosadas: los resultados se agregan sobre clima, hora del dia y escenas; la generalizacion fuera de escenas viales de EE. UU. no ha sido evaluada.
- Restricciones de licencia: el modelo es AGPL-3.0 y el dataset BDD100K permite redistribucion solo para fines educativos, de investigacion y sin animo de lucro con aviso; el uso comercial requiere permiso separado de la Office of Technology Licensing de UC Berkeley.
- Etiquetas de 2018: las anotaciones provienen de la publicacion original de 2018 (via un espejo de Kaggle de dos saltos), no de la version de 2020 del paper.
- Riesgo de alucinacion: como detector CNN, puede producir falsos positivos en clases raras o con baja confianza; no se han publicado curvas de calibracion ni umbrales recomendados por clase.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolov8m
- Dataset BDD100K (espejo del autor): https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper BDD100K (Yu et al., CVPR 2020): https://arxiv.org/abs/1805.04687 (referencia de la cita incluida en la model card)
- Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
