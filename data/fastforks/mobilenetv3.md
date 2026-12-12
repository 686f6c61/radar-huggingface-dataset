# fastforks/mobilenetv3

## Resumen

MobileNetV3 es una arquitectura de red neuronal convolucional para clasificación de imágenes publicada originalmente por Howard et al. (Google) en 2019. Este repositorio, `fastforks/mobilenetv3`, no contiene pesos propios: es una model card que documenta la integración de los pesos oficiales de MobileNetV3-Large (entrenados sobre ImageNet-1k) dentro del framework `fastforks`, una librería de inferencia orientada a rendimiento con backends portables y kernels CUDA propios.

El modelo resuelve clasificación de imágenes en 1000 clases de ImageNet-1k a partir de una única imagen RGB de 224x224 píxeles. Su relevancia actual no reside en la arquitectura en sí (ampliamente conocida y superada en precisión por modelos más recientes), sino en la infraestructura que lo envuelve: `fastforks` verifica la integridad de los pesos mediante SHA-256, ofrece un backend `portable` y un backend `kernels` con aceleración CUDA específica, y publica mediciones reproducibles de latencia y memoria.

La variante documentada es `mobilenet_v3_large.tv2_in1k@1`, con pesos de torchvision. La arquitectura emplea bloques de residual invertido con búsqueda de hiperparámetros, squeeze-excite y activación hard-swish. No se dispone de información sobre parámetros totales, longitud de contexto (no aplica, es un modelo de visión) ni idiomas en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN MobileNetV3 (inverted residuals con squeeze-excite y hard-swish) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 224x224) |
| Tipos de cuantizacion | no disponible (se documenta fp16 y fp32; no se mencionan cuantizaciones enteras) |
| Idiomas soportados | no disponible (no aplica, tarea de visión) |
| Licencia | BSD-3-Clause para el código; los autores no declaran licencia separada para los pesos (uso comercial asumido: sí) |
| Formato de pesos | `.pth` (PyTorch, enlace externo en `download.pytorch.org`); no se alojan en el repo |
| Pipeline | image-classification |
| Entrada | imagen RGB, resize lado corto 232 + center-crop a 224x224 |
| Salida | logits de 1000 clases ImageNet-1k |
| Backends | `portable`, `kernels` (CUDA) |

## Arquitectura y entrenamiento

MobileNetV3-Large es una CNN diseñada mediante búsqueda de arquitectura (NAS) combinada con bloques de residual invertido y capas de squeeze-excite para recalibración de canales. Emplea activación hard-swish en las capas profundas y ReLU en las iniciales. El modelo está entrenado sobre ImageNet-1k (ILSVRC 2012), con 1000 clases. No se detalla en la información proporcionada el número exacto de tokens (no aplica), la composición del dataset más allá de ImageNet-1k, ni si hubo fases de RLHF/DPO (no aplica a un clasificador).

La innovación relevante en este repositorio no es la arquitectura sino la capa de ejecución: `fastforks` incluye kernels CUDA propios (`cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`) que aceleran la inferencia hasta 7,9x frente al código original en fp32 y 7,0x frente al backend portable. El backend `kernels` requiere un binario precompilado para la arquitectura de GPU (se descarga desde `fastforks/kernels` en el primer uso) y un driver NVIDIA reciente; si no hay kernel disponible lanza `BackendUnavailableError` sin fallback silencioso.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k a partir de una imagen RGB de 224x224.
- Salida de logits (no probabilidades calibradas); el usuario aplica softmax si lo necesita.
- Backend `portable` (PyTorch, fp16/fp32) y backend `kernels` (CUDA acelerado).
- Verificación de integridad de pesos mediante SHA-256 contra la referencia de la model card.
- Compatibilidad con `torch.compile` y TensorRT (medido: 2,19 ms y 0,393 ms respectivamente en RTX 5060 Ti).
- No soporta tool calling, agentes, multi-step reasoning, visión más allá de clasificación, audio ni modo thinking.
- No es multilingüe (no procesa texto).

## Casos de uso

- Clasificación de imágenes en pipelines de preprocesado: etiquetar lotes de imágenes antes de un modelo mayor (por ejemplo, filtrar por categoría antes de pasar a un detector o a un VLM), aprovechando la baja latencia (0,545 ms por imagen con backend `kernels` en RTX 5060 Ti).
- Moderación de contenido por categoría: clasificar imágenes subidas por usuarios en clases ImageNet para enrutar revisiones manuales o bloqueos automáticos en un servicio web.
- Indexado y búsqueda visual: generar etiquetas de clase para un catálogo de imágenes y construir índices por categoría en un motor de búsqueda interno.
- Prototipado rápido de visión en investigación: usar el backend `portable` para validar hipótesis con paridad verificada (max |diff| <= 0.002 en CPU fp32) frente al código original de torchvision.
- Benchmarking de hardware y kernels: emplear las mediciones publicadas (latencia, memoria pico, tiempo de primera llamada) como referencia para comparar GPUs o configuraciones de despliegue en un laboratorio.
- Despliegue en edge con GPU consumer: el modelo cabe holgadamente en GPUs de consumo (0,0 GiB pico asignado en RTX 5060 Ti 16 GB con fp16), lo que permite clasificación en tiempo real en estaciones de trabajo modestas.
- Verificación de integridad en cadena de suministro de modelos: usar el SHA-256 documentado para auditar que los pesos descargados coinciden con los esperados en un pipeline de CI/CD.

