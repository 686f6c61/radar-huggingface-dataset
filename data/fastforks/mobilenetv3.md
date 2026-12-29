# fastforks/mobilenetv3

## Resumen

MobileNetV3 es una arquitectura de red neuronal convolucional para clasificación de imágenes presentada originalmente por Howard et al. en 2019. Esta ficha corresponde al repositorio `fastforks/mobilenetv3`, un paquete de integración desarrollado por fastforks que no aloja los pesos del modelo, sino que descarga el checkpoint original de torchvision y lo verifica mediante SHA-256. El modelo realiza clasificación sobre ImageNet-1k y devuelve logits para las 1000 clases.

La variante incluida es `mobilenet_v3_large.tv2_in1k`, que alcanza un 76,36 % de top-1 y un 92,94 % de top-5 en ImageNet-1k (protocolo original en fp32). El valor diferencial del repositorio es su doble backend: uno portable en PyTorch y otro con kernels CUDA personalizados que, según las mediciones del autor en una RTX 5060 Ti 16 GB, reduce el tiempo de inferencia por imagen a 0,524 ms frente a los 4,33 ms del código original en fp32, es decir, una mejora de 8,3x.

El modelo es relevante para desarrolladores que necesitan clasificación de imágenes de baja latencia en GPU de consumo, con inferencias sub-milisegundo y un consumo de memoria mínimo (46-92 MiB de pico según el backend).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN MobileNetV3 (inverted residuals con squeeze-excite y hard-swish) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de imagen 224x224 RGB) |
| Tipos de cuantizacion | fp32 y fp16 (no se mencionan cuantizaciones de enteros) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin texto) |
| Licencia | Código BSD-3-Clause; pesos sin licencia separada declarada (ver model card) |
| Formato de pesos | `.pth` (checkpoint PyTorch de torchvision, descargado externamente) |

Otras especificaciones relevantes:

| Parametro | Valor |
|---|---|
| Variante incluida | `mobilenet_v3_large.tv2_in1k@1` |
| Tarea | Clasificacion de imagenes (ImageNet-1k, 1000 clases) |
| Salida | `logits` |
| Backends | `portable`, `kernels` |
| Tamaño de entrada | Fijo 224x224 (redimensionado lado corto 232 y recorte central) |
| Repositorio | Solo model card, sin pesos alojados |
| SHA-256 (12 primeros hex) | `5c1a416349c4` |

## Arquitectura y entrenamiento

MobileNetV3 es una red convolucional diseñada mediante búsqueda arquitectónica (NAS) y optimización de hardware, que combina bloques de residual invertido con squeeze-and-excite y funciones de activación hard-swish. La variante `large` de torchvision (`tv2_in1k`) se entrenó originalmente sobre ImageNet-1k (ILSVRC 2012) y se distribuye como checkpoint preentrenado en el repositorio de torchvision en el commit `1f1a920d685d`.

El repositorio fastforks no entrena ni modifica el modelo: actúa como capa de integración que descarga el checkpoint original, verifica su integridad mediante SHA-256 y ofrece dos rutas de ejecución. El backend `portable` ejecuta el modelo en PyTorch estándar (fp16 por defecto). El backend `kernels` utiliza kernels CUDA propios (`cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`, `dw_conv`, `torch_resize`) que se descargan desde `fastforks/kernel-libs` según la arquitectura de GPU. Además, el autor reporta verificación de paridad frente al código original: en CPU float32, diferencia máxima menor o igual a 0,002; en GPU float16, diferencia media menor o igual a 0,02 y p99 menor o igual a 0,08 en los logits.

## Capacidades

