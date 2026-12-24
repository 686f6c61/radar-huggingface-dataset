# hf-index-slots/detector-fine-tune-cells-r88b385f0

## Resumen

El modelo `detector-fine-tune-cells-r88b385f0` es un detector de objetos basado en la arquitectura D-FINE, afinado por el usuario `hf-index-slots` para la deteccion de celulas en imagenes de frotis sanguineo. Distingue cinco clases: globulos rojos (`red_cell`), globulos rojos infectados (`infected_cell`), globulos rojos falciformes (`sickle_cell`), globulos blancos (`white_cell`) y plaquetas (`platelet`). Se publica bajo licencia Apache 2.0 en formato safetensors y es compatible con la libreria `transformers` mediante `AutoModelForObjectDetection`.

Con aproximadamente 3,15 millones de parametros, es un modelo muy compacto orientado a inferencia de alta resolucion: el procesador de imagen preserva el campo completo de 1920x1440 pixeles sin tiling ni aumentacion en tiempo de test. La cabeza de deteccion utiliza 300 consultas (queries), un diseno propio de los detectores tipo DETR, lo que permite detectar hasta 300 objetos por imagen en una sola pasada.

Su relevancia practica reside en el equilibrio entre tamano minimo, resolucion nativa alta y precision declarada en objetos pequenos (AP-small): el autor reporta un AP ponderado de 0,8412 sobre un conjunto de validacion de 200 campos. Es un candidato directo para despliegues en GPU modestas o incluso entornos de laboratorio con hardware consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (detector transformer de consultas, tipo DETR fine-tuning) |
| Parametros totales | 3.159.741 (metadatos del Hub); el model card indica 3.144.953 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); resolucion de imagen 1920x1440 sin tiling |
| Tipos de cuantizacion | no disponible (entrenado/inferido en fp32 segun el model card) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | object-detection |
| Numero de consultas (queries) | 300 |
| Clases | red_cell, infected_cell, sickle_cell, white_cell, platelet |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

D-FINE es un detector de objetos de la familia DETR que emplea una cabeza de consultas (300 en este caso) para predecir cajas y etiquetas en una sola pasada, sin necesidad de post-procesado no maximo (NMS). El modelo esta construido sobre `transformers` con `AutoModelForObjectDetection` y un `AutoImageProcessor` que mantiene la resolucion original de 1920x1440 sin recorte ni teselado.

El model card no detalla la composicion del dataset de entrenamiento, el numero de imagenes, las epocas ni las tecnicas de regularizacion. Tampoco menciona el uso de RLHF o DPO (no aplica). La unica informacion de validacion es un conjunto de 200 campos de frotis sanguineo con metricas AP-small de pycocotools, lo que sugiere un entrenamiento supervisado con anotaciones densas de celulas y objetos muy pequenos.

## Capacidades

- Deteccion de objetos en imagenes de microscopia de frotis sanguineo a resolucion 1920x1440 sin tiling.
- Clasificacion en cinco clases: globulos rojos, infectados, falciformes, globulos blancos y plaquetas.
- Deteccion de objetos pequenos (area <= 1024 px²) con 300 consultas.
- Inferencia en un solo paso (batch 1 en fp32) compatible con el pipeline de `transformers`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.
- No incluye generacion de texto, vision-lenguaje, audio ni modo de pensamiento.

## Casos de uso

- **Analisis de frotis sanguineo en laboratorios de investigacion**: el modelo detecta y cuenta globulos rojos, blancos y plaquetas por campo, permitiendo automatizar el recuento celular en imagenes de microscopio de 1920x1440 sin recortes ni teselado.
- **Deteccion de malaria o infecciones parasitarias**: la clase `infected_cell` permite identificar globulos rojos infectados y calcular la proporcion respecto al total de globulos rojos, util como cribado preliminar en estudios epidemiologicos.
- **Cribado de anemia falciforme**: la clase `sickle_cell` permite cuantificar globulos rojos falciformes en un frotis, lo que ayuda a priorizar muestras para revision manual.
- **Pipeline de control de calidad en microscopios automatizados**: al ser un modelo de 3,15 millones de parametros, puede ejecutarse en la propia estacion de adquisicion de imagen y filtrar campos mal enfocados o sin celulas antes de enviarlos a un sistema de archivo.
- **Herramienta docente de citologia**: integrado en una aplicacion web o de escritorio, el modelo localiza y etiqueta cada celula sobre la imagen, sirviendo como material interactivo para estudiantes de hematologia.
- **Preetiquetado semiautomatico para anotadores**: dado su AP ponderado de 0,84 en objetos pequenos, las detecciones pueden servir como propuestas iniciales para revisores humanos, reduciendo el tiempo de anotacion en nuevas cohortes de imagenes.
- **Integracion en sistemas de informacion de laboratorio (LIS)**: via el pipeline de object-detection de `transformers`, las detecciones se pueden exportar como JSON con coordenadas y clases para alimentar bases de datos clinicas o de investigacion.

