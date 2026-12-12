# fastforks/mobilenetv4

## Resumen

MobileNetV4 es una familia de redes neuronales convolucionales para clasificación de imágenes publicada por Google Research (Qin et al., 2024). Introduce el bloque "universal inverted bottleneck" (UIB), una unificación de los bloques MobileNetV2 y MobileNetV3 que permite escalar el modelo de forma más eficiente en distintos regímenes de cómputo. El modelo aquí descrito es la variante `mobilenetv4_conv_medium.e500_r256_in1k`, entrenada sobre ImageNet-1k durante 500 épocas con resolución de 256x256 píxeles.

El repositorio `fastforks/mobilenetv4` no contiene pesos: es una model card que actúa como manifiesto de un pipeline de inferencia alternativo llamado fastforks. Este pipeline descarga los pesos originales desde el repositorio de `timm`, los verifica mediante SHA-256 y los ejecuta con dos backends propios (`portable` y `kernels`), además de comparar su rendimiento y precisión contra el código original de `pytorch-image-models`.

La relevancia actual reside en su enfoque de despliegue: ofrece kernels CUDA específicos que aceleran la inferencia hasta 9x frente al código original en fp32, con paridad numérica verificada (error absoluto máximo de 0,002 en CPU float32 y error medio de 0,02 en GPU float16). Está orientado a clasificación de imágenes de una sola etiqueta sobre las 1000 clases de ImageNet-1k.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con universal inverted bottlenecks (UIB), variante conv-medium |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija de 256x256) |
| Tipos de cuantizacion | fp32, fp16 (el backend portable soporta ambos; no se documentan int8 ni otras) |
| Idiomas soportados | no aplica (clasificación de imágenes, sin componente textual) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | safetensors (pesos alojados en `timm/mobilenetv4_conv_medium.e500_r256_in1k`) |

## Arquitectura y entrenamiento

La arquitectura es una CNN pura basada en el bloque universal inverted bottleneck (UIB), que unifica las operaciones de MobileNetV2 (expansión de canales con convoluciones 1x1) y MobileNetV3 (atención por squeeze-and-excitation y activaciones). El modelo conv-medium emplea convoluciones estándar en lugar de las variantes híbridas con atención, lo que lo sitúa en el rango medio de la familia en cuanto a coste computacional. La entrada es fija: redimensionado del lado corto a 269 píxeles y recorte central a 256x256.

El entrenamiento se realizó sobre ImageNet-1k (ILSVRC 2012) durante 500 épocas con resolución de 256x256, según el identificador del checkpoint (`e500_r256_in1k`). No se documentan en la información disponible detalles sobre composición del dataset más allá de ImageNet-1k, uso de RLHF/DPO (no aplica a clasificación), ni innovaciones de decodificación. La innovación técnica destacable del repositorio fastforks es el conjunto de kernels CUDA propios (`cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`) que sustituyen las operaciones de PyTorch, con verificación de paridad numérica frente al código original fijado en el commit `0df212b369a5` de `pytorch-image-models`.

## Capacidades

- Clasificación de imágenes de una sola etiqueta sobre las 1000 clases de ImageNet-1k.
- Salida de logits (`logits`) que permiten aplicar softmax y obtener top-k clases.
- Inferencia en fp32 y fp16 sobre GPU CUDA y CPU.
- Backend `portable` con paridad numérica verificada frente al código original de `timm`.
- Backend `kernels` con kernels CUDA precompilados por arquitectura de GPU, descargados desde `fastforks/kernels` en el primer uso.
- Selección automática de backend (`mode="auto"`) basada en mediciones registradas.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, visión general (detección, segmentación) ni audio.

## Casos de uso

- Clasificación de imágenes en producción a gran escala: el modelo procesa una imagen de 256x256 en 0,641 ms con el backend `kernels` en una RTX 5060 Ti, lo que permite clasificar miles de imágenes por segundo en pipelines de etiquetado automático.
- Moderación de contenido visual: clasificación rápida de imágenes en categorías ImageNet para filtrado preliminar en plataformas de contenido generado por usuarios, con memoria pico de 54 MiB en el backend `portable`.
- Preetiquetado para anotación humana: generación de etiquetas top-5 con `result.top(5)` para acelerar el etiquetado en proyectos de visión por computador, reduciendo el coste de anotación manual.
- Servicios de inferencia de baja latencia: el backend `kernels` ofrece 9x de aceleración frente al código original en fp32 (0,641 ms frente a 5,78 ms), adecuado para APIs con requisitos de latencia estrictos.
- Despliegue en GPUs de consumo: con 54 MiB de memoria pico en `portable` y 87 MiB en `kernels`, cabe holgadamente en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 5060 Ti) e incluso en entornos con recursos limitados.
- Clasificación en pipelines de visión con requisitos de reproducibilidad: la verificación SHA-256 de los pesos y la paridad numérica documentada (error máximo de 0,002 en CPU) permiten integrar el modelo en sistemas auditables.
- Evaluación comparativa de backends: útil para equipos que necesitan medir el impacto de kernels CUDA personalizados frente a PyTorch nativo, torch.compile o TensorRT (0,345 ms con TensorRT fp16 frente a 0,641 ms con `kernels`).

