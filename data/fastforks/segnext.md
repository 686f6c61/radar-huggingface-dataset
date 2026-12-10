# fastforks/segnext

## Resumen

SegNeXt es una familia de modelos de segmentación semántica propuesta por Guo et al. en 2022, basada en un backbone convolucional de atención denominado MSCAN y una cabeza ligera llamada Hamburger. El repositorio `fastforks/segnext` no aloja pesos propios: es una model card que orquesta la descarga de los checkpoints oficiales de mmsegmentation entrenados sobre ADE20K (150 clases) y los verifica mediante SHA-256. Está pensado para su uso con la librería `fastforks`, que incluye una implementación del código de red sin dependencia de mmseg ni mmcv.

El interés actual de esta ficha reside en la infraestructura de despliegue: el autor publica benchmarks detallados en una RTX 5060 Ti 16 GB (sm_120) comparando el código original en fp32, el backend portable en fp16, `torch.compile`, TensorRT y los kernels propios de fastforks. Con estos últimos, el modelo `segnext-mscan-b-ade20k` procesa una imagen de 1024x2048 en 12,1 ms con 192 MiB de memoria pico asignada, lo que lo sitúa como una opción de segmentación de alta resolución viable en GPU de consumo.

Se ofrecen cuatro variantes (tiny, small, base y large) con licencia Apache-2.0 tanto en código como en pesos, lo que permite uso comercial. El modelo no es un LLM ni procesa texto: es un segmentador de imágenes que devuelve logits por píxel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MSCAN (convolucional con atención) + cabeza Hamburger; segmentación semántica densa |
| Parametros totales | no disponible (cuatro variantes: tiny, small, base, large) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen de cualquier H x W >= 1 (probado hasta 1024x2048) |
| Tipos de cuantizacion | fp32 (original), fp16 (portable, kernels, TensorRT); no se documentan cuantizaciones int8/int4 |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | `.pth` (PyTorch, checkpoints oficiales de mmsegmentation descargados externamente) |

## Arquitectura y entrenamiento

SegNeXt emplea un backbone MSCAN que combina convoluciones depthwise de gran kernel con mecanismos de atención multi-escala, sustituyendo los bloques de self-attention de los transformers visuales por atención convolucional. Sobre el backbone se sitúa una cabeza ligera denominada Hamburger, basada en descomposición matricial para modelar dependencias globales con coste reducido. La implementación de fastforks reescribe la red original de mmsegmentation (`c685fe6767c4`) para eliminar las dependencias de mmseg y mmcv, ofreciendo dos backends: `portable` (PyTorch puro) y `kernels` (kernels optimizados publicados en `fastforks/kernels`).

Los pesos son los checkpoints oficiales de mmsegmentation entrenados sobre ADE20K SceneParsing (150 clases) con configuración `1x16_512x512_adamw_160k`. El backbone se inicializa desde ImageNet-1k (ILSVRC 2012). No se documenta en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de segmentación). La innovación destacable de este fork es la verificación de integridad de pesos por SHA-256 y los kernels propios que aceleran la inferencia entre 2,3x y 2,9x respecto al código original en fp32.

## Capacidades

- Segmentación semántica densa: asigna una clase ADE20K (150 categorías) a cada píxel de una imagen RGB.
- Salida de logits por píxel cuando se invoca con `logits=True`, lo que permite post-procesado personalizado (argmax, softmax, umbrales por clase).
- Entrada de tamaño arbitrario (cualquier H x W >= 1), con redimensionado o padding interno gestionado por el modelo.
- Ejecución en dos backends: `portable` (PyTorch puro, fp16) y `kernels` (kernels CUDA optimizados).
- Compatibilidad con `torch.compile` y exportación a ONNX/TensorRT para despliegue de baja latencia.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un modelo de visión.
- No dispone de modo thinking, visión-lenguaje, audio ni generación de texto.

## Casos de uso