## Benchmarks y rendimiento

Segun el model card, sobre un conjunto de validacion de 200 campos con pycocotools AP-small ([0,50:0,95], area <= 1024 px², maxDets=300):

| Clase | AP-small |
|---|---|
| red_cell | 0.9213 |
| infected_cell | 0.8857 |
| sickle_cell | 0.8239 |
| white_cell | 0.8217 |
| platelet | 0.5580 |
| Media ponderada por numero de objetos | 0.8412 |
| Media ponderada con umbral 0.5 del procesador | 0.8284 |

Rendimiento medido en una A10G con batch 1 y forward en fp32 a 1920x1440: aproximadamente 28,8 pasadas por segundo (mediana de ejecuciones repetidas). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, COCO completo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 3,15 millones de parametros en fp32 (unos 12,6 MB de pesos), el cuello de botella es la activacion a 1920x1440; con batch 1 cabe comodamente en cualquier GPU con 4 GB o mas. Ejecucion en CPU es viable aunque mas lenta.
- GPU recomendadas: A10G (28,8 forwards/s segun el autor), H100, A100, L4 o RTX 4090 para mayor throughput. En consumer GPU cabe en RTX 3060, RTX 4060, RTX 4090 y similares con 6-8 GB o mas.
- Opciones de despliegue: `transformers` con `AutoModelForObjectDetection` (probado por el autor), servidores de inferencia compatibles con el pipeline de object-detection (por ejemplo, TGI o endpoints compatibles con el modelo), y exportacion a ONNX o TensorRT no documentada en el model card.
- Latencia y throughput: aproximadamente 28,8 forwards/s en A10G, batch 1, fp32, 1920x1440. No se han publicado datos de cuantizacion (int8/fp16).

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni especificaciones de modelos comparables en la informacion disponible. Como referencia estructural, cualquier DETR o D-FINE afinado para deteccion celular es comparable, pero no se dispone de metricas de terceros para establecer una tabla fiable.

| Modelo | Parametros | Licencia | Resolucion | Estado |
|---|---|---|---|---|
| detector-fine-tune-cells-r88b385f0 | 3.159.741 | Apache 2.0 | 1920x1440 sin tiling | Datos proporcionados por el autor |
| Otros D-FINE para citologia | no disponible | no disponible | no disponible | no disponible |
| Detectores DETR genericos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La clase `platelet` tiene un AP notablemente mas bajo (0.5580) que el resto, por lo que su uso en conteo clinico de plaquetas debe validarse con muestras locales antes de produccion.
- La validacion se limita a 200 campos y no se documentan sesgos de dominio: el rendimiento puede degradarse con tinciones, microscopios o preparaciones distintas a las del conjunto de entrenamiento.
- Riesgo de falsos negativos en objetos muy pequenos y solapados; el AP-small mide objetos <= 1024 px², pero no se informa del comportamiento en objetos mas grandes ni de detecciones a resoluciones distintas de 1920x1440.
- La diferencia entre los parametros del Hub (3.159.741) y los del model card (3.144.953) sugiere que conviene verificar la version exacta de los pesos antes de congelar un despliegue.
- Modelo de vision sin capacidades de texto: no puede explicar, justificar ni contextualizar sus detecciones.
- Licencia Apache 2.0 permite uso comercial con atribucion, sin restricciones adicionales de campo de uso; no obstante, su aplicacion en diagnostico clinico requiere validacion regulatoria independiente.
- El model card no especifica cuantizaciones soportadas ni requisitos minimos oficiales; las estimaciones de hardware de esta ficha son orientativas.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/detector-fine-tune-cells-r88b385f0
- No se han encontrado enlaces adicionales (paper, repositorio, demo) en la informacion disponible.
