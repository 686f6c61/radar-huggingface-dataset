# dronefreak/bdd100k-yolov9t

## Resumen

El modelo `dronefreak/bdd100k-yolov9t` es un detector de objetos YOLOv9t (variante tiny de Ultralytics) ajustado fino sobre el conjunto de datos BDD100K, orientado a escenas de conduccion autonoma. Lo desarrolla el usuario dronefreak mediante la receta de evaluacion y entrenamiento de su proyecto DetectionBench, que homogeneiza la comparativa entre distintas familias de detectores sobre el mismo split y las mismas condiciones de inferencia.

Resuelve la tarea de deteccion 2D de diez clases relevantes para conduccion: persona, ciclista, coche, camion, autobus, tren, moto, bicicleta, semaforo y senal de trafico. Con 2,02 millones de parametros y 19,1 GFLOPs a 960 px, es una de las variantes mas ligeras del zoo publicado por el autor y esta pensado para despliegue embebido o de baja latencia.

Su relevancia radica en que ofrece un punto de referencia reproducible frente a YOLOv8, YOLO10, YOLO11, YOLO26 y RF-DETR Nano sobre BDD100K, con latencias medidas en TensorRT bf16 sobre una RTX 4070 SUPER. La licencia es AGPL-3.0 y el dataset subyacente impone restricciones adicionales de redistribucion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9t (detector convolucional de una etapa, familia Ultralytics YOLOv9) |
| Parametros totales | 2.023.134 (2,1 M) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de entrenamiento 960 px) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el autor reporta latencia con engine TensorRT bf16 |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | AGPL-3.0 (modelo); BDD100K con licencia propia que restringe la redistribucion a uso educativo, de investigacion y sin animo de lucro |
| Formato de pesos | safetensors y `best.pt` (PyTorch), cargable con Ultralytics |

## Arquitectura y entrenamiento

YOLOv9t es la variante tiny de la familia YOLOv9, un detector de objetos de una etapa basado en redes convolucionales con cuello de fusion multiescala y cabecera de prediccion anclada (anchor-free en la implementacion de Ultralytics). El modelo tiene 2,02 millones de parametros y un coste computacional de 19,1 GFLOPs con entrada de 960 px.

El ajuste fino se realizo con la receta de DetectionBench sobre BDD100K: 50 epocas, paciencia de early stopping de 10, batch automatico, resolucion de 960 px, optimizador SGD con learning rate 0,01 y semilla 0. No se documenta en la informacion disponible el numero exacto de imagenes empleadas ni si se aplicaron tecnicas adicionales de aumento de datos mas alla de las de Ultralytics, ni si hubo etapas de RLHF/DPO (no aplicables en un detector). El autor indica que se emplea un split de validacion propio: el split `test` reportado corresponde al conjunto de validacion oficial de BDD100K (10.000 imagenes) mas un 15% reservado del split de entrenamiento oficial, por lo que los resultados no son comparables con el leaderboard oficial del test server de BDD100K.

## Capacidades

