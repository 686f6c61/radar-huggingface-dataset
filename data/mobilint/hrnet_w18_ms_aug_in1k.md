# mobilint/hrnet_w18_ms_aug_in1k

## Resumen

`mobilint/hrnet_w18_ms_aug_in1k` es una conversión a formato MXQv7 del conocido modelo de clasificación de imágenes HRNet-W18 (variante con multi-scale augmentation, entrenado sobre ImageNet-1k) originalmente publicado en la librería `timm` de Hugging Face. El autor de esta versión es mobilint, que redistribuye el checkpoint compilado para su toolchain de despliegue (release 1.5.1) y lo archiva en su repositorio `mblt-model-arxiv`.

HRNet (High-Resolution Network) es una arquitectura de red convolucional que mantiene representaciones de alta resolución a lo largo de todo el backbone mediante ramas paralelas con fusiones repetidas a distintas escalas. La variante W18 se refiere a un ancho base de 18 canales, lo que da un modelo compacto (42 MB en disco en formato MXQv7) adecuado para inferencia en dispositivos con recursos limitados.

Su relevancia es práctica: proporciona un clasificador de imágenes de propósito general con un 77,88 % de top-1 sobre las 50.000 imágenes de validación de ImageNet, empaquetado en un formato y toolchain específicos (mobilint) con modos de ejecución `single`, `multi`, `global4` y `global8`. No es un modelo de lenguaje ni multimodal generativo: es un backbone/clasificador convolucional clásico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | HRNet (High-Resolution Network), variante W18, CNN con ramas paralelas multi-resolución |
| Parámetros totales | no disponible (el tamaño del artefacto MXQv7 es de 42.097.541 bytes) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible (formato propietario MXQv7; no se detalla el esquema de cuantización interno) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente lingüístico) |
| Licencia | MIT (según la model card del checkpoint); el código de timm es Apache-2.0 |
| Formato de pesos | MXQv7 (propietario de mobilint); el upstream en timm está en safetensors/PyTorch |
| Tamaño de entrada | no disponible explícitamente (HRNet-W18 de timm usa típicamente 224×224) |
| Dataset de entrenamiento | ImageNet-1k (según la model card) |
| Modos de ejecución soportados | `single`, `multi`, `global4`, `global8` |

## Arquitectura y entrenamiento

HRNet-W18 es una red convolucional que, a diferencia de las arquitecturas en cascada tipo ResNet o VGG, mantiene en paralelo ramas de distinta resolución espacial (alta, media y baja) y las fusiona de forma repetida a lo largo de la red. Esto preserva información de alta resolución sin necesidad de recuperarla mediante upsampling tardío, lo que mejora la localización de características y la precisión en tareas densas y de clasificación. La variante W18 indica un ancho base de 18 canales en la rama de mayor resolución, resultando en un modelo muy compacto.

El checkpoint original (`timm/hrnet_w18.ms_aug_in1k`) fue entrenado sobre ImageNet-1k con multi-scale augmentation (`ms_aug`), una técnica de data augmentation que entrena con varias escalas de recorte para mejorar la robustez. La model card no detalla el número de épocas, el optimizador, la composición exacta del dataset ni si hubo técnicas de regularización específicas más allá de la augmentation multi-escala.

La versión de mobilint es una compilación del checkpoint original mediante su toolchain (hash `2ce0bc8a4676`, release 1.5.1) al formato MXQv7, con soporte para cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) que presumiblemente controlan el grado de paralelismo o el esquema de ejecución en el hardware objetivo (mencionado como `aries-rb` en los tags). No se documenta si la compilación introduce cuantización ni con qué precisión numérica.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k (top-1 de 0,77882 sobre 50.000 muestras de validación).
- Extracción de características visuales de alta resolución gracias a la arquitectura HRNet con ramas paralelas.
- Inferencia en cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) según el backend de mobilint.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta tool calling, function calling ni agentes multi-paso.
- No tiene capacidades multilingües (no procesa lenguaje).
- No dispone de modo de razonamiento (thinking) ni de procesamiento de audio.

## Casos de uso

