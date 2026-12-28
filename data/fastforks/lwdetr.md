# fastforks/lwdetr

## Resumen

LW-DETR es un modelo de deteccion de objetos en tiempo real de tipo DETR (end-to-end, sin NMS) desarrollado originalmente por Baidu (Chen et al., 2024, arXiv:2406.03459) y distribuido en este repositorio `fastforks/lwdetr` como ficha de integracion para la libreria `fastforks`. Combina un codificador ViT plano con atencion intercalada de ventana y atencion global, un proyector C2f y un decodificador deformable DETR de tres capas que opera sobre las mejores propuestas del codificador, produciendo cajas, puntuaciones y etiquetas COCO directamente a la resolucion de entrada.

El modelo se publica en cinco variantes de tamano (tiny, small, medium, large y xlarge) entrenadas sobre COCO 2017 durante 60 epocas, con preentrenamiento de deteccion en Objects365 y encoders ViT inicializados desde CAEv2 auto-supervisado. La deteccion es end-to-end sin supresion de no maximos, lo que simplifica el postprocesado frente a detectores clasicos como YOLO. La entrada admite cualquier resolucion H x W >= 32 (multiplo de 32), y se han probado imagenes de hasta 3000x4000 con picos de memoria inferiores a 1 GiB en una RTX 5060 Ti de 16 GB.

Este repositorio no aloja pesos: `fastforks` descarga los archivos originales de los repos del autor (`AnnaZhang/lwdetr_*_60e_coco`) y verifica su integridad mediante SHA-256. Su relevancia actual radica en ofrecer una integracion unificada con backends `portable` y `kernels` (CUDA) que acelera la inferencia entre 2,6x y 4,5x respecto al backend portable, con latencias de 1,53 ms a 7,02 ms por imagen a 800x1344 en las variantes tiny a xlarge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DETR end-to-end con encoder ViT plano (atencion de ventana y global intercaladas), proyector C2f y decoder deformable DETR de 3 capas |
| Parametros totales | No disponible (cinco variantes: tiny, small, medium, large, xlarge) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen H x W >= 32 (multiplo de 32), probado hasta 3000x4000 |
| Tipos de cuantizacion | fp16 en las pruebas documentadas; no se detallan otros formatos |
| Idiomas soportados | No disponible (modelo de vision) |
| Licencia | Apache-2.0 (codigo y pesos; licencia de datos de entrenamiento registrada como "research-use package") |
| Formato de pesos | safetensors (`model.safetensors`) con `config.json` |

## Arquitectura y entrenamiento

LW-DETR sustituye el backbone convolucional clasico de DETR por un ViT plano con atencion intercalada de ventana y global, seguido de un proyector C2f que reduce y fusiona features y un decodificador deformable DETR de 3 capas. El decodificador opera sobre las mejores propuestas del codificador y produce directamente cajas normalizadas, puntuaciones y logits de clase sin necesidad de NMS. El modelo se evalua a 640x640 (se ignora el aspect ratio), tal como indica la model card.

El entrenamiento parte de encoders ViT inicializados con CAEv2 auto-supervisado, seguido de preentrenamiento de deteccion en Objects365 y ajuste fino en COCO 2017 (anotaciones de instancia) durante 60 epocas. La ficha no documenta el numero total de tokens de imagen ni detalles de RLHF/DPO (no aplica en tareas de deteccion). El repo de fastforks aporta dos backends de ejecucion: `portable` (PyTorch, sin kernels personalizados) y `kernels` (kernels CUDA optimizados para el backend homonimo publicado en `fastforks/kernel-libs`).

## Capacidades

- Deteccion de objetos con cajas, puntuaciones y etiquetas de las 80 clases COCO.
- Salida end-to-end sin NMS, lo que simplifica el pipeline de inferencia.
- Segmentacion de instancias (etiqueta `instance-segmentation`; la model card indica salida de mascaras de instancia).
- Entrada de imagen RGB unica con resolucion flexible: cualquier H x W >= 32, redondeada a multiplo de 32; validado hasta 3000x4000.
- Dos backends intercambiables: `portable` (PyTorch estandar) y `kernels` (CUDA optimizado).
- Inferencia en fp16; no se documentan otras precisiones.
- No soporta tool calling, agentes ni generacion de texto (modelo puramente de vision).

## Casos de uso

- **Deteccion en tiempo real en video**: con latencias de 1,53 ms (tiny, backend kernels, 800x1344) a 7,02 ms (xlarge), el modelo es adecuado para procesar flujos de video a 30 FPS o mas en placas consumer, en tareas como vigilancia, control de trafico o analisis de deportes.
- **Analisis de imagenes de alta resolucion**: el soporte hasta 3000x4000 sin reescalado forzado permite detectar objetos pequenos en imagenes de satelite, fotografia aerea, radiografias o documentos escaneados sin perder detalle.
- **Cuantificacion de aforo y conteo de personas**: la salida directa de cajas y etiquetas COCO (persona) permite integrar el modelo en sistemas de conteo en interiores y comercios con un postprocesado minimo al no requerir NMS.
- **Inspeccion industrial y control de calidad**: la variante small o medium puede ejecutarse en GPU consumer y detectar defectos o componentes en lineas de montaje a 640x640 o resoluciones personalizadas, con latencias inferiores a 10 ms por imagen.
- **Aplicaciones de robtica y conduccion asistida**: la deteccion end-to-end sin NMS y el rango de latencias bajo lo hacen adecuado para percepcion en vehiculos o robots con GPUs embebidas o consumer (RTX 5060 Ti 16 GB, por ejemplo, cabe con 0,5-0,7 GiB de pico).
- **Sistemas de recuperacion visual y anotacion automatica**: el modelo puede preetiquetar imagenes para construir datasets de segmentacion o deteccion, reduciendo el coste de anotacion manual antes de un ajuste fino en dominios especificos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de precision (mAP) sobre COCO, por lo que no se presentan tablas comparativas de calidad. Si se documentan cifras de velocidad y memoria en entrada sintetica a 800x1344:

