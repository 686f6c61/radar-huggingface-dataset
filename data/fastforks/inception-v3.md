# fastforks/inception-v3

## Resumen

Inception-v3 es una arquitectura de red neuronal convolucional para clasificación de imágenes publicada originalmente por Szegedy et al. en 2015. Este repositorio de Hugging Face, `fastforks/inception-v3`, no contiene pesos propios: es una model card que documenta cómo el framework fastforks descarga los pesos originales de PyTorch y los verifica mediante SHA-256. El modelo resuelve clasificación de imágenes en ImageNet-1k (1000 clases) a partir de una única imagen RGB de 299x299 píxeles.

La relevancia de esta ficha no está en el modelo en sí, que es un clásico de 2015, sino en el ecosistema fastforks que lo envuelve: ofrece backends `portable` y `kernels` (kernels CUDA propios) con mediciones reproducibles de latencia, memoria y precisión, además de comprobaciones de paridad frente al código original de `pytorch/vision`. Para desarrolladores que necesitan un clasificador de imágenes estable, bien medido y con licencia permisiva, esta variante resulta útil como referencia.

El modelo es una CNN con módulos inception factorizados, entrada fija de 299x299, salida de logits sobre ImageNet-1k y licencia BSD-3-Clause asumida a partir del código original. No es un modelo generativo ni multilingüe: es un clasificador de imágenes puro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con modulos inception factorizados (Inception-v3) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen, entrada fija 299x299) |
| Tipos de cuantizacion | fp32 y fp16 (probados); otras no documentadas |
| Idiomas soportados | no aplica (clasificacion de imagenes, etiquetas ImageNet-1k en ingles) |
| Licencia | BSD-3-Clause (codigo); pesos sin licencia separada declarada, uso comercial permitido segun la card |
| Formato de pesos | `.pth` (PyTorch, `inception_v3_google-0cc3c7bd.pth`), descargado desde download.pytorch.org |
| Variante | `inception_v3.tv_in1k@1` |
| SHA-256 (prefijo) | `0cc3c7bd7505` |
| Entrada | RGB fija 299x299 (resize lado corto 342 + center crop) |
| Salida | logits de 1000 clases ImageNet-1k |
| Backends | `portable`, `kernels` (CUDA propio) |
| Libreria | fastforks |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

Inception-v3 es una red convolucional que introduce módulos inception factorizados, es decir, convoluciones de distinto tamaño (1x1, 3x3, 5x5) descompuestas en operaciones más pequeñas para reducir el coste computacional manteniendo la capacidad representacional. La entrada es fija de 299x299 píxeles y la salida es un vector de logits sobre las 1000 clases de ImageNet-1k. No emplea mecanismos de atención ni arquitecturas híbridas.

El entrenamiento original se realizó sobre ImageNet-1k (ILSVRC 2012 classification). La model card no detalla el número de tokens ni composición del dataset más allá de esa referencia, ni menciona RLHF, DPO ni etapas de alineación, algo esperable en un clasificador supervisado. La innovación destacable en este repositorio no es la arquitectura, sino la infraestructura de verificación: paridad numérica frente al código original (máx. |diff| ≤ 0.002 en CPU fp32; media ≤ 0.02 y p99 ≤ 0.08 en GPU fp16) y kernels CUDA propios (`cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`) que aceleran la inferencia.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k a partir de una imagen RGB.
- Salida de logits crudos y utilidades de top-k (`result.top(5)`).
- Ejecución en CPU (fp32) y GPU (fp16) con backend `portable`.
- Ejecución acelerada con backend `kernels` en GPUs NVIDIA compatibles (requiere kernel precompilado para la arquitectura y driver reciente).
- Modo `auto` que selecciona el mejor backend disponible según mediciones registradas.
- Verificación de integridad de pesos mediante SHA-256.
- No soporta tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni capacidades multilingües.

## Casos de uso

- Moderación de contenido visual: clasificar imágenes entrantes en categorías ImageNet para filtrar contenido inapropiado antes de revisión humana, aprovechando la latencia baja (0.685 ms con TensorRT fp16 en RTX 5060 Ti).
- Etiquetado automático de catálogos de producto: asignar categorías gruesas (animales, vehículos, objetos cotidianos) a imágenes de e-commerce como paso previo a un clasificador específico de dominio.
- Preprocesamiento en pipelines de visión: usar los logits como features o como filtro rápido antes de modelos más pesados, dado el bajo coste de memoria (118 MiB asignados con backend `kernels`).
- Detección de imágenes fuera de distribución: comparar la confianza top-1 frente a un umbral para descartar imágenes que no encajan en el dominio esperado.
- Benchmarking de hardware y frameworks: servir como referencia estable y reproducible (paridad verificada, protocolo documentado) para medir GPUs, drivers o compiladores.
- Prototipado rápido en investigación: validar pipelines de clasificación con un modelo conocido y licencia permisiva antes de invertir en entrenamiento propio.
- Clasificación en dispositivos con GPU consumer: desplegar en RTX 4090, RTX 5060 Ti u otras GPUs de gama media con fp16 y obtener throughput alto gracias a los kernels optimizados.

