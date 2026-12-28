# fastforks/inception-v3

## Resumen

Inception-v3 es una red neuronal convolucional para clasificación de imágenes publicada por Szegedy et al. en 2015, conocida por sus módulos Inception factorizados que reducen el coste computacional manteniendo capacidad representacional. Este repositorio de Hugging Face (`fastforks/inception-v3`) no aloja pesos: es una model card gestionada por el proyecto `fastforks` que descarga los pesos oficiales de `torchvision` y los verifica mediante SHA-256.

La ficha documenta la variante `inception_v3.tv_in1k@1`, entrenada sobre ImageNet-1k (ILSVRC 2012) con entrada fija de 299x299 píxeles y salida de logits para las 1.000 clases de ImageNet. El interés actual del repositorio está en las mediciones de rendimiento y memoria que incluye: compara la implementación original de PyTorch con los backends `portable` y `kernels` del framework `fastforks`, con aceleraciones de hasta 8,5x sobre el código original y 1,6x sobre el backend portable en una RTX 5060 Ti de 16 GB.

Es relevante para desarrolladores que integran clasificadores de imágenes en producción y necesitan estimaciones concretas de latencia, memoria y precisión (top-1 del 78,04 % en una muestra de 5.000 imágenes de validación) antes de elegir entre la implementación de referencia, `torch.compile`, TensorRT o los kernels CUDA especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN Inception-v3 (módulos Inception factorizados) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible; mediciones en fp16 y fp32 |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Codigo: BSD-3-Clause. Pesos: el autor no declara licencia separada; se asume BSD-3-Clause a partir del codigo. La model card indica "other / see-model-card" |
| Formato de pesos | `.pth` (PyTorch state dict) descargado desde download.pytorch.org |

## Arquitectura y entrenamiento

Inception-v3 es una red convolucional con módulos Inception factorizados: descompone convoluciones grandes (por ejemplo, 5x5 en dos 3x3) y utiliza convoluciones asimétricas (1x7 y 7x1) para reducir parámetros y operaciones sin perder anchura representacional. La entrada es fija a 299x299 píxeles (redimensionado al lado corto a 342 y recorte central), y la salida son logits para las 1.000 clases de ImageNet-1k. La model card no detalla el número de parámetros ni el número de capas.

Se entrena sobre ImageNet-1k (ILSVRC 2012). La model card no documenta el número de tokens de entrenamiento (no aplica en visión), la composición exacta del dataset ni si hubo técnicas de ajuste como RLHF o DPO. El repositorio de fastforks añade verificación de integridad mediante SHA-256 del checkpoint oficial `inception_v3_google-0cc3c7bd.pth` y comprobaciones de paridad frente al código original de `torchvision` en el commit fijado `1f1a920d685d`: error máximo de 0,002 en CPU fp32 y error medio de 0,02 con p99 de 0,08 en GPU fp16 para los backends `portable` y `kernels`.

## Capacidades

- Clasificación de imágenes RGB en 1.000 clases de ImageNet.
- Salida de logits (no probabilidades normalizadas); la API expone `top(k)` para las k clases más probables.
- Entrada fija 299x299 con redimensionado y recorte central; también medida a 224x224 en los benchmarks.
- Backends seleccionables: `portable`, `kernels` (kernels CUDA propios) y modo `auto`, que elige el mejor backend según las mediciones registradas.
- No soporta tool calling, agentes, generación de texto, visión generativa, audio ni multilingüismo: es exclusivamente clasificación de imágenes.

## Casos de uso

- Moderación de contenido en imágenes: el modelo devuelve los logits de las 1.000 clases de ImageNet en menos de 1 ms con el backend `kernels`, lo que permite filtrar lotes de imágenes por categorías sensibles con baja latencia.
- Clasificación de productos en catálogos de comercio electrónico: la salida de 1.000 clases se puede mapear a categorías propias del catálogo y el modelo cabe en 84 MiB de memoria pico con kernels, viable en nodos de inferencia compartidos.
- Etiquetado automático de grandes volúmenes de datos: a 0,93 ms por imagen en GPU RTX 5060 Ti con el backend `kernels`, es adecuado para procesar millones de imágenes de entrenamiento o datos de archivo.
- Pipeline de control de calidad visual: como etapa previa de filtrado o verificación de tipo de objeto antes de un modelo más pesado, reduciendo el coste total de la cadena de inferencia.
- Investigación en visión por computador: referencia consolidada con pesos oficiales verificados por hash y paridad frente a `torchvision`, útil como línea base en comparativas.
- Despliegue en entornos con poca memoria: con 84 MiB de memoria pico (backend `kernels`) y arranque de 1,08 s, cabe en GPU de consumo y permite múltiples instancias por dispositivo.
- Clasificación en tiempo real en vídeo: la latencia sub-milisegundo en GPU deja margen para procesar varios fotogramas por milisegundo en un único dispositivo.

## Benchmarks y rendimiento

| Variante | Dataset | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|---|
| `inception_v3.tv_in1k` | ImageNet-1k val, 5000 imágenes, top-1 / top-5 % | 78,00 / 93,50 | 77,98 / 93,52 | 77,98 / 93,48 | 78,04 / 93,44 | 78,04 / 93,56 |

| Modelo | Entrada | Tiempo (ms) original fp32 | Original | Portable | Kernels | Aceleración kernels vs original | vs portable |
|---|---|---|---|---|---|---|---|
| `inception_v3.tv_in1k` | 224x224 | 7,88 | 10,3 | 1,46 | 0,930 | 8,5x | 1,6x |

| Modelo | Carga (s): original / portable / kernels | Primera llamada (s): original / portable / kernels |
|---|---|---|
| `inception_v3.tv_in1k` | 1,62 / 0,93 / 1,08 | 0,40 / 0,08 / 0,04 |

