# GentleClash/mobileclip2-onnx-fp16

## Resumen

MobileCLIP2 ONNX (FP16) es un paquete de conversiones a ONNX en precisión FP16 de los modelos `s0` y `s2` de MobileCLIP2, una familia de modelos de visión-lenguaje (CLIP) desarrollada por Apple ML Research. El repositorio lo mantiene el usuario GentleClash y deriva de las conversiones previas publicadas por plhery/mobileclip2-onnx. No se trata de un modelo nuevo: es una redistribución optimizada para inferencia en formato ONNX.

La pieza clave es que el modelo resuelve tareas de embedding multimodal (imagen y texto en un espacio compartido de 512 dimensiones) con una huella de tamaño reducida, apta para dispositivos con recursos limitados. Las conversiones se han realizado con `keep_io_types=True`, de modo que las entradas y salidas permanecen en `float32`/`int64` aunque los pesos internos estén en FP16, lo que facilita la integración en runtimes que no gestionan bien tensores FP16 en la interfaz.

El repositorio ocupa aproximadamente 0,3 GB e incluye los grafos `vision_model.onnx` y `text_model.onnx` para las variantes `s0` y `s2`. Es relevante ahora para desarrolladores que necesitan desplegar búsqueda semántica de imágenes o filtrado texto-imagen en entornos ONNX Runtime sin depender de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP multimodal (codificador de visión + codificador de texto), variantes s0 y s2 de MobileCLIP2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens de texto (longitud fija de `input_ids`) |
| Tipos de cuantizacion | FP16 (pesos), con interfaz de E/S en float32/int64 |
| Idiomas soportados | no disponible (el espacio de texto del CLIP original es predominantemente inglés) |
| Licencia | apple-amlr (Apple Sample Code License) |
| Formato de pesos | ONNX (vision_model.onnx, text_model.onnx) |

## Arquitectura y entrenamiento

Los modelos subyacentes son MobileCLIP2, la familia de Apple ML Research diseñada para conseguir embeddings imagen-texto de bajo coste computacional con rendimiento competitivo en tareas de recuperación texto-imagen. La arquitectura combina un codificador de visión y un codificador de texto que proyectan ambos módulos a un espacio común de 512 dimensiones, entrenados con el objetivo contrastivo clásico de CLIP. Esta conversión no aplica entrenamiento adicional: únicamente traduce los grafos a ONNX y los guarda con pesos en FP16.

Las especificaciones de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO o destilación) no están documentadas en la model card de este repositorio; habría que consultar la información de Apple sobre MobileCLIP2 y la ficha de `plhery/mobileclip2-onnx`.

Detalles técnicos relevantes de la conversión:

- Entradas: `pixel_values` con forma `[batch, 3, 256, 256]` en layout NCHW y `input_ids` con forma `[batch, 77]`.
- Salidas: `image_embeds` y `text_embeds` con forma `[batch, 512]`, sin normalizar. Es obligatorio aplicar normalización L2 antes de calcular similitud coseno.
- Preprocesado de imagen: RGB con `image_mean=(0,0,0)` e `image_std=(1,1,1)`.
- Los grafos de visión y texto de `s0` y `s2` no son intercambiables; no deben mezclarse entre variantes.

## Capacidades

- Embeddings de imagen: genera vectores de 512 dimensiones a partir de imágenes de 256x256 píxeles.
- Embeddings de texto: genera vectores de 512 dimensiones a partir de prompts de hasta 77 tokens (`input_ids`).
- Recuperación texto-imagen y imagen-texto mediante similitud coseno previa normalización L2.
- Zero-shot classification de imágenes usando etiquetas de texto como prompts.
- Búsqueda semántica en una colección de imágenes indexando sus embeddings.
- Clasificación o filtrado de contenido por similitud semántica entre imagen y descripciones textuales.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto libre, visión generativa ni audio. No es un modelo generativo.
- Capacidad multilingüe: no documentada en la información disponible.

## Casos de uso

