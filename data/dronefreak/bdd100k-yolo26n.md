# dronefreak/bdd100k-yolo26n

## Resumen

`dronefreak/bdd100k-yolo26n` es un modelo de deteccion de objetos 2D obtenido por ajuste fino (finetuning) de YOLO26n de Ultralytics sobre el conjunto de datos BDD100K, un benchmark de escenas de conduccion autonoma. Lo publica el usuario `dronefreak` dentro del proyecto DetectionBench, una receta comun de entrenamiento y evaluacion que permite comparar distintas familias de detectores (YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR) bajo las mismas condiciones.

El modelo tiene 2,53 millones de parametros (2,6M segun la model card) y detecta diez clases de trafico: persona, ciclista, coche, camion, autobus, tren, moto, bicicleta, semaforo y senal de trafico. Sobre el split de test declarado por el autor alcanza un mAP@50 de 52,25 % y un mAP@50-95 de 29,23 %, con 72,56 % de precision y 46,87 % de recall. Es relevante como referencia ligera y reproducible para tareas de percepcion en vehiculos, y como ejemplo de evaluacion honesta que documenta limitaciones del dataset (desbalance de clases, objetos pequenos, licencia no comercial).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (detector de objetos de una etapa, familia Ultralytics YOLO26) |
| Parametros totales | 2.526.692 (2,6M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y `best.pt` (PyTorch/Ultralytics) |
| Libreria | ultralytics |
| Tarea | object-detection |
| Dataset de entrenamiento | dronefreak/BDD100K |
| Modelo base | Ultralytics/YOLO26 |
| FLOPs | 13,7B a 960 px |
| Resolucion de entrenamiento | 960 px |
| Descargas / likes | 169 descargas, 0 likes |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de una etapa de la familia YOLO26 de Ultralytics, en su variante nano (n), con 2,53 millones de parametros y 13,7 GFLOPs a 960 px. La arquitectura concreta de YOLO26 (bloques, cabeza de deteccion, mecanismos de asignacion) no se detalla en la informacion disponible; el modelo se distribuye como checkpoint de Ultralytics y se carga con la API `YOLO(...)`.

El ajuste fino se realizo con la receta de DetectionBench: 50 epocas, paciencia de 10, batch automatico, resolucion de 960 px, optimizador SGD con learning rate 0,01 y semilla 0. El conjunto de datos es BDD100K en su version de etiquetas de 2018, con las anotaciones de marcas viales y area transitable descartadas, de modo que el modelo cubre unicamente deteccion de objetos 2D. El split denominado `test` en la model card corresponde a la validacion oficial de BDD100K (10.000 imagenes) mas un 15 % reservado del train oficial, porque el test oficial no tiene etiquetas publicas.

## Capacidades

- Deteccion de objetos 2D en imagenes de escenas de conduccion.
- Diez clases: `person`, `rider`, `car`, `truck`, `bus`, `train`, `motor`, `bike`, `traffic light` y `traffic sign`.
- Inferencia sobre imagenes individuales y, por extension de Ultralytics, sobre video y lotes.
- Salida con cajas delimitadoras, clases y puntuaciones de confianza.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un modelo puramente de vision.
- No dispone de modo thinking ni capacidades de audio o lenguaje.
- No se documenta capacidad multilingue (no aplica).

## Casos de uso

- Percepcion en prototipos de conduccion autonoma: el modelo detecta coches, peatones, ciclistas y senales en fotogramas de camara frontal, con un coste computacional de 13,7 GFLOPs a 960 px que permite ejecucion en tiempo real en GPUs de gama media.
- Asistencia a la conduccion (ADAS) en investigacion: sirve como linea base ligera para medir deteccion de peatones y vehiculos antes de invertir en modelos mayores de la misma zoo (YOLO26m, RF-DETR).
- Analisis de trafico urbano a partir de video: al ser un detector nano, puede desplegarse en dispositivos de borde para contar vehiculos y peatones por clase en grabaciones de camaras fijas.
- Deteccion de senales y semaforos para estudios de infraestructura: las clases `traffic sign` (mAP@50 68,57 %) y `traffic light` (65,81 %) permiten inventariar senaletica en imagenes, con la cautela de que son objetos pequenos y su rendimiento depende de la resolucion de entrada.
- Benchmarking reproducible de detectores: el modelo forma parte de una zoo con receta y evaluacion comunes, por lo que es util para comparar familias YOLO y RF-DETR en igualdad de condiciones en un pipeline de investigacion.
- Filtrado previo en pipelines de anotacion: puede preetiquetar imagenes de conduccion para revision humana, reduciendo el coste de etiquetado en proyectos de vision por computador.
- Educacion y docencia: ejemplo Practico de finetuning de un detector Ultralytics sobre un dataset publico, con codigo de carga en tres lineas y metricas por clase documentadas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test descrito, a 960 px, con `val` de Ultralytics (conf 0,001, IoU 0,7); precision y recall al mejor F1:

| Metrica | Valor |
|---|---|
| mAP@50 | 52,25 % |
| mAP@50-95 | 29,23 % |
| Precision | 72,56 % |
| Recall | 46,87 % |

Comparativa dentro de la zoo de BDD100K del mismo autor (mAP@50 / mAP@50-95 / Precision / Recall):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 |
| YOLO11m | 61,10 | 35,57 | 66,78 | 55,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 |
| YOLO11s | 57,63 | 33,10 | 74,31 | 52,42 |
| RF-DETR Nano | 56,90 | 31,58 | 80,68 | 64,78 |
| **YOLO26n** | **52,25** | **29,23** | **72,56** | **46,87** |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 |

Resultados por clase de YOLO26n (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 61,39 | 30,65 |
| rider | 41,68 | 20,22 |
| car | 79,54 | 49,08 |
| truck | 61,51 | 44,87 |
| bus | 60,53 | 46,58 |
| train | 0,00 | 0,00 |
| motor | 42,38 | 19,60 |
| bike | 41,07 | 19,99 |
| traffic light | 65,81 | 25,06 |
| traffic sign | 68,57 | 36,23 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,53 millones de parametros y 13,7 GFLOPs a 960 px, la huella de pesos en precision completa es de aproximadamente 10 MB, por lo que la memoria dominante es la de las activaciones a 960 px.
- GPU recomendadas: cualquier GPU moderna con al menos 4-6 GB de VRAM es suficiente para inferencia; para entrenamiento a 960 px se recomienda una GPU de 8 GB o superior (RTX 3060/4060 en adelante).
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 3050, RTX 4060 y similares; tambien es viable en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a ONNX, TensorRT, OpenVINO y TFLite mediante la API de Ultralytics; no se documenta soporte GGUF ni llama.cpp (no aplica a vision).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 (BDD100K, split del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26n (este modelo) | 2,53M | no aplica | 52,25 | AGPL-3.0 | Hugging Face, libreria ultralytics |
| YOLO11n | no disponible | no aplica | 51,63 | AGPL-3.0 (Ultralytics) | Hugging Face / Ultralytics |
| YOLOv8n | no disponible | no aplica | 51,67 | AGPL-3.0 (Ultralytics) | Hugging Face / Ultralytics |
| RF-DETR Nano | no disponible | no aplica | 56,90 | no disponible | Hugging Face / Roboflow |

Dentro de la gama nano, YOLO26n obtiene el mejor mAP@50 de la comparativa (52,25 frente a 51,63-52,04 de YOLO11n, YOLOv8n, YOLOv10n y YOLOv9t), aunque RF-DETR Nano lo supera con 56,90 y un recall notablemente mayor (64,78 frente a 46,87). Frente a las variantes medianas (YOLO26m con 61,55), la diferencia es de casi 9 puntos de mAP@50, lo que refleja el compromiso capacidad-rendimiento de la variante nano.

## Limitaciones y advertencias

- El split llamado `test` no es el test oficial de BDD100K: corresponde a la validacion oficial (10.000 imagenes) mas un 15 % del train, por lo que los resultados no son comparables con el leaderboard oficial del dataset.
- Fuerte desbalance de clases: `car` (55,4 % de las cajas), `traffic sign` (18,6 %) y `traffic light` (14,5 %) dominan, mientras que `rider` (0,4 %), `motor` (0,2 %) y sobre todo `train` (unas 150 cajas en todo el dataset) son raros. La clase `train` obtiene 0,0 de mAP y su metrica es practicamente ruido.
- Objetos pequenos: la caja mediana cubre solo el 0,09 % del fotograma de 1280x720, y semaforos y senales tienen medianas de unos 16 px y 21 px a resolucion nativa; su rendimiento depende criticamente de la resolucion de entrada.
- Solo deteccion de objetos 2D: se descartaron las anotaciones de marcas viales y area transitable de BDD100K.
- Las condiciones meteorologicas, de iluminacion y de escena no se desglosan; la generalizacion fuera de las escenas de carretera de EE. UU. que cubre BDD100K no esta evaluada.
- Licencia del modelo AGPL-3.0, con implicaciones de copyleft para uso en red. Ademas, la licencia de los datos BDD100K permite redistribucion solo con fines educativos, de investigacion y sin animo de lucro; el uso comercial requiere permiso separado de UC Berkeley.
- Las etiquetas utilizadas son de la version de 2018, no de la publicacion de 2020, y proceden de un espejo de Kaggle en dos saltos.
- Riesgo de falsos positivos y negativos en clases raras y objetos pequenos; no se han publicado curvas de calibracion ni evaluaciones de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolo26n
- Dataset BDD100K (espejo del autor): https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Paper de BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
- Referencia arXiv indicada en los tags: https://arxiv.org/abs/2606.03748
- Demo en video: https://huggingface.co/dronefreak/bdd100k-yolo26n/resolve/main/assets/demo_banner.mp4
- Matriz de confusion: https://huggingface.co/dronefreak/bdd100k-yolo26n/blob/main/confusion_matrix_normalized.png