| Modelo | Entrada | Portable | torch.compile | TensorRT (fp16) | Kernels | Preparación compile | Preparación ONNX + engine | Memoria pico portable (MiB, alloc/reserved) | Compile | Kernels | TensorRT |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `inception_v3.tv_in1k` | 224x224 | 1,46 ms | 3,03 ms | 0,685 ms | 0,930 ms | 8,61 s | 22,4 s | 113 / 156 | 152 / 184 | 84 / 116 | 184 / 234 |

Comprobación de paridad con el código original: en CPU fp32, error máximo de 0,002; en GPU fp16 (por defecto), error medio de 0,02 y p99 de 0,08 en los logits para `portable` y `kernels`. Todas las mediciones se realizaron en una NVIDIA GeForce RTX 5060 Ti de 16 GB (sm_120), con torch 2.14.1+cu130 y fastforks 939adfe8 (2026-11-06) y 7c91993 (2026-10-31) para portable fp32.

## Requisitos de hardware

- Memoria pico medida en RTX 5060 Ti 16 GB: 113 MiB asignados / 156 MiB reservados (portable), 84 / 116 MiB (kernels), 152 / 184 MiB (torch.compile), 184 / 234 MiB (TensorRT); la medición completa a 299x299 en portable fp16 indica 0,1 GiB pico asignado y 0,2 GiB reservado.
- Cabe en cualquier GPU de consumo moderna con al menos 1 GB de VRAM; también es viable en CPU con el backend portable (no se publican latencias de CPU).
- GPU de referencia utilizada: NVIDIA GeForce RTX 5060 Ti de 16 GB (sm_120), driver reciente de NVIDIA.
- El backend `kernels` requiere un kernel precompilado para la arquitectura de la GPU, descargado de https://huggingface.co/fastforks/kernel-libs en el primer uso; si no existe, lanza `BackendUnavailableError` y no hace fallback silencioso.
- Opciones de despliegue: framework `fastforks` (pip install fastforks), `torchvision` original, `torch.compile` y TensorRT vía exportación ONNX + engine.
- Rendimiento: 0,930 ms por imagen a 224x224 con kernels (1,46 ms portable, 0,685 ms TensorRT fp16, 3,03 ms con torch.compile); a 299x299 el peak asignado es de 0,1 GiB en portable.
- Coste de puesta en marcha: carga de 0,93 s (portable) a 1,62 s (original); primera llamada de 0,04 s en kernels frente a 0,40 s en el original. Compilar con `torch.compile` requiere 8,61 s en frío; construir ONNX + engine de TensorRT, 22,4 s.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/entrada | Precisión top-1 (ImageNet-1k) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inception-v3 (fastforks) | CNN Inception factorizada | no disponible | 299x299 fija | 78,04 % (muestra de 5.000 imágenes val) | Código BSD-3-Clause; pesos sin licencia separada declarada | Repo de model card; pesos oficiales de torchvision |
| ResNet-50 (torchvision original) | CNN residual | no disponible en esta ficha | 224x224 | no disponible en esta ficha | BSD-3-Clause (asumida de código) | Disponible como pesos oficiales |
| EfficientNet-B0 (torchvision original) | CNN escalada por compound scaling | no disponible en esta ficha | 224x224 | no disponible en esta ficha | BSD-3-Clause (asumida de código) | Disponible como pesos oficiales |

La model card de fastforks no incluye comparativas con otros modelos; las alternativas de la tabla se citan por categoría (clasificadores ImageNet-1k de torchvision) sin datos de rendimiento propios de este repositorio.

## Limitaciones y advertencias

- El repositorio no contiene pesos: la descarga se realiza desde los enlaces oficiales de PyTorch, por lo que la disponibilidad y los hashes dependen de terceros.
- La licencia de los pesos no está declarada por los autores; se asume BSD-3-Clause por analogía con el código de `torchvision`. Para uso comercial conviene revisar la declaración original antes de desplegar.
- La tarjeta se describe como "research-use package"; no hay garantías explícitas de idoneidad para producción.
- Entrada fija 299x299 con un preprocesado específico (redimensionado al lado corto a 342 y recorte central); variaciones en el preprocesado degradan la precisión.
- El modelo está entrenado sobre ImageNet-1k y hereda los sesgos de ese dataset en clases de personas, objetos y escenas.
- Riesgo de alucinación de clases: como cualquier clasificador cerrado, asigna siempre una de las 1.000 clases aunque la imagen no encaje en ninguna, por lo que no devuelve "desconocido".
- No hay cuantizaciones documentadas (INT8, GGUF); las únicas precisiones medidas son fp16 y fp32.
- El backend `kernels` depende de disponibilidad de un binario precompilado para la GPU del usuario y de un driver reciente; en arquitecturas sin kernel lanzará error en lugar de degradar.
- Las mediciones de rendimiento proceden de una única GPU (RTX 5060 Ti, sm_120); no hay datos de A100, H100 ni CPU.

## Enlaces

- Repositorio de model card en Hugging Face: https://huggingface.co/fastforks/inception-v3
- Librería de kernels para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Código del framework fastforks: https://github.com/kleinicke/fastforks
- `card.toml` con los hashes SHA-256 completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/inception_v3/card.toml
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Checkpoint oficial de los pesos: https://download.pytorch.org/models/inception_v3_google-0cc3c7bd.pth
- Código original de torchvision (commit fijado): https://github.com/pytorch/vision
- Licencia del código de torchvision: https://github.com/pytorch/vision/blob/1f1a920d685d46dfbe187934b785b7ecb7a182f2/LICENSE
