# EdgeFirst/yolov8-det

## Resumen

EdgeFirst/yolov8-det es el modelo de deteccion de objetos de la familia YOLOv8 publicado por EdgeFirst dentro de su Model Zoo orientado a inteligencia artificial en el borde (edge AI). Se distribuye en variantes Nano, Small, Medium, Large y XLarge con 3,2 M, 11,2 M, 25,9 M, 43,7 M y 68,2 M de parametros respectivamente, entrenadas sobre COCO 2017 (80 clases) y exportadas a formatos de despliegue como ONNX y TFLite INT8, ademas de artefactos compilados para NPU de NXP, Hailo y Jetson.

El valor principal del repositorio no es un nuevo entrenamiento, sino la validacion reproducible en hardware real: cada cifra de precision va acompanada de una sesion de validacion en EdgeFirst Studio (por ejemplo v-1926 para Nano), ejecutada con el EdgeFirst Profiler sobre el dispositivo, lo que permite comparar la precision del modelo en FP32 contra la de los artefactos cuantizados o compilados en la misma plataforma.

Es relevante ahora porque cubre el tramo de despliegue que suele quedar sin datos publicados: la precision efectiva tras cuantizacion INT8 y compilacion para NPU. El repositorio ocupa 2,7 GB e incluye multiples variantes y formatos, y su licencia AGPL-3.0 condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8, red convolutional con cabeza de deteccion anchor-free DFL (distribution focal loss) |
| Parametros totales | 3,2 M (Nano), 11,2 M (Small), 25,9 M (Medium), 43,7 M (Large), 68,2 M (XLarge) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32 (referencia ONNX) e INT8 (TFLite); artefactos compilados HEF para Hailo y formatos para NPU de NXP y Jetson |
| Idiomas soportados | no disponible (modelo de vision; las clases de COCO son etiquetas en ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite (INT8), artefactos compilados para NPU (HEF y equivalentes); safetensors no disponible |

## Arquitectura y entrenamiento

YOLOv8 es una red convolutional de una sola etapa con cabeza de deteccion anchor-free basada en DFL, que predice directamente las cajas sin anclas predefinidas. El repositorio cubre cinco escalas con distintos costes computacionales: desde 8,9 GFLOPs en Nano hasta 258,5 GFLOPs en XLarge. La model card indica que existen tambien variantes de deteccion y de segmentacion de instancias, aunque el pipeline declarado es object-detection.

No hay reentrenamiento: los pesos son los oficiales de Ultralytics, byte a byte. El trabajo de EdgeFirst consiste en exportar y validar el camino de despliegue: grafo ONNX de entrada fija con letterbox cuadrado, evaluacion con pycocotools sobre COCO val2017 (5.000 imagenes) y convencion estandar AP@[maxDets=100]. Esto explica la diferencia de aproximadamente 1 punto porcentual frente a las cifras publicadas por Ultralytics, atribuible a la metodologia de evaluacion y a la decodificacion de despliegue, no a los pesos. La model card menciona ademas un experimento de entrenamiento de 2026 Q2 cuyos pesos se guardan bajo la etiqueta `2026Q2` del repositorio. No se detallan en la informacion disponible datos como el numero de tokens o la composicion exacta del dataset, ni fases de RLHF o DPO, que no aplican a un detector.

## Capacidades

- Deteccion de objetos en 80 clases de COCO 2017, con cabeza anchor-free DFL.
- Variantes de segmentacion de instancias mencionadas en la model card junto a las de deteccion.
- Exportacion a ONNX y TFLite INT8, y compilacion para NPU de NXP, Hailo y Jetson.
- Validacion de pipeline completo en dispositivo con el EdgeFirst Profiler, con trazas Perfetto por etapa.
- Ejecucion en hardware embebido y aceleradores de bajo consumo.
- Soporte de tool calling, agentes, razonamiento o capacidades multilingues: no disponible (no es un modelo de lenguaje).

## Casos de uso

- Vigilancia perimetral en camaras IP: la variante Nano o Small cabe en un SoC con NPU y procesa el flujo de video localmente, evitando enviar imagen a la nube gracias a los 8,9 o 28,8 GFLOPs de coste por inferencia.
- Deteccion en vehiculos y robotics embarcada: Medium (25,9 M parametros, 79,3 GFLOPs) es un compromiso adecuado cuando se necesita 65,96 % de mAP@0.5 en una plataforma Jetson o NPU Hailo, y el repositorio ya incluye artefactos compilados para esos objetivos.
- Conteo y control de stock en retail: el modelo detecta las 80 clases de COCO, suficiente para personas, botellas, mobiliario u objetos comunes; la validacion INT8 permite estimar la perdida de precision antes de comprar el hardware.
- Automatizacion industrial con PLC y microcontroladores: las exportaciones TFLite INT8 reducen el modelo a enteros de 8 bits, lo que lo hace desplegable en controladores de bajo coste sin GPU.
- Sistemas de asistencia en carretera (ADAS de nivel bajo): deteccion de peatones, vehiculos y senales de trafico con latencia baja en un NPU integrado, usando las variantes Small o Medium segun presupuesto de calculo.
- Monitoreo de instalaciones con infraestructura existente: la evaluacion reproducible por sesiones v-XXXX permite auditar la precision real en el hardware ya desplegado antes de un despliegue masivo.
- Base para fine-tuning propio: la linea de entrenamiento de EdgeFirst Studio (proyecto p-694) permite partir de estos pesos y adaptarlos a clases especificas.

## Benchmarks y rendimiento

Resultados declarados por el autor de la model card, evaluados sobre COCO val2017 (5.000 imagenes) con artefactos ONNX FP32 y pycocotools. Ninguno esta marcado como `verified` en el model-index.

| Tamano | Parametros | GFLOPs | mAP@0.5 | mAP@0.5-0.95 | mAP@0.75 |
|---|---|---|---|---|---|
| Nano | 3,2 M | 8,9 | 51,64 % | 36,73 % | 39,91 % |
| Small | 11,2 M | 28,8 | 60,64 % | 44,23 % | 47,88 % |
| Medium | 25,9 M | 79,3 | 65,96 % | 49,46 % | 53,88 % |
| Large | 43,7 M | 165,7 | no disponible | no disponible | no disponible |
| XLarge | 68,2 M | 258,5 | no disponible | no disponible | no disponible |

Reconciliacion de la cifra de Nano (mAP@0.5:0.95 sobre COCO val2017, FP32) segun la propia model card:

| Fuente | mAP@0.5:0.95 | Que mide |
|---|---|---|
| EdgeFirst (este zoo) | 36,73 % | Ruta de despliegue fija: ONNX de entrada fija y pycocotools |
| Proxy del validador de Ultralytics | 36,71 % | Reimplementacion portable del validador de Ultralytics |
| Ultralytics (oficial) | 37,3 % | Cifra COCO publicada por Ultralytics |

La diferencia de aproximadamente 1 pp se descompone en 0,6-0,7 pp por metodologia (letterbox cuadrado, tratamiento de regiones crowd y maxDets) y 0,5-0,9 pp por decodificacion de despliegue. La model card no publica cifras de precision para las variantes Large y XLarge, ni resultados de latencia o throughput en este documento.

## Requisitos de hardware

- VRAM estimada: al tratarse de modelos pequenos, Nano y Small se ejecutan en memoria compartida de SoC; en GPU dedicada, un presupuesto inferior a 1 GB es suficiente en FP32 para Nano, que pesa unos 13 MB en pesos. La informacion disponible no ofrece cifras medidas de VRAM.
- GPU recomendadas: cualquier GPU NVIDIA con tensor cores o capacidad equivalente; las tarjetas H100 o RTX 4090 exceden ampliamente las necesidades del modelo, cuyo uso previsto es NPU y aceleradores embebidos.
- Consumer GPU: si, cualquier GPU consumer moderna puede ejecutar el modelo con holgura; Nano y Small funcionan incluso en CPU y en GPU integradas.
- Plataformas de destino: NPU de NXP, aceleradores Hailo (formato HEF) y Nvidia Jetson, segun las etiquetas del repositorio.
- Opciones de despliegue: Onnx Runtime, TFLite/EdgeFirst profiler, herramientas de compilacion Hailo y NXP, y el entorno EdgeFirst Studio para validacion.
- Latencia y throughput: no disponible en la informacion proporcionada; cada sesion de validacion enlazada incluye una traza Perfetto por etapa y la descripcion del hardware, pero los valores no se muestran en este documento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Precision COCO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EdgeFirst/yolov8-det (Nano) | 3,2 M | Entrada fija (letterbox cuadrado) | 36,73 % mAP@0.5:0.95 (FP32 ONNX) | AGPL-3.0 | Hugging Face, formatos ONNX/TFLite/HEF |
| YOLOv8 oficial de Ultralytics (Nano) | 3,2 M | Inferencia rectangular | 37,3 % mAP@0.5:0.95 | AGPL-3.0 | Ultralytics, pesos PyTorch |
| Modelos del EdgeFirst Model Zoo (otras tareas) | no disponible | no disponible | no disponible | AGPL-3.0 | Hugging Face Spaces de EdgeFirst |
| Alternativas YOLO fuera de la informacion disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa es con el propio YOLOv8 de Ultralytics, del que este repositorio toma los pesos sin cambios; la diferencia es el foco en exportacion INT8 y validacion por dispositivo. No se ofrecen en la informacion disponible datos de otros detectores comparables.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en servicios o productos distribuidos obliga a liberar el codigo fuente correspondiente o a negociar una licencia alternativa; conviene revisarlo antes de integrarlo en producto cerrado.
- Sesgos: los modelos entrenados sobre COCO heredan el desbalance de sus 80 clases y las limitaciones de deteccion de objetos pequenos u ocultos.
- Riesgo de falsos positivos y negativos: no es un modelo generativo, pero la cuantizacion INT8 puede reducir la precision; la model card marca con un aviso las sesiones que quedan mas de 10 puntos porcentuales por debajo de la referencia FP32.
- Large y XLarge no estan validadas en el zoo: sus cifras de precision figuran como no disponibles, por lo que no deberian usarse en produccion sin evaluacion propia.
- Las cifras del model-index estan marcadas como `verified: false`: son resultados declarados por el autor.
- Las diferencias de ~1 pp frente a las cifras oficiales de Ultralytics responden a metodologia de evaluacion, condicion que hay que tener en cuenta al comparar con terceros.
- No dispone de capacidades de lenguaje, razonamiento o tool calling; no debe usarse para tareas de texto.
- La evaluacion es sobre COCO val2017; el rendimiento en dominios especificos (industrial, aereo, nocturno) puede degradarse sin fine-tuning.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EdgeFirst/yolov8-det
- EdgeFirst Model Zoo (Space): https://huggingface.co/spaces/EdgeFirst/Models
- Blog de presentacion del Model Zoo: https://huggingface.co/blog/EdgeFirst/model-zoo-intro
- Dataset y proyecto en EdgeFirst Studio: https://edgefirst.studio/public/projects/p-694/home
- Experimento de entrenamiento: https://edgefirst.studio/public/p-694/exp-be3/trainings
- Experimento de entrenamiento 2026 Q2: https://edgefirst.studio/public/p-694/exp-842/trainings
- Sesion de validacion Nano (v-1926): https://edgefirst.studio/public/validation/v-1926/details?mode=charts
- Sesion de validacion Small (v-1927): https://edgefirst.studio/public/validation/v-1927/details?mode=charts
- Sesion de validacion Medium (v-192a): https://edgefirst.studio/public/validation/v-192a/details?mode=charts
- Encuestas de la comunidad EdgeFirst: https://github.com/orgs/EdgeFirstAI/discussions/categories/polls
