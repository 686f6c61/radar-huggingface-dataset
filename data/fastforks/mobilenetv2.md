# fastforks/mobilenetv2

## Resumen

`fastforks/mobilenetv2` es un repositorio de tipo model card que distribuye, a través de la librería `fastforks`, el clasificador de imágenes MobileNetV2 original (Sandler et al., 2018) con pesos preentrenados en ImageNet-1k y extraídos de `torchvision`. No aloja los pesos en Hugging Face: el repositorio contiene la tarjeta con enlaces a los archivos originales de PyTorch y sus hashes SHA-256 para verificación. La variante disponible es `mobilenet_v2.tv2_in1k@1`.

MobileNetV2 es una red convolucional ligera basada en bloques de residuos invertidos con cuellos de botella lineales, pensada para inferencia en dispositivos con recursos limitados. En este caso, `fastforks` añade backends propios (`portable` y `kernels`) que reimplementan la ejecución sobre CUDA y compiten en latencia con el código original de PyTorch. Es relevante porque ofrece una forma reproducible de ejecutar un clasificador estándar de 224x224 con aceleración por kernels CUDA y verificación de paridad numérica frente a la implementación de referencia.

La tarea es clasificación de imagen única en las 1000 clases de ImageNet-1k, con salida de logits. La licencia del código es BSD-3-Clause, mientras que la licencia de los pesos no está declarada de forma independiente por los autores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN MobileNetV2 (residuos invertidos, cuellos de botella lineales) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 224x224 px |
| Tipos de cuantizacion | fp16 y fp32 (medidos); no se documentan otros formatos |
| Idiomas soportados | no disponible (modelo de visión, sin idioma) |
| Licencia | Código BSD-3-Clause; licencia de pesos no declarada por los autores (la tarjeta cita `see-model-card`) |
| Formato de pesos | `.pth` (PyTorch) descargado desde `download.pytorch.org`; no hay safetensors ni GGUF |
| Variante | `mobilenet_v2.tv2_in1k@1` |
| Backends | `portable` y `kernels` (CUDA) |
| Hardware probado | RTX 5060 Ti 16 GB (sm_120), CUDA |
| Dataset de entrenamiento | ImageNet-1k (ILSVRC 2012 classification) |
| Salida | Logits de 1000 clases |

## Arquitectura y entrenamiento

MobileNetV2 propone bloques de residuos invertidos: expanden la representación con una convolución 1x1, aplican una convolución en profundidad 3x3 y proyectan de vuelta con otra 1x1 sin no linealidad (cuello de botella lineal), preservando información en dimensiones bajas. El diseño reduce operaciones y parámetros frente a convoluciones estándar, lo que lo hace adecuado para despliegue en dispositivos con presupuesto reducido.

Los pesos proceden de `torchvision` (`mobilenet_v2.tv2_in1k`, archivo `mobilenet_v2-7ebf99e0.pth`). No se documentan detalles adicionales del preentrenamiento (número de épocas, recetas de aumento de datos, uso de destilación o regularización) en la información disponible. `fastforks` no reentrena el modelo: reimplementa la ejecución en sus backends propios (`portable` y `kernels`, con kernels CUDA como `cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`, `torch_resize` y `dw_conv`) y verifica paridad numérica frente a la salida del código original (en CPU fp32, diferencia máxima ≤ 0,002; en GPU fp16, error medio ≤ 0,02 y p99 ≤ 0,08 sobre los logits).

## Capacidades

- Clasificación de imagen en las 1000 clases de ImageNet-1k con salida de logits y método para obtener el top-5.
- Preprocesado fijado: redimensionado por el lado corto a 232 px y recorte central a 224x224 RGB.
- Ejecución en GPU con precisión fp16 por defecto y fp32 opcional.
- Dos backends seleccionables: `portable` (implementación portable de PyTorch) y `kernels` (kernels CUDA propios), con modo `auto` que elige `kernels` cuando puede ejecutarse.
- Integración con `torch.compile` y exportación a ONNX con construcción de motor TensorRT documentadas.
- No soporta tool calling, agentes, generación de texto, visión general ni capacidades multilingües: es un clasificador de imagen por lotes unitarios.