- Deteccion de objetos 2D en imagenes de escenas de conduccion en diez clases: person, rider, car, truck, bus, train, motor, bike, traffic light y traffic sign.
- Inferencia directa con la libreria Ultralytics (`YOLO.predict`) sobre imagenes individuales o lotes.
- Exportacion a distintos formatos de despliegue via Ultralytics (TensorRT, ONNX y otros soportados por la libreria; el autor valida latencia en TensorRT bf16).
- Salida con bounding boxes, etiquetas de clase y puntuaciones de confianza; el umbral de confianza es configurable en la llamada `predict` (ejemplo con `conf=0.25`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual de vision por computador.
- No incluye predicciones de lineas de carril ni de area transitable, aunque BDD100K contiene esas anotaciones: el ajuste fino cubre solo deteccion 2D.

## Casos de uso

- **Percepcion a bordo en vehiculos y prototipos de conduccion autonoma**: el modelo detecta coches, peatones, senales, semaforos y ciclistas a 960 px; con 1,38 ms de red en TensorRT bf16 sobre RTX 4070 SUPER y 2,1 M de parametros, encaja en plataformas de computo embebido o en bancos de pruebas de bajo presupuesto.
- **Deteccion de senales y semaforos para sistemas de asistencia al conductor**: las clases traffic sign (mAP@50 de 67,34) y traffic light (63,74) son directamente utiles para alertas de velocidad, prioridad y estado del semaforo en pipelines de ADAS; conviene alimentar la entrada a resolucion alta porque estos objetos miden medianamente 16-21 px a resolucion nativa.
- **Analitica de trafico a partir de video de camaras fijas**: al detectar car, truck, bus y bike, se puede contar flujo vehicular y ocupacion por carril en grabaciones urbanas o de autopista, integrandolo con un tracker externo (SORT, ByteTrack) sobre las detecciones del modelo.
- **Monitorizacion de infraestructura viaria en imagenes de dron o camara elevada**: el modelo base (YOLOv9t) y el ajuste sobre escenas de conduccion generalizan razonablemente a vistas cenitales y de trafico, aunque la generalizacion fuera de escenas viales de EE. UU. no esta evaluada; como linea base rapida para inspeccion de senalizacion, el coste es muy bajo.
- **Filtrado previo en pipelines de anotacion o autoetiquetado**: con precision del 71,34% al mejor F1, las detecciones de alta confianza pueden usarse para preetiquetar imagenes nuevas y reducir el trabajo manual de anotadores, dejando la revision humana para las clases mas dificiles.
- **Comparativa y benchmarking reproducible**: el zoo publicado por el autor (YOLOv8, YOLOv10, YOLO11, YOLO26, RF-DETR) con la misma receta permite usar este YOLOv9t como linea base ligera para justificar el salto a YOLO11n o YOLO26n (0,84-0,91 ms de latencia, mAP@50 ~51,6-52,2) o a variantes medium (~60-61 mAP@50 a ~3,6-3,9 ms).

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split `test` definido en DetectionBench (validacion oficial de BDD100K + 15% del train oficial), a 960 px, con Ultralytics `val` (conf 0,001, IoU 0,7). Precision y recall al mejor F1. Los valores no estan verificados por un tercero.

| Metrica | Valor |
|---|---|
| mAP@50 | 52,04% |
| mAP@50-95 | 29,46% |
| Precision | 71,34% |
| Recall | 46,72% |
| Parametros | 2,1 M |
| FLOPs | 19,1 G @ 960 px |
| Latencia (red, TensorRT bf16, batch 1, RTX 4070 SUPER) | 1,38 ms (727 FPS) |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 61,88 | 31,17 |
| rider | 43,07 | 21,55 |
| car | 79,57 | 49,36 |
| truck | 62,21 | 45,41 |
| bus | 60,59 | 46,77 |
| train | 0,0 | 0,0 |
| motor | 38,15 | 18,46 |
| bike | 43,89 | 21,69 |
| traffic light | 63,74 | 24,45 |
| traffic sign | 67,34 | 35,77 |

Comparativa interna del zoo BDD100K del autor (misma receta y split; latencia en TensorRT bf16, batch 1, RTX 4070 SUPER; YOLO a 960 px, RF-DETR a 576 px; NMS no incluido):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 | 3,71 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 | no medido |
| YOLO11m | 61,1 | 35,57 | 66,78 | 55,61 | 3,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 | 3,87 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 | 1,73 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 | 1,62 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 | no medido |
| YOLO11s | 57,63 | 33,1 | 74,31 | 52,42 | 1,61 |
| RF-DETR Nano | 56,9 | 31,58 | 80,68 | 64,78 | 2,10 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 | 0,91 |
| YOLOv9t (este modelo) | 52,04 | 29,46 | 71,34 | 46,72 | 1,38 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 | no medido |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 | 0,77 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 | 0,84 |

El autor advierte de que la precision y el recall siguen la convencion de mejor F1 de cada framework y de que la precision se midio en PyTorch, no sobre el engine bf16.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no se reporta consumo de memoria en la informacion disponible. Con 2,1 M de parametros y 19,1 GFLOPs a 960 px, cabe con holgura en cualquier GPU consumer actual (estimacion tipica de un detector de este tamano: menos de 1-2 GB en bf16 para batch 1, mas el coste de los activadores a 960 px).
- **GPUs recomendadas**: por la cifra reportada, la referencia medida es una RTX 4070 SUPER con TensorRT bf16 (1,38 ms de red). El modelo es suficientemente pequeno para GPUs de gama de entrada (GTX 16XX, RTX 30XX/40XX) y para plataformas embebidas tipo Jetson cuando se exporta a TensorRT.
- **Condiciones del benchmark de latencia**: batch 1, red sin NMS, TensorRT bf16, RTX 4070 SUPER; la medida no incluye pre/postprocesado ni NMS, por lo que el tiempo end-to-end en produccion sera mayor.
- **Opciones de despliegue**: la libreria Ultralytics es el camino natural (carga de `best.pt` o safetensors via `YOLO(...)`). Se puede exportar a TensorRT, ONNX u otros formatos soportados por Ultralytics. No se documenta soporte especifico para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector convolucional de vision).
- **Throughput estimado**: 727 FPS de red a batch 1 segun el autor; el rendimiento real con NMS y preprocesado dependera de la implementacion.