- Segmentación de escenas interiores y exteriores: el modelo etiqueta 150 clases de ADE20K (muebles, paredes, vegetación, vehículos, personas), adecuado para pipelines de análisis de imágenes en entornos controlados con la resolución nativa de 512x512 o superior.
- Pre-procesado para conducción autónoma o robótica: la variante `segnext-mscan-t` procesa 1024x2048 en 9,02 ms con el backend `kernels`, lo que permite segmentación por frame en tiempo real sobre GPU de consumo.
- Edición de imágenes y retoque asistido: los logits por píxel permiten construir máscaras por clase (cielo, vegetación, suelo) para sustitución de fondos o filtros selectivos.
- Análisis de imágenes satelitales o aéreas: la entrada arbitraria y el soporte probado hasta 1024x2048 permiten procesar teselas de alta resolución sin reentrenamiento.
- Moderación y clasificación de contenido visual: la segmentación densa sirve como señal auxiliar para detectar regiones de interés (personas, vehículos, objetos) en pipelines de revisión automática.
- Investigación en visión por computador: al estar el código libre de mmseg/mmcv y verificar los pesos por hash, resulta útil como baseline reproducible para comparar arquitecturas convolucionales con atención.
- Despliegue en producción con TensorRT: la variante `segnext-mscan-s` alcanza 18,0 ms en 1024x2048 con TensorRT fp16, con un coste de preparación de 56,6 s (ONNX + engine), adecuado para servicios con tráfico sostenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mIoU sobre ADE20K) en la información disponible. Los datos aportados son de latencia y memoria en una RTX 5060 Ti 16 GB (sm_120), entrada 1024x2048:

| Variante | Original fp32 (ms) | Portable fp16 (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|
| `segnext-mscan-b-ade20k` | 44,8 | 28,3 | 12,1 | 2,8x | 376 / 424 | 192 / 226 |
| `segnext-mscan-l-ade20k` | 69,7 | 43,1 | 20,7 | 2,5x | 417 / 458 | 277 / 320 |
| `segnext-mscan-s-ade20k` | 28,6 | 18,5 | 8,04 | 2,9x | 350 / 402 | 164 / 202 |
| `segnext-mscan-t-ade20k` | 21,1 | 15,9 | 9,02 | 2,3x | 332 / 378 | 110 / 158 |

Comparativa con `torch.compile` y TensorRT (misma entrada y hardware):

| Variante | Portable (ms) | Compile (ms) | TensorRT fp16 (ms) | Preparación compile (s) | Preparación ONNX+engine (s) |
|---|---|---|---|---|---|
| `segnext-mscan-b-ade20k` | 28,3 | 40,7 | 23,3 | 24,1 | 66,3 |
| `segnext-mscan-l-ade20k` | 43,1 | 63,6 | 32,3 | 34,9 | 82,2 |
| `segnext-mscan-s-ade20k` | 18,5 | 24,9 | 18,0 | 17,2 | 56,6 |
| `segnext-mscan-t-ade20k` | 15,9 | 16,6 | 16,0 | 19,1 | 59,6 |

Tiempos de carga y primera llamada (512x512): la carga oscila entre 0,13 s y 0,57 s según backend y variante; la primera llamada con `kernels` se sitúa entre 0,10 s y 0,20 s.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,11 GiB y 0,28 GiB de memoria pico asignada con el backend `kernels` a 1024x2048; entre 0,33 GiB y 0,42 GiB con `portable`; entre 1,5 GiB y 1,9 GiB con TensorRT (incluye engine y runtime de PyTorch).
- GPU recomendadas: RTX 5060 Ti 16 GB (hardware de referencia de los benchmarks, sm_120); cualquier GPU NVIDIA con soporte CUDA y al menos 2 GB de VRAM libre es suficiente para las variantes tiny y small.
- Cabe en GPU de consumo: sí, todas las variantes caben en GPUs consumer modernas; la variante tiny con `kernels` requiere ~110 MiB pico asignados.
- Opciones de despliegue: backend `portable` (PyTorch), backend `kernels` (kernels CUDA propios), `torch.compile`, exportación a ONNX y TensorRT. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de segmentación).
- Latencia y throughput: con `kernels` a 1024x2048, entre 8,04 ms (small) y 20,7 ms (large), lo que equivale a entre 48 y 124 imágenes por segundo en una sola RTX 5060 Ti 16 GB, sin contar pre/post-procesado.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SegNeXt (este repo) | MSCAN + Hamburger | no disponible (4 variantes) | imagen arbitraria, probado 1024x2048 | Apache-2.0 | pesos vía mmsegmentation, código fastforks |
| Mask2Former | Transformer con attention enmascarada | no disponible | imagen arbitraria | Apache-2.0 (mmsegmentation) | pesos vía mmsegmentation |
| SegFormer | Transformer jerárquico (MiT) | no disponible | imagen arbitraria | Apache-2.0 (mmsegmentation) | pesos vía mmsegmentation |
| DeepLabV3+ | CNN con ASPP | no disponible | imagen arbitraria | Apache-2.0 (mmsegmentation) | pesos vía mmsegmentation |

