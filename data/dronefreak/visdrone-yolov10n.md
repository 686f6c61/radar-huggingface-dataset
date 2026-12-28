# dronefreak/visdrone-yolov10n

## Resumen

visdrone-yolov10n es un detector de objetos YOLOv10n afinado sobre el conjunto de datos VisDrone-DET para deteccion aerea con drones. Lo publica el usuario dronefreak dentro del proyecto DetectionBench, que agrupa una zoo de modelos afinados con una unica receta de entrenamiento y evaluacion homogenea. Parte del modelo base Ultralytics/YOLOv10 y se distribuye con la libreria ultralytics en formato PyTorch.

El modelo resuelve la deteccion de objetos pequenos y densos vistos desde altitud elevada, un escenario donde los detectores genericos rinden muy por debajo de lo habitual. Con 2,73 millones de parametros y 34,8 GFLOPs a 1280 px, es la variante mas ligera de la familia y esta pensada para inferencia en tiempo real sobre hardware modesto o embarcado.

Es relevante porque ofrece una linea base reproducible y comparable dentro de una tabla donde se evaluan mas de quince detectores (YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR) bajo el mismo protocolo, lo que permite decidir con datos que arquitectura compensa el coste de computo en aplicaciones de vision aerea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10n (detector de una etapa, sin NMS) |
| Parametros totales | 2.731.458 (~2,8 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch; exportacion a TensorRT bf16 usada en las mediciones del autor) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt); el repositorio incluye tambien confusio_matrix_normalized.png y assets de demo |
| Entrada de inferencia | imagenes, evaluado a 1280 px |
| Coste computacional | 34,8 GFLOPs a 1280 px |
| Modelo base | Ultralytics/YOLOv10 |
| Conjunto de datos | Voxel51/VisDrone2019-DET (split de test) |
| Tamano del repositorio | 0,1 GB |
| Libreria | ultralytics |

## Arquitectura y entrenamiento

YOLOv10 es un detector de una etapa que elimina la supresion de no maximos (NMS) mediante un entrenamiento consistente con la asignacion dual y una prediccion sin NMS (arquitectura descrita en arXiv:2405.14458). La variante nano usa el backbone y el cuello compactos de la familia, con 2,8 M de parametros y 34,8 GFLOPs a 1280 px.

El ajuste fino se realizo con 100 epocas, paciencia de 25, batch automatico, resolucion de 1280 px, optimizador SGD con tasa de aprendizaje 0,01 y semilla 0. Todo el proceso sigue la receta de DetectionBench, comun a todos los modelos de la zoo, de modo que las cifras son comparables entre familias.

## Capacidades

- Deteccion de objetos en imagenes aereas tomadas desde dron, con 10 clases: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus y motor, ademas de la clase others.
- Deteccion de objetos pequenos y de alta densidad: el conjunto de entrenamiento promedia unas 53 cajas anotadas por imagen y alrededor del 69 % de las cajas cubren menos del 0,1 % del area de la imagen.
- Inferencia sin NMS (end-to-end), lo que reduce la latencia de postprocesado propia de YOLOv8, YOLOv9, YOLO11 y YOLO26.
- Integracion directa con Ultralytics: `model.predict("image.jpg", conf=0.25)` y visualizacion con `results[0].show()`.
- Exportacion a otros formatos soportados por Ultralytics (el autor reporta latencias con TensorRT bf16 en los modelos de la zoo).
- No dispone de capacidades de texto, tool calling, agentes, razonamiento multilingue, vision generativa ni audio: es exclusivamente un modelo de vision por computador.

## Casos de uso

