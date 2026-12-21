# dronefreak/uavdt-rfdetr-medium

## Resumen

`dronefreak/uavdt-rfdetr-medium` es un modelo de deteccion de objetos basado en RF-DETR Medium (arquitectura DETR de Roboflow) afinado sobre el conjunto de datos UAVDT, orientado a la deteccion de vehiculos en imagenes aereas captadas por drones. Lo publica el usuario `dronefreak` dentro de su proyecto DetectionBench, una receta comun de entrenamiento y evaluacion que aplica a varias familias de detectores (RF-DETR, YOLO) para compararlas bajo las mismas condiciones.

El modelo resuelve el problema de deteccion de objetos pequenos en escenarios de trafico aereo no tripulado, un regimen especialmente dificil: la caja mediana ocupa solo el 0,14 % del area de la imagen y existe un fuerte desequilibrio de clases (`car` concentra el 94,6 % de las anotaciones frente al 3,1 % de `truck` y el 2,3 % de `bus`). Con 33,7 millones de parametros y un checkpoint de 0,4 GB, es un detector de tamano medio pensado para investigacion y experimentacion, no para produccion directa.

Su relevancia radica en que ofrece una referencia reproducible y comparable frente a multiples variantes de YOLO (v8, v9, v10, v11, v26) evaluadas con el mismo protocolo en el split de test de UAVDT, lo que permite analizar el comportamiento de las arquitecturas DETR frente a las basadas en anclas en regimen de objetos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Medium (transformer DETR, Roboflow) |
| Parametros totales | 33,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en el repo; checkpoint `checkpoint_best_total.pth` para inferencia con `rfdetr` |
| Tarea | Deteccion de objetos (`object-detection`) |
| Libreria | `rfdetr` |
| Modelo base | Roboflow/rf-detr-medium |
| Dataset de ajuste | dronefreak/UAVDT |
| Resolucion de entrada | 640 px |
| FLOPs | no disponible |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

RF-DETR Medium es un detector basado en transformer con arquitectura DETR (DETection TRansformer), que formula la deteccion como un problema de prediccion de conjuntos mediante attention y eliminacion de la necesidad de anchors y NMS. El modelo base procede de Roboflow y ha sido afinado por `dronefreak` sobre UAVDT siguiendo la receta de DetectionBench.

El ajuste se realizo durante 20 epocas (detenido en la epoca 0 con paciencia 5), con batch de 12, resolucion de 640 px, optimizador AdamW con tasa de aprendizaje 5e-05 y semilla 42. El conjunto de datos UAVDT contiene aproximadamente 40,7 mil imagenes etiquetadas extraidas de 50 secuencias de video; las 50 secuencias solo de tracking sin etiquetas de deteccion quedaron excluidas. El split de validacion se separo por secuencia (no por fotograma) para evitar fuga de informacion, aunque la diversidad efectiva es mucho menor de lo que sugiere el numero de imagenes debido a la correlacion entre fotogramas consecutivos. La densidad de instancias por imagen varia entre splits: 15,7 en entrenamiento, 28,0 en validacion y 22,7 en test.

## Capacidades

- Deteccion de objetos en imagenes aereas captadas desde drones (UAV).
- Deteccion especifica de vehiculos en tres clases: `car`, `truck` y `bus`.
- Deteccion de objetos muy pequenos (caja mediana de 0,14 % del area de imagen).
- Inferencia sobre imagenes individuales mediante `model.predict("image.jpg", threshold=0.25)`.
- Integracion en pipelines de vision por computador basados en PyTorch y la libreria `rfdetr`.
- Evaluacion con metricas estandar de deteccion: mAP@50, mAP@50-95, precision y recall.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues por ser un modelo puramente de vision.

## Casos de uso

- Monitorizacion de trafico aereo con drones: el modelo puede procesar fotogramas captados por un UAV para localizar vehiculos en carretera, aprovechando su entrenamiento especifico sobre secuencias de video aereas de UAVDT.
- Investigacion comparativa de detectores: sirve como referencia DETR en estudios que comparen arquitecturas sobre UAVDT, ya que el autor publica resultados de mas de 25 configuraciones YOLO bajo el mismo protocolo.
- Analisis de objetos pequenos en imagenes aereas: util en experimentos sobre deteccion de vehiculos a gran altitud donde la caja mediana apenas ocupa el 0,14 % de la imagen.
- Prototipado de sistemas de vigilancia de carreteras: permite validar rapidamente un pipeline de deteccion de vehiculos con `rfdetr` antes de invertir en un detector de produccion.
- Generacion de lineas base (baselines) en articulos academicos: las metricas publicadas (mAP@50 de 33,28 y mAP@50-95 de 20,54) permiten comparar nuevos metodos frente a un detector DETR afinado con receta reproducible.
- Experimentacion con DetectionBench: el modelo se integra en el framework del autor para reproducir el entrenamiento y la evaluacion con la misma configuracion (20 epocas, batch 12, 640 px, AdamW, lr 5e-05, semilla 42).
- Deteccion de vehiculos en conjuntos derivados de video: aprovecha la naturaleza de UAVDT (fotogramas de 50 secuencias) para tareas de seguimiento o conteo aproximado sobre clips aereos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT a 640 px (Supervision mAP; precision y recall al umbral de confianza que maximiza F1 con IoU 0,5):

