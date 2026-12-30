# fastforks/segnext

## Resumen

SegNeXt (fastforks) es un paquete de inferencia para los modelos de segmentación semántica SegNeXt, propuestos por Guo et al. en 2022. El repositorio `fastforks/segnext` no aloja pesos: es únicamente una model card que describe cómo `fastforks` descarga los checkpoints originales de mmsegmentation (entrenados sobre ADE20K, 150 clases) y los verifica mediante SHA-256. Incluye cuatro variantes del backbone convolucional con atención MSCAN: tiny, small, base y large, todas con la cabeza ligera Hamburger.

La relevancia práctica de este empaquetado está en la eliminación de dependencias de mmseg y mmcv: el código de red está vendorizado y se ofrece en dos backends, `portable` (PyTorch) y `kernels` (kernels personalizados en CUDA). Según las mediciones del autor en una RTX 5060 Ti de 16 GB, el backend `kernels` reduce el tiempo de inferencia hasta 7,4 veces respecto al código original en fp32 y rebaja la memoria pico de aproximadamente 1,6-1,85 GiB a 110-277 MiB según variante, lo que permite procesar imágenes de hasta 1024x2048 en GPU de consumo.

Es un modelo de visión por computador, no un modelo de lenguaje: no tiene parámetros de contexto ni capacidades generativas de texto. La ficha siguiente recoge sus especificaciones como modelo de segmentación semántica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional con atención MSCAN (SegNeXt, Guo et al. 2022) y cabeza ligera Hamburger |
| Parametros totales | No disponible (no se indica el recuento por variante) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen de cualquier H x W >= 1, redimensionada o con padding dentro del modelo |
| Tipos de cuantizacion | fp32 y fp16 (el backend portable usa fp16, o fp32 cuando fp16 no es soportado o no es finito); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo de imagen, sin componente lingüístico) |
| Licencia | Apache-2.0 (código y pesos de las cuatro variantes; uso comercial permitido) |
| Formato de pesos | `.pth` de PyTorch, descargados desde download.openmmlab.com y verificados por SHA-256 |

Variantes disponibles:

| Variante | SHA-256 (12 primeros digitos) | Licencia de pesos | Uso comercial |
|---|---|---|---|
| `segnext-mscan-t-ade20k@1` | `226138b43873` | Apache-2.0 | Si |
| `segnext-mscan-s-ade20k@1` | `ae9f7baa3081` | Apache-2.0 | Si |
| `segnext-mscan-b-ade20k@1` | `647a0cda7678` | Apache-2.0 | Si |
| `segnext-mscan-l-ade20k@1` | `6593bd76d60d` | Apache-2.0 | Si |

## Arquitectura y entrenamiento

SegNeXt es una red de segmentación semántica cuyo bloque fundamental es MSCAN, un mecanismo de atención convolucional multiplexada que sustituye la autoatención de los transformers por convoluciones de distintas escalas. La cabeza de segmentación es Hamburger, un decodificador ligero de tipo matrix decomposition. El paquete de fastforks vendoriza el código de mmsegmentation en el commit `c685fe6767c4`, de modo que no requiere instalar mmseg ni mmcv.

Los checkpoints originales de mmsegmentation se entrenaron sobre el conjunto de segmentación semántica ADE20K (SceneParsing, 150 clases), con configuraciones `1x16` a 512x512 y 160k iteraciones de optimización con AdamW según la nomenclatura de los ficheros. El modelo parte de un backbone preentrenado en ImageNet-1k (ILSVRC 2012, clasificación). No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de segmentación.

La innovación principal del empaquetado fastforks es el backend `kernels`, con kernels CUDA propios publicados en `fastforks/kernel-libs`. Frente al código original en fp32, acelera la inferencia entre 4,6 y 7,4 veces en las cuatro variantes a 1024x2048.

## Capacidades

- Segmentación semántica por píxel de una única imagen RGB de entrada.
- Salida de etiquetas de clase por píxel; opcionalmente logits con `logits=True`.
- Predicción sobre 150 clases de ADE20K, orientadas a escenas interiores y urbanas.
- Acepta entradas de cualquier tamaño H x W >= 1, con redimensionado o padding interno.
- Dos backends intercambiables: `portable` (PyTorch) y `kernels` (CUDA).
- Compatible con `torch.compile` y TensorRT (fp16) según las pruebas del autor.
- Tier declarado: `stable`.

No dispone de generación de texto, razonamiento, código, tool calling, capacidad de agentes ni soporte multilingüe.

## Casos de uso