## Benchmarks y rendimiento

Precisión en ImageNet-1k val (5000 imágenes aleatorias, top-1 / top-5 %):

| Variante | original fp32 | original fp16 | portable | portable fp32 | kernels |
|---|---|---|---|---|---|
| mobilenetv4_conv_medium.e500_r256_in1k | 80,80 / 95,36 | 80,80 / 95,32 | 80,86 / 95,38 | 80,84 / 95,38 | 80,84 / 95,38 |

Latencia y memoria (entrada 224x224, RTX 5060 Ti 16 GB, sm_120):

| Configuración | Tiempo (ms) | Memoria pico (MiB, alloc/reserved) |
|---|---|---|
| original fp32 | 5,78 | 90 / 106 |
| original (fp16) | 7,77 | no disponible |
| portable | 3,91 | 54 / 86 |
| kernels | 0,641 | 87 / 124 |
| torch.compile | 2,48 | 87 / 102 |
| TensorRT (fp16) | 0,345 | 88 / 116 |

Arranque y primera llamada:

| Configuración | Carga (s) | Primera llamada (s) |
|---|---|---|
| original | 1,56 | 2,29 |
| portable | 0,36 | 0,04 |
| kernels | 1,89 | 0,05 |

No se han publicado resultados de benchmarks frente a otros modelos de clasificación (ResNet, EfficientNet, ConvNeXt) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 54 MiB pico en `portable` fp16 y 87 MiB en `kernels`; el modelo es extremadamente ligero.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA reciente. El backend `kernels` requiere una compilación precompilada para la arquitectura de la GPU (probado en sm_120, RTX 5060 Ti); si no existe, lanza `BackendUnavailableError` sin fallback silencioso.
- Cabe en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 5060 Ti, e incluso GPUs con 4 GB de VRAM.
- Opciones de despliegue: `fastforks` (`pip install fastforks`), con backends `portable` (PyTorch) y `kernels` (CUDA propio). También es posible usar el checkpoint original vía `timm` o `pytorch-image-models`, y exportar a ONNX/TensorRT (0,345 ms fp16 documentado).
- Latencia y throughput: 0,641 ms por imagen con `kernels` y 3,91 ms con `portable` en RTX 5060 Ti; TensorRT fp16 alcanza 0,345 ms. La primera llamada tras la carga es de 0,04-0,05 s en los backends de fastforks.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileNetV4 conv-medium (este) | no disponible | 256x256 | 80,84 % (medido) | Apache-2.0 | Hugging Face (timm) + fastforks |
| MobileNetV3 | no disponible | 224x224 | no disponible en la información | Apache-2.0 | timm |
| EfficientNet-B0 | no disponible | 224x224 | no disponible en la información | Apache-2.0 | timm |
| ResNet-50 | no disponible | 224x224 | no disponible en la información | Apache-2.0 | timm |

No se dispone de datos comparativos de precisión, latencia o parámetros para los modelos alternativos en la información proporcionada; los valores de la columna Top-1 para alternativas se indican como no disponibles para no inventar cifras.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes: no genera texto, no razona, no soporta tool calling ni agentes.
- Restringido a las 1000 clases de ImageNet-1k; no reconoce categorías fuera de ese vocabulario.
- Entrada fija de 256x256 (redimensionado del lado corto a 269 y recorte central); no admite resoluciones arbitrarias sin reentrenamiento o ajuste.
- El repositorio no contiene pesos: depende de la descarga desde `timm` y de la verificación SHA-256; si el enlace original cambia, el pipeline puede fallar.
- El backend `kernels` requiere una compilación precompilada para la arquitectura de GPU del usuario y un driver NVIDIA reciente; en arquitecturas no cubiertas no hay fallback automático.
- Posibles sesgos heredados de ImageNet-1k (desequilibrio de clases, sesgos culturales y geográficos en las anotaciones), no documentados en la información disponible.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte que el paquete fastforks es de "research-use" y recomienda revisar las cadenas de licencia originales antes de otros usos.
- No se documentan métricas de robustez ante perturbaciones, imágenes adversarias ni dominios distintos de ImageNet.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/mobilenetv4
- Pesos originales (timm): https://huggingface.co/timm/mobilenetv4_conv_medium.e500_r256_in1k
- Código fastforks: https://github.com/kleinicke/fastforks
- Kernels CUDA: https://huggingface.co/fastforks/kernels
- Código original (pytorch-image-models, commit 0df212b369a5): https://github.com/huggingface/pytorch-image-models
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Evidencia de licencia: https://huggingface.co/timm/mobilenetv4_conv_medium.e500_r256_in1k/blob/ad66898c045c1b5223ea3f2c0830b74cf2e75bac/README.md
- Paper de MobileNetV4 (Qin et al. 2024): no disponible en la información proporcionada
