# fastforks/mobilenetv4

## Resumen
`fastforks/mobilenetv4` es una ficha de integración de MobileNetV4 (Qin et al., 2024), una red convolucional ligera para clasificación de imágenes. El repositorio pertenece a fastforks y no aloja pesos: actúa como tarjeta de modelo que enlaza al checkpoint oficial publicado por el proyecto `timm` y verifica su integridad mediante SHA-256.

La variante documentada es `mobilenetv4_conv_medium.e500_r256_in1k`, un modelo conv-medium con arquitectura de bloques UIB (universal inverted bottleneck), entrenado sobre ImageNet-1k y con entrada fija de 256x256 píxeles. El checkpoint está entrenado durante 500 épocas a resolución 256 y pertenece a la familia MobileNetV4, orientada a inferencia de bajo coste en GPU y dispositivos de borde.

La relevancia actual del repositorio radica en que fastforks aporta backends de ejecución (`portable` y `kernels`) con benchmarks medidos frente al código original, y mantiene paridad numérica con la referencia. En la configuración `kernels` sobre una RTX 5060 Ti 16 GB, el modelo ejecuta una imagen de 224x224 en 0,547 ms, con un rendimiento top-1/top-5 de 80,84/95,38 % en 5.000 imágenes aleatorias de validación de ImageNet-1k. La licencia es Apache-2.0 y permite uso comercial.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | CNN MobileNetV4 con universal inverted bottlenecks (variante conv-medium) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 256x256 píxeles, redimensionado con lado corto 269 y recorte central) |
| Tipos de cuantizacion | no disponible; el repositorio mide fp16 y fp32, y TensorRT fp16 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; las etiquetas son las 1.000 clases de ImageNet-1k) |
| Licencia | Apache-2.0 (código y pesos; uso comercial permitido) |
| Formato de pesos | safetensors (checkpoint alojado en `timm/mobilenetv4_conv_medium.e500_r256_in1k`, no en este repositorio) |
| Pipeline | image-classification |
| Librería | fastforks |
| Salida | logits de 1.000 clases |
| Backends | `portable`, `kernels` |
| Entrada | una imagen RGB, 256x256 fija |
| Hardware de referencia en benchmarks | NVIDIA GeForce RTX 5060 Ti 16 GB (sm_120) |

## Arquitectura y entrenamiento
MobileNetV4, descrita por Qin et al. en 2024, es una familia de redes convolucionales para visión por computador construida sobre bloques de cuello de botella invertido universal (UIB). Estos bloques combinan operaciones convolucionales y de atención ligera en una arquitectura unificada, buscando eficiencia computacional en GPUs y aceleradores móviles. La variante documentada aquí es `conv_medium`, un tamaño intermedio de la familia conv.

El checkpoint está entrenado sobre ImageNet-1k (ILSVRC 2012) con el protocolo de `timm` indicado en el nombre: 500 épocas (e500) a resolución 256 (r256), evaluación en ImageNet-1k (in1k). No se indican en la información disponible el número total de tokens, la composición detallada del dataset, ni si hubo RLHF, DPO u otras fases de alineación; al ser un modelo de clasificación supervisada, no aplica el esquema de instrucciones. La innovación relevante para el usuario final es la integración de fastforks: kernels CUDA propios (`cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`, `dw_conv`, `torch_resize`) y una implementación portable con paridad numérica verificada frente al código original.

## Capacidades
- Clasificación de imágenes en las 1.000 clases de ImageNet-1k, con salida de logits.
- Inferencia de entrada fija: redimensionado del lado corto a 269 píxeles y recorte central a 256x256.
- Ejecución con dos backends: `portable` (PyTorch) y `kernels` (kernels CUDA propios, con selección automática en `mode="auto"`).
- Aceleración por `torch.compile` y TensorRT (fp16) documentada en el repositorio.
- Paridad numérica con el código original: en CPU float32, diferencia máxima <= 0,002; en GPU float16 con `portable` y `kernels`, error medio <= 0,02 y p99 <= 0,08 sobre los logits.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general (detección o segmentación), tool calling, agentes, modo thinking, audio ni capacidades multilingües.

