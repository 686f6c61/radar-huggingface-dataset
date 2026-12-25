# dronefreak/bdd100k-yolo11n

## Resumen

`dronefreak/bdd100k-yolo11n` es un detector de objetos YOLO11n (variante nano) afinado sobre el conjunto de datos BDD100K para escenas de conduccion. Lo desarrolla el usuario de Hugging Face dronefreak y se distribuye dentro de su zoo de modelos DetectionBench, una receta comun de ajuste fino y evaluacion aplicada a varias familias de detectores (YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR). El modelo parte de `Ultralytics/YOLO11` y se entrena con la libreria Ultralytics.

El problema que resuelve es la deteccion de objetos en imagenes de trafico con las 10 clases de BDD100K: persona, ciclista, coche, camion, autobus, tren, moto, bicicleta, semaforo y senal de trafico. Con 2,6 millones de parametros y 14,8 GFLOPs a 960 px, esta pensado para inferencia de muy baja latencia en entornos con recursos limitados (borde, sistemas embebidos, prototipos de conduccion autonoma).

Es relevante ahora porque ofrece cifras de referencia medibles y reproducibles (mAP@50 de 51,63 %, mAP@50-95 de 29,06 %) dentro de un zoo comparativo que permite situar rapidamente el compromiso precision/coste entre familias de detectores recientes. Ademas, el repositorio documenta de forma explicita las limitaciones del conjunto de datos (desequilibrio de clases, objetos pequenos, condiciones agregadas), algo poco habitual en modelos afinados de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (detector CNN de una etapa, familia Ultralytics YOLO11) |
| Parametros totales | 2.607.166 (2,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 960 px en evaluacion) |
| Tipos de cuantizacion | no disponible de forma explicita; el autor reporta latencia con motor TensorRT en bf16 |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | agpl-3.0 (codigo/modelo); el dataset BDD100K tiene licencia propia no comercial con permiso previo para uso comercial |
| Formato de pesos | safetensors (tag) y `best.pt` (PyTorch, segun el ejemplo de uso) |
| Libreria | ultralytics |
| Tarea | object-detection |
| Dataset de entrenamiento | dronefreak/BDD100K (10 clases) |
| Modelo base | Ultralytics/YOLO11 |
| FLOPs | 14,8 GFLOPs a 960 px |
| Latencia reportada | 0,84 ms (1194 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS) |
| Descargas / likes | 222 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-09-21 / 2026-12-24 |

## Arquitectura y entrenamiento

El modelo es un YOLO11n, la variante nano de la familia YOLO11 de Ultralytics: un detector de objetos de una etapa basado en red convolucional, con 2,6 millones de parametros y 14,8 GFLOPs a una resolucion de entrada de 960 px. El modelo base es `Ultralytics/YOLO11` y se ajusta fino con la receta de DetectionBench, compartida por todo el zoo publicado por el autor para permitir comparaciones homogeneas entre familias (YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR).

El entrenamiento se realizo durante 50 epocas con paciencia de 10, batch automatico, resolucion de 960 px, optimizador SGD con tasa de aprendizaje de 0,01 y semilla 0. El conjunto de datos es BDD100K (etiquetas de deteccion, version 2018) con 10 clases. La evaluacion se hace con `val` de Ultralytics (confianza 0,001, IoU 0,7) sobre un split de test que en realidad corresponde al conjunto de validacion oficial de BDD100K (10.000 imagenes), mas un 15 % del split de entrenamiento oficial reservado como validacion. Las metricas de precision y recall se reportan en la confianza del mejor F1.

## Capacidades

- Deteccion de objetos 2D en imagenes de escenas de conduccion para 10 clases: person, rider, car, truck, bus, train, motor, bike, traffic light y traffic sign.
- Localizacion con cajas delimitadoras y etiqueta de clase, con puntuacion de confianza por deteccion.
- Inferencia de muy baja latencia apta para procesamiento en tiempo real (hasta 1194 FPS de red en RTX 4070 SUPER con TensorRT bf16, sin NMS).
- Integracion directa con la libreria Ultralytics mediante `YOLO(...)` y `model.predict(...)`.
- Exportacion y despliegue a traves de los formatos soportados por Ultralytics (no detallado en la informacion disponible).
- Solo deteccion de objetos: no cubre segmentacion de carretera, marcas viales, ni tareas de lenguaje o generacion.