| Metrica | Valor |
|---|---|
| mAP@50 | 33,28 |
| mAP@50-95 | 20,54 |
| Precision | 73,03 |
| Recall | 70,03 |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| car | 74,75 | 43,64 |
| truck | 6,73 | 4,51 |
| bus | 18,37 | 13,46 |

Comparativa dentro del zoo UAVDT del autor (mismo protocolo de evaluacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 |
| YOLO11x | 31,05 | 18,31 | 37,4 | 36,38 |
| YOLO11m | 30,47 | 17,71 | 37,7 | 37,01 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,7 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 |
| YOLOv10l | 29,16 | 16,54 | 36,9 | 35,6 |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 |
| YOLO11s | 29,1 | 17,16 | 34,32 | 37,31 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 |
| YOLO11n | 28,56 | 16,3 | 38,04 | 32,26 |
| YOLOv9e | 28,1 | 16,6 | 35,51 | 32,54 |
| YOLOv8n | 27,8 | 15,34 | 35,42 | 33,61 |
| YOLOv10n | 27,17 | 15,16 | 33,3 | 31,21 |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El checkpoint pesa 0,4 GB y el modelo tiene 33,7 M de parametros, lo que sugiere requisitos moderados, pero no se han publicado mediciones concretas de VRAM.
- GPU recomendadas: no disponible. No se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la documentacion.
- Encaje en GPU de consumo: no confirmado por el autor; por tamano de checkpoint (0,4 GB) es plausible que quepa en GPU de consumo, pero no hay dato verificado.
- Opciones de despliegue: inferencia mediante la libreria `rfdetr` en PyTorch, cargando el checkpoint `checkpoint_best_total.pth` con `hf_hub_download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos de lenguaje, no aplicables a un detector).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (UAVDT) | mAP@50-95 (UAVDT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RF-DETR Medium (este modelo) | 33,7 M | 33,28 | 20,54 | Apache 2.0 | Hugging Face (`dronefreak/uavdt-rfdetr-medium`) |
| YOLO26m | no disponible | 33,43 | 19,56 | no disponible | Zoo UAVDT del autor |
| RF-DETR Nano | no disponible | 32,78 | 20,31 | Apache 2.0 (modelo base) | Zoo UAVDT del autor |
| RF-DETR Small | no disponible | 32,62 | 20,21 | Apache 2.0 (modelo base) | Zoo UAVDT del autor |
| YOLO26s | no disponible | 32,98 | 19,61 | no disponible | Zoo UAVDT del autor |

RF-DETR Medium lidera en mAP@50-95 (20,54) frente a todas las variantes YOLO del zoo, y solo YOLO26m le supera ligeramente en mAP@50 (33,43 frente a 33,28). En precision y recall, las variantes RF-DETR muestran valores muy superiores (73,03 / 70,03) a las YOLO (en torno a 38-44), aunque el autor advierte que cada framework usa su propia convencion de mejor-F1 para precision y recall, por lo que la comparacion directa de esas dos metricas entre familias debe tomarse con cautela.

## Limitaciones y advertencias

- Fuerte desequilibrio de clases: `car` concentra el 94,6 % de las cajas anotadas, mientras que `truck` (3,1 %) y `bus` (2,3 %) son raras; el rendimiento en clases minoritarias es muy bajo (mAP@50 de 6,73 en `truck` y 18,37 en `bus`) y se mide sobre pocos ejemplos.
- Regimen de objetos muy pequenos: la caja mediana cubre solo el 0,14 % del area de la imagen (media 0,26 %), lo que produce valores absolutos de mAP bajos en todas las arquitecturas. El autor indica explicitamente que los numeros deben leerse como comparacion relativa entre modelos, no como un detector de calidad de produccion.
- Fotogramas derivados de video altamente correlacionados: las ~40,7 mil imagenes etiquetadas provienen de 50 secuencias de video, por lo que fotogramas consecutivos son casi duplicados; la diversidad efectiva es mucho menor de lo que sugiere el conteo de imagenes.
- Densidad distinta por split: 15,7 instancias por imagen en entrenamiento, 28,0 en validacion y 22,7 en test, porque los splits contienen secuencias distintas; las metricas de validacion no predicen directamente las de test.
- Datos solo para investigacion: UAVDT se distribuye "for research purpose only" sin permiso de redistribucion, por lo que el dataset no se replica en Hugging Face; debe obtenerse de la fuente oficial y revisarse sus terminos antes de cualquier uso mas alla de investigacion.
- Licencia del modelo Apache 2.0, pero el uso del dataset subyacente esta restringido a investigacion, lo que condiciona el uso comercial del modelo afinado.
- Metricas no verificadas: el model-index declara `verified: false` para todas las metricas.
- Riesgo de alucinacion: no aplica en el sentido habitual de modelos generativos, pero si existe riesgo de falsos positivos y falsos negativos en deteccion, especialmente en clases minoritarias y objetos muy pequenos.
- No se proporcionan datos de sesgos, latencia, throughput ni requisitos de hardware verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-rfdetr-medium
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base RF-DETR Medium: https://huggingface.co/Roboflow/rf-detr-medium
- Paper UAVDT (Du et al., ECCV 2018): https://arxiv.org/abs/2511.09554 (referencia arxiv:2511.09554 en los tags)
- Referencia arxiv adicional en tags: https://arxiv.org/abs/2304.07193
- Demo en video: https://huggingface.co/dronefreak/uavdt-rfdetr-medium/resolve/main/assets/demo_banner.mp4