- Segmentación de escenas interiores en productos de realidad aumentada: la variante `segnext-mscan-t-ade20k` a 1024x2048 tarda 2,84 ms en el backend `kernels` con 110 MiB pico, adecuada para inferencia en tiempo real en GPU de consumo.
- Preprocesado de imágenes para pipelines de edición fotográfica: obtener máscaras de 150 clases (suelo, pared, cielo, mobiliario) permite segmentación interactiva sin modelos de prompt de gran tamaño.
- Análisis de imágenes aéreas o de gran resolución: la entrada admite cualquier tamaño y el modelo procesa 1024x2048 en menos de 12 ms con `segnext-mscan-l-ade20k` en fp16 con kernels.
- Clasificación de píxeles para conducción autónoma en prototipos de investigación: las máscaras de carretera, vehículos, peatones y vegetación de ADE20K son un punto de partida común para evaluación de algoritmos.
- Servicio de segmentación por lotes en servidor con TensorRT: el paquete incluye medidas de construcción de motor ONNX/TensorRT (56-82 s) y tiempos de 16-32 ms por imagen 1024x2048, útiles para dimensionar un servicio de alto rendimiento.
- Datos sintéticos y aumento de datos: las máscaras semánticas obtenidas sirven para entrenar o etiquetar otros modelos de visión, aprovechando que las cuatro variantes consumen menos de 0,5 GiB reservados en el backend portable.
- Ejecución en entornos sin mmseg/mmcv: la vendorización del código permite integrar SegNeXt en entornos de producción con dependencias mínimas de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no se incluyen mIoU ni métricas de precisión sobre ADE20K). Las únicas medidas proporcionadas son de latencia y memoria en una RTX 5060 Ti de 16 GB (sm_120) con entrada sintética de 1024x2048.

Tiempo de inferencia y memoria pico:

| Variante | Original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Memoria portable (MiB, alloc/reserved) | Memoria kernels (MiB, alloc/reserved) |
|---|---|---|---|---|---|---|
| `segnext-mscan-t-ade20k` | 21,1 | 23,8 | 16,1 | 2,84 | 241 / 278 | 110 / 158 |
| `segnext-mscan-s-ade20k` | 28,6 | 23,3 | 18,9 | 3,90 | 259 / 282 | 164 / 222 |
| `segnext-mscan-b-ade20k` | 44,8 | 33,9 | 28,7 | 6,71 | 285 / 324 | 190 / 264 |
| `segnext-mscan-l-ade20k` | 69,7 | 52,2 | 43,5 | 11,3 | 326 / 358 | 277 / 360 |

Aceleración del backend `kernels` frente a original fp32: 7,4x (t), 6,0x (s), 5,0x (b) y 4,6x (l).

Rendimiento con `torch.compile` y TensorRT (entrada 1024x2048):

| Variante | Portable (ms) | Compile (ms) | TensorRT fp16 (ms) | Kernels (ms) | Preparacion compile (s) | Preparacion ONNX+engine (s) |
|---|---|---|---|---|---|---|
| `segnext-mscan-t-ade20k` | 16,1 | 16,6 | 16,0 | 2,84 | 19,1 | 59,6 |
| `segnext-mscan-s-ade20k` | 18,9 | 24,9 | 18,0 | 3,90 | 17,2 | 56,6 |
| `segnext-mscan-b-ade20k` | 28,7 | 40,7 | 23,3 | 6,71 | 24,1 | 66,3 |
| `segnext-mscan-l-ade20k` | 43,5 | 63,6 | 32,3 | 11,3 | 34,9 | 82,2 |

Carga de pesos: 0,19-0,57 s en original y 0,25-0,64 s en kernels según variante. Primera llamada a 512x512: 0,10-0,21 s con kernels.

## Requisitos de hardware

- VRAM de inferencia a 1024x2048: 110-277 MiB pico con `kernels`; 241-326 MiB con `portable`; 1593-1849 MiB con el código original en fp32.
- TensorRT necesita más memoria total por motor y PyTorch (1476-1634 MiB pico reservado), porque el runtime incluye el motor optimizado y la infraestructura de PyTorch.
- GPU de pruebas del autor: RTX 5060 Ti 16 GB (sm_120). No se documentan pruebas en A100, H100 ni RTX 4090.
- Las cuatro variantes caben sobradamente en cualquier GPU de consumo moderna, con menos de 0,5 GiB para inferencia fp16 y menos de 0,4 GiB con kernels.
- Opciones de despliegue documentadas: PyTorch con backend `portable`, backend `kernels` (CUDA), `torch.compile` y exportación a ONNX y TensorRT. No se documenta soporte de vLLM, llama.cpp ni Ollama, lógicos por tratarse de un modelo de visión.
- Latencia a 1024x2048 en RTX 5060 Ti: 2,84 ms (t) a 11,3 ms (l) con Python y `kernels`; 16-43,5 ms con `portable`; 16-32,3 ms con TensorRT.
- Compilación a TensorRT: 56,6-82,2 s de construcción de motor; `torch.compile` añade 17,2-34,9 s de preparación.