## Casos de uso

- Moderación de contenido en pipelines de imágenes: clasificar automáticamente fotografías subidas por usuarios en clases de ImageNet y filtrar categorías no permitidas antes de almacenarlas o publicarlas.
- Clasificación de producto en catálogos de comercio electrónico: usar las clases de ImageNet como etiquetado preliminar de fotos de producto para enrutar a revisión humana o a taxonomías internas.
- Organización automática de galerías fotográficas: etiquetar lotes de imágenes con top-5 y agrupar por clase de forma heurística; el coste computacional es bajo (menos de 1 ms por imagen en `kernels`).
- Validación de pipelines de visión en CI: servir como referencia rápida de clasificación con paridad numérica comprobada frente a `torchvision`, útil para detectar regresiones al actualizar librerías CUDA o drivers.
- Prototipado de sistemas de análisis visual en borde: el diseño ligero de MobileNetV2 permite embebieron en dispositivos con GPU integrada o inferencia en fp16, clasificando frames o capturas puntuales.
- Detección de imágenes fuera de dominio: usar la distribución de logits y la confianza del top-1 como señal para descartar entradas que no pertenecen a ninguna categoría clara antes de un clasificador específico.
- Benchmark de kernels CUDA: comparar el rendimiento y la precisión del backend `kernels` frente a `portable`, `torch.compile` y TensorRT en RTX 5060 Ti para decidir el despliegue.

## Benchmarks y rendimiento

Precisión en ImageNet-1k val (5000 imágenes aleatorias, top-1 / top-5 %):

| Variante | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `mobilenet_v2.tv2_in1k` | 73,72 / 91,16 | 73,72 / 91,14 | 73,88 / 91,20 | 73,82 / 91,18 | 73,88 / 91,18 |

Latencia y memoria en clasificación con entrada sintética 224x224 (RTX 5060 Ti 16 GB, sm_120):

| Modelo | Entrada | Original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Aceleración kernels vs portable | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|---|---|---|
| `mobilenet_v2.tv2_in1k` | 224x224 | 3,60 | 5,14 | 0,697 | 0,457 | 7,9x | 1,5x | 73 / 92 | 43 / 72 |

Arranque y primera llamada:

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `mobilenet_v2.tv2_in1k` | 1,23 | 0,74 | 0,80 | 1,65 | 0,35 | 0,04 |

`torch.compile` y TensorRT:

| Modelo | Entrada | Portable (ms) | Compile (ms) | TensorRT fp16 (ms) | Kernels (ms) | Preparación compile (s) | Preparación ONNX + engine (s) |
|---|---|---|---|---|---|---|---|
| `mobilenet_v2.tv2_in1k` | 224x224 | 0,697 | 1,82 | 0,261 | 0,457 | 6,56 | 16,3 |

Memoria pico (alloc / reserved, MiB) con TensorRT: 76 / 84 (motor + torch). En `compile`: 77 / 92.

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K) por tratarse de un modelo de clasificación de imagen.

## Requisitos de hardware

