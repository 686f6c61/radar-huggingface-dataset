# birder-project/d_fine_l_objects365-coco_hgnet_v2_b4_pp-imagenet22k

## Resumen

`d_fine_l_objects365-coco_hgnet_v2_b4_pp-imagenet22k` es un detector de objetos D-FINE de escala L desarrollado por birder-project, construido sobre un backbone HGNet v2 B4 preentrenado en ImageNet-22K. El modelo se entrenó primero en Objects365-2020 y después se ajustó fino en COCO 2017 (80 clases), con entrenamiento multi-resolución entre 480 y 800 píxeles. Resuelve el problema de detección de objetos en imágenes con precisión de estado del arte para su rango de parámetros: 31,3 millones de parámetros y 56,71 mAP en COCO a 640x640.

D-FINE redefine la tarea de regresión de los DETR mediante un mecanismo de refinamiento fino de distribución (Fine-grained Distribution Refinement), lo que permite obtener cajas delimitadoras más precisas sin aumentar significativamente el coste computacional. El repositorio incluye además un checkpoint reparametrizado estructuralmente optimizado para inferencia, que fusiona ramas de convolución y normalización compatibles y elimina componentes del decodificador usados solo en entrenamiento, manteniendo los mismos valores de mAP.

Es relevante ahora porque ofrece un detector compacto (31,3 M de parámetros, repositorio de 0,2 GB) con licencia Apache 2.0 y métricas competitivas, adecuado para despliegue en producción con requisitos moderados de hardware, y porque la librería birder facilita la carga, el preprocesamiento y la inferencia con una API mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (DETR con Fine-grained Distribution Refinement) con backbone HGNet v2 B4 |
| Parametros totales | 31,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 640x640 por defecto, rango de entrenamiento 480-800 px) |
| Tipos de cuantizacion | no disponible (pesos PyTorch; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no aplica (modelo de detección de objetos; etiquetas de clase en inglés: 80 clases COCO) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (checkpoint de la librería birder); variante `_reparameterized` para inferencia |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura D-FINE, una familia de detectores basados en DETR que sustituye la regresión directa de cajas por un refinamiento fino de distribución: las predicciones de las esquinas de la caja se modelan como distribuciones de probabilidad que se refinan iterativamente en el decodificador. El backbone es HGNet v2 B4, preentrenado en ImageNet-22K, lo que aporta representaciones visuales robustas antes del entrenamiento de detección. El modelo usa atención deformable con kernels personalizados optimizados; si hay problemas de compilación, se puede activar la implementación pura de PyTorch con la variable de entorno `DISABLE_CUSTOM_KERNELS=1`.

El entrenamiento se realizó en dos fases: primero sobre Objects365-2020 (un dataset de detección a gran escala con más clases y anotaciones que COCO) y después ajuste fino sobre COCO 2017 con las 80 clases estándar. Durante el entrenamiento se muestrearon resoluciones de entrada entre 480 y 800 píxeles, lo que permite al modelo operar con tamaños variables en inferencia (por ejemplo, 512, 576, 608, 640, 672 o 704 px) con degradación gradual y predecible de la precisión. El checkpoint reparametrizado fusiona ramas de convolución y normalización y elimina componentes solo de entrenamiento, sin pérdida apreciable de mAP (diferencias de centésimas).

## Capacidades

- Detección de objetos en imágenes RGB con 80 clases COCO (persona, vehículo, animal, mobiliario, etc.).
- Salida estructurada con cajas delimitadoras en formato `[x1, y1, x2, y2]`, etiquetas de clase y puntuaciones de confianza.
- Inferencia multi-resolución: el modelo acepta entradas desde 512x512 hasta 704x704 (y potencialmente otras dentro del rango de entrenamiento 480-800 px) con precisión creciente a mayor resolución.
- Preprocesamiento integrado mediante `birder.detection_transform`, que aplica normalización RGB y redimensionado según la firma del modelo.
- Soporte de tamaño dinámico de entrada (`model_info.signature["dynamic"]`).
- Checkpoint reparametrizado para despliegue con la misma precisión que el estándar.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un modelo de visión para detección.

## Casos de uso

- **Vigilancia y análisis de vídeo en producción**: el modelo detecta personas y vehículos a 640x640 con 56,71 mAP y 31,3 M de parámetros, lo que permite procesar fotogramas en tiempo real en GPU de gama media; el checkpoint reparametrizado reduce la latencia al fusionar operaciones.
- **Conteo y control de aforo**: aplicar el detector sobre imágenes o secuencias de cámaras para contar personas (clase `person` de COCO) en interiores o exteriores, usando la resolución 512x512 para maximizar el throughput cuando la precisión de cajas no es crítica.
- **Moderación de contenido visual**: identificar objetos y escenas potencialmente inapropiadas o peligrosas (armas, vehículos en zonas restringidas) combinando las 80 clases COCO con reglas de negocio sobre las puntuaciones de confianza.
- **Automatización de inventario y logística**: detectar cajas, paquetes y productos en imágenes de almacén o línea de montaje; la resolución 704x704 (57,09 mAP) mejora la localización de objetos pequeños cuando la cámara está lejos.
- **Análisis de imágenes médicas o científicas como etapa previa**: usar el detector como filtro de regiones de interés (ROI) antes de un modelo especializado, aprovechando la salida de cajas y scores para recortar y priorizar.
- **Sistemas de asistencia a la conducción (ADAS) en prototipos**: detección de peatones, coches, semáforos y señales de tráfico (clases COCO) en pipelines de investigación, con la ventaja de una licencia Apache 2.0 permisiva para uso comercial.
- **Etiquetado asistido de datasets**: preanotar imágenes con las detecciones del modelo y revisar manualmente, acelerando la construcción de datasets propios; el ajuste fino posterior puede hacerse con el checkpoint estándar y reparametrizar al final.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre COCO 2017 (80 clases), comparando el checkpoint estándar y el reparametrizado:

| Input size | mAP | mAP (reparam.) | mAP@50 | mAP@50 (reparam.) | mAP@75 | mAP@75 (reparam.) |
|---|---:|---:|---:|---:|---:|---:|
| 512 x 512 | 54,60 | 54,60 | 72,65 | 72,64 | 59,31 | 59,34 |
| 576 x 576 | 56,09 | 56,12 | 73,88 | 73,90 | 61,00 | 61,01 |
| 608 x 608 | 56,38 | 56,38 | 74,15 | 74,15 | 61,50 | 61,51 |
| 640 x 640 | 56,71 | 56,72 | 74,32 | 74,32 | 61,69 | 61,71 |
| 672 x 672 | 56,85 | 56,86 | 74,41 | 74,41 | 61,93 | 61,94 |
| 704 x 704 | 57,09 | 57,09 | 74,72 | 74,72 | 62,25 | 62,24 |

No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, sobre Objects365 o datasets de dominio específico) ni comparativas oficiales con otros detectores.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 31,3 M de parámetros en FP32, los pesos ocupan aproximadamente 125 MB; sumando activaciones y buffers para una entrada de 640x640, el consumo típico se sitúa en el rango de 1-2 GB de VRAM, aunque no se han publicado cifras oficiales.
- **GPU recomendadas**: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; para alto throughput se recomiendan NVIDIA A100, H100 o L40S; para entornos de desarrollo, RTX 3060, RTX 4070 o RTX 4090.
- **Cabe en GPU de consumo**: sí, en prácticamente cualquier GPU consumer moderna (GTX 1060 6 GB en adelante, RTX 20/30/40 series) e incluso en CPU para inferencia por lotes pequeños.
- **Opciones de despliegue**: la librería `birder` es la vía oficial (`birder.load_pretrained_model`, `infer_image`); al ser un modelo PyTorch estándar, puede exportarse a TorchScript/ONNX o servirse con TorchServe, Triton Inference Server o FastAPI. No se documenta soporte nativo en vLLM, llama.cpp ni Ollama (no son aplicables a un detector de visión de este tipo).
- **Latencia y throughput estimados**: no disponibles en la información proporcionada; el checkpoint reparametrizado está diseñado para reducir la latencia de inferencia al fusionar operaciones.
- **Kernels personalizados**: la atención deformable usa kernels optimizados; si fallan en compilación, activar `DISABLE_CUSTOM_KERNELS=1` (con posible impacto en rendimiento).

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos comparativos con otros detectores. A continuación se indica qué comparaciones serían pertinentes y qué datos faltan:

| Modelo | Parametros | Contexto/entrada | mAP COCO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d_fine_l_objects365-coco_hgnet_v2_b4_pp-imagenet22k | 31,3 M | 640x640 (480-800 px) | 56,71 (640px) | Apache 2.0 | Hugging Face (birder-project) |
| Otros detectores D-FINE de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |
| YOLO / RT-DETR / otros DETR | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes en la información disponible para establecer una comparativa cuantitativa fiable con alternativas concretas.

## Limitaciones y advertencias

- **Clases limitadas**: el modelo está ajustado fino en COCO 2017, por lo que solo detecta las 80 clases de COCO; objetos fuera de ese vocabulario no serán reconocidos aunque el backbone haya visto más clases en Objects365-2020.
- **Riesgo de alucinación en detección**: como todo detector, puede producir falsos positivos con puntuaciones de confianza medias en escenas ambiguas; se recomienda aplicar umbrales de score y NMS en producción.
- **Sesgos del dataset**: COCO y Objects365 tienen sesgos conocidos de distribución geográfica, contexto urbano y categorías sobrerrepresentadas; el rendimiento puede degradarse en dominios muy distintos (imágenes médicas, satelitales, industriales).
- **Resolución de entrenamiento**: el modelo se entrenó con entradas entre 480 y 800 px; usar resoluciones muy fuera de ese rango puede degradar la precisión.
- **Checkpoint reparametrizado**: está pensado solo para inferencia; para reentrenamiento o ajuste fino debe usarse el checkpoint estándar y reparametrizar al finalizar.
- **Kernels personalizados**: pueden requerir compilación específica de CUDA; en entornos sin soporte, usar `DISABLE_CUSTOM_KERNELS=1`, con posible penalización de rendimiento.
- **Licencia**: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y sin garantías; revisar obligaciones de aviso de licencia en productos derivados.
- **Idiomas**: no aplica; las etiquetas de salida son índices de clase COCO, no texto multilingüe.
- **Datos de despliegue**: no se publican cifras de latencia, throughput ni consumo de VRAM medidos, por lo que deben validarse en el hardware objetivo antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/birder-project/d_fine_l_objects365-coco_hgnet_v2_b4_pp-imagenet22k
- Checkpoint reparametrizado: https://huggingface.co/birder-project/d_fine_l_objects365-coco_hgnet_v2_b4_pp-imagenet22k_reparameterized
- Paper D-FINE (arXiv:2410.13842): https://arxiv.org/abs/2410.13842
- Librería birder: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