- Vigilancia de trafico urbano con dron: el modelo detecta `car`, `bus`, `truck` y `van` a 1280 px en una sola pasada, y la clase `car` alcanza 78,88 mAP@50, la mas fiable con diferencia, lo que lo hace adecuado para estimacion de flujos vehiculares.
- Conteo de peatones en espacios publicos: `pedestrian` y `people` suman el 23,12 % de las cajas del entrenamiento y permiten estimar densidad de personas en plazas o eventos con un modelo de 2,8 M de parametros desplegable en un dron o en un nodo perimetral.
- Inspeccion de infraestructura viaria: deteccion de vehiculos y motocicletas en autopistas, aparcamientos o peajes para auditar ocupacion o incidencias, aprovechando la inferencia sin NMS para procesar video en tiempo real.
- Analitica de flotas de reparto urbano: la deteccion de `tricycle` y `awning-tricycle` (aunque con mAP bajo) permite estudiar la presencia de vehiculos de reparto de tres ruedas en zonas historicas o mercados.
- Pipeline de anotacion asistida: usar las detecciones con umbral bajo como propuesta inicial para preetiquetar imagenes aereas antes de la revision humana, ya que el modelo es pequeno y rapido de ejecutar en lote.
- Benchmarking de detectores aereos: la zoo de DetectionBench permite comparar YOLOv10n con YOLO11n, YOLO26n, YOLOv8n y RF-DETR Nano con la misma receta de evaluacion, util para elegir modelo en un proyecto de vision aerea.
- Prototipado en dispositivos de borde: al ocupar 0,1 GB de repositorio y 2,8 M de parametros, cabe en drones con GPU integrada o en cajas de inferencia tipo Jetson para pruebas de concepto.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de VisDrone-DET a 1280 px, con la herramienta `val` de Ultralytics (conf 0,001, IoU 0,7). Precisión y recall se miden en la confianza de mejor F1. No estan verificados de forma independiente.

| Metrica | Valor |
|---|---|
| mAP@50 | 39,8 |
| mAP@50-95 | 23,08 |
| Precision | 51,22 |
| Recall | 41,5 |
| Parametros | 2,8 M |
| FLOPs | 34,8 G a 1280 px |

