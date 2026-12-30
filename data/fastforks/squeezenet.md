# fastforks/squeezenet

## Resumen

SqueezeNet 1.1 es una red neuronal convolucional ligera para clasificación de imágenes, propuesta por Iandola et al. en 2016. Este repositorio de Hugging Face es un descriptor de modelo gestionado por la librería `fastforks`: no aloja los pesos, sino que registra los enlaces de descarga y los hashes SHA-256 para verificarlos. La arquitectura emplea módulos "fire", que consisten en una convolución 1x1 de compresión seguida de convoluciones 1x1 y 3x3 de expansión, reduciendo drásticamente el número de parámetros y el consumo de memoria respecto a modelos como AlexNet.

El modelo está entrenado sobre ImageNet-1k (ILSVRC 2012) y produce logits para 1.000 clases. Su relevancia actual radica en el despliegue en entornos con recursos muy limitados: con aproximadamente 1,24 millones de parámetros, puede ejecutarse en GPU de gama de entrada con latencias inferiores al milisegundo para una imagen de 224x224. La versión documentada en esta ficha es `squeezenet1_1.tv_in1k`, con backend "portable" y "kernels" (CUDA) optimizados en la librería fastforks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con modulos fire (convolucion 1x1 de squeeze y convoluciones 1x1 / 3x3 de expand) |
| Parametros totales | ~1,24 millones (SqueezeNet 1.1, dato clasico del paper; no explicito en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija 224x224) |
| Tipos de cuantizacion | no disponible; el modelo card reporta fp32 y fp16 (portable y kernels) |
| Idiomas soportados | no disponible (tarea de vision) |
| Licencia | Codigo BSD-3-Clause; los autores no declaran licencia especifica de pesos; el card indica "commercial use: yes" |
| Formato de pesos | .pth (PyTorch); los pesos se descargan de download.pytorch.org y se verifican con SHA-256 |

## Arquitectura y entrenamiento

SqueezeNet 1.1 es una CNN feedforward compuesta por módulos fire: una capa de convolución 1x1 reduce el número de canales (squeeze) y a continuación dos ramas paralelas de convolución 1x1 y 3x3 expanden la representación. La versión 1.1 reduce el coste computacional frente a la 1.0 manteniendo el número de parámetros, y combina convoluciones de 3x3 con skip connections al estilo ResNet. La entrada está fijada a 224x224 RGB (redimensionado de lado corto 256 y recorte central).

El entrenamiento se realizó sobre ImageNet-1k (ILSVRC 2012). No se documenta en la información disponible el número de tokens, la composición del dataset, ni si hubo RLHF o DPO (no aplica a clasificación de imágenes). La innovación destacable es la reducción de parámetros y de tamaño de pesos (aproximadamente 4,8 MB en fp32) sin pérdida significativa de precisión frente a arquitecturas más pesadas. La librería fastforks añade backends optimizados (portable y kernels CUDA) y verificación de paridad en la salida de logits respecto al código original de torchvision.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k con una sola imagen RGB de entrada (224x224 fija).
- Salida en forma de logits; el usuario obtiene las top-k clases mediante la API (`result.top(5)`).
- Ejecución en GPU NVIDIA con fp16 (por defecto) y fp32; también en CPU en fp32.
- Backend "kernels" con kernels CUDA especializados (`cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`, `dw_conv`, `torch_resize`) para acelerar la inferencia.
- Backend "portable" reproducible en cualquier hardware con PyTorch.
- No dispone de generación de texto, razonamiento, código, tool calling ni capacidades multilingües: es exclusivamente un clasificador de imágenes.

## Casos de uso

- Filtrado o etiquetado automático de imágenes en pipelines de ingesta: el modelo clasifica cada imagen en una de las 1.000 clases de ImageNet con inferencia inferior a 1 ms en GPU, lo que permite procesar lotes grandes en servidores modestos.
- Prototipado rápido de sistemas de visión: al cargar en menos de 0,4 s y ocupar menos de 10 MiB de memoria en GPU, es adecuado para experimentar con clasificación de imágenes en cuadernos o scripts locales.
- Clasificación en dispositivos con recursos limitados: el tamaño reducido de pesos (unos pocos MiB) facilita el despliegue en GPUs de gama de entrada o en el borde cuando se combina con un recorte fijo de 224x224.
- Detección basada en clasificación en pipelines de streaming de vídeo: la baja latencia (0,38 ms en backend kernels, 0,52 ms en portable) permite ejecutar el modelo sobre múltiples fotogramas por segundo con un coste computacional mínimo.
- Benchmarking y verificación de backends CUDA: el repositorio incluye medidas reproducibles (paridad de logits, tiempos y memoria) útiles para validar kernels personalizados frente al código original de torchvision.
- Tareas de control de calidad en producción donde se requiera verificar que una imagen pertenece a una clase esperada antes de enviarla a un modelo mayor, usando esta red como primera etapa de filtrado.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre ImageNet-1k val (5.000 imágenes aleatorias, top-1 / top-5 %):

| Variante | Backend | Top-1 | Top-5 |
|---|---|---|---|
| `squeezenet1_1.tv_in1k` | original fp32 | 59,02 | 81,26 |
| `squeezenet1_1.tv_in1k` | original fp16 | 58,98 | 81,28 |
| `squeezenet1_1.tv_in1k` | portable | 59,18 | 81,32 |
| `squeezenet1_1.tv_in1k` | portable fp32 | 59,22 | 81,34 |
| `squeezenet1_1.tv_in1k` | kernels | 59,18 | 81,30 |