- Clasificación de imágenes en producción con recursos limitados: el modelo ocupa unos 42 MB en formato MXQv7 y su backbone W18 es lo suficientemente ligero para ejecutarse en dispositivos edge o embebidos, lo que lo hace adecuado para tareas de etiquetado automático de imágenes en tiempo real.
- Filtrado y moderación de contenido visual: al clasificar en las 1.000 clases de ImageNet, puede usarse como primera etapa para detectar categorías sensibles (armas, contenido no deseado) antes de pasar a un modelo más específico.
- Preprocesado para pipelines de visión: HRNet preserva alta resolución, por lo que puede servir como extractor de características congelado para tareas downstream (detección, segmentación, búsqueda por similitud) cuando no se dispone de un backbone más grande.
- Indexación y búsqueda de imágenes: los embeddings de la penúltima capa pueden alimentar un índice vectorial para recuperación por similitud en catálogos de producto o archivos fotográficos.
- Clasificación de imágenes médicas o industriales de bajo coste: aunque entrenado en ImageNet, el backbone puede afinarse (fine-tuning) en dominios específicos con datasets pequeños, aprovechando su tamaño reducido y su licencia MIT.
- Despliegue en hardware mobilint (aries-rb): el formato MXQv7 y los modos `global4`/`global8` están pensados para ejecutarse en el stack de mobilint, por lo que es la opción natural cuando el objetivo es desplegar en ese hardware concreto.
- Validación de pipelines de compilación: al incluir métricas de retención (99,695 % de top-1 respecto al original), sirve como caso de referencia para verificar que una compilación a MXQv7 no degrada la precisión.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Conjunto |
|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,77882 | 50.000 muestras de validación |
| ImageNet-1k | Retención de top-1 respecto al original | 99,695 % | — |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el artefacto MXQv7 pesa 42.097.541 bytes, por lo que el uso de memoria en inferencia debería ser del orden de decenas de MB, pero no se documenta.
- GPU recomendadas: no disponible. El modelo está empaquetado para el backend `aries-rb` de mobilint, no para GPUs de propósito general.
- Compatibilidad con GPU de consumo: no confirmada; el formato MXQv7 es propietario y no se indica que pueda cargarse directamente en PyTorch, ONNX Runtime o llama.cpp.
- Opciones de despliegue: toolchain de mobilint (release 1.5.1, toolchain hash `2ce0bc8a4676`) con modos `single`, `multi`, `global4` y `global8`. Para el checkpoint original de timm puede usarse PyTorch o `timm` en GPU/CPU estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/hrnet_w18_ms_aug_in1k` | no disponible (artefacto 42 MB) | imagen 224×224 (típico en HRNet-W18) | 0,77882 | MIT (checkpoint) / Apache-2.0 (código timm) | Hugging Face (mobilint), formato MXQv7 |
| `timm/hrnet_w18.ms_aug_in1k` | no disponible | imagen 224×224 | no disponible en la información | MIT | Hugging Face (timm) |
| ResNet-18 (referencia de la misma categoría) | ~11,7 M | imagen 224×224 | ~0,697 (referencia habitual) | BSD/Apache según implementación | Amplia |
| MobileNetV3-Small (referencia de la misma categoría) | ~2,5 M | imagen 224×224 | ~0,674 (referencia habitual) | Apache-2.0 | Amplia |

Nota: los valores de ResNet-18 y MobileNetV3-Small son referencias de la literatura y no provienen de la información proporcionada; se incluyen solo como orientación de categoría. El único dato verificado en la model card es el 0,77882 de top-1 de este modelo.

## Limitaciones y advertencias

- Es un clasificador de imágenes de 1.000 clases de ImageNet; no genera texto, no razona y no procesa lenguaje.
- El formato MXQv7 es propietario de mobilint y requiere su toolchain; no es directamente portable a PyTorch, ONNX Runtime, vLLM ni llama.cpp sin reconversión.
- La licencia del checkpoint es MIT, pero el código de timm es Apache-2.0; conviene revisar ambas antes de uso comercial y redistribución.
- La model card no documenta el esquema de cuantización ni la precisión numérica de la compilación MXQv7, por lo que no se puede garantizar el comportamiento fuera del hardware objetivo.
- El rendimiento se ha medido solo en ImageNet-1k; no hay datos de generalización a otros dominios (médico, industrial, satelital) ni de robustez frente a corrupción o adversariales.
- Riesgo de sesgo heredado de ImageNet-1k: las clases y la distribución del dataset introducen sesgos conocidos en la literatura (representación desigual de categorías, sesgos geográficos y culturales).
- No se documenta el preprocesado exacto (tamaño de recorte, normalización, interpolación) necesario para reproducir el 0,77882; debe consultarse el checkpoint original de timm.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación comunitaria de esta conversión concreta.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/hrnet_w18_ms_aug_in1k
- Checkpoint original en timm: https://huggingface.co/timm/hrnet_w18.ms_aug_in1k
- Repositorio de pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Repositorio de modelos de mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/hrnet_w18_ms_aug_in1k