## Casos de uso

- Prototipado de percepcion para conduccion autonoma: el modelo detecta coches, peatones, senales y semaforos a 960 px; su tamano de 2,6 M de parametros permite iterar rapidamente en pipelines de investigacion sin gran infraestructura.
- Sistemas de asistencia a la conduccion en dispositivos de borde: con 14,8 GFLOPs y latencia sub-milisegundo de red, es viable en hardware embebido o GPUs de consumo para avisos de colision o deteccion de peatones.
- Analisis de trafico y conteo de vehiculos en grabaciones: la clase `car` alcanza 79,28 de mAP@50, lo que lo hace adecuado para procesar flujos de video de carretera en modo batch.
- Deteccion de senales y semaforos en sistemas de reconocimiento vial: con 67,19 y 64,21 de mAP@50 respectivamente, sirve como primera etapa en pipelines de alerta o señalizacion, teniendo en cuenta que son clases de objetos pequenos.
- Linea base (baseline) en benchmarks academicos de deteccion sobre BDD100K: el zoo de DetectionBench proporciona metricas homogeneas y una receta fija para comparar familias de detectores.
- Seleccion de modelo dentro de una jerarquia de detectores: al compartir receta con YOLO11m, YOLO11s, YOLOv8n y otros, permite elegir el punto de la curva precision/latencia que encaje en el presupuesto de computo.
- Generacion de datos etiquetados asistida o preetiquetado de imagenes de trafico: el modelo puede proponer cajas y clases para revision humana en proyectos de anotacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test de BDD100K a 960 px, evaluacion con Ultralytics (conf 0,001, IoU 0,7):

