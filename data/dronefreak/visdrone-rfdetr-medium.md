# dronefreak/visdrone-rfdetr-medium

## Resumen

visdrone-rfdetr-medium es un modelo de deteccion de objetos entrenado mediante ajuste fino de RF-DETR Medium (Roboflow) sobre el conjunto de datos VisDrone-DET, orientado a imagenes aereas capturadas desde drones. Lo publica el usuario dronefreak dentro del proyecto DetectionBench, que agrupa una familia de modelos entrenados con la misma receta y evaluados de forma homogenea. El modelo resuelve la deteccion de objetos pequenos y densos en escenas aereas: peatones, vehiculos, bicicletas, motocicletas y otras clases tipicas de VisDrone.

Arquitectonicamente es un Detection Transformer (DETR) con backbone DINOv2, de 33,7 millones de parametros, que opera a una resolucion de 640 px y no requiere supresion de no-maximos (NMS) en inferencia. Su relevancia actual radica en que ofrece una alternativa basada en transformer a las familias YOLO en el nicho de deteccion aerea, con una latencia de 2,42 ms (413 FPS) medida en TensorRT bf16 sobre una RTX 4070 SUPER, y una precision del 70,62 % en el split de test, superior a la de los YOLO comparados en la misma receta.

El modelo se distribuye con licencia Apache 2.0, pero el conjunto de datos de origen (VisDrone) tiene licencia CC BY-NC-SA 3.0, lo que condiciona el uso comercial del modelo entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Detection Transformer con backbone DINOv2) |
| Parametros totales | 33,7 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, resolucion de entrada 640 px) |
| Tipos de cuantizacion | no disponible (se menciona ejecucion en TensorRT bf16 para la medicion de latencia) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache 2.0 (con restriccion derivada de la licencia CC BY-NC-SA 3.0 del dataset VisDrone) |
| Formato de pesos | PyTorch (.pth, checkpoint_best_total.pth) y safetensors en el repositorio; tamano del repo 0,4 GB |

## Arquitectura y entrenamiento

RF-DETR es un Detection Transformer que combina un backbone preentrenado DINOv2 con un decoder de tipo DETR. Al ser un detector basado en transformer con asignacion de consultas, no necesita NMS en la etapa de postprocesado, lo que simplifica el despliegue y reduce la latencia de extremo a extremo. El modelo base es Roboflow/rf-detr-medium y este checkpoint es un ajuste fino sobre VisDrone-DET.

El ajuste fino se realizo durante 100 epocas con parada temprana en la epoca 49, paciencia de 20, batch de 12, resolucion de 640 px, optimizador AdamW con learning rate 0,0001 y semilla 42. El conjunto de datos VisDrone-DET presenta un desequilibrio de clases severo: `car` (42,21 %) y `pedestrian` (23,12 %) concentran dos tercios de las cajas anotadas, mientras que `awning-tricycle` (0,95 %) y `tricycle` (1,40 %) son clases raras. La clase `others` no tiene ninguna instancia anotada en el conjunto de entrenamiento y su AP es siempre 0. Ademas, la densidad de objetos es extrema: unas 53 cajas anotadas por imagen de media, con cerca del 69 % de las cajas cubriendo menos del 0,1 % del area de la imagen.

## Capacidades

- Deteccion de objetos en imagenes aereas y capturas de dron a resolucion de 640 px.
- Deteccion de las clases de VisDrone: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus, motor y others.
- Deteccion de objetos pequenos y densos, con hasta decenas de instancias por imagen.
- Inferencia sin NMS, lo que reduce la latencia de postprocesado.
- No incluye capacidades de generacion de texto, razonamiento, codigo ni vision-lenguaje; es exclusivamente un detector de objetos.
- No soporta tool calling ni agentes; su integracion se realiza a traves de la API de Python de la libreria rfdetr.

## Casos de uso

- Vigilancia aerea con drones: el modelo puede procesar fotogramas de video a 640 px para detectar peatones y vehiculos en escenas urbanas o rurales, aprovechando su capacidad para objetos pequenos y su baja latencia (2,42 ms en TensorRT bf16).
- Analisis de trafico urbano: conteo de vehiculos (car, van, truck, bus) en imagenes aereas de camaras fijas o drones, usando la clase `car` con mAP@50 de 75,62 como principal indicador de fiabilidad.
- Seguridad y control de aglomeraciones: deteccion de `pedestrian` y `people` en eventos multitudinarios, aunque con recall limitado (46,76 % global) que obliga a umbrales de confianza bajos y revision humana.
- Monitorizacion de infraestructuras: inspeccion de aparcamientos, carreteras y zonas industriales mediante deteccion de vehiculos y motocicletas; la clase `truck` alcanza 50,00 de mAP@50.
- Investigacion en vision aerea: uso como referencia (baseline) para comparar recetas de ajuste fino sobre VisDrone dentro del zoo de DetectionBench.
- Sistemas de alerta en tiempo real embarcados: la ausencia de NMS y la latencia de 2,42 ms a bf16 permiten integrar el modelo en pipelines de video en streaming sobre GPUs de gama media.
- Procesamiento por lotes de datasets aereos: extraccion de cajas y etiquetas para tareas de anotacion asistida o analisis estadistico, con la salvedad de las clases raras y de `others`.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de VisDrone-DET a 640 px (mAP medido con Supervision; precision y recall al umbral de confianza que maximiza F1 con IoU 0,5; no verificados por terceros):

