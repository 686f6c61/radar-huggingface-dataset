# fastforks/vgg

## Resumen

Repositorio de model card para VGG16 en la librería fastforks. No contiene pesos: actúa como ficha de registro que apunta a los pesos originales de torchvision (`vgg16-397923af.pth`) y verifica su integridad mediante SHA-256. La arquitectura subyacente es la VGG original de Simonyan y Zisserman (2014): convoluciones 3x3 apiladas y tres capas totalmente conectadas, con unos 138 millones de parámetros en la variante VGG16.

El modelo resuelve clasificación de imágenes sobre ImageNet-1k (1000 clases), devolviendo logits. Su relevancia actual es de infraestructura: fastforks ofrece backends alternativos (`portable` y `kernels`) que aceleran la inferencia respecto al código original, con métricas de paridad numérica documentadas. La entrada es fija de 224x224 píxeles RGB.

La ficha está pensada para desarrolladores que evalúan si integrar esta variante de VGG16 a través de fastforks frente a la carga estándar de torchvision. Los datos de rendimiento y precisión se han medido en una RTX 5060 Ti de 16 GB con torch 2.14.1+cu130.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN VGG (convoluciones 3x3 apiladas + 3 capas FC) |
| Parámetros totales | no disponible en la información proporcionada |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen, entrada fija 224x224) |
| Tipos de cuantización | fp16 y fp32 (según datos de benchmark); no se documentan cuantizaciones enteras |
| Idiomas soportados | no disponible |
| Licencia | `other` / `see-model-card`; código BSD-3-Clause; licencia de pesos no declarada explícitamente por los autores (se asume BSD-3-Clause a partir del código) |
| Formato de pesos | `.pth` (PyTorch) descargado desde download.pytorch.org; este repositorio no aloja pesos |

## Arquitectura y entrenamiento

VGG16 es una red convolucional feed-forward con bloques de convoluciones 3x3 y max-pooling, seguida de tres capas totalmente conectadas que producen los logits de las 1000 clases de ImageNet-1k. La variante registrada es `vgg16.tv_in1k@1`, el checkpoint de torchvision entrenado sobre ILSVRC 2012 (ImageNet-1k).

No se documentan en la información disponible detalles sobre el procedimiento de entrenamiento (número de tokens/epochs, aumentos de datos, ni si hubo ajuste con RLHF u otras técnicas, que en cualquier caso no aplican a este tipo de modelo). La innovación relevante de este repositorio no está en el modelo sino en la infraestructura: fastforks proporciona backends `portable` y `kernels` (kernels CUDA propios: `cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`, `dw_conv`, `torch_resize`) con verificación de paridad numérica frente al código original (max |diff| <= 0.002 en CPU fp32; mean |diff| <= 0.02 y p99 <= 0.08 en GPU fp16).

## Capacidades

- Clasificación de imágenes RGB en 1000 clases de ImageNet-1k, devolviendo logits.
- Entrada fija 224x224 (redimensionado del lado corto a 256 y recorte central).
- Ejecución en GPU NVIDIA mediante backends `portable` (PyTorch) y `kernels` (CUDA propio), con selección automática en `mode="auto"`.
- Soporte de `torch.compile` y exportación a TensorRT (fp16) según los benchmarks del repositorio.
- Integración con el paquete `pip install fastforks` mediante API `classification.load("vgg16.tv_in1k")` y método `result.top(5)`.
- No soporta generación de texto, tool calling, agentes, visión general más allá de la clasificación, ni capacidades multilingües (no aplica).

## Casos de uso

- Etiquetado automático de catálogos de producto: clasificar fotografías de artículos en las 1000 categorías de ImageNet como paso previo a un sistema de búsqueda o filtrado.
- Moderación de contenido por categoría: filtrar imágenes que entren en clases sensibles usando los logits como señal para políticas de revisión.
- Clasificación rápida en pipelines de visión industrial: con 1,17 ms por imagen en TensorRT fp16, sirve para inspección de piezas en línea de producción donde la latencia importa.
- Prototipado de investigación con backends acelerados: usar los kernels CUDA de fastforks para comparar tiempos y precisión frente a la carga original de torchvision (72,96 % top-1 frente a 72,86 % fp32 original en la medición documentada).
- Servicio de clasificación en GPU de consumo: con ~330 MiB de memoria pico en backend `portable` fp16, cabe holgadamente en GPUs como RTX 5060 Ti y similares, permitiendo despliegues en estaciones de trabajo.
- Benchmarking de kernels y exportaciones: usar el modelo como referencia reproducible para validar TensorRT, `torch.compile` o nuevos kernels antes de aplicarlos a arquitecturas más pesadas.
- Clasificación por lotes en pipelines offline: procesar grandes colecciones de imágenes con el backend `kernels` para reducir el coste computacional frente a la implementación original.
- Verificación de integridad de checkpoints: el repositorio documenta SHA-256 de los pesos originales, útil en flujos de auditoría de dependencias de modelos.

## Benchmarks y rendimiento

Rendimiento en clasificación sintética, entrada 224x224 (RTX 5060 Ti 16 GB, sm_120, torch 2.14.1+cu130):

