# dronefreak/visdrone-yolov10x

## Resumen

`dronefreak/visdrone-yolov10x` es un modelo de deteccion de objetos ajustado (fine-tuning) sobre el detector YOLOv10x de Ultralytics para el dominio de imagen aerea captada por drones. Lo publica el usuario de Hugging Face `dronefreak` y se entrena sobre el conjunto VisDrone2019-DET (Voxel51/VisDrone2019-DET), un benchmark especifico de deteccion en escenas aereas con categorias como peatones, coches, bicicletas, autobuses o motos.

El modelo parte de los pesos `Ultralytics/YOLOv10` (variante `x`, 31,8 millones de parametros) y se entrena durante 300 epocas con el kit de herramientas propio del autor, el VisDrone Dataset Python Toolkit. Con 171,8 GFLOPs declarados y pesos en safetensors/`.pt`, esta pensado para aplicaciones de vision por computador en drones, vigilancia aerea y analisis de trafico urbano donde los objetos son pequenos y aparecen en alta densidad.

Su relevancia practica es que ofrece un punto de partida listo para usar en deteccion aerea con la libreria Ultralytics, aunque sus metricas declaradas (mAP@50 de 37,24 en el split de test) quedan por debajo de las variantes medianas de la misma familia YOLO (YOLOv10m: 46,73, YOLO11m: 48,03), lo que refleja principalmente la mayor dificultad del dataset VisDrone frente a COCO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10x (detector de una sola etapa, CNN tipo YOLO de Ultralytics) |
| Parametros totales | 31.817.666 (31,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision por computador, sin contexto de texto) |
| Tipos de cuantizacion | no disponible explicitamente; admite exportacion a ONNX, TensorRT y formatos de Ultralytics |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | agpl-3.0 |
| Formato de pesos | PyTorch (.pt), safetensors; repo de 0,2 GB |
| Resolucion de entrada | 1280 px (segun benchmark del autor) |
| FLOPs | 171,8 GFLOPs |
| Dataset de entrenamiento | Voxel51/VisDrone2019-DET |
| Modelo base | Ultralytics/YOLOv10 |

## Arquitectura y entrenamiento

YOLOv10 es un detector de objetos de una sola etapa basado en redes convolucionales de Ultralytics que introduce, respecto a YOLOv8, un diseno con asignacion de etiquetas consistente en doble sentido y una prediccion "NMS-free" (sin supresion no maxima en inferencia). La variante `x` es la de mayor tamano de la familia original, con 31,8 millones de parametros y 171,8 GFLOPs segun la model card. Este repositorio concreto reutiliza esos pesos y los ajusta sobre VisDrone.

El ajuste se realizo durante 300 epocas sobre el split de entrenamiento de VisDrone2019-DET (10 categorias: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus y motor). El autor advierte de que el entrenamiento se hizo con su propio toolkit (VisDrone Dataset Python Toolkit) y no con la receta DetectionBench usada en su "model zoo", por lo que los resultados no son directamente comparables con las filas de ese zoo. No se documentan hiperparametros adicionales (learning rate, augmentation, batch size) ni el uso de tecnicas como DPO/RLHF (no aplican en este dominio).

## Capacidades

- Deteccion de objetos en imagenes aereas (drones) con 10 clases especificas de VisDrone: peatones, personas, bicicletas, coches, furgonetas, camiones, triciclos, triciclos con toldo, autobuses y motos.
- Inferencia de una sola etapa con post-procesamiento integrado (modelo NMS-free de YOLOv10).
- Integracion directa con la libreria Ultralytics (`YOLO().predict(...)`), incluyendo obtencion de bounding boxes, confianza y clases.
- Segmentacion y otras tareas no disponibles: el pipeline declarado es `object-detection`.
- Sin soporte de texto, tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking ni funcionalidades multimodales adicionales.

## Casos de uso

- Inhibicion de perdida y monitorizacion de trafico en drones: el modelo detecta coches, autobuses, furgonetas y motos en tomas aereas, permitiendo conteo y estimacion de densidad de trafico a partir de 1280 px de resolucion.
- Vigilancia de aglomeraciones y seguridad en eventos: al estar entrenado sobre clases `pedestrian` y `people` de VisDrone, es util para alertar sobre concentraciones de personas en espacios abiertos.
- Gestion de trafico urbano desde camaras elevadas: la deteccion de `car`, `bus`, `truck` y `van` permite estadisticas de ocupacion por carril si se integra con un tracker tipo ByteTrack.
- Analisis de patrullas y dispositivos de movilidad ligera: las clases `bicycle`, `motor`, `tricycle` y `awning-tricycle` lo hacen apto para estudios de movilidad ciclista o deterioro en zonas urbanas.
- Prototipado rapido de sistemas de vision aerea: al cargarse con `hf_hub_download` y `ultralytics.YOLO`, se puede integrar en pocas lineas en un pipeline de inferencia sobre videos de drones.
- Investigacion academica sobre deteccion aerea de pequenos objetos: su comparativa por clase (por ejemplo, `car` con mAP@50=76,21 frente a `people` con 19,79) sirve de linea base para estudiar la dificultad de las clases pequenas en VisDrone.
- Generacion de datos etiquetados asistida: el modelo puede utilizarse para pre-anotar imagenes aereas y acelerar el etiquetado manual en nuevos datasets de dominio.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de VisDrone-DET (no verificados por Hugging Face):

