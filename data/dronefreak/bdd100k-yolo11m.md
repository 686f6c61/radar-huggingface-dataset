# dronefreak/bdd100k-yolo11m

## Resumen

`dronefreak/bdd100k-yolo11m` es un modelo de deteccion de objetos 2D obtenido por ajuste fino de YOLO11m de Ultralytics sobre el dataset de conduccion BDD100K. Lo publica el usuario dronefreak en Hugging Face y su proposito es ofrecer un detector de clases viales (persona, ciclista, coche, camion, autobus, tren, moto, bicicleta, semaforo y senal de trafico) entrenado con una receta reproducible mediante el proyecto DetectionBench.

El modelo parte de la arquitectura YOLO11 media, con 20.106.670 parametros y 154,1 GFLOPs a 960 px, y se distribuye en formato PyTorch (`best.pt`) compatible con la libreria `ultralytics`. No es un modelo de lenguaje: no tiene contexto de texto ni capacidades generativas, solo inferencia de cajas y clases sobre imagenes.

Su relevancia practica reside en que forma parte de un zoo comparativo de 14 detectores (YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR) evaluados con la misma receta y el mismo split, lo que permite comparar familias con criterio homogeneo. El autor advierte que la licencia AGPL-3.0 del modelo y la licencia no comercial de los datos de BDD100K limitan el uso en produccion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11m (detector de una etapa, familia Ultralytics YOLO11) |
| Parametros totales | 20.106.670 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; se evalua a 960 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | agpl-3.0 |
| Formato de pesos | PyTorch (`best.pt`), repo con safetensors y libreria `ultralytics` |
| Tarea | object-detection |
| Dataset de entrenamiento | dronefreak/BDD100K |
| Modelo base | Ultralytics/YOLO11 |
| Tamano del repositorio | 0,1 GB |
| FLOPs | 154,1 GFLOPs a 960 px |
| Descargas / likes | 620 / 0 |

## Arquitectura y entrenamiento

YOLO11m es un detector de objetos de una sola etapa basado en una red troncal convolucional con modulos de agregacion de caracteristicas y cabezas de prediccion densas; el modelo se limita a la tarea de deteccion 2D, sin segmentacion ni prediccion de carriles o areas transitables. El ajuste fino se realizo durante 50 epocas con paciencia de 10, tamano de lote 16, resolucion de entrada de 960 px, optimizador SGD con tasa de aprendizaje 0,01 y semilla 0, segun indica la model card.

El entrenamiento usa las anotaciones de deteccion de BDD100K (10 clases) y descarta las etiquetas de marcas de carril y area conduccible. El autor senala que el split llamado `test` corresponde en realidad al conjunto de validacion oficial de BDD100K (10.000 imagenes), porque el test oficial no tiene etiquetas publicas, y que un 15 % del train oficial se reservo para validacion con semilla fija. No se documenta en la informacion proporcionada el numero total de tokens ni tecnicas como RLHF o DPO, que no aplican a un detector visual.

## Capacidades

- Deteccion de objetos 2D en escenas de conduccion con 10 clases: `person`, `rider`, `car`, `truck`, `bus`, `train`, `motor`, `bike`, `traffic light` y `traffic sign`.
- Inferencia sobre imagenes individuales o lotes mediante la API de `ultralytics` (`model.predict`).
- Salida de cajas delimitadoras con clase y puntuacion de confianza; umbral de confianza configurable (el ejemplo de la model card usa `conf=0.25`).
- Evaluacion integrada con `model.val` de Ultralytics (la model card reporta conf 0,001 e IoU 0,7).
- Capacidad de procesar resoluciones altas (evaluado a 960 px), relevante para objetos pequenos como semaforos y senales.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes, capacidades multilingues ni modo de razonamiento extendido.

## Casos de uso

- Deteccion de vehiculos y peatones en pipelines de vision para conduccion autonoma o ADAS: el modelo entrega cajas por clase con mAP@50 de 84,39 en `car` y 73,08 en `person`, adecuado para modulos de percepcion en prototipos y entornos de investigacion.
- Analisis de trafico urbano a partir de grabaciones de camaras: permite contar y clasificar coches, autobuses, camiones y ciclistas en escenas de carretera, con la salvedad de que las escenas son de EE. UU.
- Deteccion de senales y semaforos para sistemas de asistencia: las clases `traffic sign` (mAP@50 76,64) y `traffic light` (72,23) son utiles para experimentos de reconocimiento de senaletica, aunque su rendimiento depende de la resolucion de entrada por su tamano reducido.
- Baseline de investigacion en deteccion de objetos: forma parte de un zoo de 14 modelos evaluados con la misma receta, lo que lo convierte en referencia para comparar familias YOLO y RF-DETR en BDD100K.
- Etiquetado asistido (autoetiquetado) de imagenes de conduccion: las predicciones pueden usarse como preanotaciones para acelerar la creacion de datasets propios, revisando manualmente las clases raras.
- Monitorizacion de aforos y ocupacion en aparcamientos o vias privadas: con 20,1 M de parametros y 154,1 GFLOPs a 960 px, es viable en GPUs de gama media para inferencia por lotes.
- Prototipos de robotica movil o vehiculos de bajo coste: el modelo cabe en GPUs de consumo y se integra con la libreria `ultralytics`, lo que simplifica el despliegue en plataformas embebidas con GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados), sobre el split `test` de BDD100K a 960 px, con `val` de Ultralytics (conf 0,001, IoU 0,7):

