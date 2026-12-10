# fastforks/efficientnetv2

## Resumen

EfficientNetV2 es una familia de redes neuronales convolucionales para clasificación de imágenes presentada originalmente por Mingxuan Tan y Quoc V. Le en 2021. Este repositorio concreto, `fastforks/efficientnetv2`, no contiene pesos propios: es una model card gestionada por el proyecto fastforks que documenta cómo descargar y verificar los pesos oficiales del autor (publicados por PyTorch Vision) y los ejecuta mediante dos backends alternativos, `portable` y `kernels`, con validación de integridad por SHA-256.

La variante documentada es `efficientnet_v2_s.tv_in1k`, es decir, EfficientNetV2-S preentrenado en ImageNet-1k (ILSVRC 2012) y distribuido en formato `.pth` de PyTorch. La arquitectura combina etapas iniciales con Fused-MBConv y etapas posteriores con MBConv, un diseño que busca mejorar la eficiencia de entrenamiento frente a la generación anterior de EfficientNet. La entrada es una única imagen RGB de 384x384 y la salida son logits sobre las 1000 clases de ImageNet-1k.

Su relevancia práctica no está en el modelo en sí (que es un estándar consolidado de visión por computador), sino en el envoltorio de inferencia: el proyecto fastforks ofrece kernels CUDA propios que, según las mediciones de la model card, aceleran la inferencia entre 5 y 6 veces respecto a la implementación portable en una RTX 5060 Ti, manteniendo una paridad de precisión verificada frente al código original. Es, por tanto, una ficha orientada a desarrolladores que quieran desplegar clasificación de imágenes con latencias bajas en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (EfficientNetV2: Fused-MBConv en etapas iniciales, MBConv en etapas posteriores) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de imagen) |
| Tipos de cuantizacion | no disponible; la model card reporta ejecucion en fp16 y fp32 |
| Idiomas soportados | no aplica (clasificacion de imagenes, sin componente textual) |
| Licencia | Codigo BSD-3-Clause; pesos sin licencia separada declarada por el autor; la card indica "see-model-card" y uso comercial "yes" asumido |
| Formato de pesos | `.pth` (PyTorch); descarga desde `download.pytorch.org`, verificacion SHA-256 |

## Arquitectura y entrenamiento

EfficientNetV2-S es una red convolucional pura (no transformer, no híbrida) que sustituye las primeras etapas de MBConv del EfficientNet original por bloques Fused-MBConv, más eficientes en las resoluciones iniciales, y mantiene MBConv con atención por squeeze-and-excitation en las etapas profundas. El modelo se entrenó sobre ImageNet-1k (ILSVRC 2012), un dataset de aproximadamente 1,28 millones de imágenes de entrenamiento y 50 000 de validación repartidas en 1000 clases. La model card no detalla el número exacto de tokens ni la composición del dataset más allá de la referencia a ImageNet-1k, ni menciona fases de RLHF o DPO (no aplicables a un clasificador).

La innovación destacable de este repositorio no está en la arquitectura, sino en la capa de ejecución: el backend `kernels` implementa kernels CUDA propios (`cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`) que se descargan bajo demanda desde `fastforks/kernels` según la arquitectura de GPU detectada. La card reporta una verificación de paridad numérica frente al código original de PyTorch Vision en el commit `1f1a920d685d`: en CPU float32 la diferencia máxima absoluta es de 0,002, y en GPU float16 la diferencia media es de 0,02 con p99 de 0,08 sobre los logits.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k, con salida de logits y utilidad `top(k)` para obtener las k clases más probables.
- Entrada de una única imagen RGB con preprocesado fijo: redimensionado del lado corto a 384 píxeles y recorte central a 384x384.
- Ejecución en dos backends: `portable` (implementación genérica en PyTorch, fp16 o fp32) y `kernels` (kernels CUDA optimizados con selección automática mediante `mode="auto"`).
- Verificación de integridad de los pesos mediante SHA-256 antes de la carga.
- Compatibilidad con `torch.compile` y exportación a ONNX/TensorRT según las mediciones de la card.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un clasificador de imágenes.
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Moderación de contenido visual: clasificar imágenes subidas por usuarios en categorías ImageNet para filtrar contenido no deseado antes de su publicación; el modelo ofrece latencias de 1,35 ms con TensorRT en fp16, adecuadas para pipelines de alta concurrencia.
- Etiquetado automático de catálogos de producto: preclasificar imágenes de e-commerce en categorías genéricas como prendas, muebles o vehículos, usando las 1000 clases de ImageNet como taxonomía base y refinando después con un clasificador específico.
- Preprocesado para sistemas de búsqueda visual: generar etiquetas de clase como señal auxiliar en un índice de búsqueda por similitud, aprovechando que el modelo cabe en 81 MiB de memoria asignada en GPU.
- Filtrado previo en datasets de entrenamiento: descartar o agrupar imágenes por clase antes de anotaciones más costosas, con un throughput alto gracias al backend `kernels` (1,91 ms por imagen a 224x224 en una RTX 5060 Ti).
- Clasificación en dispositivos de borde con GPU de consumo: desplegar el modelo en una estación de trabajo con RTX 4090 o RTX 5060 Ti para tareas de inspección visual en tiempo real, dado el bajo consumo de memoria y la disponibilidad de kernels precompilados.
- Benchmarking y validación de pipelines de inferencia: usar el par `portable` frente a `kernels` como referencia para medir el impacto de kernels CUDA personalizados en un modelo conocido, con paridad numérica documentada.
- Prototipado rápido en investigación de visión: cargar el modelo con una sola línea (`classification.load("efficientnet_v2_s.tv_in1k")`) para obtener una línea base de clasificación con precisión top-1 del 85 % en ImageNet-1k.