## Benchmarks y rendimiento

Precisión en ImageNet-1k val (5000 imágenes aleatorias, top-1 / top-5 %):

| Variante | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `inception_v3.tv_in1k` | 78.00 / 93.50 | 77.98 / 93.52 | 77.98 / 93.48 | 78.04 / 93.44 | 78.04 / 93.56 |

Latencia y memoria (entrada 224x224, RTX 5060 Ti 16 GB, sm_120):

| Modelo | Tiempo original fp32 | Original | Portable | Kernels | Aceleración kernels vs original | vs portable | Memoria pico asignada/reservada (MiB): original / portable / kernels |
|---|---|---|---|---|---|---|---|
| `inception_v3.tv_in1k` | 7.88 ms | 10.3 ms | 5.13 ms | 1.31 ms | 6.0x | 3.9x | 185/206 · 120/164 · 118/208 |

Otras mediciones:

| Configuracion | Tiempo | Memoria pico (MiB) | Preparacion |
|---|---|---|---|
| Portable | 5.13 ms | 120 / 164 | — |
| torch.compile | 3.03 ms | 152 / 184 | 8.61 s (primera llamada en frio) |
| TensorRT fp16 | 0.685 ms | 184 / 234 | 22.4 s (ONNX + build) |
| Kernels | 1.31 ms | 118 / 208 | — |

Arranque y primera llamada:

| Modelo | Carga (s): original / portable / kernels | Primera llamada (s): original / portable / kernels |
|---|---|---|
| `inception_v3.tv_in1k` | 1.62 / 1.70 / 2.10 | 0.40 / 0.10 / 0.05 |

## Requisitos de hardware

- VRAM estimada: ~120 MiB asignados en fp16 con backend portable; ~118 MiB con kernels; ~185 MiB en fp32 original.
- GPU recomendadas: cualquier NVIDIA con soporte CUDA reciente; los benchmarks se realizaron en RTX 5060 Ti 16 GB (sm_120). Para el backend `kernels` se requiere un kernel precompilado para la arquitectura de la GPU; si no existe, se lanza `BackendUnavailableError` sin fallback silencioso.
- Cabe holgadamente en GPUs consumer (RTX 3060, 4060, 4090, etc.) e incluso en CPU en fp32.
- Opciones de despliegue: fastforks (`classification.load`), PyTorch nativo, torch.compile, TensorRT (via ONNX) y backend `kernels`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen).
- Latencia: 0.685 ms con TensorRT fp16, 1.31 ms con kernels, 3.03 ms con torch.compile, 5.13 ms con portable en la RTX 5060 Ti a 224x224. A 299x299 el consumo es mayor (0.1 GiB pico asignado, 0.2 reservado con portable fp16).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inception-v3 (fastforks) | no disponible | 299x299 | 78.0 % | BSD-3-Clause (codigo) | Hugging Face + PyTorch Hub |
| ResNet-50 | no disponible en esta ficha | 224x224 | no disponible | BSD-3-Clause | PyTorch Hub |
| EfficientNet-B0 | no disponible en esta ficha | 224x224 | no disponible | Apache 2.0 | PyTorch Hub / timm |
| MobileNetV3 | no disponible en esta ficha | 224x224 | no disponible | BSD-3-Clause | PyTorch Hub |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada; la comparativa se limita a la disponibilidad y licencia. Para una comparación numérica rigurosa habría que consultar las model cards de cada alternativa.

## Limitaciones y advertencias

- Es un clasificador cerrado de 1000 clases ImageNet-1k: no genera texto, no razona y no responde a instrucciones.
- Riesgo de sesgo heredado de ImageNet: las etiquetas y la distribución del dataset original condicionan los errores del modelo.
- Entrada fija de 299x299: no admite resoluciones arbitrarias ni imágenes múltiples por llamada.
- No hay licencia separada declarada para los pesos; la card asume BSD-3-Clause a partir del código original. Conviene verificar antes de uso comercial en producción.
- El repositorio no aloja pesos: depende de la disponibilidad de download.pytorch.org y de la verificación SHA-256.
- El backend `kernels` requiere GPU NVIDIA compatible y driver reciente; si no hay kernel precompilado, falla explícitamente.
- No hay información sobre calibración, cuantización int8 ni despliegue en dispositivos sin CUDA más allá de CPU fp32.
- Solo 11 descargas y 0 likes en el momento de la consulta: ecosistema joven, menor soporte comunitario que alternativas consolidadas.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/inception-v3
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels backend: https://huggingface.co/fastforks/kernels
- Card TOML: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/inception_v3/card.toml
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Pesos originales: https://download.pytorch.org/models/inception_v3_google-0cc3c7bd.pth
- Codigo original (pytorch/vision, commit 1f1a920d685d): https://github.com/pytorch/vision
- Licencia del codigo original: https://github.com/pytorch/vision/blob/1f1a920d685d46dfbe187934b785b7ecb7a182f2/LICENSE