No se dispone de datos de precisión (mIoU) en la información proporcionada para establecer una comparación cuantitativa con estos modelos; la comparativa se limita a aspectos de licencia y disponibilidad.

## Limitaciones y advertencias

- El repositorio no aloja pesos: la descarga depende de los enlaces externos de mmsegmentation, lo que introduce un punto de fallo de red y de disponibilidad a largo plazo.
- Solo se ofrecen checkpoints entrenados en ADE20K (150 clases); el modelo no generaliza a otras taxonomías sin fine-tuning.
- No hay datos publicados de mIoU en esta información, por lo que no es posible verificar la calidad de segmentación frente a alternativas.
- Los benchmarks se han medido exclusivamente en una RTX 5060 Ti 16 GB (sm_120); el rendimiento en otras GPU (A100, H100, RTX 4090) no está documentado.
- `torch.compile` resulta más lento que el backend `portable` en todas las variantes probadas (por ejemplo, 40,7 ms frente a 28,3 ms en base), por lo que no se recomienda su uso sin validación previa.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que el paquete es de uso de investigación y recomienda revisar las cadenas de licencia originales antes de cualquier otro uso.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de segmentación errónea en clases poco representadas o en dominios alejados de ADE20K (escenas interiores y exteriores cotidianas).
- No se documentan sesgos demográficos ni geográficos, aunque al entrenar sobre ADE20K puede heredar el sesgo de composición de dicho dataset.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/segnext
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original de mmsegmentation (commit `c685fe6767c4`): https://github.com/open-mmlab/mmsegmentation
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Fichero de definición de variantes: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/segmentation/models/segnext/card.toml
- Pesos `segnext-mscan-b-ade20k`: https://download.openmmlab.com/mmsegmentation/v0.5/segnext/segnext_mscan-b_1x16_512x512_adamw_160k_ade20k/segnext_mscan-b_1x16_512x512_adamw_160k_ade20k_20230209_172053-b6f6c70c.pth
- Pesos `segnext-mscan-l-ade20k`: https://download.openmmlab.com/mmsegmentation/v0.5/segnext/segnext_mscan-l_1x16_512x512_adamw_160k_ade20k/segnext_mscan-l_1x16_512x512_adamw_160k_ade20k_20230209_172055-19b14b63.pth
- Pesos `segnext-mscan-s-ade20k`: https://download.openmmlab.com/mmsegmentation/v0.5/segnext/segnext_mscan-s_1x16_512x512_adamw_160k_ade20k/segnext_mscan-s_1x16_512x512_adamw_160k_ade20k_20230214_113014-43013668.pth
- Pesos `segnext-mscan-t-ade20k`: https://download.openmmlab.com/mmsegmentation/v0.5/segnext/segnext_mscan-t_1x16_512x512_adamw_160k_ade20k/segnext_mscan-t_1x16_512x512_adamw_160k_ade20k_20230210_140244-05bd8466.pth
- Evidencia de licencia de mmsegmentation: https://github.com/open-mmlab/mmsegmentation/blob/c685fe6767c4cadf6b051983ca6208f1b9d1ccb8/README.md#license