## Comparativa con modelos similares

La comparativa mas directa es el zoo BDD100K del propio autor (receta y split identicos). Frente a alternativas de la misma categoria (detectores ligeros):

| Modelo | Parametros | Contexto / resolucion | mAP@50 BDD100K | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLOv9t (este) | 2,1 M | 960 px | 52,04 | 1,38 | AGPL-3.0 + restriccion BDD100K | Hugging Face `dronefreak/bdd100k-yolov9t` |
| YOLO11n | no disponible | 960 px | 51,63 | 0,84 | AGPL-3.0 + restriccion BDD100K | mismo zoo del autor |
| YOLO26n | no disponible | 960 px | 52,25 | 0,91 | AGPL-3.0 + restriccion BDD100K | mismo zoo del autor |
| YOLOv8n | no disponible | 960 px | 51,67 | 0,77 | AGPL-3.0 + restriccion BDD100K | mismo zoo del autor |
| RF-DETR Nano | no disponible | 576 px | 56,9 | 2,10 | no disponible | mismo zoo del autor |

En terminos de mAP@50-95, YOLOv9t (29,46) supera ligeramente a YOLO26n (29,23), YOLOv8n (29,09) y YOLO11n (29,06), aunque es mas lento que las variantes nano de YOLO11 y YOLOv8 en la misma medida. Frente a modelos medium, la brecha es de unos 9 puntos de mAP@50 (61,1-61,55). No se dispone de datos de comparacion con detectores fuera de este zoo.

## Limitaciones y advertencias

- **Clase `train` sin deteccion efectiva**: mAP@50 y mAP@50-95 son 0,0; el autor senala que en todo el conjunto hay unos 150 cajas de tren, por lo que la metrica es practicamente ruido y el modelo no es fiable para esa clase.
- **Desbalance severo de clases**: `car` (55,4% de las cajas), `traffic sign` (18,6%) y `traffic light` (14,5%) dominan el conjunto, mientras `rider` (0,4%), `motor` (0,2%) y `train` (~150 cajas) son muy raras; el rendimiento en rider (43,07 mAP@50), motor (38,15) y bike (43,89) es sustancialmente inferior al de coches (79,57).
- **Objetos pequenos**: la caja mediana cubre solo un 0,09% del fotograma 1280x720; semaforos y senales miden medianamente 16 y 21 px a resolucion nativa, por lo que la puntuacion depende mucho de la resolucion de entrada. Ejecutar a 960 px o menos puede degradar estas clases.
- **No comparable con el leaderboard oficial de BDD100K**: el split `test` es la validacion oficial (10.000 imagenes) mas un 15% del train oficial, no el test server con etiquetas ocultas.
- **Generalizacion no evaluada**: las condiciones meteorologicas, de hora del dia y de escena estan agregadas sin desglose, y la generalizacion fuera de escenas viales de EE. UU. (unico ambito de BDD100K) no ha sido probada.
- **Solo deteccion 2D**: no incluye segmentacion de carril ni area transitable pese a existir en BDD100K.
- **Etiquetas de 2018**: las anotaciones replicadas corresponden a la release original de 2018 de BDD100K, obtenidas via un mirror de Kaggle; el autor senala que no pudo localizar ni verificar una release posterior.
- **Restricciones de licencia**: el modelo se publica bajo AGPL-3.0, lo que impone obligaciones de copyleft en servicios en red; ademas, la licencia de BDD100K limita la redistribucion a fines educativos, de investigacion y sin animo de lucro, y exige permiso separado de UC Berkeley para uso comercial. Conviene revisar ambas antes de desplegar en produccion.
- **Alucinacion y falsos positivos**: precision del 71,34% al mejor F1 y recall del 46,72% implican una tasa apreciable de falsos positivos y falsos negativos; en aplicaciones de seguridad (deteccion de peatones o ciclistas) se recomienda umbral alto y supervision humana.
- **Latencia medida sin NMS**: los 1,38 ms son solo red en TensorRT bf16; el coste real incluye preprocesado, NMS y postprocesado, y la precision se midio en PyTorch, no en el engine bf16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolov9t
- Dataset BDD100K usado: https://huggingface.co/datasets/dronefreak/BDD100K
- Proyecto DetectionBench (repositorio): https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Ultralytics/YOLOv9
- Paper de YOLOv9 referenciado en los tags (arXiv 2402.13616): https://arxiv.org/abs/2402.13616
