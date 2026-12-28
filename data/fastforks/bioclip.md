# fastforks/bioclip

## Resumen

BioCLIP es un conjunto de torres de imagen CLIP ViT desarrolladas por Imageomics y entrenadas de forma contrastiva sobre el Tree of Life, es decir, pares de imágenes con sus nombres taxonómicos. El objetivo es obtener características de imagen a nivel de especie y habilitar clasificación taxonómica zero-shot. La variante BioCLIP 2 amplía el modelo original con un checkpoint más reciente y mejores resultados en tareas de visión general.

Este repositorio de `fastforks/bioclip` no aloja pesos: es únicamente una model card que define cómo descargar los pesos originales de Imageomics, verificarlos mediante SHA-256 e integrarlos en la librería `fastforks`. Ofrece dos variantes (`bioclip@1` y `bioclip-2@1`) con salidas densas de parches (`last_hidden_state`), una característica pooled (`pooler_output`) y `hidden_states`, con soporte para dos backends (`portable` y `kernels`).

Su relevancia actual reside en que permite extraer características de imágenes biológicas a resoluciones arbitrarias (probado hasta 3000x4000 en una RTX 5060 Ti de 16 GB) con aceleración mediante kernels CUDA y grafos de CUDA, manteniendo paridad numérica con el código original. La licencia MIT de los pesos y del código facilita su uso comercial, algo poco habitual en modelos de visión especializados en biodiversidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT (vision transformer contrastivo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen de cualquier H x W >= 1) |
| Tipos de cuantizacion | fp16 y fp32 (soportados por los backends) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos y codigo original Apache-2.0) |
| Formato de pesos | `.bin` (bioclip) y `.safetensors` (bioclip-2) |

Notas adicionales de la ficha:

| Parametro | Valor |
|---|---|
| Variantes | `bioclip@1`, `bioclip-2@1` |
| Backends | `portable`, `kernels` |
| Salidas | `last_hidden_state`, `pooler_output`, `hidden_states` |
| Tarea | `image-feature-extraction` |
| Libreria | `fastforks` |
| Hardware probado | NVIDIA GeForce RTX 5060 Ti 16 GB (sm_120) |
| Entrada | una imagen RGB, redimensionada o con padding interno |

## Arquitectura y entrenamiento

BioCLIP utiliza una torre de imagen CLIP basada en Vision Transformer (ViT), entrenada de forma contrastiva sobre el dataset TreeOfLife-10M, compuesto por imágenes de iNat21, BIOSCAN-1M y Encyclopedia of Life emparejadas con sus nombres taxonómicos. El entrenamiento contrastivo alinea representaciones de imagen con etiquetas taxonómicas, lo que permite obtener características útiles para clasificación de especies y tareas biológicas relacionadas.

La implementación de `fastforks` reproduce el código original de `pytorch-image-models` (commit `0df212b369a5`) y añade dos backends: `portable`, una implementación en PyTorch puro, y `kernels`, que utiliza kernels CUDA personalizados y reutiliza grafos de CUDA por forma de entrada pequeña. El `pooler_output` corresponde al token CLS tras LayerNorm y antes de la proyección, de modo que estos modelos exponen tokens no proyectados; para búsqueda de texto o clasificación zero-shot con texto debe cargarse la variante `bioclip-text` o `bioclip-2-text`.

## Capacidades

- Extracción de características de imagen densas (tokens de parche) y pooled (token CLS).
- Soporte de resolución arbitraria de entrada (cualquier H x W >= 1), con redimensionado o padding interno.
- Clasificación zero-shot de taxones mediante la variante de texto correspondiente (`bioclip-text` o `bioclip-2-text`).
- Salida de `hidden_states` intermedios para análisis y fine-tuning.
- Backend `kernels` con aceleración CUDA y reutilización de grafos de CUDA.
- Compatibilidad con `torch.compile` y exportación a TensorRT/ONNX.
- Ejecución en fp16 y fp32 con paridad numérica frente al código original.
- Uso comercial permitido bajo licencia MIT.