- Clasificación de imágenes RGB en 1000 clases de ImageNet-1k, devolviendo logits y un método `top(5)` para obtener las cinco clases más probables.
- Ejecución en GPU con precisión fp16 y fp32.
- Backend `portable` basado en PyTorch y backend `kernels` con kernels CUDA personalizados para reducir latencia.
- Integración con `torch.compile` y exportación a ONNX/TensorRT (reportados en las mediciones del autor).
- Selección automática de backend mediante `mode="auto"`, que elige `kernels` cuando puede ejecutarse y registra la decisión.
- Verificación de integridad de pesos mediante SHA-256.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imágenes puro.

## Casos de uso

- Moderación de contenido en plataformas de usuario: el modelo clasifica imágenes en 1000 categorías de ImageNet con latencia de 0,5-0,7 ms por imagen en GPU, lo que permite procesar flujos de subida de imágenes en tiempo real con hardware de consumo.
- Etiquetado automático de catálogos e-commerce: dada su baja huella de memoria (46-92 MiB de pico), se pueden ejecutar varias instancias en una sola GPU consumer para etiquetar lotes de imágenes de producto.
- Preprocesado en pipelines de visión por computador: como extractor o filtro previo que descarta imágenes irrelevantes antes de pasarlas a modelos más pesados de detección o segmentación.
- Sistemas de búsqueda visual por categoría: generar etiquetas de clase para indexar imágenes y habilitar filtros por categoría en aplicaciones de galería o archivo.
- Prototipado e investigación en visión: con paridad verificada frente al código original de torchvision, sirve como referencia rápida para experimentos de clasificación sin depender del loader estándar.
- Despliegue en dispositivos con GPU NVIDIA consumer (por ejemplo, RTX 5060 Ti): el backend `kernels` reduce la primera llamada a 0,04 s frente a 1,97 s del código original, lo que facilita arranques en frío en servicios serverless o contenedores.

## Benchmarks y rendimiento

Precisión en ImageNet-1k (5000 imágenes aleatorias de validación):

| Variante | Backend / precisión | Top-1 (%) | Top-5 (%) |
|---|---|---|---|
| `mobilenet_v3_large.tv2_in1k` | Original fp32 | 76,36 | 92,94 |
| `mobilenet_v3_large.tv2_in1k` | Original fp16 | 76,28 | 92,96 |
| `mobilenet_v3_large.tv2_in1k` | Portable fp16 | 76,20 | 93,06 |
| `mobilenet_v3_large.tv2_in1k` | Portable fp32 | 76,28 | 93,10 |
| `mobilenet_v3_large.tv2_in1k` | Kernels | 76,24 | 93,04 |

Latencia y memoria en clasificación sintética (entrada 224x224, RTX 5060 Ti 16 GB):

| Métrica | Original fp32 | Original | Portable | Kernels |
|---|---|---|---|---|
| Tiempo por imagen (ms) | 4,33 | 6,20 | 0,736 | 0,524 |
| Memoria pico asignada (MiB) | 65 | no disponible | 76 | 46 |
| Memoria pico reservada (MiB) | 80 | no disponible | 112 | 92 |
| Aceleración vs. original | — | — | — | 8,3x (1,4x vs. portable) |

Arranque y primera llamada:

| Métrica | Original | Portable | Kernels |
|---|---|---|---|
| Tiempo de carga (s) | 1,25 | 0,77 | 0,83 |
| Primera llamada (s) | 1,97 | 0,53 | 0,04 |

`torch.compile` y TensorRT (entrada 224x224, fp16 salvo indicación):

| Backend | Tiempo por imagen (ms) | Preparación |
|---|---|---|
| Portable | 0,736 | — |
| `torch.compile` | 2,19 | 10,2 s (cold first call) |
| TensorRT | 0,393 | 36,5 s (ONNX + engine build) |
| Kernels | 0,524 | — |

## Requisitos de hardware

