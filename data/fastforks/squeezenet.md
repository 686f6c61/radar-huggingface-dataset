# fastforks/squeezenet

## Resumen

SqueezeNet 1.1 es una red neuronal convolucional para clasificación de imágenes en ImageNet-1k, publicada originalmente por Iandola et al. en 2016. Su rasgo distintivo es el uso de módulos fire, que combinan una convolución de compresión 1x1 (squeeze) con una expansión paralela de convoluciones 1x1 y 3x3, reduciendo drásticamente el número de parámetros frente a arquitecturas como AlexNet manteniendo una precisión comparable. Este repositorio, `fastforks/squeezenet`, no contiene pesos: es una model card que documenta cómo el paquete `fastforks` descarga los pesos originales de PyTorch Vision, los verifica mediante SHA-256 y ofrece tres backends de inferencia (portable, kernels CUDA propios y torch.compile/TensorRT).

El modelo está pensado para clasificación de imágenes RGB de 224x224 con salida de logits sobre las 1000 clases de ImageNet-1k. La relevancia actual no está en la arquitectura en sí, sino en la infraestructura de despliegue que documenta: mediciones de latencia, memoria y precisión en una RTX 5060 Ti, kernels CUDA propios con aceleraciones de hasta 4,7x frente al backend portable, y comprobaciones de paridad numérica contra el código original.

La ficha cubre la variante `squeezenet1_1.tv_in1k@1`, la única disponible en este repositorio, con licencia de código BSD-3-Clause y uso comercial permitido según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con modulos fire (squeeze 1x1 + expand 1x1/3x3), SqueezeNet 1.1 |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen, entrada fija 224x224) |
| Tipos de cuantizacion | no disponible; se documentan fp32 y fp16 |
| Idiomas soportados | no aplica (vision); etiquetas de clase en ingles (ImageNet-1k) |
| Licencia | codigo BSD-3-Clause; pesos sin licencia separada declarada por los autores; uso comercial permitido segun la model card |
| Formato de pesos | `.pth` (PyTorch), descargados desde download.pytorch.org y verificados por SHA-256 |

## Arquitectura y entrenamiento

SqueezeNet 1.1 es una CNN feed-forward compuesta por módulos fire. Cada módulo aplica una convolución 1x1 de compresión seguida de una expansión con convoluciones 1x1 y 3x3 en paralelo cuyas salidas se concatenan. La versión 1.1 reduce el número de filtros en los módulos fire respecto a la 1.0. La entrada es fija: redimensionado con lado corto 256 y recorte central a 224x224. La salida son logits de 1000 clases.

El entrenamiento se realizó sobre ImageNet-1k (ILSVRC 2012). La model card no detalla el número de tokens (no aplica), la composición del dataset más allá de ImageNet-1k, ni si hubo ajuste fino con RLHF/DPO (no aplica en visión). La innovación documentada en este repositorio es de despliegue: kernels CUDA propios (`cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`) que aceleran la inferencia, con verificación de paridad numérica contra el código original (CPU fp32: max |diff| <= 0.002; GPU fp16: mean |diff| <= 0.02, p99 <= 0.08).

## Capacidades

- Clasificación de imágenes RGB en las 1000 clases de ImageNet-1k, con salida de logits.
- Extracción de top-k clases mediante `result.top(k)`.
- Tres backends de inferencia: `portable` (PyTorch estándar), `kernels` (kernels CUDA propios) y compilación con torch.compile o TensorRT.
- Selección automática de backend con `mode="auto"`, que elige `kernels` cuando puede ejecutarse y registra la decisión.
- Verificación de integridad de pesos mediante SHA-256 antes de la carga.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un clasificador de imagen).
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Clasificación de imágenes en lote para etiquetado automático de catálogos: el modelo procesa imágenes de 224x224 con una latencia de 0,376 ms por imagen en el backend `kernels` sobre RTX 5060 Ti, lo que permite etiquetar grandes volúmenes con coste computacional mínimo.
- Preprocesado en pipelines de visión por computador: usar los logits de ImageNet como características de entrada para un clasificador posterior o para filtrar imágenes antes de un modelo mayor.
- Moderación de contenido preliminar: descartar o marcar imágenes por categoría (por ejemplo, detectar clases relacionadas con armas o contenido no deseado) antes de una revisión más fina.
- Prototipado rápido en entornos con GPU de consumo: con 0,0 GiB de memoria pico asignada en fp16 y 224x224, cabe en cualquier GPU consumer moderna, incluidas las de gama baja.
- Despliegue en producción con TensorRT: la model card reporta 0,214 ms por imagen con TensorRT fp16, adecuado para servicios de clasificación de baja latencia.
- Benchmarking y validación de infraestructura: servir como modelo de referencia para comparar el rendimiento de distintos backends (portable, kernels, torch.compile, TensorRT) en una GPU concreta.
- Educación y experimentación: arquitectura ligera y bien documentada para estudiar módulos fire y técnicas de compresión de modelos.

## Benchmarks y rendimiento