## Casos de uso

- Identificación de especies en aplicaciones de biodiversidad: el modelo extrae características de imagen a partir de las cuales un clasificador kNN o una cabeza lineal puede predecir taxones; la resolución arbitraria permite trabajar con fotografías de campo de alta resolución.
- Búsqueda visual en catálogos biológicos: almacenar los embeddings pooled de millones de imágenes de museos o herbarios para recuperar imágenes similares por similitud coseno.
- Análisis de imágenes de trampas cámara o cámaras trampa en proyectos de seguimiento ecológico: inferencia rápida (1,32 ms por imagen 224x224 con `kernels`) que permite procesar grandes lotes en una GPU de consumo.
- Pipelines de investigación en iNaturalist o GBIF: generar características para agrupar observaciones, detectar duplicados o validar etiquetas comunitarias.
- Fine-tuning para tareas específicas de biología (segmentación por parches, clasificación de estadios larvarios, detección de especies invasoras): los tokens de parche y `hidden_states` sirven como base congelada para cabezas ligeras.
- Integración en sistemas de monitorización de cultivos o fauna con hardware modesto: el modelo cabe en GPUs de consumo (por ejemplo, RTX 5060 Ti 16 GB) y procesa imágenes de hasta 3000x4000 con 1,7 GiB (bioclip) o 2,9 GiB (bioclip-2) de memoria pico.
- Despliegue en entornos de investigación con requisitos de reproducibilidad: la verificación SHA-256 y la paridad numérica con el código original facilitan la auditoría de experimentos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre ImageNet-1k val con kNN top-1 (%) (k = 20, 10000 imágenes etiquetadas / 5000 de test, lado corto 256 con recorte central 224, similitud coseno):

| Variante | portable | portable fp32 | kernels |
|---|---|---|---|
| `bioclip` | 33,28 | 33,30 | 33,30 |
| `bioclip-2` | 56,62 | 56,52 | 56,62 |

Rendimiento de extracción de características a 224x224 (RTX 5060 Ti 16 GB):

| Modelo | Tiempo: original fp32 | original | portable | kernels | Aceleracion vs original | Memoria pico (MiB) portable | Memoria pico (MiB) kernels |
|---|---|---|---|---|---|---|---|
| `bioclip` | 6,21 ms | 5,21 ms | 2,26 ms | 1,32 ms | 3,9x | 235 / 270 | 172 / 210 |
| `bioclip-2` | 21,6 ms | 10,2 ms | 6,09 ms | 3,86 ms | 2,6x | 654 / 688 | 591 / 628 |

Arranque y primera llamada:

| Modelo | Carga (s): original | portable | kernels | Primera llamada (s): original | portable | kernels |
|---|---|---|---|---|---|---|
| `bioclip` | 1,21 | 1,58 | 1,60 | 0,06 | 0,03 | 0,02 |
| `bioclip-2` | 3,29 | 1,66 | 1,72 | 0,07 | 0,03 | 0,03 |

`torch.compile` y TensorRT a 224x224:

| Modelo | portable | compile | TensorRT fp16 | kernels | Preparacion compile | Preparacion ONNX + engine |
|---|---|---|---|---|---|---|
| `bioclip` | 2,26 ms | 2,47 ms | 1,13 ms | 1,32 ms | 6,53 s | 23,7 s |
| `bioclip-2` | 6,09 ms | 6,28 ms | 4,18 ms | 3,86 ms | 9,01 s | 31,9 s |