- VRAM estimada: el consumo pico medido es de 46 MiB asignados / 92 MiB reservados con el backend `kernels`, y 76/112 MiB con el backend `portable`. El modelo cabe sobradamente en cualquier GPU moderna.
- GPU recomendadas: cualquiera compatible con CUDA; las mediciones se realizaron en una NVIDIA RTX 5060 Ti 16 GB (sm_120).
- Cabe en GPU consumer: sí, incluso en GPU de gama baja con 4 GB de VRAM. No se aportan datos de ejecución en CPU más allá de la verificación de paridad (max |diff| <= 0,002 en float32).
- Opciones de despliegue: `fastforks` (instalación vía `pip install fastforks`), PyTorch nativo, `torch.compile`, exportación a ONNX y TensorRT. El backend `kernels` requiere compatibilidad de arquitectura de GPU y controladores NVIDIA recientes; si no hay kernel precompilado para la GPU, lanza `BackendUnavailableError` sin degradar silenciosamente.
- Latencia y throughput: 0,524 ms por imagen con `kernels` en 224x224 (≈ 1.900 imágenes/s por GPU en la RTX 5060 Ti); 0,736 ms con `portable`; 0,393 ms con TensorRT. Primera llamada de 0,04 s con `kernels`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MobileNetV3-Large (esta variante) | CNN | no disponible | 224x224 | 76,36 % (medido por fastforks) | BSD-3-Clause (código) | fastforks / torchvision |
| MobileNetV3-Small | CNN | no disponible | 224x224 | no disponible en esta ficha | BSD-3-Clause (código) | torchvision |
| ResNet-50 | CNN | no disponible | 224x224 | no disponible en esta ficha | BSD-3-Clause (torchvision) | torchvision |
| EfficientNet-B0 | CNN | no disponible | 224x224 | no disponible en esta ficha | BSD-3-Clause (torchvision) | torchvision |

No se dispone de datos de benchmarks comparativos de otros modelos en la información proporcionada; los valores de esta tabla solo incluyen los datos medidos en la model card de fastforks.

## Limitaciones y advertencias

- El repositorio no contiene los pesos: cualquier uso requiere descargar el checkpoint de PyTorch desde `download.pytorch.org`, lo que implica acceso a red y dependencia de la disponibilidad de ese servidor.
- Licencia ambigua de los pesos: la model card indica que los autores no declaran una licencia separada para los pesos y que la licencia BSD-3-Clause del código se asume por herencia; el autor recomienda revisar los términos antes de usos distintos de investigación.
- El modelo solo acepta entradas de tamaño fijo 224x224; imágenes de otra resolución deben redimensionarse (lado corto 232) y recortarse al centro.
- Es un clasificador cerrado a las 1000 categorías de ImageNet-1k; las clases fuera de ese vocabulario no se reconocen correctamente y las imágenes ambiguas pueden asignarse a la categoría más cercana con alta confianza.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas en distribuciones alejadas de ImageNet (dominios médicos, industriales, arte, etc.).
- La primera llamada del backend `kernels` requiere descargar el kernel precompilado desde `fastforks/kernel-libs`; sin conexión o sin kernel para la arquitectura de GPU se produce `BackendUnavailableError` (no hay degradación automática silenciosa).
- El backend `kernels` necesita controladores NVIDIA recientes y una arquitectura de GPU soportada (validada en sm_120).
- Las mediciones de latencia y memoria se realizaron con una única configuración (RTX 5060 Ti 16 GB, torch 2.14.1+cu130); no se garantizan los mismos rendimientos en otro hardware.
- No hay información sobre sesgos de género, raza o etnia medidos específicamente para esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/mobilenetv3
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels precompilados: https://huggingface.co/fastforks/kernel-libs
- Model card en TOML: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/mobilenetv3/card.toml
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Código original (torchvision): https://github.com/pytorch/vision
- Licencia torchvision: https://github.com/pytorch/vision/blob/1f1a920d685d46dfbe187934b785b7ecb7a182f2/LICENSE
- Checkpoint de pesos original: https://download.pytorch.org/models/mobilenet_v3_large-5c1a4163.pth