## Benchmarks y rendimiento

Precisión en ImageNet-1k val (5000 imágenes aleatorias, top-1 / top-5 en %):

| Variante | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `efficientnet_v2_s.tv_in1k` | 85,00 / 96,90 | 84,96 / 96,90 | 84,96 / 96,86 | 84,94 / 96,86 | 84,92 / 96,84 |

Latencia y memoria (RTX 5060 Ti 16 GB, sm_120, entrada 224x224):

| Modelo | Tiempo original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|---|
| `efficientnet_v2_s.tv_in1k` | 12,1 | 16,6 | 10,2 | 1,91 | 6,4x | 81 / 126 | 81 / 128 |

Comparativa de aceleración adicional (224x224):

| Modelo | Portable | torch.compile | TensorRT fp16 | Kernels | Tiempo de compilación | Tiempo de build ONNX + engine |
|---|---|---|---|---|---|---|
| `efficientnet_v2_s.tv_in1k` | 10,2 ms | 5,39 ms | 1,35 ms | 1,91 ms | 12,1 s | 32,0 s |

Arranque y primera llamada:

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `efficientnet_v2_s.tv_in1k` | 1,48 | 1,78 | 2,11 | 0,97 | 0,42 | 0,06 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 81 MiB de memoria asignada por el allocator de PyTorch en fp16 (126-128 MiB reservados) para entrada 224x224; la card reporta 0,1 GiB de pico para 384x384 en el backend portable.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA reciente; las mediciones se realizaron en una RTX 5060 Ti 16 GB (sm_120). El backend `kernels` requiere un kernel precompilado para la arquitectura de GPU concreta, descargado desde `fastforks/kernels`; si no existe, lanza `BackendUnavailableError` sin fallback silencioso.
- Cabe holgadamente en cualquier GPU de consumo con al menos 2 GB de VRAM; también puede ejecutarse en CPU en fp32 con el backend portable.
- Opciones de despliegue: paquete `fastforks` (`pip install fastforks`), backends `portable` y `kernels`, exportación a ONNX y TensorRT. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes.
- Latencia y throughput: 1,91 ms por imagen a 224x224 con `kernels` en RTX 5060 Ti (unas 523 imágenes/s en lote de tamaño 1); 1,35 ms con TensorRT fp16; 5,39 ms con `torch.compile`; 10,2 ms en portable. La primera llamada con `kernels` es de 0,06 s frente a 0,97 s del código original.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet-1k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientNetV2-S (este repo) | no disponible en la card | 384x384 fija | 85,00 % (fp32, medido) | Codigo BSD-3-Clause; pesos sin licencia separada | Hugging Face (card) + pesos en download.pytorch.org |
| EfficientNetV2-S (PyTorch Vision original) | no disponible en la card | 384x384 fija | 85,00 % (referencia) | BSD-3-Clause | torchvision |
| EfficientNetV2-M / L | no disponible | mayor resolucion | no disponible en la informacion proporcionada | BSD-3-Clause | torchvision |
| Otras CNN de clasificacion (ResNet, ConvNeXt) | no disponible en la informacion proporcionada | variable | no disponible en la informacion proporcionada | variable | variable |

La model card únicamente proporciona datos comparativos frente a la implementación original de PyTorch Vision; no incluye comparaciones con otras familias de modelos.

## Limitaciones y advertencias

- El repositorio no aloja pesos: depende de la disponibilidad de `download.pytorch.org` y de la verificación SHA-256; si el fichero remoto cambia, la carga fallará.
- La licencia de los pesos no está declarada explícitamente por el autor original; la card asume BSD-3-Clause a partir del código y marca uso comercial "yes", pero recomienda revisarlo antes de cualquier uso en producción.
- El modelo está entrenado exclusivamente en ImageNet-1k: sus 1000 clases son genéricas y no cubren dominios especializados (medicina, industria, satélite) sin reentrenamiento o fine-tuning.
- Riesgo de sesgo heredado de ImageNet-1k: desequilibrios demográficos y geográficos en las clases de personas y objetos cotidianos.
- Riesgo de alucinación en sentido estricto no aplica (no genera texto), pero sí de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Entrada fija a 384x384 con redimensionado y recorte central: objetos pequeños o recortados en los bordes pueden perderse.
- El backend `kernels` requiere una GPU NVIDIA con arquitectura soportada y drivers recientes; en otras GPUs hay que usar `portable` o `torch.compile`.
- No soporta lotes variables sin preprocesado manual ni tareas distintas de la clasificación (detección, segmentación, generación).
- La card indica que el paquete es de uso en investigación ("research-use package"); conviene verificar las condiciones antes de un despliegue comercial a gran escala.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/efficientnetv2
- Repositorio del proyecto fastforks: https://github.com/kleinicke/fastforks
- Kernels CUDA precompilados: https://huggingface.co/fastforks/kernels
- Fichero de definicion de la variante (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/efficientnetv2/card.toml
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Pesos oficiales (PyTorch): https://download.pytorch.org/models/efficientnet_v2_s-dd5fe13b.pth
- Codigo original (PyTorch Vision, commit 1f1a920d685d): https://github.com/pytorch/vision
- Licencia del codigo original: https://github.com/pytorch/vision/blob/1f1a920d685d46dfbe187934b785b7ecb7a182f2/LICENSE