| Metrica | Valor | Conjunto |
|---|---|---|
| mAP@50 | 37,24 | VisDrone-DET, test split |
| mAP@50-95 | 21,81 | VisDrone-DET, test split |
| Precision | 52,59 | VisDrone-DET, test split |
| Recall | 39,84 | VisDrone-DET, test split |
| Parametros | 31,8 M | – |
| FLOPs | 171,8 B | – |

Resultados por clase (mismo split):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pedestrian | 33,68 | 13,78 |
| people | 19,79 | 6,89 |
| bicycle | 13,91 | 5,85 |
| car | 76,21 | 49,11 |
| van | 40,44 | 27,48 |
| truck | 47,50 | 31,52 |
| tricycle | 25,59 | 14,18 |
| awning-tricycle | 20,35 | 12,22 |
| bus | 58,47 | 42,16 |
| motor | 36,41 | 14,93 |

Nota del autor: estas cifras se obtuvieron con el VisDrone Dataset Python Toolkit y no con la receta DetectionBench del "zoo", por lo que no son directamente comparables con la tabla de referencia incluida en la model card (donde los modelos YOLO26m, YOLO11m, YOLOv9m y YOLOv10m rondan mAP@50 de 46-49 sobre el mismo dataset pero con otra receta).

## Requisitos de hardware

- Inferencia en FP32/FP16: alrededor de 0,2 GB de pesos, por lo que cabe comodamente en cualquier GPU consumer con >= 4-6 GB de VRAM en resolucion 1280 px, segun el lote y las optimizaciones aplicadas.
- GPU recomendadas: RTX 4070 SUPER o superior segun la medicion del autor (que reporta latencias de ~6 ms para modelos YOLO medianos en TensorRT bf16, batch 1, red solo, 1280 px); para el tamano `x` se esperan latencias proporcionalmente mayores. Modelos como A100, H100 o L4 son adecuados para despliegue en servidor a gran escala.
- Cabe en GPUs consumer de gama media como RTX 3060/4060 (8 GB) para inferencia; para entrenamiento completo a 300 epocas sobre VisDrone se recomienda al menos 16-24 GB de VRAM.
- Opciones de despliegue: Ultralytics (Python, via `YOLO(...)`), exportacion a ONNX, TensorRT y TFLite; integracion con `huggingface_hub`. No es compatible con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles para esta variante concreta; la model card reporta la latencia de los modelos del zoo (por ejemplo, YOLO11m con 6,14 ms y YOLOv10m sin medir), pero no de este checkpoint `x`.

## Comparativa con modelos similares

Comparacion con las variantes YOLO del mismo zoo (receta DetectionBench, test split), recordando que este checkpoint usa una receta distinta y no es directamente comparable:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLOv10x VisDrone (esta ficha) | 37,24 | 21,81 | 52,59 | 39,84 | no disponible |
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,30 | 6,14 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,40 | 7,75 |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 | no disponible |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 | 6,49 |
| YOLOv10s | 44,51 | 26,28 | 55,97 | 45,61 | no disponible |
| YOLOv10n | 39,80 | 23,08 | 51,22 | 41,50 | no disponible |

Aunque el modelo `x` es el de mayor capacidad de la familia YOLOv10 en numero de parametros, sus resultados declarados con la receta del toolkit son inferiores a las variantes medianas del zoo con DetectionBench, lo que subraya la importancia de la receta de entrenamiento y del proceso de evaluacion. No hay datos disponibles de otros modelos comparables de terceros sobre VisDrone en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso comercial o distribucion debe cumplir con las obligaciones copyleft de AGPL, incluida la publicacion del codigo fuente modificado si se ofrece como servicio en red.
- El dataset original VisDrone se distribuye bajo CC BY-NC-SA 3.0 (uso no comercial solo para investigacion); el autor advierte de que esta restriccion afecta a cualquier modelo entrenado sobre VisDrone, no solo a las imagenes.
- Rendimiento reducido en condiciones documentadas por el autor: aglomeraciones extremadamente densas, oclusiones severas, motion blur fuerte, objetos muy pequenos (pocos pixeles) e imagenes nocturnas o con poca luz.
- Riesgo de falsos negativos en clases pequenas: el recall global (39,84) y los mAP@50 de clases como `bicycle` (13,91) y `people` (19,79) son bajos, por lo que no se recomienda usar el modelo como unica fuente en aplicaciones de seguridad.
- Sesgo de dominio: solo se ha entrenado en escenas aereas de VisDrone; su rendimiento en imagenes terrestres, satelitales de otra resolucion o con otras camaras puede degradarse sustancialmente.
- No hay datos sobre calibracion, sesgos sociodemograficos ni comportamiento en clases fuera de las 10 de VisDrone.
- Resultados de benchmark declarados por el autor y no verificados (`verified: false` en el model-index), obtenidos con un toolkit diferente al del zoo; conviene re-evaluarlos en el pipeline propio antes de tomar decisiones de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-yolov10x
- VisDrone Dataset Python Toolkit (repositorio del autor): https://github.com/dronefreak/VisDrone-dataset-python-toolkit
- Dataset VisDrone2019-DET en Hugging Face: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Modelo base YOLOv10: https://huggingface.co/Ultralytics/YOLOv10
- Paper de VisDrone (Zhu et al., IJCV 2021): https://arxiv.org/abs/2109.07074 (referencia bibliografica del autor)