| Metrica | Valor |
|---|---|
| mAP@50 | 51,63 % |
| mAP@50-95 | 29,06 % |
| Precision | 71,68 % |
| Recall | 46,34 % |
| Parametros | 2,6 M |
| FLOPs | 14,8 B @ 960 px |
| Latencia | 0,84 ms (1194 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 60,53 | 30,32 |
| rider | 40,86 | 20,37 |
| car | 79,28 | 49,08 |
| truck | 61,50 | 44,39 |
| bus | 59,73 | 46,07 |
| train | 0,00 | 0,00 |
| motor | 41,01 | 19,35 |
| bike | 42,01 | 20,75 |
| traffic light | 64,21 | 24,62 |
| traffic sign | 67,19 | 35,70 |

Comparativa dentro del zoo BDD100K del autor (misma receta, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 | 3,71 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 | – |
| YOLO11m | 61,10 | 35,57 | 66,78 | 55,61 | 3,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 | 3,87 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 | 1,73 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 | 1,62 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 | – |
| YOLO11s | 57,63 | 33,10 | 74,31 | 52,42 | 1,61 |
| RF-DETR Nano | 56,90 | 31,58 | 80,68 | 64,78 | 2,10 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 | 0,91 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 | 1,38 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 | – |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 | 0,77 |
| YOLO11n (este modelo) | 51,63 | 29,06 | 71,68 | 46,34 | 0,84 |

Latencia medida con TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 960 px y RF-DETR a 576 px; NMS para YOLOv8, YOLOv9 y YOLO11 no incluido; guion significa no medido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Por tamano (2,6 M de parametros, 14,8 GFLOPs a 960 px) es un modelo muy ligero que cabe con holgura en cualquier GPU de consumo.
- GPU recomendadas: el autor reporta latencia en una RTX 4070 SUPER con TensorRT bf16; al ser un modelo de 2,6 M de parametros, tambien es desplegable en GPUs de gama media y baja, aunque no especifica cifras para otras.
- GPU de consumo: si, cabe en GPU de consumo (la medicion reportada usa una RTX 4070 SUPER). Tambien es candidato para aceleradores de borde o CPU mediante C++/ONNX segun soporte de Ultralytics (no consta medicion concreta en la informacion).
- Opciones de despliegue: libreria Ultralytics (PyTorch, `best.pt`), motor TensorRT bf16 (formato en el que se midio la latencia). Otros backends de Ultralytics (ONNX, OpenVINO, etc.) no se detallan en la informacion disponible.
- Latencia y throughput: 0,84 ms y 1194 FPS a batch 1 con TensorRT bf16 en RTX 4070 SUPER, solo red y sin NMS.

## Comparativa con modelos similares

Alternativas del mismo zoo, con la misma receta y evaluacion:

| Modelo | Parametros (referencia) | Contexto/entrada | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLO11n (este) | 2,6 M | 960 px | 51,63 | 29,06 | agpl-3.0 | Hugging Face (dronefreak) |
| YOLOv8n | no disponible | 960 px | 51,67 | 29,09 | no indicada en la ficha | zoo DetectionBench |
| YOLOv10n | no disponible | 960 px | 51,95 | 29,31 | no indicada en la ficha | zoo DetectionBench |
| YOLO26n | no disponible | 960 px | 52,25 | 29,23 | no indicada en la ficha | zoo DetectionBench |
| YOLO11s | no disponible | 960 px | 57,63 | 33,10 | no indicada en la ficha | zoo DetectionBench |
| RF-DETR Nano | no disponible | 576 px | 56,90 | 31,58 | no indicada en la ficha | zoo DetectionBench |

Dentro de los modelos nano, YOLO11n se situa practicamente al mismo nivel que YOLOv8n y YOLOv10n en mAP, con una latencia de red de 0,84 ms (la mas baja del grupo junto con YOLOv8n, 0,77 ms) y la mejor precision del grupo nano (71,68 %). YOLO26n ofrece ligeramente mas mAP (52,25) con 0,91 ms de latencia. El salto a YOLO11s implica +6 puntos de mAP@50 a cambio de mas que duplicar la latencia (1,61 ms).

## Limitaciones y advertencias

- Dato de `train` es ruido: solo hay unos 150 cajas de esa clase en todo el conjunto de datos; su mAP 0,00 no es interpretable.
- Fuerte desequilibrio de clases: `car` (55,4 %), `traffic sign` (18,6 %) y `traffic light` (14,5 %) dominan las cajas, mientras que `rider` (0,4 %), `motor` (0,2 %) y `train` son muy raras.
- Objetos pequenos: la caja mediana cubre solo el 0,09 % del fotograma de 1280x720; semaforos y senales (medianas de 16 px y 21 px a resolucion nativa) son las clases mas dificiles y sensitivas a la resolucion de entrada.
- Solo deteccion de objetos: no se usan las anotaciones de marcas viales ni de area transitable; el modelo no cubre esos objetivos.
- Resultados agregados: no se desglosan por clima, hora del dia o tipo de escena; la generalizacion fuera de las escenas viales de EE. UU. de BDD100K no esta probada.
- Splits no oficiales: el "test" usado aqui es el conjunto de validacion oficial de BDD100K (10.000 imagenes) mas un 15 % reservado del train oficial. Los resultados no son comparables con el leaderboard oficial de BDD100K, que no publica etiquetas del test.
- Etiquetas de 2018: las etiquetas de deteccion corresponden a la version de 2018, no a la publicacion del articulo en 2020, llegadas a traves de un espejo de Kaggle en dos saltos.
- Licencia AGPL-3.0 para el modelo: impone obligaciones de copyleft sobre el codigo distribuido; antes de uso comercial hay que revisar implicaciones y, ademas, el uso comercial del dataset BDD100K requiere permiso especifico de UC Berkeley (su licencia solo permite redistribucion educativa, de investigacion y no lucrativa con aviso).
- Riesgo de falsos positivos/negativos en clases de objetos pequenos y raras; precision 71,68 % y recall 46,34 % reflejan un compromiso orientado a precision en el mejor F1.
- Las metricas son declaradas por el autor (verified: false) y no han sido verificadas de forma independiente.
- Idiomas no disponibles: no aplica, es un modelo de vision sin componente linguistico.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolo11n
- Dataset BDD100K en HF: https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Paper relacionado (tag arxiv): https://arxiv.org/abs/2410.17725
- Licencia del modelo (AGPL-3.0): https://www.gnu.org/licenses/agpl-3.0.html
- Demo multimedia: https://huggingface.co/dronefreak/bdd100k-yolo11n/resolve/main/assets/demo_banner.mp4
