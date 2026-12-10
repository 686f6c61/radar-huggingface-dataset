# fastforks/dinov3-convnext

## Resumen

DINOv3 ConvNeXt es una familia de backbones convolucionales de extracción de características visuales desarrollada por Meta (FAIR) y publicada en 2025 como parte de la línea DINOv3. Estos modelos se obtienen mediante destilación del profesor DINOv3 ViT-7B sobre arquitecturas ConvNeXt en cuatro escalas (tiny, small, base y large), con el objetivo de ofrecer características visuales densas y de alta calidad con un coste computacional mucho menor que el del transformer de referencia. El repositorio `fastforks/dinov3-convnext` es una model card de integración: no aloja pesos, sino que documenta cómo descargar, verificar y ejecutar los pesos oficiales de Meta a través de la librería fastforks.

El modelo resuelve el problema de obtener representaciones visuales de propósito general (dense patch features y un vector pooled por imagen) sin necesidad de fine-tuning supervisado, útiles como backbone en segmentación, detección, recuperación de imágenes o clasificación con pocas etiquetas. Frente al ViT-7B original, las variantes ConvNeXt reducen drásticamente los requisitos de memoria y latencia, manteniendo la señal del profesor gracias a la destilación. La integración de fastforks añade backends optimizados (`portable` y `kernels`) con verificación de integridad por SHA-256.