Paridad numérica con el código original: en CPU float32, max |diff| <= 0,002; en GPU float16, portable y kernels presentan mean |diff| <= 0,02 y p99 <= 0,17 sobre `last_hidden_state`.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16 a 224x224, entre 172 y 270 MiB para `bioclip` y entre 591 y 688 MiB para `bioclip-2` según backend.
- Entradas de gran tamaño: probado hasta 3000x4000 con 1,7 GiB (bioclip) o 2,9 GiB (bioclip-2) de memoria pico asignada en una RTX 5060 Ti 16 GB.
- GPU recomendadas: cualquier GPU CUDA con al menos 4 GB de VRAM para uso general en 224x224; RTX 4090, RTX 5060 Ti, A100 o H100 para lotes grandes y altas resoluciones.
- Cabe en GPU de consumo actual: RTX 5060 Ti 16 GB es la tarjeta de referencia en los benchmarks; tarjetas de 8 GB o más son suficientes para la mayoría de escenarios.
- Opciones de despliegue: librería `fastforks` (backends `portable` y `kernels`), `torch.compile`, exportación a ONNX y TensorRT; no se menciona soporte en la ficha para vLLM, llama.cpp, Ollama o TGI, que son orientados a texto.
- Latencia y throughput: 1,32 ms por imagen 224x224 en `bioclip` con `kernels` (3,9x frente al código original en fp32); 3,86 ms para `bioclip-2`.
- Nota de memoria: activar `stream=True` en CUDA mantiene los bloques del transformer en RAM de host paginada, dejando embeddings, pooling y salidas en GPU.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / entrada | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BioCLIP (`bioclip`) | CLIP ViT | Imagen H x W >= 1 | ImageNet-1k kNN top-1 33,30 % | MIT (pesos) | Pesos en HF (`imageomics/bioclip`) |
| BioCLIP 2 (`bioclip-2`) | CLIP ViT | Imagen H x W >= 1 | ImageNet-1k kNN top-1 56,62 % | MIT (pesos) | Pesos en HF (`imageomics/bioclip-2`) |
| CLIP ViT estándar | CLIP ViT | 224x224 típico | no disponible en la ficha | variable | Ampliamente disponible |
| BioCLIP texto (`bioclip-text`) | CLIP ViT + texto | Imagen + texto | no disponible en la ficha | MIT (pesos) | Pesos en HF |

No se dispone en la información proporcionada de resultados comparativos frente a alternativas concretas distintas de las variantes del propio BioCLIP.

## Limitaciones y advertencias

- Estos checkpoints son torres de imagen sin proyección: para clasificación zero-shot o búsqueda de texto es obligatorio cargar las variantes `bioclip-text` o `bioclip-2-text`.
- Este repositorio no aloja pesos; depende de la disponibilidad de los repositorios de Imageomics y de la verificación SHA-256.
- El paquete original está marcado como de uso de investigación; aunque la licencia MIT permite uso comercial, conviene revisar las cadenas de licencia antes de producción.
- En GPU fp16 la salida presenta errores numéricos medios de hasta 0,02 y p99 de 0,17 frente al código original en float32.
- Con `stream=True` en CUDA, la exportación y la reproducción de grafos de CUDA requieren que los pesos estén residentes en GPU.
- El backend `kernels` reproduce grafos de CUDA por forma de entrada pequeña y sin `hidden_states`; no se detalla cuál es el límite exacto de activaciones (la model card menciona aproximadamente 1M de activaciones).
- Las métricas publicadas son de kNN sobre ImageNet-1k val; no se han publicado resultados específicos de tareas biológicas en la información disponible.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/fastforks/bioclip
- Repositorio de pesos original BioCLIP: https://huggingface.co/imageomics/bioclip
- Repositorio de pesos original BioCLIP 2: https://huggingface.co/imageomics/bioclip-2
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels de fastforks: https://huggingface.co/fastforks/kernel-libs
- Código original de referencia (timm): https://github.com/huggingface/pytorch-image-models (commit `0df212b369a5`)
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Evidencia de licencia del modelo original: https://huggingface.co/imageomics/bioclip/blob/ce901ab3c6a913f9e9ef94ce6d27761069f4f01c/README.md