- Búsqueda semántica de imágenes en catálogos: se indexan los `image_embeds` de un catálogo (por ejemplo, productos o archivos personales) y se consulta con `text_embeds` de descripciones; la variante `s0` permite ejecutar la inferencia en CPU o dispositivos de borde.
- Filtrado automático de contenido: se comparan los embeddings de imágenes subidas frente a prompts que describen contenido no deseado, usando similitud coseno con umbral configurable.
- Etiquetado zero-shot en pipelines de datos: asignar categorías a imágenes sin entrenamiento específico, empleando las etiquetas como prompts de texto y seleccionando la categoría con mayor similitud coseno.
- Detección de duplicados y clustering visual: los embeddings de imagen permiten agrupar o deduplicar colecciones de imágenes midiendo distancias coseno, útil en pipelines de limpieza de datasets.
- Integración en aplicaciones móviles o de escritorio con ONNX Runtime: el formato ONNX en FP16 y la interfaz float32/int64 simplifican el despliegue sin PyTorch, con latencias bajas para inferencia individual.
- Recomendación multimodal en comercio electrónico: asociar descripciones de producto con imágenes mediante `text_embeds` e `image_embeds`, generando candidatos de recomendación por similitud.
- Moderación y curaduría de datasets: revisar lotes de imágenes frente a términos de búsqueda concretos para seleccionar subconjuntos, sin necesidad de anotación humana exhaustiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio únicamente documenta el proceso de conversión ONNX y las condiciones de uso de las entradas y salidas; no incluye métricas de recuperación (R@1 de MS-COCO, ImageNet zero-shot, etc.) de las variantes `s0` y `s2`.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa aproximadamente 0,3 GB, con los cuatro grafos ONNX incluidos; cada grafo individual es del orden de decenas de megabytes en FP16. No se han publicado cifras exactas por variante.
- GPU recomendadas: no hay requisitos documentados en la información disponible; por el tamaño reducido, las variantes `s0` y `s2` son aptas para GPUs consumer (RTX 3060, RTX 4090) e incluso para ejecución en CPU con ONNX Runtime.
- Posibilidad de ejecución en GPU consumer: sí, dado el tamaño reducido de los pesos, aunque no se documentan latencias concretas.
- Opciones de despliegue: ONNX Runtime (Python, C++, JavaScript y bindings móviles) es el runtime natural; también es posible usar TensorRT o OpenVINO como backends de ONNX. vLLM, llama.cpp y Ollama no son aplicables porque no es un modelo de generación de texto.
- Latencias y throughput: no disponibles. La variante `s0` está orientada a dispositivos con menos recursos y la `s2` a mayor precisión, pero no hay cifras medidas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto texto | Embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileCLIP2 ONNX FP16 (s0/s2) | CLIP multimodal, ONNX FP16 | 77 tokens | 512 | apple-amlr | Hugging Face (repo de terceros) |
| plhery/mobileclip2-onnx (FP32) | CLIP multimodal, ONNX FP32 | 77 tokens | 512 | apple-amlr | Hugging Face |
| OpenCLIP ViT-B/32 | CLIP multimodal, PyTorch | 77 tokens | 512 | MIT (según variante) | Hugging Face / GitHub |
| SigLIP (google) | CLIP multimodal, PyTorch | 64 tokens | variable | Apache 2.0 (según variante) | Hugging Face |

No se dispone de datos de rendimiento de este repositorio para comparar numéricamente con OpenCLIP ni SigLIP; las cifras de parámetros exactas de `s0` y `s2` tampoco están disponibles en la información proporcionada. La ventaja diferencial de esta conversión es el formato ONNX en FP16 con E/S float32, pensado para runtimes sin soporte de PyTorch, y la licencia de código de muestra de Apple, más restrictiva que MIT o Apache 2.0.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni razonamiento; solo embeddings.
- Los embeddings de salida no están normalizados; usar similitud coseno sin aplicar L2 previamente produce resultados incorrectos.
- Preprocesado específico: hay que respetar RGB, `image_mean=(0,0,0)` e `image_std=(1,1,1)` y la resolución exacta de 256x256 píxeles.
- No se deben mezclar grafos de `s0` y `s2` (visión con texto) en la misma pareja.
- Idioma: la model card no documenta idiomas soportados; los modelos CLIP originales rinden notablemente peor en idiomas distintos del inglés, por lo que el rendimiento en castellano es incierto.
- Licencia `apple-amlr` (Apple Sample Code License): es una licencia de código de muestra, con términos más restrictivos que licencias permisivas estándar; conviene revisar sus cláusulas antes de un uso comercial en producción.
- Sesgos: los CLIP heredan sesgos de sus datos de entrenamiento (asociaciones de género, raza y contexto); no hay evaluación de sesgos publicada para esta conversión.
- Riesgo de alineación errónea en umbrales de similitud: las puntuaciones coseno no son probabilidades calibradas; es necesario calibrar umbrales por caso de uso.
- Sin métricas verificadas: al no haber benchmarks publicados por el autor de la conversión, el rendimiento respecto a los modelos originales de Apple no está garantizado oficialmente.
- Repositorio recién creado (0 descargas, 0 likes) y de autor individual: la trazabilidad y el mantenimiento son limitados; conviene validar internamente antes de adoptarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GentleClash/mobileclip2-onnx-fp16
- Repositorio de origen de las conversiones: https://huggingface.co/plhery/mobileclip2-onnx
- Apple ML Research (MobileCLIP2): no disponible en la información proporcionada