## Casos de uso
- Moderación y etiquetado masivo de imágenes: procesar lotes de imágenes con la inferencia de ~1 ms por imagen (224x224, `portable` o `kernels`) permite etiquetar catálogos de cientos de miles de imágenes en minutos con una sola GPU de gama media.
- Clasificación en dispositivos de borde o GPU de consumo: el bajo consumo de memoria (23 MiB asignados en el backend `kernels`, 85 MiB en `portable`) lo hace apto para aplicaciones donde no cabe un modelo de visión grande.
- Preetiquetado en pipelines de datos: usar los logits top-k como clasificación preliminar sobre un dataset propio antes de entrenar un modelo específico, reduciendo el coste de anotación humana.
- Filtrado previo en sistemas de búsqueda o recomendación visual: clasificar la imagen y reordenar resultados mediante las probabilidades de las clases de ImageNet.
- Control de calidad en líneas de inspección: incorporar el modelo en un servicio de inferencia (por ejemplo con TensorRT fp16 a 0,345 ms) para clasificar piezas o productos a alta cadencia.
- Demo interactiva o prueba de integración: el repositorio permite cargar el modelo con `classification.load("mobilenetv4_conv_medium.e500_r256_in1k")` y obtener las cinco clases más probables en unas pocas líneas de Python, útil para validar una tubería antes de desplegar.
- Benchmarking de backends: comparar `portable`, `kernels`, `torch.compile` y TensorRT en el hardware objetivo para elegir el backend con mejor relación latencia/memoria.

## Benchmarks y rendimiento
Precisión sobre ImageNet-1k val (5.000 imágenes aleatorias, top-1 / top-5 %):

| Variante | original fp32 | original fp16 | portable | portable fp32 | kernels |
|---|---|---|---|---|---|
| `mobilenetv4_conv_medium.e500_r256_in1k` | 80,80 / 95,36 | 80,80 / 95,32 | 80,86 / 95,38 | 80,84 / 95,38 | 80,84 / 95,38 |

Latencia y memoria en clasificación sintética (entrada 224x224, RTX 5060 Ti 16 GB):

| Modelo | original fp32 | original | portable | kernels | Aceleración vs original | Aceleración vs portable | Pico memoria original (MiB) | Pico memoria portable (MiB) | Pico memoria kernels (MiB) |
|---|---|---|---|---|---|---|---|---|---|
| `mobilenetv4_conv_medium.e500_r256_in1k` | 5,78 ms | 7,77 ms | 1,05 ms | 0,547 ms | 10,6x | 1,9x | 90 / 106 | 85 / 126 | 23 / 84 |

Tiempos de arranque y primera llamada:

| Modelo | Carga original | Carga portable | Carga kernels | Primera llamada original | Primera llamada portable | Primera llamada kernels |
|---|---|---|---|---|---|---|
| `mobilenetv4_conv_medium.e500_r256_in1k` | 1,56 s | 1,61 s | 1,69 s | 2,29 s | 0,50 s | 0,02 s |

`torch.compile` y TensorRT (224x224):

| Modelo | portable | compile | TensorRT (fp16) | kernels | Preparación compile | Preparación ONNX + engine | Pico MiB portable | Pico MiB compile | Pico MiB kernels | Pico MiB TensorRT (engine + torch) |
|---|---|---|---|---|---|---|---|---|---|---|
| `mobilenetv4_conv_medium.e500_r256_in1k` | 1,05 ms | 2,48 ms | 0,345 ms | 0,547 ms | 6,98 s | 19,6 s | 85 / 126 | 87 / 102 | 23 / 84 | 88 / 116 |

Las celdas de memoria se expresan como asignado / reservado por el asignador de PyTorch. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de lenguaje, ya que el modelo no es de lenguaje.

