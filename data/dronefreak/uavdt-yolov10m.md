# dronefreak/uavdt-yolov10m

## Resumen

`dronefreak/uavdt-yolov10m` es un detector de objetos YOLOv10m afinado sobre el conjunto de datos UAVDT (Unmanned Aerial Vehicle Benchmark), orientado a la deteccion de vehiculos en imagenes aereas captadas por drones. Lo desarrolla el usuario `dronefreak` como parte de su zoo de modelos DetectionBench, una receta comun de entrenamiento y evaluacion aplicada a varias familias de detectores (YOLO, RF-DETR) sobre el mismo split de test.

El modelo parte de `Ultralytics/YOLOv10` (arquitectura YOLOv10m, 16,6 M de parametros) y se reentrena con 30 epocas (detenidas en la 13) a 1024 px sobre UAVDT, un dataset con unas 40,7 k imagenes etiquetadas derivadas de 50 secuencias de video. Su interes practico no esta en el rendimiento absoluto, que es bajo (mAP@50 de 30,12 %), sino en que ofrece una referencia reproducible y comparable frente a otros detectores en un regimen dificil de objetos muy pequenos y fuerte desequilibrio de clases.

Es relevante ahora porque la deteccion aerea de vehiculos es un nicho con pocos modelos publicos y porque el autor documenta de forma transparente las limitaciones del dataset (desbalance, objetos diminutos, frames correlacionados), algo poco habitual en model cards de deteccion. El modelo se distribuye bajo licencia AGPL-3.0 y en formato safetensors/PyTorch consumible con la libreria Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10m (detector one-stage, familia YOLOv10 de Ultralytics) |
| Parametros totales | 16.555.090 (16,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen a 1024 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (`best.pt`), libreria Ultralytics |

## Arquitectura y entrenamiento

YOLOv10m es un detector de objetos de una sola etapa con backbone y cabeza convolucionales y asignacion de etiquetas sin NMS (NMS-free) en la version v10 de Ultralytics. El modelo base se afino sobre UAVDT siguiendo la receta de DetectionBench, compartida por todo el zoo del autor: 30 epocas con parada temprana en la 13 (paciencia 8), batch automatico, resolucion de entrada de 1024 px, optimizador AdamW con learning rate 0,0005 y semilla 0.

El coste computacional declarado es de 165,1 GFLOPs a 1024 px. El conjunto de datos UAVDT contiene aproximadamente 40,7 k imagenes etiquetadas procedentes de 50 secuencias de video, con tres clases (car, truck y bus) y un desequilibrio severo: `car` representa el 94,6 % de las cajas anotadas, frente al 3,1 % de `truck` y el 2,3 % de `bus`. El split de validacion se separa por secuencia (no por frame) para evitar fuga de informacion, aunque el autor advierte que la diversidad efectiva es mucho menor que el numero de imagenes sugiere. No se menciona uso de RLHF/DPO ni tecnicas de decodificacion especulativa, por tratarse de un modelo de vision.

## Capacidades

- Deteccion de objetos en imagenes aereas (UAV) con tres clases: `car`, `truck` y `bus`.
- Deteccion de objetos muy pequenos: la caja mediana cubre solo el 0,14 % del area de la imagen (media 0,26 %).
- Inferencia a resolucion de 1024 px, adecuada para escenas aereas de gran campo de vision.
- Integracion directa con la libreria Ultralytics (`YOLO(...)`, `model.predict(...)`).
- Salida estandar de deteccion: cajas, clases y puntuaciones de confianza.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente visual).
- No dispone de modo thinking, vision multimodal ni audio.

## Casos de uso

- **Monitorizacion de trafico aereo con drones**: el modelo detecta vehiculos en fotogramas de video captados por UAV a 1024 px; es util como linea base en proyectos de investigacion sobre conteo y seguimiento de trafico, aunque su mAP@50 de 30,12 % exige validacion adicional antes de uso operativo.
- **Investigacion comparativa de detectores**: al compartir receta y split con el resto del zoo DetectionBench (YOLO26, RF-DETR, YOLOv8, YOLOv9, YOLO11, YOLOv10), sirve para comparar familias de detectores en el regimen de objetos pequenos sin reentrenar.
- **Prototipado de vigilancia de carreteras**: permite construir rapidamente un pipeline de deteccion de vehiculos en imagenes aereas con `ultralytics`, usando `conf=0.25` como umbral inicial y ajustando segun el caso.
- **Generacion de pseudoetiquetas para datasets propios**: las detecciones sobre imagenes aereas no etiquetadas pueden servir como punto de partida para anotacion asistida, siempre que se revise manualmente dada la precision del 40,13 %.
- **Benchmark interno de despliegue en edge**: con 16,6 M de parametros y 165,1 GFLOPs a 1024 px, es un candidato razonable para medir latencia y throughput en plataformas de inferencia embarcada antes de invertir en modelos mayores.
- **Analisis de clases minoritarias**: el modelo y su documentacion permiten estudiar el impacto del desequilibrio de clases (truck y bus con mAP@50 de 6,82 % y 12,37 %) en estrategias de reentrenamiento o aumento de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de UAVDT a 1024 px (Ultralytics `val`, conf 0,001, IoU 0,7; precision y recall al mejor F1). No verificados.

