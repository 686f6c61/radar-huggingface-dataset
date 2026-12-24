# berkimren/berremangra-orange-yolo26s-seg-640-v1

## Resumen
berremangra-orange-yolo26s-seg-640-v1 es un modelo de segmentación de instancias basado en Ultralytics YOLO26S-SEG, desarrollado por el usuario berkimren. Está especializado en la detección y segmentación de naranjas en un huerto de la variedad Valencia (Berremangra), con una única clase objetivo ("orange"). El problema que resuelve es la localización precisa a nivel de píxel de la fruta en imágenes de campo, una tarea clave para robótica agrícola, estimación de cosecha y monitorización de cultivos.

El modelo parte de pesos preentrenados en COCO y se ha ajustado durante hasta 100 épocas a 640 px en una única GPU sobre el dataset berkimren/berremangra-orange-yoloseg. Se publica como pesos best.pt listos para usar con la librería ultralytics y la API de Hugging Face Hub. Su relevancia actual radica en que ofrece un baseline reproducible y ligero (variante S) para segmentación de fruta, con métricas de validación declaradas por el autor.

La arquitectura es la de YOLO26S-SEG (familia YOLO de Ultralytics, pipeline de segmentación de instancias), con entrada de 640x640 px y una sola clase. El repo tiene un tamaño de 0.0 GB según los metadatos, lo que indica que los pesos no están o no están disponibles en la información proporcionada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics, segmentación de instancias) |
| Parametros totales | no disponible (variante S; cifra exacta no indicada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; entrada 640x640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | AGPL-3.0 (pesos) / CC BY 4.0 (datos de entrenamiento) |
| Formato de pesos | best.pt (PyTorch/Ultralytics); safetensors no disponible |

## Arquitectura y entrenamiento
El modelo usa la arquitectura YOLO26S-SEG de Ultralytics, una red de segmentación de instancias de la familia YOLO (detector + rama de máscaras), entrenada a resolución 640 px. Se inicializó desde pesos preentrenados en COCO y se ajustó durante hasta 100 épocas en una sola GPU sobre el dataset berremangra-orange-yoloseg.

El conjunto de entrenamiento contiene 569 imágenes de 640x640 px y 5.482 polígonos, con partición 497/48/24 (train/val/test) del dataset original. El set de entrenamiento incluye aproximadamente tres versiones aumentadas de cada foto (rotación y brillo) generadas por la fuente. Se eliminaron 13 imágenes sin etiquetas porque en ellas eran visibles naranjas, y parte de la fruta lejana o muy ocluida no está etiquetada. El entrenamiento se realizó en la plataforma EVREN. No se indica uso de RLHF ni DPO (no aplica a un modelo de visión).

## Capacidades
- Segmentación de instancias de naranjas (clase única "orange") con salida de cajas y máscaras a nivel de píxel.
- Detección de objetos (bounding boxes) como salida acoplada a la segmentación.
- Inferencia sobre imágenes de 640x640 px mediante la librería ultralytics.
- Uso en pipelines de visión por computador y robótica agrícola (por ejemplo, guiado de manipuladores o vehículos).
- Capacidades multilingües: no aplica (modelo de imagen).
- Capacidades especiales: no se declaran funciones adicionales (sin tool calling, sin modo thinking, sin audio ni vídeo).

## Casos de uso
- Estimación de cosecha en huertos de Valencia: contar y segmentar naranjas por imagen para estimar volumen y madurez de forma automatizada, aprovechando la segmentación a nivel de píxel.
- Robótica de recolección: proporcionar máscaras de cada fruta para localización y guiado de pinzas o brazos en entornos de campo con resoluciones de 640 px.
- Monitorización de cultivos con drones: procesar imágenes aéreas o de campo para inventariar fruta y detectar zonas con mayor o menor densidad.
- Control de calidad en planta: inspección visual de fruta en cinta transportadora, usando las máscaras para medir tamaño y descartar piezas dañadas.
- Sistemas de agricultura de precisión: integrar el modelo en pipelines de visión embebida para alertas de cosecha y planificación de recursos.
- Investigación en segmentación agrícola: servir como baseline reproducible y ligero (variante S) para comparar nuevos métodos en el dataset Berremangra.
- Automatización de inventario en almacén: segmentar fruta en fotografías de cajas o palés para conteo y gestión logística.

## Benchmarks y rendimiento
Resultados de validación declarados por el autor (model-index y model card):

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 91.4% | 91.3% |
| mAP@50-95 | 73.6% | 59.8% |
| Precision | 81.6% | 80.6% |
| Recall | 87.3% | 88.3% |

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| orange | 91.0% | 82.4% | 83.6% |

El model-index declara box mAP@50 = 0.91415 y box mAP@50-95 = 0.7359 sobre el dataset "Orange segmentation in a Valencia orchard (Berremangra, 1 class)". Estas métricas figuran como no verificadas. No se han publicado otros resultados de benchmarks comparativos en la información disponible.

## Requisitos de hardware
- VRAM para inferencia: no disponible de forma explícita; por ser una variante S de YOLO a 640 px, el requisito es moderado y en principio cabe en GPU de consumo, aunque la cifra exacta no se indica.
- GPU recomendadas: no especificadas; el entrenamiento se realizó en una sola GPU (modelo no indicado).
- GPU de consumo: no hay datos confirmados; por tamaño de la variante S es plausible en GPUs consumer, pero no está verificado en la información.
- Opciones de despliegue: librería ultralytics (Python) mediante YOLO(hf_hub_download(..., "best.pt")); otras opciones como vLLM, llama.cpp, Ollama o TGI no aplican a un modelo de visión YOLO y no están contempladas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se han proporcionado modelos comparables en la información disponible. Alternativas de la misma categoría (otras variantes YOLO-SEG de Ultralytics o modelos de segmentación agrícola) no están documentadas en los datos recibidos.

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| berremangra-orange-yolo26s-seg-640-v1 | no disponible (variante S) | 640x640 px | mAP@50 box 91.4% / mask 91.3% | AGPL-3.0 | Hugging Face (repo 0.0 GB) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: el modelo está entrenado solo con naranjas de un huerto de Valencia (Berremangra); su generalización a otras variedades, iluminaciones o regiones no está verificada.
- Riesgo de alucinación/detección errónea: parte de la fruta lejana o muy ocluida no está etiquetada en el dataset, lo que puede provocar falsos negativos en esos casos.
- Limitaciones de contexto o entrada: entrada fija de 640x640 px; no es un modelo multimodal ni de texto.
- Restricciones de licencia: los pesos son AGPL-3.0 (producidos con Ultralytics YOLO); el uso comercial requiere licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset.
- Caveat de producción: el repo aparece con tamaño 0.0 GB y sin descargas ni likes, por lo que la disponibilidad efectiva de los pesos debe verificarse antes de desplegar. Las métricas declaradas están marcadas como no verificadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/berkimren/berremangra-orange-yolo26s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/berremangra-orange-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.20481328
- Entrenamiento en EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/bahcede-portakal-bolutleme-berremangra-avustr-yolo26s-seg
- Cita del dataset: Beldek, C., Cobbler, Z., Sariyildiz, E., Alici, G., & Phung, S. L. (2026). Berremangra Orange Dataset. Zenodo.