Comparativa de la zoo de DetectionBench (misma receta de evaluacion, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---|---|---|---|---|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,3 | 6,14 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,4 | 7,75 |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 | no medido |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 | 6,49 |
| YOLOv9s | 45,38 | 26,95 | 56,95 | 46,19 | 3,31 |
| YOLO26s | 44,87 | 26,43 | 56,44 | 45,41 | 2,65 |
| YOLOv10s | 44,51 | 26,28 | 55,97 | 45,61 | no medido |
| YOLO11s | 43,64 | 25,88 | 54,48 | 45,01 | 2,49 |
| YOLOv8s | 43,47 | 25,77 | 56,09 | 44,51 | 2,53 |
| YOLOv9t | 40,67 | 23,73 | 52,84 | 41,78 | 1,95 |
| YOLO26n | 39,9 | 22,95 | 51,14 | 42,08 | 1,32 |
| YOLOv10n (este modelo) | 39,8 | 23,08 | 51,22 | 41,5 | no medido |
| YOLOv8n | 39,69 | 23,03 | 52,02 | 41,36 | 1,18 |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 |
| YOLO11n | 39,52 | 23,0 | 51,49 | 41,02 | 1,3 |
| RF-DETR Small | 39,13 | 21,68 | 64,38 | 49,47 | 2,36 |
| RF-DETR Nano | 37,92 | 20,88 | 69,02 | 46,21 | 2,31 |

Latencia medida con TensorRT bf16, batch 1, en RTX 4070 SUPER, solo red; YOLO a 1280 px y RF-DETR a 640 px. La latencia de YOLOv8, YOLOv9, YOLO11 y YOLO26 no incluye NMS. Un guion significa no medido.

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| pedestrian | 38,87 | 16,05 |
| people | 23,11 | 8,4 |
| bicycle | 17,77 | 7,56 |
| car | 78,88 | 50,88 |
| van | 43,49 | 29,69 |
| truck | 46,8 | 30,01 |
| tricycle | 25,44 | 14,51 |
| awning-tricycle | 23,35 | 13,79 |
| bus | 60,59 | 43,13 |
| motor | 39,72 | 16,78 |
| others | 0,0 | 0,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 2,8 M de parametros los pesos en precision completa ocupan del orden de decenas de MB, por lo que cabe en cualquier GPU consumer actual.
- GPU recomendadas: el autor midio latencias en una RTX 4070 SUPER con TensorRT bf16. No hay datos publicados para A100, H100, RTX 4090 ni otras GPU.
- Inferencia en consumer GPU: si, el modelo nano (2,8 M de parametros) esta disenado para ello; la RTX 4070 SUPER es la unica referencia medida.
- Opciones de despliegue: Ultralytics (script Python `model.predict`), exportacion a TensorRT bf16 (formato usado en las mediciones del autor) y el resto de backends que soporta Ultralytics. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput: el autor no reporta latencia para YOLOv10n (marcada con guion). Como referencia de la misma zoo, los modelos nano rondan 1,2-1,3 ms de latencia de red en RTX 4070 SUPER a 1280 px con TensorRT bf16, sin NMS en el caso de las variantes que lo requieren.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (VisDrone) | mAP@50-95 | Licencia | Notas |
|---|---|---|---|---|---|
| YOLOv10n (este modelo) | 2,8 M | 39,8 | 23,08 | AGPL-3.0 | Inferencia sin NMS, base de la comparativa |
| YOLO11n | no disponible | 39,52 | 23,0 | AGPL-3.0 (Ultralytics) | Requiere NMS; 1,30 ms en la misma zoo |
| YOLO26n | no disponible | 39,9 | 22,95 | no disponible | Requiere NMS; 1,32 ms en la misma zoo |
| YOLOv8n | no disponible | 39,69 | 23,03 | AGPL-3.0 (Ultralytics) | Requiere NMS; 1,18 ms en la misma zoo |
| RF-DETR Nano | no disponible | 37,92 | 20,88 | no disponible | Evaluado a 640 px; 2,31 ms |

Las cuatro variantes nano de la zoo tienen mAP@50 entre 39,5 y 39,9, con diferencias inferiores a medio punto; la eleccion entre ellas depende mas de latencia, soporte de NMS y licencia que de precision.

## Limitaciones y advertencias

- El autor advierte que la licencia original de VisDrone es CC BY-NC-SA 3.0, de uso exclusivo para investigacion no comercial, y que esto afecta a cualquier modelo entrenado con el conjunto, no solo a las imagenes originales. Ademas, el modelo se distribuye bajo AGPL-3.0, una licencia copyleft fuerte.
- Fuerte desequilibrio de clases: `car` (42,21 %) y `pedestrian` (23,12 %) concentran dos tercios de las cajas del entrenamiento, mientras que `awning-tricycle` (0,95 %) y `tricycle` (1,40 %) son muy raras.
- La clase `others` no tiene ninguna instancia anotada en el entrenamiento y su AP es siempre 0; es inutilizable.
- Riesgo alto de falsos negativos y confusion en objetos pequenos: alrededor del 69 % de las cajas del conjunto cubren menos del 0,1 % del area de la imagen y hay unas 53 cajas por imagen, lo que impone un limite practico a la resolucion de entrada y a la confusion entre clases visualmente parecidas (`people`, `pedestrian`, `motor`).
- El recall global (41,5) y el mAP@50-95 (23,08) indican que el modelo no es apto para aplicaciones donde el coste de un falso negativo sea critico.
- Los datos de precision, recall y mAP son declarados por el autor y figuran como no verificados; no hay evaluacion independiente ni resultados en otros splits.
- El idioma, los sesgos y las capacidades multimodales no aplican, pero el modelo no incluye ninguna documentacion sobre dominios distintos del aereo (camaras fijas, vision cercana), por lo que se desaconseja su uso fuera de ese dominio sin afinado adicional.
- No se publica latencia del propio YOLOv10n; la estimacion debe hacerse por analogia con los modelos nano de la zoo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-yolov10n
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Conjunto de datos VisDrone-DET: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Articulo VisDrone (arXiv:1804.07437): https://arxiv.org/abs/1804.07437
- Articulo YOLOv10 (arXiv:2405.14458): https://arxiv.org/abs/2405.14458
- Modelo base Ultralytics YOLOv10: https://github.com/THU-MIG/yolov10
- Demo en video del autor: https://huggingface.co/dronefreak/visdrone-yolov10n/resolve/main/assets/demo_banner.mp4
- Matriz de confusion: https://huggingface.co/dronefreak/visdrone-yolov10n/resolve/main/confusion_matrix_normalized.png
