# dronefreak/bdd100k-yolov8n

## Resumen

`dronefreak/bdd100k-yolov8n` es un modelo de deteccion de objetos YOLOv8n (variante nano de Ultralytics) afinado sobre el conjunto de datos BDD100K, un corpus de escenas de conduccion urbana y en carretera. Lo publica el usuario `dronefreak` como parte de un zoo de modelos de deteccion entrenados con una receta comun denominada DetectionBench, pensada para comparar familias de detectores (YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR) bajo una misma evaluacion.

El modelo resuelve la deteccion 2D de diez clases relevantes para conduccion autonoma: `person`, `rider`, `car`, `truck`, `bus`, `train`, `motor`, `bike`, `traffic light` y `traffic sign`. Con 3,2 millones de parametros y 19,6 GFLOPs a 960 px, esta disenado para escenarios con restricciones de computo (vehiculo embebido, edge computing), donde modelos de mayor tamano no son viables.

Su relevancia radica en que ofrece una linea base reproducible y ligera sobre BDD100K con resultados declarados de forma transparente (mAP@50 de 51,67 %), y en que documenta explicitamente las limitaciones del conjunto (desbalance de clases, objetos pequenos, etiquetas de 2018). No es un modelo de lenguaje: no tiene contexto, idiomas ni capacidades de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (Ultralytics, CNN de deteccion en una etapa) |
| Parametros totales | 3.023.198 (3,2 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos en safetensors y `best.pt`; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo de deteccion de imagenes) |
| Licencia | AGPL-3.0 (con restricciones adicionales por la licencia de BDD100K) |
| Formato de pesos | Safetensors y PyTorch (`best.pt`) |
| Tarea | Object detection (2D) |
| Dataset de entrenamiento | `dronefreak/BDD100K` |
| Modelo base | Ultralytics/YOLOv8 |
| Resolucion de evaluacion | 960 px |
| FLOPs | 19,6 GFLOPs a 960 px |
| Libreria | ultralytics |

## Arquitectura y entrenamiento

YOLOv8n es un detector de objetos en una sola etapa basado en una red troncal convolucional con cuello PAN-FPN y cabezal de prediccion anclaje-libre (anchor-free), con asignacion dinamica de etiquetas. La variante `n` (nano) es la mas pequena de la familia YOLOv8: 3,2 M de parametros y 19,6 GFLOPs a 960 px.

El afinado se realizo con la receta DetectionBench: 50 epocas, paciencia de early stopping de 10, batch automatico, resolucion de 960 px, optimizador SGD con learning rate 0,01 y semilla 0. La evaluacion se hizo con la funcion `val` de Ultralytics a confianza 0,001 e IoU 0,7 sobre el split de test del dataset. No se documenta en la informacion disponible el numero de tokens (no aplica), la composicion exacta del dataset de entrenamiento ni si hubo tecnicas adicionales como aumento de datos o regularizacion especifica.

Una innovacion destacable del ecosistema es la comparabilidad: todos los modelos del zoo comparten receta y evaluacion, lo que permite comparar familias heterogeneas (YOLOv8, v9, v10, v11, v26 y RF-DETR) bajo la misma configuracion.

## Capacidades

- Deteccion de objetos 2D en imagenes de escenas de conduccion.
- Diez clases: `person`, `rider`, `car`, `truck`, `bus`, `train`, `motor`, `bike`, `traffic light` y `traffic sign`.
- Inferencia sobre imagenes individuales o video (el demo de la model card muestra detecciones sobre clips de test).
- Integracion directa con la libreria `ultralytics` mediante `YOLO(...).predict(...)`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No soporta vision multimodal ni audio: es un detector puro.
- No tiene capacidades multilingues (no procesa lenguaje).
- No incluye anotaciones de carriles ni de area transitable: solo deteccion de objetos.

## Casos de uso

- **Percepcion en vehiculo embebido**: con 3,2 M de parametros y 19,6 GFLOPs a 960 px, el modelo puede ejecutarse en hardware de bajo consumo (Jetson Nano, Raspberry Pi con acelerador) para detectar vehiculos, peatones y senales en tiempo real.
- **Deteccion de peatones y ciclistas en sistemas ADAS**: las clases `person`, `rider` y `bike` permiten alertar al conductor de usuarios vulnerables de la via; aunque el recall es moderado (46,59 % global), el modelo sirve como primera capa de filtrado.
- **Reconocimiento de senales y semaforos**: las clases `traffic sign` (mAP@50 67,55 %) y `traffic light` (64,45 %) son utiles para sistemas de asistencia que avisan de limites de velocidad o estado de semaforos, siempre que la resolucion de entrada sea alta (los objetos median ~16-21 px en resolucion nativa).
- **Analisis de trafico a partir de video de camaras fijas**: el modelo puede procesar fotogramas de camaras de trafico urbano para contar vehiculos (`car`, `truck`, `bus`, `motor`) y estimar densidad, con la ventaja de su bajo coste computacional.
- **Prototipado rapido de pipelines de vision**: al integrarse en una linea de tres lineas de codigo con `ultralytics` y `huggingface_hub`, es adecuado para validar ideas de deteccion antes de invertir en modelos mayores.
- **Generacion de datos sinteticos o etiquetado asistido**: el modelo puede pre-etiquetar imagenes de escenas de conduccion para revision humana, acelerando la creacion de nuevos datasets.
- **Benchmarking de detectores ligeros**: al formar parte de un zoo con receta comun, sirve como referencia para comparar el rendimiento de nuevos modelos nano en BDD100K.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de BDD100K (evaluacion Ultralytics `val`, conf 0,001, IoU 0,7, a 960 px):