## Comparativa con modelos similares

No se han publicado resultados de precisión (mIoU sobre ADE20K) en la información disponible, por lo que la comparativa se limita a características estructurales y de empaquetado.

| Modelo | Tamaño de entrada | Dependencias | Licencia | Uso comercial | Empaquetado |
|---|---|---|---|---|---|
| `fastforks/segnext` | H x W >= 1 (probado hasta 1024x2048) | PyTorch; sin mmseg/mmcv | Apache-2.0 | Si | Model card sin pesos; descarga con SHA-256 |
| mmsegmentation SegNeXt (original) | 512x512 en la configuracion de entrenamiento | mmseg, mmcv | Apache-2.0 | Si (verificar licencia de mmsegmentation) | Pesos `.pth` alojados en download.openmmlab.com |
| Otros modelos de segmentación semántica (p. ej. familias de segmentación basadas en transformer) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación con otras familias (DeepLabV3+, Mask2Former, etc.) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: si no se dispone de acceso a los enlaces de download.openmlab.com, no es posible ejecutar el modelo.
- No se publica mIoU ni ningún benchmark de precisión, por lo que el rendimiento de segmentación debe validarse en el caso de uso propio.
- Las clases son las 150 de ADE20K; dominios fuera de ese vocabulario (medicina, satélite específico, industriales) requerirán reentrenamiento.
- Los pesos están entrenados y pensados para escenas interiores y urbanas de ADE20K; existe riesgo de sesgo hacia las categorías y objetos más frecuentes del dataset.
- La licencia declarada es Apache-2.0 para código y pesos, pero la card advierte de que las cadenas originales del código se registran tal cual y que se trata de un paquete de uso de investigación; conviene revisar la licencia de mmsegmentation y de los datos de entrenamiento antes de un uso comercial distinto del inferencial.
- Las mediciones se han realizado en una única GPU (RTX 5060 Ti 16 GB, sm_120); los tiempos en otras arquitecturas pueden variar.
- No se documenta el recuento de parámetros de cada variante ni el consumo de memoria de entrenamiento o ajuste fino.
- `torch.compile` en esta configuración resultó más lento que el backend `portable` en tres de las cuatro variantes (p. ej. 40,7 ms frente a 28,7 ms en base), según los datos del autor.
- El soporte de `kernels` depende de CUDA y de la biblioteca `fastforks/kernel-libs`; en entornos sin esa dependencia habrá que usar `portable`.
- Es un modelo de segmentación semántica, no de instancias ni panóptico: no separa objetos individuales de la misma clase.

## Enlaces

- Model card: https://huggingface.co/fastforks/segnext
- Codigo fastforks: https://github.com/kleinicke/fastforks
- Kernels: https://huggingface.co/fastforks/kernel-libs
- Codigo original: https://github.com/open-mmlab/mmsegmentation (commit `c685fe6767c4`)
- Definicion de variantes y hashes: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/segmentation/models/segnext/card.toml
- Benchmark y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Evidencia de licencia: https://github.com/open-mmlab/mmsegmentation/blob/c685fe6767c4cadf6b051983ca6208f1b9d1ccb8/README.md#license
- Pesos `segnext-mscan-t-ade20k`: https://download.openmlab.com/mmsegmentation/v0.5/segnext/segnext_mscan-t_1x16_512x512_adamw_160k_ade20k/segnext_mscan-t_1x16_512x512_adamw_160k_ade20k_20230210_140244-05bd8466.pth
- Pesos `segnext-mscan-s-ade20k`: https://download.openmlab.com/mmsegmentation/v0.5/segnext/segnext_mscan-s_1x16_512x512_adamw_160k_ade20k/segnext_mscan-s_1x16_512x512_adamw_160k_ade20k_20230214_113014-43013668.pth
- Pesos `segnext-mscan-b-ade20k`: https://download.openmlab.com/mmsegmentation/v0.5/segnext/segnext_mscan-b_1x16_512x512_adamw_160k_ade20k/segnext_mscan-b_1x16_512x512_adamw_160k_ade20k_20230209_172053-b6f6c70c.pth
- Pesos `segnext-mscan-l-ade20k`: https://download.openmlab.com/mmsegmentation/v0.5/segnext/segnext_mscan-l_1x16_512x512_adamw_160k_ade20k/segnext_mscan-l_1x16_512x512_adamw_160k_ade20k_20230209_172055-19b14b63.pth