| Modelo | Backend original (ms) | Portable (ms) | Kernels (ms) | Speed-up kernels vs portable | Memoria pico kernels (MiB alloc/res) |
|---|---|---|---|---|---|
| lw-detr-tiny-coco | 16,4 | 6,93 | 1,53 | 4,5x | 85 / 114 |
| lw-detr-small-coco | 19,9 | 8,44 | 1,92 | 4,4x | 90 / 120 |
| lw-detr-medium-coco | 23,3 | 8,59 | 2,56 | 3,4x | 122 / 166 |
| lw-detr-large-coco | 22,8 | 9,61 | 3,66 | 2,6x | 185 / 238 |
| lw-detr-xlarge-coco | 25,5 | 12,1 | 7,02 | 1,7x | 327 / 404 |

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| lw-detr-large-coco | 3,82 | 2,50 | 2,58 | 0,72 | 0,33 | 0,30 |

Los datos completos de carga y primera llamada para el resto de variantes aparecen truncados en la model card y no estan disponibles. El modelo no ha publicado metricas de precision (mAP, F1, recall) en la informacion proporcionada.

## Requisitos de hardware

- **VRAM estimada**: segun los picos medidos a 800x1344 con backend `kernels`, el rango va de 85 MiB (tiny) a 327 MiB (xlarge) de memoria asignada, y de 114 MiB a 404 MiB reservada. A 3000x4000 se observo un pico de 0,5 GiB (tiny a large) y 0,7 GiB (xlarge) en una RTX 5060 Ti 16 GB.
- **GPU recomendadas**: cualquier GPU CUDA con al menos ~1 GiB libre; se ha validado en RTX 5060 Ti 16 GB. Las cifras de fp16 y backend `kernels` estan orientadas a GPUs modernas con soporte de CUDA.
- **GPUs consumer**: si, cabe en cualquier GPU consumer reciente con pocos cientos de MiB de VRAM, incluidas placas de 8 GB o menos.
- **Opciones de despliegue**: backend `portable` (PyTorch), backend `kernels` (CUDA optimizado, publicado en `fastforks/kernel-libs`). No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI (orientados a modelos de lenguaje).
- **Latencia y throughput**: 1,53 ms (tiny) a 7,02 ms (xlarge) por imagen a 800x1344 en backend `kernels`; tiempo de carga de 2,50 s (portable) y 2,58 s (kernels) para large.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lw-detr (fastforks) | No disponible (5 variantes) | H x W >= 32, probado hasta 3000x4000 | No publicado (mAP no disponible); latencias 1,53-7,02 ms a 800x1344 | Apache-2.0 | HF (`AnnaZhang/lwdetr_*_60e_coco`) y fastforks |
| DETR original | No disponible en la informacion | 640x640 | No disponible | No disponible en la informacion | No disponible en la informacion |
| YOLO (varias versiones) | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |
| RT-DETR | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificados de otros modelos comparables en la informacion proporcionada; no se inventan cifras.

## Limitaciones y advertencias

- **Sin metricas de precision**: la model card no incluye mAP ni otras metricas de calidad sobre COCO, por lo que no se puede validar el rendimiento real frente a detectores alternativos sin evaluar el modelo.
- **Repositorio sin pesos**: `fastforks/lwdetr` solo contiene la ficha; los pesos se descargan de repos del autor y se verifican por SHA-256. Si los repos del autor cambian o desaparecen, la integracion se rompe.
- **Licencia de datos**: la licencia Apache-2.0 cubre codigo y pesos, pero la ficha registra la licencia de datos de entrenamiento como "research-use package" y recomienda revisarla antes de otros usos; conviene comprobar los datos de COCO 2017 y Objects365 para uso comercial.
- **Resolucion de evaluacion**: el modelo se evalua a 640x640 ignorando el aspect ratio; imagenes muy alargadas o con objetos pequenos pueden sufrir distorsion si se reescalan de forma agresiva.
- **Sesgos y dominios**: entrenado solo con las 80 clases COCO, no detecta clases fuera de ese conjunto; el rendimiento en dominios no representados puede degradarse.
- **Segmentacion de instancias**: la ficha menciona salida de mascaras de instancia, pero no detalla la calidad ni el formato de las mascaras; debe verificarse antes de usarla en producción.
- **Backend `portable` mas lento**: desactivar los kernels CUDA cuadruplica la latencia respecto al backend optimizado.
- **Estado experimental**: la model card clasifica el modelo como "experimental"; no se recomienda su uso en producción sin validacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/lwdetr
- Kernel libs: https://huggingface.co/fastforks/kernel-libs
- Codigo fastforks: https://github.com/kleinicke/fastforks
- Paper arXiv: https://arxiv.org/abs/2406.03459
- Codigo original (Transformers): https://github.com/huggingface/transformers (commit `c4c4605f9618`)
- Pesos xlarge: https://huggingface.co/AnnaZhang/lwdetr_xlarge_60e_coco
- Pesos large: https://huggingface.co/AnnaZhang/lwdetr_large_60e_coco
- Pesos medium: https://huggingface.co/AnnaZhang/lwdetr_medium_60e_coco
- Pesos small: https://huggingface.co/AnnaZhang/lwdetr_small_60e_coco
- Pesos tiny: https://huggingface.co/AnnaZhang/lwdetr_tiny_60e_coco