Precisión en ImageNet-1k val (5000 imágenes aleatorias, top-1 / top-5 en %):

| Variante | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `squeezenet1_1.tv_in1k` | 59,02 / 81,26 | 58,98 / 81,28 | 59,18 / 81,32 | 59,22 / 81,34 | 59,18 / 81,30 |

Latencia y memoria (entrada 224x224, RTX 5060 Ti 16 GB, sm_120):

| Modelo | Tiempo original fp32 | Original | Portable | Kernels | Aceleración kernels vs original | Aceleración kernels vs portable | Memoria pico (MiB, asignada/reservada) original / portable / kernels |
|---|---|---|---|---|---|---|---|
| `squeezenet1_1.tv_in1k` | 1,72 ms | 2,63 ms | 1,78 ms | 0,376 ms | 4,6x | 4,7x | 10/30 · 7/28 · 8/12 |

Arranque y primera llamada:

| Modelo | Carga (s) original / portable / kernels | Primera llamada (s) original / portable / kernels |
|---|---|---|
| `squeezenet1_1.tv_in1k` | 1,09 / 1,19 / 1,33 | 0,37 / 0,06 / 0,08 |

torch.compile y TensorRT:

| Modelo | Entrada | Portable | Compile | TensorRT (fp16) | Kernels | Preparación compile (primera llamada en frío) | ONNX + build del engine |
|---|---|---|---|---|---|---|---|
| `squeezenet1_1.tv_in1k` | 224x224 | 1,78 ms | 1,13 ms | 0,214 ms | 0,376 ms | 4,49 s | 9,10 s |

Memoria pico (asignada/reservada, MiB): portable 7/28, compile 39/48, kernels 8/12, TensorRT 38/40.

## Requisitos de hardware

- VRAM estimada: 0,0 GiB de memoria pico asignada en fp16 con 224x224 (backend portable), segun la model card.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; las mediciones se realizaron en una RTX 5060 Ti 16 GB (sm_120).
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna; el modelo es extremadamente ligero.
- Opciones de despliegue: paquete `fastforks` (`pip install fastforks`), backends `portable` y `kernels`; también torch.compile y TensorRT según las mediciones documentadas. El backend `kernels` requiere un kernel precompilado para la arquitectura de la GPU, descargado desde `fastforks/kernels` en el primer uso, y un driver NVIDIA reciente; si no existe, lanza `BackendUnavailableError` sin fallback silencioso.
- Latencia y throughput: 0,376 ms por imagen con `kernels`, 0,214 ms con TensorRT fp16, 1,78 ms con portable y 1,13 ms con torch.compile en RTX 5060 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Precisión ImageNet-1k top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SqueezeNet 1.1 (este repo) | no disponible | 224x224 fija | 59,02 % (original fp32) | BSD-3-Clause (código) | Hugging Face vía fastforks |
| MobileNetV2 | no disponible en esta ficha | 224x224 | no disponible | BSD-3-Clause (código, PyTorch Vision) | PyTorch Vision |
| ResNet-18 | no disponible en esta ficha | 224x224 | no disponible | BSD-3-Clause (código, PyTorch Vision) | PyTorch Vision |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada; la comparativa se limita a señalar que SqueezeNet 1.1 prioriza un número reducido de parámetros y baja latencia frente a arquitecturas más profundas como ResNet-18 o MobileNetV2, a costa de una precisión top-1 inferior (59 % frente a valores típicamente superiores en esas arquitecturas, no verificados aquí).

## Limitaciones y advertencias

- Precisión limitada: 59,02 % top-1 en ImageNet-1k, inferior a arquitecturas más modernas; no apto para tareas que requieran alta exactitud.
- Entrada fija de 224x224: no admite resoluciones variables sin redimensionado y recorte previos.
- Dominio restringido: entrenado solo en ImageNet-1k; el rendimiento puede degradarse en dominios alejados de las imágenes naturales de esa base de datos.
- Sesgos: no documentados en la model card; ImageNet-1k presenta sesgos conocidos de representación y etiquetado que el modelo hereda.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo siempre produce una de las 1000 clases, incluso para imágenes fuera de distribución.
- Licencia: el código es BSD-3-Clause; los autores no declaran una licencia separada para los pesos. La model card indica uso comercial permitido, pero conviene revisar la evidencia de licencia antes de un uso en producción.
- El repositorio no aloja pesos: depende de la disponibilidad de download.pytorch.org y de la verificación SHA-256.
- El backend `kernels` requiere una GPU con kernel precompilado y driver reciente; no hay fallback silencioso a portable.
- No soporta texto, audio ni tareas multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/squeezenet
- Repositorio del paquete fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Codigo original (PyTorch Vision, commit 1f1a920d685d): https://github.com/pytorch/vision
- Licencia de PyTorch Vision: https://github.com/pytorch/vision/blob/1f1a920d685d46dfbe187934b785b7ecb7a182f2/LICENSE
- Pesos originales: https://download.pytorch.org/models/squeezenet1_1-b8a52dc0.pth
- Card TOML con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/squeezenet/card.toml
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