## Benchmarks y rendimiento

Precisión en ImageNet-1k val (5000 imágenes aleatorias, top-1 / top-5 %):

| Variante | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `mobilenet_v3_large.tv2_in1k` | 76,36 / 92,94 | 76,28 / 92,96 | 76,20 / 93,06 | 76,28 / 93,10 | 76,24 / 93,04 |

Latencia y memoria (entrada 224x224, RTX 5060 Ti 16 GB, sm_120):

| Modelo | Tiempo original fp32 | Original | Portable | Kernels | Aceleración kernels vs original | vs portable | Memoria pico (MiB alloc/reserved): original / portable / kernels |
|---|---|---|---|---|---|---|---|
| `mobilenet_v3_large.tv2_in1k` | 4,33 ms | 6,20 ms | 3,80 ms | 0,545 ms | 7,9x | 7,0x | 65/80 · 46/76 · 78/114 |

Aceleración adicional:

| Configuración | Tiempo | Memoria pico (MiB) |
|---|---|---|
| Portable | 3,80 ms | 46 / 76 |
| `torch.compile` | 2,19 ms | 79 / 90 |
| TensorRT (fp16) | 0,393 ms | 80 / 106 |
| Kernels | 0,545 ms | 78 / 114 |

Tiempos de arranque y primera llamada:

| Modelo | Carga (s): original / portable / kernels | Primera llamada (s): original / portable / kernels |
|---|---|---|
| `mobilenet_v3_large.tv2_in1k` | 1,25 / 0,34 / 1,46 | 1,97 / 0,03 / 0,05 |

Paridad con el código original: CPU fp32 max |diff| <= 0,002; GPU fp16 (portable y kernels) mean |diff| <= 0,02 y p99 <= 0,08 sobre los logits.

## Requisitos de hardware

- VRAM estimada: despreciable. Memoria pico asignada de 46 MiB (portable) y 78 MiB (kernels) en RTX 5060 Ti 16 GB con fp16.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA reciente. Para el backend `kernels` se requiere un binario precompilado para la arquitectura de la GPU (sm_120 en las mediciones); sin él, usar `portable`.
- Cabe en cualquier GPU consumer: RTX 5060 Ti 16 GB es el hardware de referencia; por el tamaño de memoria, cabría en GPUs con mucha menos VRAM.
- Opciones de despliegue: `fastforks` (`pip install fastforks`), PyTorch nativo (pesos `.pth` de torchvision), `torch.compile`, TensorRT (exportación ONNX + engine). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de visión).
- Latencia: 0,393 ms con TensorRT fp16, 0,545 ms con kernels, 2,19 ms con `torch.compile`, 3,80 ms portable, 6,20 ms con el código original en fp16.
- Throughput: no se publica directamente; con 0,545 ms por imagen en kernels equivale a ~1835 imágenes/s en una sola RTX 5060 Ti, aunque el dato no está confirmado como throughput sostenido por el autor.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparativas con otros modelos de clasificación (ResNet, EfficientNet, ConvNeXt, ViT) en parámetros, contexto o licencia. Los únicos datos comparativos disponibles son internos al propio repositorio (original vs portable vs kernels vs TensorRT), recogidos en la sección de benchmarks.

| Modelo | Parámetros | Contexto | Precisión ImageNet top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileNetV3-Large (este repo) | no disponible | no aplica | 76,24-76,36 % | BSD-3-Clause (código); pesos sin licencia separada declarada | Hugging Face (solo card) + torchvision |
| Alternativas (ResNet, EfficientNet, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos: solo la model card. Los pesos se descargan de `download.pytorch.org` y se verifican por SHA-256.
- La licencia de los pesos no está declarada de forma explícita por los autores; la model card asume BSD-3-Clause a partir del código y marca uso comercial como "sí", pero recomienda verificar antes de cualquier uso.
- Es un clasificador cerrado de 1000 clases ImageNet-1k: no generaliza a categorías fuera de ese vocabulario ni produce descripciones en lenguaje natural.
- Precisión top-1 de ~76 %: errores esperables en clases visualmente similares o imágenes fuera de distribución.
- Sin información sobre sesgos del dataset ImageNet-1k más allá de lo conocido públicamente; la model card no documenta análisis de sesgo.
- El backend `kernels` depende de un binario precompilado por arquitectura de GPU y de un driver NVIDIA reciente; si no está disponible, falla con `BackendUnavailableError` (no hay fallback silencioso).
- La paridad con el código original en GPU fp16 admite un error medio de hasta 0,02 y p99 de 0,08 en los logits, lo que puede alterar el orden de clases muy próximas.
- Entrada fija a 224x224: no soporta resoluciones arbitrarias sin reentrenamiento o adaptación.
- No apto para tareas multimodales, texto, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/mobilenetv3
- Repositorio del framework: https://github.com/kleinicke/fastforks
- Kernels CUDA: https://huggingface.co/fastforks/kernels
- Pesos (torchvision): https://download.pytorch.org/models/mobilenet_v3_large-5c1a4163.pth
- Código original (torchvision, commit `1f1a920d685d`): https://github.com/pytorch/vision
- Licencia del código original: https://github.com/pytorch/vision/blob/1f1a920d685d46dfbe187934b785b7ecb7a182f2/LICENSE
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Ficha de la variante (`card.toml`): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/mobilenetv3/card.toml
