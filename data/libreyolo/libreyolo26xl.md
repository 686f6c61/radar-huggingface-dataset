# LibreYOLO/LibreYOLO26xl

## Resumen

LibreYOLO26xl es un detector de objetos en tiempo real de la familia LibreYOLO26, publicada por el proyecto LibreYOLO. Es la variante «extra large» de la familia y está entrenada para detectar las 80 clases de COCO a una resolución de entrada de 640 x 640 píxeles. El modelo se distribuye como checkpoint afinado sobre `LibreYOLO/LibreYOLO26xl-obj365`, un preentrenamiento a gran escala sobre Objects365 v2.

Con 55,18 millones de parámetros y 173,8 GFLOPs, el modelo declara un Box mAP 50:95 de 57,71 en COCO val2017, lo que lo sitúa como la variante más precisa de la serie frente a las versiones n, s, m y l. Su relevancia actual radica en que ofrece pesos abiertos bajo licencia Apache 2.0 y una librería de inferencia propia (`libreyolo`), lo que facilita el despliegue sin depender de licencias restrictivas de terceros.

La ficha disponible no incluye información sobre idiomas, cuantizaciones ni detalles de entrenamiento posteriores al preentrenamiento, por lo que esos apartados se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Detector tipo YOLO con backbone HGNetv2 (según la model card, inicializado desde el checkpoint `dfine_x_obj365.pth` de D-FINE) |
| Parámetros totales | 55,18 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de 640 x 640 píxeles) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (tarea de detección de objetos; sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint `.pt` (PyTorch), cargado mediante la librería `libreyolo` |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de una sola etapa con backbone HGNetv2. Según la model card, el backbone parte del checkpoint de Objects365 de D-FINE (`dfine_x_obj365.pth`), que a su vez se inicializó desde pesos de ImageNet de PaddleClas. El detector completo se entrenó primero sobre Objects365 v2 (dando lugar a `LibreYOLO26xl-obj365`, con 40,6 mAP en Objects365) y después se afinó sobre COCO, que es la versión publicada en este repositorio.

No se detallan en la información disponible el número de tokens o imágenes de entrenamiento, la composición exacta de los datasets, ni si se emplearon técnicas de optimización posteriores como RLHF o DPO (no aplicables a un detector de objetos). Tampoco se describen innovaciones específicas como decodificación especulativa o atención lineal. El repo ocupa 0,2 GB y la librería de inferencia es `libreyolo` (versión 1.10.0 o superior).

## Capacidades

- Detección de objetos en imágenes con las 80 clases de COCO a resolución de entrada 640 x 640.
- Inferencia en tiempo real: 14,00 ms por imagen en una GPU T4 según los datos del autor.
- Afinamiento (fine-tuning) sobre datasets propios: el autor reporta 61,3 mAP en el benchmark RF100-VL, que evalúa la capacidad de aprendizaje con 100 datasets del mundo real.
- Variantes de la misma familia para otras tareas: segmentación (mask mAP), pose (keypoint mAP), detección orientada (rotated mAP), clasificación (top-1) y preentrenamiento Objects365.
- Integración mediante la librería `libreyolo` con una API de alto nivel (`LibreYOLO("LibreYOLO26xl.pt")`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo, visión generativa, audio ni modo «thinking».

## Casos de uso

- Detección de objetos en vídeo en tiempo real: con 14 ms por imagen en T4, el modelo puede procesar flujos de vídeo a decenas de FPS en una GPU de gama media, adecuado para vigilancia o análisis de tráfico.
- Control de calidad industrial: el modelo detecta las 80 clases de COCO y puede afinarse con imágenes propias para identificar defectos o piezas; el resultado de 61,3 mAP en RF100-VL indica buena transferencia a datasets pequeños.
- Sistemas de automatización de inventario o logística: detección de paquetes, vehículos o personas en cámaras fijas, aprovechando la inferencia rápida y la licencia Apache 2.0 para uso comercial.
- Análisis de imágenes aéreas o de satélite: la variante `-obb` de la familia (43,3 mAP rotado) cubre detección orientada, útil para vehículos y edificios en imágenes de dron.
- Aplicaciones de conteo y seguimiento: al ser un detector de una etapa, puede combinarse con trackers externos para contar peatones o vehículos en escenas con múltiples objetos.
- Prototipado rápido en visión por computador: la instalación vía `pip install -U libreyolo` y la API de dos líneas permiten integrar detección en notebooks o scripts de investigación sin infraestructura compleja.
- Preentrenamiento para tareas derivadas: el checkpoint `LibreYOLO26xl-obj365` sirve como base para afinar detectores en dominios específicos con menos datos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card:

| Modelo | Box mAP 50:95 (COCO val2017) | Params (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n | 41,8 | 3,38 | 8,7 | 1,80 |
| LibreYOLO26s | 50,7 | 9,18 | 27,5 | 3,78 |
| LibreYOLO26m | 52,4 | 12,37 | 38,7 | 4,70 |
| LibreYOLO26l | 56,0 | 31,39 | 95,1 | 8,54 |
| LibreYOLO26xl | 57,71 | 55,18 | 173,8 | 14,00 |

El valor de 57,71 mAP en COCO val2017 figura en el model-index con `verified: false`, es decir, no está verificado de forma independiente. El autor reporta además 61,3 mAP en RF100-VL (fine-tuning) y 40,6 mAP en Objects365 para la variante `LibreYOLO26xl-obj365`. No se han publicado en la información disponible otros benchmarks como MMLU, HumanEval o GSM8K, que no son aplicables a un modelo de detección.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 55,18 M de parámetros en precisión completa el peso ronda los 220 MB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el autor reporta 14,00 ms por imagen en una NVIDIA T4; no se especifican otras GPUs.
- Compatibilidad con GPU de consumo: sí, por el tamaño de parámetros y el formato `.pt`, aunque no se detallan tiempos en RTX 4090 o similares.
- Opciones de despliegue: librería `libreyolo` (versión 1.10.0 o superior); no se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp u Ollama.
- Latencia y throughput: 14,00 ms por imagen en T4 (datos del autor); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Params (M) | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| LibreYOLO26xl | 55,18 | 640 x 640 px | 57,71 mAP COCO; 61,3 mAP RF100-VL | Apache 2.0 | Hugging Face, librería `libreyolo` |
| LibreYOLO26l | 31,39 | 640 x 640 px | 56,0 mAP COCO | Apache 2.0 | Hugging Face |
| LibreYOLO26m | 12,37 | 640 x 640 px | 52,4 mAP COCO | Apache 2.0 | Hugging Face |
| Otros YOLOs de tamaño similar | No disponible | No disponible | El autor afirma que LibreYOLO26xl supera a «otros YOLOs populares del mismo tamaño» en RF100-VL, sin cifras concretas | No disponible | No disponible |

La comparación con otros detectores de la misma categoría (por ejemplo, versiones de Ultralytics YOLO o D-FINE) no está disponible en la información proporcionada, salvo la afirmación cualitativa del autor sobre RF100-VL.

## Limitaciones y advertencias

- El resultado de 57,71 mAP en COCO val2017 está marcado como no verificado (`verified: false`) en el model-index; conviene reproducirlo antes de usarlo en decisiones de producción.
- El modelo está entrenado para las 80 clases de COCO; el rendimiento en clases fuera de ese conjunto no está documentado y requiere fine-tuning.
- No se dispone de información sobre sesgos del dataset de entrenamiento (Objects365 y COCO tienen distribuciones sesgadas hacia escenas cotidianas) ni sobre robustez ante condiciones adversas.
- Riesgo de falsos positivos y negativos en objetos pequeños u ocluidos no cuantificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datasets de entrenamiento (COCO y Objects365 tienen sus propias licencias que deben revisarse).
- No se documentan métodos de cuantización ni formatos de exportación alternativos, lo que puede limitar el despliegue en dispositivos embebidos.
- Al ser un modelo de visión, no procesa texto ni mantiene contexto conversacional; las menciones a «idiomas» o «contexto» no aplican.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26xl
- Repositorio GitHub de LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper (libreyolo26): https://github.com/LibreYOLO/libreyolo26
- Documentación: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rápido en Colab: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Colección de modelos en Hugging Face: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Modelo base (Objects365): https://huggingface.co/LibreYOLO/LibreYOLO26xl-obj365
- Checkpoint de D-FINE Objects365: https://huggingface.co/Peterande/D-FINE/blob/main/dfine_x_obj365.pth
- Benchmark RF100-VL: https://rf100-vl.org