- VRAM: el pico asignado es de 43 MiB con el backend `kernels` y 73 MiB con `portable` en RTX 5060 Ti; la memoria reservada llega a 72-92 MiB. Es un modelo que cabe en cualquier GPU mínima con CUDA.
- GPU recomendadas: cualquier NVIDIA con soporte CUDA reciente; los kernels propios requieren un binario precompilado para la arquitectura (descargado de `fastforks/kernel-libs`). RTX 5060 Ti 16 GB es el hardware de referencia medido.
- Consumer GPU: sí, cabe en GPU de gama baja y también es ejecutable en CPU en fp32.
- Despliegue: `pip install fastforks` con `classification.load("mobilenet_v2.tv2_in1k")`; el backend `kernels` usa kernels CUDA propios y el `portable` usa PyTorch. Se documentan `torch.compile` y exportación a ONNX + TensorRT. No se documentan soporte de vLLM, llama.cpp, Ollama ni TGI, que están orientados a LLM.
- Latencia y throughput: 0,457 ms por imagen con `kernels`, 0,697 ms con `portable` y 0,261 ms con TensorRT fp16 en la configuración medida; la primera llamada con `kernels` es de 0,04 s.
- Si no hay kernel precompilado para la arquitectura de la GPU, el backend `kernels` lanza `BackendUnavailableError` y no realiza fallback silencioso.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Entrada | Top-1 ImageNet (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `fastforks/mobilenetv2` (`mobilenet_v2.tv2_in1k`) | CNN MobileNetV2 | no disponible en la ficha | 224x224 fija | 73,72 % (medido fp16/fp32 original) | Código BSD-3-Clause; pesos sin licencia explícita | Hugging Face (solo tarjeta) + `download.pytorch.org` |
| `torchvision.models.mobilenet_v2` | CNN MobileNetV2 | no disponible en la ficha | 224x224 | 73,72 % | BSD-3-Clause (código) | `torchvision` (referencia original) |
| MobileNetV3 (torchvision) | CNN con búsqueda de arquitectura | no disponible en la ficha | 224x224 | no disponible en esta ficha | BSD-3-Clause (código) | `torchvision` |
| ResNet-50 (torchvision) | CNN residual | no disponible en la ficha | 224x224 | no disponible en esta ficha | BSD-3-Clause (código) | `torchvision` |

La ficha no incluye datos de los comparables más allá de lo indicado; la única comparación con números disponibles es la precisión del propio MobileNetV2 frente a la implementación original de PyTorch.

## Limitaciones y advertencias

- El repositorio no contiene pesos: solo la tarjeta, los enlaces y los hashes SHA-256. La descarga depende de `download.pytorch.org` y de `fastforks/kernel-libs`.
- Los pesos no tienen licencia declarada por los autores; la tarjeta asume BSD-3-Clause a partir del código. Antes de un uso comercial hay que verificar la licencia de los archivos de pesos en origen.
- Modelo de clasificación de 1000 clases de ImageNet: no genera texto, no hace detección de objetos con cajas, no genera descripciones ni procesa múltiples imágenes por muestra en la interfaz documentada.
- Entrada fija de 224x224 tras redimensionado a 232 px por el lado corto y recorte central; las partes de la imagen fuera del recorte se descartan.
- Precisión de ~73,7 % top-1, con confusiones esperables en clases finas y sensibilidad a dominio desplazado (el modelo está entrenado en ImageNet-1k y puede degradarse en imágenes médicas, satelitales o de redes sociales).
- El backend `kernels` requiere un binario precompilado para la arquitectura de la GPU y un driver NVIDIA reciente; si no está disponible lanza `BackendUnavailableError`.
- Los benchmarks se midieron en una RTX 5060 Ti 16 GB con versiones concretas de PyTorch y `fastforks`; los tiempos pueden variar en otros equipos.
- El uso de fp16 en GPU es el modo por defecto y no se garantiza paridad numérica exacta con fp32 (errores medios ≤ 0,02 y p99 ≤ 0,08 en los logits).

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/mobilenetv2
- Pesos originales: https://download.pytorch.org/models/mobilenet_v2-7ebf99e0.pth
- Código `fastforks`: https://github.com/kleinicke/fastforks
- `card.toml` con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/mobilenetv2/card.toml
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Código original `torchvision`: https://github.com/pytorch/vision (commit `1f1a920d685d46dfbe187934b785b7ecb7a182f2`)
- Licencia de `torchvision`: https://github.com/pytorch/vision/blob/1f1a920d685d46dfbe187934b785b7ecb7a182f2/LICENSE