| Metrica | Valor |
|---|---|
| mAP@50 | 61,1 |
| mAP@50-95 | 35,57 |
| Precision | 66,78 |
| Recall | 55,61 |

Comparativa del zoo BDD100K publicado por el autor (misma receta y split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 |
| **YOLO11m (este modelo)** | **61,1** | **35,57** | **66,78** | **55,61** |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 |
| YOLO11s | 57,63 | 33,1 | 74,31 | 52,42 |
| RF-DETR Nano | 56,9 | 31,58 | 80,68 | 64,78 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 |

Resultados por clase del modelo:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 73,08 | 39,0 |
| rider | 54,52 | 28,76 |
| car | 84,39 | 53,02 |
| truck | 70,07 | 51,77 |
| bus | 69,52 | 54,52 |
| train | 0,7 | 0,42 |
| motor | 53,13 | 26,66 |
| bike | 56,68 | 30,06 |
| traffic light | 72,23 | 29,3 |
| traffic sign | 76,64 | 42,21 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de calculo, un detector de 20,1 M de parametros en precision FP32 ocupa unos 80 MB de pesos, mas activaciones que dependen de la resolucion (960 px) y del tamano de lote.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano y FLOPs (154,1 GFLOPs a 960 px), es apto para GPUs de consumo y de centro de datos (por ejemplo, RTX 4090, A100, H100), aunque el autor no publica cifras de latencia ni throughput.
- Cabe en GPU de consumo: si, por el tamano de pesos (20,1 M de parametros) y el formato PyTorch, aunque no hay mediciones publicadas para confirmarlo.
- Opciones de despliegue: libreria `ultralytics` con PyTorch (`best.pt`), descarga via `huggingface_hub`. No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni otros formatos en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 (BDD100K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11m (este modelo) | 20,1 M | no aplica | 61,1 | AGPL-3.0 | Hugging Face, repo 0,1 GB |
| YOLOv10m | no disponible | no aplica | 61,13 | no disponible | mismo zoo DetectionBench |
| YOLO26m | no disponible | no aplica | 61,55 | no disponible | mismo zoo DetectionBench |
| YOLOv8m | no disponible | no aplica | 60,89 | no disponible | mismo zoo DetectionBench |
| RF-DETR Nano | no disponible | no aplica | 56,9 | no disponible | mismo zoo DetectionBench |

En la comparativa del zoo, YOLO11m queda en tercera posicion por mAP@50 entre los modelos de tamano medio, por detras de YOLO26m (61,55) y YOLOv10m (61,13), y por delante de YOLOv8m (60,89). Su precision (66,78) es inferior a la de YOLOv10m (76,78) y YOLO26m (77,04), mientras que su recall (55,61) es practicamente identico al de YOLOv10m (55,65). No se dispone de datos de parametros ni licencias de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `car` (55,4 % de las cajas), `traffic sign` (18,6 %) y `traffic light` (14,5 %) dominan el dataset, mientras que `rider` (0,4 %), `motor` (0,2 %) y `train` (unas 150 cajas en todo el dataset) son raras; la metrica de `train` (mAP@50 0,7) es practicamente ruido.
- Objetos pequenos: la caja mediana cubre solo el 0,09 % de un fotograma de 1280x720, y los semaforos y senales tienen medianas de unos 16 px y 21 px a resolucion nativa, por lo que su rendimiento depende mucho de la resolucion de entrada.
- Solo deteccion 2D: las anotaciones de marcas de carril y area conduccible de BDD100K se descartan.
- Condiciones no desglosadas: las metricas se agregan sobre clima, hora del dia y escenas distintas, y no se ha probado la generalizacion fuera de las escenas de carretera de EE. UU. que cubre BDD100K.
- Los resultados no son comparables con el leaderboard oficial de test de BDD100K: el split `test` usado es la validacion oficial (10.000 imagenes) mas un 15 % del train retenido.
- Licencia del modelo AGPL-3.0: impone obligaciones de copyleft para uso en red y distribucion.
- Licencia de los datos BDD100K: permite redistribucion solo con fines educativos, de investigacion y sin animo de lucro con aviso; el uso comercial requiere permiso separado de la Office of Technology Licensing de UC Berkeley.
- Antiguedad de las etiquetas: corresponden a la publicacion de anotaciones de 2018, no a la fecha del paper (2020), y provienen de un espejo intermedio en Kaggle.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero si existe riesgo de falsos positivos y falsos negativos en clases raras y objetos pequenos.
- No hay datos publicados de cuantizacion, latencia ni despliegue en formatos distintos de PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolo11m
- Dataset BDD100K (espejo del autor): https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Paper referenciado en los tags (arXiv:2410.17725): https://arxiv.org/abs/2410.17725
- Demo en video: https://huggingface.co/dronefreak/bdd100k-yolo11m/resolve/main/assets/demo_banner.mp4
- Poster de la demo: https://huggingface.co/dronefreak/bdd100k-yolo11m/resolve/main/assets/demo_banner_poster.jpg