La relevancia actual reside en que ofrece una alternativa convolucional eficiente a los backbones ViT de DINOv3, con soporte para imágenes de resolución arbitraria (probado hasta 3000x4000 píxeles) y con licencia DINOv3 que permite uso comercial bajo condiciones de atribución. El pipeline declarado es `image-feature-extraction` y las salidas son `last_hidden_state` y `pooler_output`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN) destilada del profesor DINOv3 ViT-7B; extracción de características con features de rejilla stride-32 y token pooled |
| Parametros totales | no disponible (cuatro variantes: tiny, small, base, large; cifras por variante no publicadas en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen de cualquier tamaño H x W >= 1 (probado hasta 3000x4000) |
| Tipos de cuantizacion | fp32 y fp16 documentados en las pruebas; otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | DINOv3 License (LicenseRef-DINOv3-License); uso comercial permitido con atribución y condiciones |
| Formato de pesos | safetensors (`model.safetensors`), pesos oficiales alojados en los repos de Meta |

## Arquitectura y entrenamiento

La familia emplea arquitecturas ConvNeXt en cuatro escalas (tiny, small, base y large), destiladas del profesor DINOv3 ViT-7B. El entrenamiento es auto-supervisado sobre LVD-1689M, un conjunto de 1.689 millones de imágenes curadas a partir de imágenes públicas de Instagram, según el paper de DINOv3. Los pesos destilados no se publican como dataset, pero el proceso sigue la metodología DINOv3. La salida combina características densas de parches con una rejilla de stride 32 y un vector pooled por imagen, lo que facilita su uso como backbone en tareas densas y de clasificación.

La innovación principal es la destilación de un transformer de 7.000 millones de parámetros hacia CNNs ligeras, conservando la calidad de representación con una fracción del coste. La integración de fastforks añade dos backends: `portable` (implementación compatible) y `kernels` (kernels optimizados publicados en `fastforks/kernels`), con verificación SHA-256 de los pesos descargados. El código base corresponde a Hugging Face Transformers en la versión v5.19.0.

## Capacidades

- Extracción de características visuales densas (mapas de parches con stride 32) y vector pooled por imagen.
- Backbone de propósito general para tareas downstream: segmentación semántica, detección, profundidad, correspondencia densa y recuperación de imágenes.
- Acepta imágenes de resolución arbitraria (H x W >= 1), redimensionando o rellenando internamente.
- Soporte de dos backends de ejecución: `portable` y `kernels` (este último con aceleración).
- Compatibilidad con `torch.compile` y exportación a ONNX/TensorRT según la documentación de rendimiento.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo thinking ni procesamiento de audio.

## Casos de uso

- Segmentación semántica y de instancias: usar los mapas densos de parches como entrada a cabezas de segmentación ligeras, aprovechando la calidad de las características destiladas del ViT-7B sin el coste de este.
- Recuperación de imágenes (image retrieval): emplear el `pooler_output` como embedding global para indexar y buscar imágenes por similitud en bases de datos vectoriales.
- Detección de objetos con pocas etiquetas: congelar el backbone y entrenar solo la cabeza de detección, ya que las características de propósito general reducen la necesidad de datos anotados.
- Control de calidad industrial: procesar imágenes de alta resolución (hasta 3000x4000 probado) para detectar defectos mediante comparación de características densas entre imágenes de referencia y de producción.
- Clasificación de imágenes con pocos ejemplos: usar el vector pooled como descriptor en clasificadores lineales o kNN, adecuado cuando no hay presupuesto para fine-tuning completo.
- Análisis de imágenes médicas o satelitales: la resolución arbitraria de entrada permite trabajar con imágenes de gran tamaño sin recortes agresivos, extrayendo características a distintas escalas.
- Preprocesamiento en pipelines de visión multimodal: generar embeddings visuales que alimenten modelos de lenguaje multimodal o sistemas de búsqueda visual.

## Benchmarks y rendimiento

La información proporcionada incluye mediciones de velocidad y memoria, no benchmarks de calidad (MMLU, HumanEval, etc. no aplican a un modelo visual). Se presentan los datos de rendimiento disponibles:

| Modelo | Tiempo (ms) original fp32 | Original | Portable | Kernels | Aceleración kernels vs original | Memoria pico (MiB, alloc/reserved) portable |
|---|---|---|---|---|---|---|
| dinov3-convnext-base | 7,38 | 6,62 | 5,71 | 2,19 | 3,0x | 208 / 232 |
| dinov3-convnext-large | 10,5 | 6,72 | 5,45 | 3,61 | 1,9x | 419 / 430 |
| dinov3-convnext-small | 5,97 | 6,62 | 5,42 | 1,98 | no disponible | 134 / 150 |
| dinov3-convnext-tiny | 2,96 | 3,60 | 3,04 | 1,22 | no disponible | 93 / 108 |

Mediciones sobre entrada sintética de 224x224 en RTX 5060 Ti 16 GB. No se han publicado resultados de benchmarks de calidad (por ejemplo, mAP en detección o mIoU en segmentación) en la información disponible.

## Requisitos de hardware

- VRAM estimada: la variante base consume 208 MiB asignados (232 reservados) en 224x224; la large, 419 MiB (430 reservados); small, 134 MiB; tiny, 93 MiB. Con imágenes de 3000x4000, el pico sube a 2,5 GiB (base), 3,7 GiB (large), 1,9 GiB (small) y 1,9 GiB (tiny) en fp16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para las variantes pequeñas; para imágenes de alta resolución se recomienda 8 GB o más. Probado en RTX 5060 Ti 16 GB.
- Cabe en GPU de consumo: sí, todas las variantes caben en GPUs consumer modernas (RTX 3060 en adelante) para resoluciones moderadas.
- Opciones de despliegue: fastforks con backends `portable` y `kernels`; también es posible usar los pesos con Hugging Face Transformers (v5.19.0) y exportar a ONNX/TensorRT.
- Latencia: en 224x224, entre 1,22 ms (tiny, kernels) y 3,61 ms (large, kernels); en portable, entre 3,04 ms (tiny) y 5,71 ms (base). El arranque varía entre 0,08 s y 0,85 s según variante y backend.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv3 ConvNeXt (este) | ConvNeXt destilado de ViT-7B | no disponible por variante | imagen arbitraria | DINOv3 License (comercial con condiciones) | pesos oficiales en HF (gated) |
| DINOv3 ViT-7B (profesor) | ViT | 7.000 M | imagen arbitraria | DINOv3 License | pesos oficiales en HF |
| DINOv2 ViT (Meta) | ViT | 86M–1.1B según variante | imagen fija (518 px típico) | Apache 2.0 en algunas variantes | pesos públicos en HF |
| CLIP ViT (OpenAI) | ViT + texto | 86M–632M | 224 px típico | MIT (variantes abiertas) | pesos públicos |

La comparativa se limita a arquitecturas y disponibilidad; no se dispone de datos de calidad comparativa en la información proporcionada.

## Limitaciones y advertencias

- Modelo puramente visual: no procesa texto ni lenguaje, por lo que no sirve para tareas de NLP, tool calling ni agentes conversacionales.
- Sesgos: entrenado sobre imágenes públicas de Instagram (LVD-1689M), lo que puede introducir sesgos geográficos, culturales y demográficos en las representaciones.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las características pueden producir correspondencias erróneas en tareas densas sin validación downstream.
- Licencia DINOv3: el uso comercial está permitido pero sujeto a atribución y condiciones; es necesario leer el archivo LICENSE.md antes de desplegar en producción. Los pesos están gated en Hugging Face y requieren aceptar la licencia.
- La model card de fastforks no aloja pesos: es necesario descargar `model.safetensors` manualmente y colocarlo en `FASTFORKS_WEIGHTS_PATH`; fastforks no envía el token de Hugging Face.
- Resolución de entrada: aunque se acepta cualquier tamaño, el consumo de memoria crece con la resolución; imágenes muy grandes pueden agotar la VRAM en GPUs de gama baja.
- Idiomas: no disponible, al no ser un modelo de lenguaje.
- Sin benchmarks de calidad publicados en la información disponible: la idoneidad para tareas concretas debe validarse empíricamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/dinov3-convnext
- Pesos base (Meta): https://huggingface.co/facebook/dinov3-convnext-base-pretrain-lvd1689m
- Pesos large (Meta): https://huggingface.co/facebook/dinov3-convnext-large-pretrain-lvd1689m
- Pesos small (Meta): https://huggingface.co/facebook/dinov3-convnext-small-pretrain-lvd1689m
- Pesos tiny (Meta): https://huggingface.co/facebook/dinov3-convnext-tiny-pretrain-lvd1689m
- Código fastforks: https://github.com/kleinicke/fastforks
- Kernels: https://huggingface.co/fastforks/kernels
- Código original (Transformers v5.19.0): https://github.com/huggingface/transformers
- Licencia DINOv3: https://huggingface.co/facebook/dinov3-convnext-tiny-pretrain-lvd1689m/blob/10d30274b4d445111e2d5bf75ac93bbd94db274b/LICENSE.md