## Requisitos de hardware
- VRAM estimada: 0,1 GiB de pico asignado en `portable` fp16 para 256x256; 23 MiB asignados (84 MiB reservados) en el backend `kernels` a 224x224; 85 MiB asignados en `portable` a 224x224.
- GPU recomendadas: los benchmarks se midieron en NVIDIA GeForce RTX 5060 Ti 16 GB (sm_120). Al ser un modelo convolucional de bajo coste, cabe con holgura en cualquier GPU NVIDIA con CUDA reciente, incluida la gama de entrada; no se documentan requisitos mínimos concretos.
- Cabe en GPU de consumo: sí; la RTX 5060 Ti 16 GB es la referencia medida.
- Opciones de despliegue: librería `fastforks` (`pip install fastforks`) con backends `portable` y `kernels`; exportación a ONNX y motor TensorRT; `torch.compile`; el repositorio cita el código original de `pytorch-image-models` (`timm`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 0,345 ms con TensorRT fp16, 0,547 ms con `kernels`, 1,05 ms con `portable` y 2,48 ms con `torch.compile` a 224x224; 5,78 ms en el código original en fp32 y 7,77 ms en el original a la precisión de `portable`.
- Throughput: no disponible de forma explícita; la inferencia por imagen inferior a 1 ms en los backends rápidos permite del orden de miles de imágenes por segundo en una sola GPU de consumo, pero el dato no figura en la información proporcionada.
- El backend `kernels` requiere un kernel precompilado para la arquitectura de GPU del usuario, descargado de `fastforks/kernel-libs` en el primer uso, y un controlador NVIDIA reciente; si no hay kernel compatible, lanza `BackendUnavailableError` sin degradar de forma silenciosa.

## Comparativa con modelos similares
No se dispone en la información proporcionada de resultados de benchmarks de modelos alternativos, por lo que no se puede construir una comparativa cuantitativa fiable. Como referencia estructural, se puede comparar con otros modelos de la familia MobileNet y clasificadores de ImageNet, pero los datos de parámetros, contexto (no aplica), rendimiento, licencia y disponibilidad de esas alternativas no están en la documentación consultada: no disponible.

| Modelo | Parámetros | Entrada | Top-1 ImageNet-1k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/mobilenetv4` (variante conv-medium, e500_r256_in1k) | no disponible | 256x256 | 80,84–80,86 % (5.000 imágenes aleatorias) | Apache-2.0 | Repositorio fastforks + checkpoint en `timm` |
| Alternativas de la familia MobileNetV4 / ImageNet | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El repositorio no contiene los pesos: hay que descargarlos del repositorio `timm/mobilenetv4_conv_medium.e500_r256_in1k` y verificar el SHA-256 (prefijo `35ca23dc46c0`; el hash completo está en `card.toml`).
- Entrada fija de 256x256 con redimensionado del lado corto a 269 y recorte central; no admite resoluciones arbitrarias sin preprocesado adicional.
- Salida limitada a las 1.000 clases de ImageNet-1k; no es un modelo de propósito general ni admite prompts, etiquetas de texto ni clasificación abierta.
- Riesgo de sesgo heredado del dataset de entrenamiento (ImageNet-1k) en las categorías representadas; no se documenta análisis de sesgos.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí de clasificaciones erróneas cuando la imagen no pertenece a ninguna de las 1.000 clases.
- No soporta idiomas ni texto; las etiquetas están fijadas por el dataset.
- Licencia Apache-2.0 declarada para código y pesos, con uso comercial permitido; el repositorio indica que las cadenas de la licencia original se registran tal cual y recomienda revisarlas antes de otros usos.
- El backend `kernels` depende de la arquitectura de GPU; en arquitecturas sin kernel precompilado falla de forma explícita y hay que usar `portable`.
- Los números de precisión se midieron sobre 5.000 imágenes aleatorias de validación, no sobre el conjunto completo, por lo que pueden variar ligeramente.
- El proyecto se describe como paquete de investigación; para producción conviene validar la paridad numérica y el rendimiento en el hardware objetivo.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/fastforks/mobilenetv4
- Checkpoint de pesos en `timm`: https://huggingface.co/timm/mobilenetv4_conv_medium.e500_r256_in1k
- Observaciones de licencia del checkpoint: https://huggingface.co/timm/mobilenetv4_conv_medium.e500_r256_in1k/blob/ad66898c045c1b5223ea3f2c0830b74cf2e75bac/README.md
- Código de fastforks: https://github.com/kleinicke/fastforks
- Tarjeta `card.toml` con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/mobilenetv4/card.toml
- Documentación de benchmarks de fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Código original (pytorch-image-models, commit `0df212b369a5`): https://github.com/huggingface/pytorch-image-models