| Variante | Backend | Tiempo (ms) | Speed-up vs original | Speed-up vs portable | Mem. pico asignada / reservada (MiB) |
|---|---|---|---|---|---|
| `vgg16.tv_in1k` | original fp32 | 3,62 | — | — | 825 / 846 |
| `vgg16.tv_in1k` | original | 4,09 | — | — | 825 / 846 |
| `vgg16.tv_in1k` | portable | 2,01 | — | — | 330 / 388 |
| `vgg16.tv_in1k` | kernels | 1,49 | 2,4x | 1,3x | 309 / 346 |

Arranque y primera llamada:

| Variante | Carga (s): original / portable / kernels | Primera llamada (s): original / portable / kernels |
|---|---|---|
| `vgg16.tv_in1k` | 3,22 / 1,03 / 1,02 | 0,30 / 0,05 / 0,02 |

Comparativa `torch.compile` y TensorRT (entrada 224x224):

| Variante | portable | compile | TensorRT fp16 | kernels | Preparación compile (primera llamada en frío) | Preparación ONNX + engine | Mem. pico (MiB) portable / compile / kernels / TensorRT |
|---|---|---|---|---|---|---|---|
| `vgg16.tv_in1k` | 2,01 ms | 1,86 ms | 1,17 ms | 1,49 ms | 4,08 s | 15,9 s | 330/388; 342/368; 309/346; 599/628 |

Precisión en ImageNet-1k val (5000 imágenes aleatorias, top-1 / top-5 en %):

| Variante | original fp32 | original fp16 | portable | portable fp32 | kernels |
|---|---|---|---|---|---|
| `vgg16.tv_in1k` | 72,86 / 90,68 | 72,84 / 90,68 | 72,90 / 90,64 | 72,88 / 90,62 | 72,96 / 90,62 |

## Requisitos de hardware

- VRAM estimada para inferencia: ~330 MiB asignados / ~388 MiB reservados en backend `portable` fp16; ~309 / ~346 MiB con `kernels`; ~825 MiB en el código original fp32.
- GPU recomendadas: cualquier NVIDIA con arquitectura soportada por los kernels precompilados (el benchmark se realizó en RTX 5060 Ti 16 GB, sm_120). Para el backend `kernels` se requiere un driver NVIDIA reciente y un binario precompilado en fastforks/kernel-libs para la arquitectura concreta.
- ¿Cabe en GPU de consumo? Sí, con amplio margen: menos de 1 GiB de memoria pico en todos los backends.
- Opciones de despliegue: paquete `fastforks` (`mode="portable"` basado en PyTorch o `mode="kernels"` con kernels CUDA propios), exportación ONNX y TensorRT; también se puede usar la carga estándar de torchvision.
- Latencia y throughput estimados: 1,49 ms/imagen con `kernels`, 2,01 ms con `portable`, 1,17 ms con TensorRT fp16 y 4,09 ms con el código original (mediciones en RTX 5060 Ti 16 GB). No se documenta throughput agregado en imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Top-1 ImageNet (según dato disponible) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VGG16 (fastforks) | no disponible en la ficha | 224x224 fija | 72,90–72,96 % (medido en val 5000 imgs) | other; código BSD-3-Clause | HF `fastforks/vgg` (sin pesos) + torchvision |
| VGG16 original (torchvision, `vgg16.tv_in1k`) | no disponible en la información | 224x224 | 72,86 % fp32 / 72,84 % fp16 | BSD-3-Clause (código); pesos sin licencia declarada | torchvision |
| Otras CNN de torchvision (ResNet, etc.) | no disponible | no disponible | no disponible en la información | BSD-3-Clause típicamente | torchvision |
| Vision Transformer (ViT) de torchvision | no disponible | no disponible | no disponible en la información | BSD-3-Clause típicamente | torchvision |

No se han publicado en la información disponible datos comparativos con modelos de la misma categoría más allá del propio VGG16 original.

## Limitaciones y advertencias

- El repositorio no contiene pesos: depende de la descarga externa desde download.pytorch.org y de la verificación SHA-256 contra `card.toml`.
- Precisión modesta: ~73 % top-1 en ImageNet-1k, inferior a arquitecturas CNN y ViT más modernas.
- Entrada fija de 224x224: no admite resolución variable sin adaptar el pipeline.
- Idioma: no aplica, es un modelo de clasificación de imágenes sin componentes textuales.
- Licencia: el código es BSD-3-Clause, pero los autores no declaran una licencia separada para los pesos; la ficha asume BSD-3-Clause a partir del código y recomienda comprobarlo antes de cualquier uso comercial.
- Uso en producción: requiere un binario de kernel CUDA precompilado para la arquitectura de la GPU si se usa `mode="kernels"`; si no existe, lanza `BackendUnavailableError` y no hace fallback silencioso.
- Sesgos: no documentados en la información disponible; el modelo está entrenado exclusivamente sobre ImageNet-1k (ILSVRC 2012) y su vocabulario de 1000 clases es limitado frente a taxonomías más amplias.
- Riesgo de alucinación: no aplica a generación de texto, aunque sí existe riesgo de clasificación errónea fuera de la distribución de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/vgg
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels backend: https://huggingface.co/fastforks/kernel-libs
- Código original (torchvision, commit `1f1a920d685d`): https://github.com/pytorch/vision
- Licencia de torchvision: https://github.com/pytorch/vision/blob/1f1a920d685d46dfbe187934b785b7ecb7a182f2/LICENSE
- Defininición de tarjeta (`card.toml`): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/vgg/card.toml
- Protocolo de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Pesos originales: https://download.pytorch.org/models/vgg16-397923af.pth