Rendimiento y memoria medidos en una RTX 5060 Ti 16 GB (sm_120):

| Backend | Tiempo 224x224 (ms) | Pico asignado / reservado (MiB) | Carga (s) | Primera llamada (s) |
|---|---|---|---|---|
| original fp32 | 1,72 | 10 / 30 | 1,09 | 0,37 |
| portable | 0,52 | 8 / 32 | 0,29 | 0,10 |
| kernels | 0,38 | 7 / 10 | 0,37 | 0,02 |

Con `torch.compile` (portable) se midió 1,13 ms y con TensorRT fp16 0,214 ms; los tiempos de preparación fueron de 4,49 s (compile en frío) y 9,10 s (build ONNX + engine). No se comparan en la ficha con otros modelos clasificadores de la misma familia.

## Requisitos de hardware

- VRAM estimada: menos de 10 MiB de pico asignado en GPU (portable 8 MiB, kernels 7 MiB) para una imagen a 224x224 en fp16; no hay requisitos de memoria significativos.
- GPU recomendadas: cualquier NVIDIA con soporte CUDA reciente; las mediciones se hicieron en RTX 5060 Ti 16 GB. Funciona también en CPU en fp32.
- Cabe en cualquier GPU consumer: RTX 4090, RTX 5060 Ti, GTX 10xx y superiores con CUDA; incluso en dispositivos de gama de entrada.
- Opciones de despliegue: la librería fastforks (instalación con `pip install fastforks`), backend portable o kernels. No se documentan exportaciones GGUF, ONNX ni despliegues con vLLM, llama.cpp u Ollama (no aplican a un clasificador de imágenes).
- Latencia y throughput: 0,38 ms (kernels), 0,52 ms (portable) y 0,214 ms (TensorRT fp16) por imagen a 224x224; la primera llamada tras cargar cuesta entre 0,02 y 0,37 s según el backend.
- Backend kernels: requiere un kernel precompilado para la arquitectura de la GPU (se descarga de fastforks/kernel-libs en el primer uso) y un driver NVIDIA reciente; si no hay kernel disponible, lanza `BackendUnavailableError`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet (aprox.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SqueezeNet 1.1 (fastforks) | ~1,24 M | 224x224 | 59,18 % (medido en esta ficha) | BSD-3-Clause (pesos sin licencia separada) | fastforks / torchvision |
| MobileNetV2 | ~3,4 M | 224x224 | ~71 % | Apache-2.0 (torchvision) | torchvision, varias librerias |
| ShuffleNetV2 | ~2,3 M | 224x224 | ~69 % | Apache-2.0 | torchvision |
| AlexNet | ~60 M | 224x224 | ~56 % | BSD-3-Clause (torchvision) | torchvision |

Nota: las cifras de Top-1 de los modelos comparados no están en la información proporcionada y corresponden a referencias conocidas del campo; tómese como orientación. La ventaja de SqueezeNet 1.1 es su tamaño de pesos muy reducido (unos pocos MiB) frente a MobileNetV2 o ShuffleNetV2, a costa de una precisión menor.

## Limitaciones y advertencias

- Es un clasificador de imágenes fijo a ImageNet-1k: no admite prompts, texto ni entradas de tamaño distinto a 224x224 sin reescalado y recorte previos.
- Precisión moderada (top-1 en torno al 59 %): no es adecuado para aplicaciones que requieran alta exactitud sin una etapa posterior de verificación.
- Sesgos heredados del dataset ImageNet-1k: las clases reflejan la distribución, sesgos y etiquetas de ILSVRC 2012.
- Riesgo de alucinación en forma de clasificaciones erróneas: al ser una red pequeña, tiende a fallar en clases poco representadas o imágenes fuera de dominio.
- Licencia: el código es BSD-3-Clause; los autores no declaran una licencia separada para los pesos. El card indica "commercial use: yes" pero conviene verificar las condiciones antes de uso productivo.
- El repositorio no aloja los pesos: depende de que el enlace a download.pytorch.org y el hash SHA-256 sigan siendo válidos; cualquier cambio en el servidor de origen rompería la verificación.
- El backend kernels requiere un driver NVIDIA reciente y kernels precompilados para la arquitectura de la GPU; no hay fallback silencioso si no están disponibles.
- Sin datos de idiomas: no aplica a texto, pero el modelo no está pensado para describir ni etiquetar texto.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/squeezenet
- Librería fastforks: https://github.com/kleinicke/fastforks
- Card del modelo (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/squeezenet/card.toml
- Benchmarks de fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Kernels backend: https://huggingface.co/fastforks/kernel-libs
- Código original (pytorch/vision en commit 1f1a920d685d): https://github.com/pytorch/vision/tree/1f1a920d685d46dfbe187934b785b7ecb7a182f2
- Licencia del código original: https://github.com/pytorch/vision/blob/1f1a920d685d46dfbe187934b785b7ecb7a182f2/LICENSE
- Pesos (squeezenet1_1-b8a52dc0.pth): https://download.pytorch.org/models/squeezenet1_1-b8a52dc0.pth