| Metrica | Valor |
|---|---|
| mAP@50 | 30,12 % |
| mAP@50-95 | 17,33 % |
| Precision | 40,13 % |
| Recall | 35,68 % |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 71,18 % | 38,45 % |
| truck | 6,82 % | 4,33 % |
| bus | 12,37 % | 9,21 % |

Comparativa dentro del zoo UAVDT del autor (mismo split y receta):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 |
| YOLO11m | 30,47 | 17,71 | 37,70 | 37,01 |
| **YOLOv10m (este modelo)** | **30,12** | **17,33** | **40,13** | **35,68** |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 16,6 M de parametros en precision FP32 los pesos ocupan aproximadamente 66 MB; el consumo real dependera de la resolucion de entrada (1024 px) y del batch.
- GPU recomendadas: no disponible. Por tamano y coste (165,1 GFLOPs a 1024 px), el modelo es compatible con GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, y con aceleradores de datacenter como A100 o H100, aunque el autor no publica mediciones.
- Cabe en GPU de consumo: si, por el reducido numero de parametros; no se dispone de cifras de VRAM medidas.
- Opciones de despliegue: libreria Ultralytics (PyTorch); no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni despliegue con vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@50 (UAVDT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv10m (este modelo) | 16,6 M | 1024 px | 30,12 | AGPL-3.0 | Hugging Face |
| RF-DETR Medium | no disponible | no disponible | 33,28 | no disponible | zoo DetectionBench |
| YOLO26m | no disponible | no disponible | 33,43 | no disponible | zoo DetectionBench |
| YOLOv8m | no disponible | no disponible | 31,42 | no disponible | zoo DetectionBench |
| YOLO11m | no disponible | no disponible | 30,47 | no disponible | zoo DetectionBench |

Dentro del zoo UAVDT, RF-DETR Medium y YOLO26m superan a YOLOv10m en mAP@50 (33,28 y 33,43 frente a 30,12) y en mAP@50-95 (20,54 y 19,56 frente a 17,33). RF-DETR destaca ademas en precision y recall (73,03 % y 70,03 %), muy por encima del 40,13 % y 35,68 % de YOLOv10m. YOLOv10m queda en una posicion intermedia del zoo, por encima de YOLOv10x, YOLOv10l y YOLOv10s en mAP@50.

## Limitaciones y advertencias

- **Desequilibrio severo de clases**: `car` domina con el 94,6 % de las cajas; `truck` (3,1 %) y `bus` (2,3 %) tienen un rendimiento muy bajo (mAP@50 de 6,82 % y 12,37 %), medido sobre pocos ejemplos.
- **Objetos extremadamente pequenos**: la caja mediana cubre solo el 0,14 % del area de la imagen; el autor advierte que los valores absolutos de mAP son bajos en todas las arquitecturas y deben leerse como comparacion relativa, no como calidad de produccion.
- **Frames correlacionados**: las ~40,7 k imagenes provienen de 50 secuencias de video, con frames consecutivos casi duplicados; la diversidad efectiva es mucho menor que el numero de imagenes.
- **Densidad distinta por split**: 15,7 instancias/imagen en train, 28,0 en valid y 22,7 en test, por lo que las metricas de validacion no predicen directamente las de test.
- **Datos solo para investigacion**: UAVDT se distribuye "for research purpose only" sin permiso de redistribucion; debe obtenerse de la fuente oficial y revisar sus terminos antes de cualquier uso mas alla de la investigacion.
- **Licencia AGPL-3.0**: impone obligaciones de copyleft para uso en red; conviene revisar implicaciones antes de integrarlo en productos comerciales.
- **Riesgo de alucinacion**: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y negativos, especialmente en clases minoritarias.
- **Metricas no verificadas**: los resultados del model-index figuran con `verified: false`; no han sido auditados de forma independiente.
- **Entrenamiento interrumpido**: el entrenamiento se detuvo en la epoca 13 de 30 por parada temprana, lo que puede limitar la convergencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov10m
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper YOLOv10 (arXiv:2405.14458): https://arxiv.org/abs/2405.14458
- Paper UAVDT (ECCV 2018): https://arxiv.org/abs/1804.07437
- Demo en video: https://huggingface.co/dronefreak/uavdt-yolov10m/resolve/main/assets/demo_banner.mp4
- Ultralytics (libreria): https://github.com/ultralytics/ultralytics