| Metrica | Valor |
|---|---|
| mAP@50 | 51,67 % |
| mAP@50-95 | 29,09 % |
| Precision | 70,95 % |
| Recall | 46,59 % |
| Parametros | 3,2 M |
| FLOPs | 19,6 GFLOPs @ 960 px |

Comparativa dentro del zoo BDD100K del mismo autor (misma receta y evaluacion):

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
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 |
| **YOLOv8n (este modelo)** | **51,67** | **29,09** | **70,95** | **46,59** |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 |

Resultados por clase del modelo:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 61,65 | 30,82 |
| rider | 41,33 | 20,69 |
| car | 79,67 | 49,26 |
| truck | 61,86 | 44,77 |
| bus | 60,43 | 46,63 |
| train | 0,00 | 0,00 |
| motor | 37,35 | 17,59 |
| bike | 42,38 | 20,71 |
| traffic light | 64,45 | 24,58 |
| traffic sign | 67,55 | 35,87 |

Nota: estos resultados no son comparables con la leaderboard oficial del test server de BDD100K, ya que el split de test usado aqui es el conjunto de validacion oficial (10.000 imagenes) mas un 15 % reservado del train oficial.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explicita. Con 3,2 M de parametros, el modelo ocupa unos pocos MB en memoria (del orden de 12-15 MB en FP32), por lo que la VRAM necesaria es minima y viene dominada por el tamano de la imagen de entrada (960 px) y el batch.
- **GPU recomendadas**: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; tambien es viable en CPU y en aceleradores embebidos (Jetson Nano, Jetson Orin Nano).
- **Cabe en GPU consumer**: si, en practicamente cualquier GPU consumer e incluso en CPU.
- **Opciones de despliegue**: libreria `ultralytics` (PyTorch), exportacion a ONNX, TensorRT, OpenVINO o TFLite mediante las utilidades de Ultralytics (no documentado en la model card, pero soportado por la herramienta). Descarga directa desde Hugging Face con `hf_hub_download`.
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada. El bajo numero de FLOPs (19,6 GFLOPs a 960 px) sugiere latencias de milisegundos en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (BDD100K) | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8n (este modelo) | 3,2 M | 51,67 | 29,09 | AGPL-3.0 | Hugging Face |
| YOLO11n | No disponible | 51,63 | 29,06 | AGPL-3.0 (Ultralytics) | Hugging Face / Ultralytics |
| YOLOv10n | No disponible | 51,95 | 29,31 | AGPL-3.0 (Ultralytics) | Hugging Face / Ultralytics |
| YOLO26n | No disponible | 52,25 | 29,23 | No disponible | Hugging Face / Ultralytics |
| RF-DETR Nano | No disponible | 56,90 | 31,58 | No disponible | Hugging Face / Roboflow |
| YOLOv8s | No disponible | 57,93 | 33,25 | AGPL-3.0 | Hugging Face / Ultralytics |

Los modelos nano de la familia YOLO se sitúan en un rango muy estrecho de rendimiento (51,6-52,3 mAP@50), con RF-DETR Nano claramente por encima (56,90) a costa de una precision y recall mayores (80,68 / 64,78). El salto a la variante `s` (YOLOv8s) supone unos 6 puntos de mAP@50 adicionales.

## Limitaciones y advertencias

- **Desbalance severo de clases**: `car` (55,4 % de las cajas), `traffic sign` (18,6 %) y `traffic light` (14,5 %) dominan el dataset; `rider` (0,4 %), `motor` (0,2 %) y especialmente `train` (~150 cajas en todo el dataset) son raros. La clase `train` obtiene 0,00 mAP y su evaluacion es practicamente ruido.
- **Objetos pequenos**: la caja mediana cubre solo el 0,09 % del fotograma de 1280x720; los semaforos y senales tienen medianas de ~16 px y ~21 px en resolucion nativa, por lo que su deteccion depende criticamente de la resolucion de entrada.
- **Solo deteccion de objetos**: las anotaciones de carriles y area transitable de BDD100K se descartan; el modelo no cubre esas tareas.
- **Condiciones no desglosadas**: los resultados se agregan sobre clima, hora del dia y escenas; no hay evaluacion por condicion ni generalizacion fuera de las carreteras de EE. UU. que cubre BDD100K.
- **Riesgo de alucinacion**: como detector, el riesgo se traduce en falsos positivos y falsos negativos; con precision 70,95 % y recall 46,59 %, el modelo tiende a omitir objetos (especialmente en clases raras y objetos pequenos).
- **Restricciones de licencia**: el modelo se publica bajo AGPL-3.0, pero el dataset BDD100K tiene su propia licencia que solo permite redistribucion con fines educativos, de investigacion y sin animo de lucro; el uso comercial requiere permiso separado de la Office of Technology Licensing de UC Berkeley. No es una licencia de no redistribucion en bloque.
- **Etiquetas de 2018**: las etiquetas de deteccion corresponden a la version original de 2018, no a la publicacion del paper de 2020, y proceden de un espejo de Kaggle en dos saltos.
- **No comparable con la leaderboard oficial**: el split de test usado es la validacion oficial mas un 15 % del train, no el test server oficial (cuyas etiquetas no se han publicado).
- **Sin datos de cuantizacion ni latencia**: no se documentan variantes cuantizadas ni cifras de throughput, lo que dificulta estimar el despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolov8n
- Dataset BDD100K (espejo del autor): https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
- Paper BDD100K: Yu et al., "BDD100K: A Diverse Driving Dataset for Heterogeneous Multitask Learning", CVPR 2020 (citado en la model card; no se proporciona URL directa en la informacion disponible)
- Demo de detecciones: https://huggingface.co/dronefreak/bdd100k-yolov8n/resolve/main/assets/demo_banner.mp4