| Metrica | Valor |
|---|---|
| mAP@50 | 39,62 |
| mAP@50-95 | 21,99 |
| Precision | 70,62 |
| Recall | 46,76 |
| Parametros | 33,7 M |
| FLOPs | no disponible |
| Latencia | 2,42 ms (413 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red |

Comparativa con los modelos del mismo zoo (misma receta DetectionBench, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,30 | 6,14 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,40 | 7,75 |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 | – |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 | 6,49 |
| YOLO11s | 43,64 | 25,88 | 54,48 | 45,01 | 2,49 |
| YOLOv8s | 43,47 | 25,77 | 56,09 | 44,51 | 2,53 |
| YOLO11n | 39,52 | 23,00 | 51,49 | 41,02 | 1,30 |
| RF-DETR Medium (este modelo) | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 |
| RF-DETR Small | 39,13 | 21,68 | 64,38 | 49,47 | 2,36 |
| RF-DETR Nano | 37,92 | 20,88 | 69,02 | 46,21 | 2,31 |

Nota: la latencia de los YOLO se midio a 1280 px y sin incluir NMS; RF-DETR a 640 px y sin NMS. La precision de RF-DETR es la mas alta del zoo, pero su mAP@50-95 queda por debajo de los YOLO de tamano medio y de los YOLO `n`.

Resultados por clase de RF-DETR Medium:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pedestrian | 31,03 | 12,36 |
| people | 25,29 | 9,08 |
| bicycle | 18,60 | 7,41 |
| car | 75,62 | 46,26 |
| van | 42,95 | 26,97 |
| truck | 50,00 | 32,35 |
| tricycle | 27,39 | 13,83 |
| awning-tricycle | 23,19 | 13,06 |
| bus | 64,29 | 43,83 |
| motor | 37,89 | 14,70 |
| others | 0,00 | 0,00 |

## Requisitos de hardware

- Parametros: 33,7 M, lo que corresponde a unos 135 MB en FP32 y unos 67 MB en bf16/FP16 (estimacion a partir del numero de parametros; el repositorio ocupa 0,4 GB por incluir otros artefactos).
- VRAM estimada para inferencia: no disponible de forma explicita en la model card; con 33,7 M de parametros y resolucion 640 px cabe holgadamente en GPUs de consumo.
- GPU recomendadas: RTX 4070 SUPER es la GPU usada por el autor para medir 2,42 ms a bf16 con TensorRT. GPUs de gama media-alta (RTX 3060, RTX 4060, RTX 4070, RTX 4090) son adecuadas; A100/H100 no son necesarias para inferencia.
- Cabe en GPU de consumo: si, dado el tamano del modelo y la resolucion de 640 px.
- Opciones de despliegue: libreria rfdetr (PyTorch) mediante llama a `RFDETRMedium.predict`; exportacion a TensorRT bf16 (la configuracion usada para medir la latencia). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput: 2,42 ms por imagen (413 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red. La precision se midio en PyTorch, no sobre el motor bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | mAP@50 (VisDrone-DET) | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RF-DETR Medium (este modelo) | 33,7 M | 640 px | 39,62 | 21,99 | Apache 2.0 + CC BY-NC-SA 3.0 (dataset) | Hugging Face, libreria rfdetr |
| RF-DETR Small | no disponible | 640 px | 39,13 | 21,68 | Apache 2.0 + CC BY-NC-SA 3.0 (dataset) | Hugging Face |
| RF-DETR Nano | no disponible | 640 px | 37,92 | 20,88 | Apache 2.0 + CC BY-NC-SA 3.0 (dataset) | Hugging Face |
| YOLO11m | no disponible | 1280 px | 48,03 | 28,56 | segun framework (no especificada en la model card) | zoo DetectionBench |
| YOLO11n | no disponible | 1280 px | 39,52 | 23,00 | segun framework (no especificada en la model card) | zoo DetectionBench |

Frente a los RF-DETR de menor tamano, este modelo mejora ligeramente el mAP@50 (39,62 frente a 39,13 y 37,92). Frente a los YOLO de tamano medio (YOLO11m, YOLO26m), el mAP@50 es entre 8 y 9,5 puntos inferior y el mAP@50-95 tambien es menor, aunque la precision de RF-DETR Medium es 10 puntos superior. En cambio, a igualdad de latencia, RF-DETR Medium supera ligeramente a YOLO11n en mAP@50 con un numero de parametros mucho mayor.

## Limitaciones y advertencias

- Desequilibrio de clases severo: las clases `awning-tricycle`, `tricycle`, `bicycle` y `people` tienen recall bajo; la clase `others` tiene 0 instancias en entrenamiento y su AP es siempre 0 (no utilizable).
- Objetos extremadamente pequenos: cerca del 69 % de las cajas cubren menos del 0,1 % del area de la imagen; el rendimiento en objetos muy pequenos es limitado, con mAP@50-95 global de 21,99.
- Licencia del dataset: VisDrone se distribuye bajo CC BY-NC-SA 3.0 (uso no comercial, investigacion), y esta restriccion se extiende a los modelos entrenados con el. El uso comercial del modelo no esta garantizado por la licencia Apache 2.0 del repositorio.
- Precision medida en PyTorch, no en el motor TensorRT bf16: los numeros de rendimiento pueden variar en despliegue real.
- Metricas no verificadas: el model-index marca las metricas como `verified: false`; los resultados proceden del autor.
- No se han publicado datos de sesgos, tasa de alucinacion ni comportamiento fuera del dominio aereo de VisDrone; la deteccion en otras condiciones (interior, camaras convencionales) no esta garantizada.
- No dispone de componente de lenguaje ni de soporte multilingue; no es adecuado para tareas de VQA o descripcion de imagenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-rfdetr-medium
- Dataset VisDrone-DET: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base RF-DETR Medium: https://huggingface.co/Roboflow/rf-detr-medium
- Paper RF-DETR (ICLR 2026): https://arxiv.org/abs/2511.09554
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Paper VisDrone (arXiv 1804.07437): https://arxiv.org/abs/1804.07437
