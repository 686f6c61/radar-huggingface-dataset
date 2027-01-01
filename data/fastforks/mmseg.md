# fastforks/mmseg

## Resumen

fastforks/mmseg es un paquete de inferencia para segmentacion semantica clasica basada en los checkpoints de ADE20K de mmsegmentation: FCN, PSPNet, DeepLabV3 y DeepLabV3+ sobre ResNet-101 con output stride 8, y HRNetV2-W48 con cabeza FCN. Lo mantiene el proyecto fastforks (repositorio de codigo en GitHub), que reempaqueta las redes originales de OpenMMLab sin dependencia de mmseg ni mmcv.

El repositorio de Hugging Face no aloja pesos: es exclusivamente una model card con enlaces de descarga de los pesos de OpenMMLab y sus hashes SHA-256 para verificacion. Resuelve el problema de desplegar segmentacion densa (150 clases de ADE20K) con una integracion ligera, backends portables y kernels optimizados, y con licencia Apache-2.0 que permite uso comercial.

Su relevancia practica esta en las cifras de rendimiento publicadas: con el backend `kernels` se obtienen entre 2,7x y 5,3x de aceleracion frente al modelo original en fp32 para entradas de 1024x2048, con pico de memoria de 268-356 MiB asignados frente a 1915-2031 MiB del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN: ResNet-101 dilatado (output stride 8) con cabezas FCN, PSPNet, DeepLabV3 y DeepLabV3+; HRNetV2-W48 con cabeza FCN |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen de cualquier H x W >= 1, redimensionada o con padding dentro del modelo; evaluado con 512x512, 1024x2048 y hasta 3000x4000) |
| Tipos de cuantizacion | no disponible (inferencia en fp16 y fp32; soporte TensorRT fp16) |
| Idiomas soportados | no disponible (tarea de vision) |
| Licencia | Apache-2.0 (codigo y pesos de los cinco variantes) |
| Formato de pesos | `.pth` de PyTorch descargados desde los enlaces oficiales de OpenMMLab (no alojados en el repositorio) |

Variantes incluidas y hash SHA-256 (prefijo de 12 digitos):

| Variante | SHA-256 (prefijo) | Licencia de pesos | Uso comercial |
|---|---|---|---|
| `deeplabv3-r101-d8-ade20k@1` | `b1f72b3ba583` | Apache-2.0 | si |
| `deeplabv3plus-r101-d8-ade20k@1` | `38ed86bbd468` | Apache-2.0 | si |
| `fcn-r101-d8-ade20k@1` | `fd192bd5eced` | Apache-2.0 | si |
| `hrnet-w48-fcn-ade20k@1` | `a52fc02c6328` | Apache-2.0 | si |
| `pspnet-r101-d8-ade20k@1` | `967c316f8cd5` | Apache-2.0 | si |

## Arquitectura y entrenamiento

Se trata de redes convolucionales clasicas de segmentacion semantica, no de transformers. Cuatro de las variantes usan un ResNet-101 dilatado con output stride 8 como backbone, combinado con cuatro cabezas distintas: FCN (cabeza lineal sobre logits a escala 1/8), PSPNet (pooling piramidal), DeepLabV3 (modulo ASPP) y DeepLabV3+ (ASPP mas decodificador). La quinta variante es HRNetV2-W48 con cabeza FCN, que mantiene resoluciones altas en paralelo a lo largo de toda la red. Las redes estan vendidas (vendored) directamente desde mmsegmentation en el commit `c685fe6767c4`, sin dependencias de mmseg ni mmcv.

Los pesos son los checkpoints oficiales de ADE20K de mmsegmentation, entrenados sobre ADE20K SceneParsing (150 clases) partiendo de backbones preentrenados en ImageNet-1k (ILSVRC 2012). La model card no detalla el numero de tokens (no aplica), la composicion del dataset mas alla de ADE20K e ImageNet-1k, ni si hubo ajuste por RLHF/DPO (no aplica en vision). La innovacion tecnica del paquete es de despliegue: dos backends (`portable` y `kernels`), salida configurable como etiquetas por pixel o como logits (`logits=True`), y verificacion de integridad de pesos mediante SHA-256.

## Capacidades

- Segmentacion semantica densa de imagenes RGB: una imagen de entrada, una etiqueta de clase por pixel (150 clases de ADE20K).
- Salida en logits con `logits=True`, util para post-procesado, umbralizado o calculo de confianza por pixel.
- Acepta imagenes de cualquier resolucion H x W >= 1; el redimensionado o padding se hace dentro del modelo.
- Evaluado hasta 3000x4000 en fp16 en una RTX 5060 Ti de 16 GB con pico de 7,2-7,3 GiB asignados.
- Dos backends de ejecucion: `portable` (PyTorch) y `kernels` (kernel optimizados del proyecto, en `fastforks/kernel-libs`).
- Compatibilidad con `torch.compile` y exportacion a ONNX con ejecucion en TensorRT fp16.
- Sin soporte de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo exclusivamente de vision.

## Casos de uso

- Segmentacion de escenas urbanas en pipelines de vision por computador: con DeepLabV3+ sobre ResNet-101 (output stride 8) se obtienen mapas de 150 clases de ADE20K sobre imagenes de alta resolucion, utiles para analisis de escenas, conduccion o urbanismo.
- Preprocesado de datasets de imagen: generar mascaras semanticas automaticas para etiquetado asistido o control de calidad de anotaciones, aprovechando la salida en logits para medir incertidumbre por pixel.
- Procesamiento por lotes de imagenes grandes: con el backend `kernels` a 1024x2048 se procesa en 8,99-19,9 ms por imagen con 268-356 MiB de pico, lo que permite alta tasa de imagenes por segundo en un servidor con GPU modesta.
- Despliegue en produccion con requisitos de licencia permisiva: las cinco variantes y el codigo son Apache-2.0, por lo que se pueden integrar en productos comerciales sin restricciones de investigacion.
- Integracion en aplicaciones de borde o consumer GPU: los modelos caben con holgura en una RTX 5060 Ti de 16 GB incluso a 3000x4000 (7,2-7,3 GiB), y a 1024x2048 el pico es inferior a 500 MiB.
- Servicios de analisis de imagen con TensorRT: la exportacion a ONNX y motor TensorRT fp16 reduce el tiempo de inferencia a 27,4-30,9 ms en 1024x2048, adecuado para servicios de baja latencia.
- Comparativa de cabezas de segmentacion en investigacion: el paquete incluye FCN, PSPNet, DeepLabV3, DeepLabV3+ y HRNetV2-W48 entrenados en el mismo dataset, lo que facilita experimentos controlados entre arquitecturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay metricas de mIoU ni de conjuntos como MMLU, HumanEval o GSM8K, que no aplican). Los datos publicados son de velocidad y memoria.

### Segmentacion, entrada sintetica 1024x2048

| Modelo | Tiempo (ms): original fp32 | original | portable | kernels | Aceleracion kernels vs original | vs portable | Memoria pico (MiB, alloc / reserved): original | portable | kernels |
|---|---|---|---|---|---|---|---|---|---|
| `deeplabv3-r101-d8-ade20k` | 108 | 54,8 | 48,4 | 19,9 | 2,7x | 2,4x | 2031 / 2162 | 411 / 452 | 356 / 414 |
| `deeplabv3plus-r101-d8-ade20k` | 104 | 53,4 | 47,6 | 17,1 | 3,1x | 2,8x | 1891 / 2024 | 396 / 452 | 355 / 414 |
| `fcn-r101-d8-ade20k` | 94,2 | 47,0 | 41,2 | 16,4 | 2,9x | 2,5x | 1925 / 2102 | 327 / 392 | 288 / 394 |
| `hrnet-w48-fcn-ade20k` | 48,1 | 54,8 | 27,3 | 8,99 | 5,3x | 3,0x | 1915 / 2010 | 333 / 368 | 268 / 406 |
| `pspnet-r101-d8-ade20k` | 92,5 | 47,2 | 49,1 | 15,9 | 3,0x | 3,1x | 1922 / 2222 | 350 / 412 | 335 / 414 |

### Carga y primera llamada (512x512)

| Modelo | Carga (s): original | portable | kernels | Primera llamada (s): original | portable | kernels |
|---|---|---|---|---|---|---|
| `deeplabv3-r101-d8-ade20k` | 1,64 | 0,80 | 0,76 | 0,03 | 0,15 | 0,04 |
| `deeplabv3plus-r101-d8-ade20k` | 4,72 | 0,71 | 0,70 | 0,66 | 0,11 | 0,03 |
| `fcn-r101-d8-ade20k` | 4,72 | 0,80 | 0,69 | 0,39 | 0,16 | 0,02 |
| `hrnet-w48-fcn-ade20k` | 1,48 | 0,67 | 0,66 | 0,08 | 0,09 | 0,03 |
| `pspnet-r101-d8-ade20k` | 1,35 | 0,80 | 0,76 | 0,09 | 0,17 | 0,04 |

### torch.compile y TensorRT (1024x2048)

| Modelo | portable | compile | TensorRT (fp16) | kernels | Preparacion: compile (s) | ONNX + engine build (s) | Pico MiB: portable | compile | kernels |
|---|---|---|---|---|---|---|---|---|---|
| `deeplabv3-r101-d8-ade20k` | 48,4 ms | 42,1 ms | 30,6 ms | 19,9 ms | 9,60 | 25,8 | 411 / 452 | 450 / 512 | 356 / 414 |
| `deeplabv3plus-r101-d8-ade20k` | 47,6 ms | 44,6 ms | 30,9 ms | 17,1 ms | 10,9 | 23,3 | 396 / 452 | 410 / 432 | 355 / 414 |
| `fcn-r101-d8-ade20k` | 41,2 ms | 35,6 ms | 27,4 ms | 16,4 ms | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- GPU de referencia de las mediciones: RTX 5060 Ti de 16 GB, backend portable en fp16.
- Hasta 3000x4000: pico de 7,2-7,3 GiB asignados (7,5 GiB reservados) para los cinco modelos; cabe en GPUs consumer de 16 GB.
- A 1024x2048: pico de 268-356 MiB en el backend `kernels` y de 327-411 MiB en `portable`, frente a 1915-2031 MiB del original; cabe ampliamente en GPUs consumer de 8 GB o menos.
- Con TensorRT el pico medido (motor + PyTorch) oscila entre 1683 y 1764 MiB, por lo que sigue cabiendo en GPUs consumer de 4-8 GB en funcion de la modelo y la resolucion.
- Latencia por imagen a 1024x2048: entre 8,99 ms (HRNetV2-W48) y 19,9 ms (DeepLabV3) con `kernels`; con `portable` entre 27,3 y 49,1 ms.
- Opciones de despliegue documentadas: backend `portable` (PyTorch), backend `kernels` (kernel optimizados de fastforks), `torch.compile`, exportacion ONNX y TensorRT fp16. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de vision).
- Tiempo de carga a 512x512: 0,66-0,80 s en portable y kernels; primera llamada de 0,02-0,17 s.
- Preparacion: `torch.compile` presenta una primera llamada fria de 9,60-10,9 s; la construccion de ONNX y motor TensorRT tarda 23,3-25,8 s.

## Comparativa con modelos similares

No disponible: la model card no incluye comparativas frente a otros modelos de segmentacion y la informacion disponible no ofrece metricas de mIoU para comparar. Las unicas referencias internas comparables son las propias variantes incluidas en el paquete (FCN, PSPNet, DeepLabV3, DeepLabV3+ sobre ResNet-101 output stride 8 y HRNetV2-W48 con FCN), todas entrenadas en ADE20K con licencia Apache-2.0 y uso comercial permitido.

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene pesos: es solo la model card. Fastforks descarga los pesos desde los enlaces de OpenMMLab y los verifica contra el SHA-256 publicado; sin esa descarga el modelo no es utilizable.
- Restriccion sobre el dominio del dataset: los pesos estan entrenados en ADE20K (150 clases de escenas); su rendimiento fuera de las clases y contextos de ADE20K no esta documentado.
- La model card indica literalmente que la licencia recoge "original-code strings, recorded as they are (research-use package; check them before any other use)". Aunque el codigo y los pesos figuran como Apache-2.0, recomienda revisar esas cadenas antes de cualquier uso distinto.
- No hay metricas de calidad (mIoU) en la informacion disponible, por lo que no se puede evaluar la precision de las segmentaciones frente a alternativas.
- Los tiempos y picos de memoria estan medidos en una RTX 5060 Ti de 16 GB con entradas sinteticas; en otro hardware o con imagenes reales de distintas distribuciones pueden variar.
- El soporte de `torch.compile` y TensorRT implica costes de compilacion/exportacion (9,6-25,8 s) y en TensorRT un mayor consumo de memoria (hasta 1764 MiB) que el backend `kernels`.
- No se documentan sesgos, capacidades multilingues ni alucinacion (no aplica a un modelo de segmentacion), pero no hay informacion sobre sesgos en las clases de ADE20K.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/mmseg
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernel para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Codigo original (mmsegmentation, commit `c685fe6767c4`): https://github.com/open-mmlab/mmsegmentation
- Licencia original de mmsegmentation: https://github.com/open-mmlab/mmsegmentation/blob/c685fe6767c4cadf6b051983ca6208f1b9d1ccb8/README.md#license
- Pesos `deeplabv3-r101-d8-ade20k`: https://download.openmmlab.com/mmsegmentation/v0.5/deeplabv3/deeplabv3_r101-d8_512x512_160k_ade20k/deeplabv3_r101-d8_512x512_160k_ade20k_20200615_105816-b1f72b3b.pth
- Pesos `deeplabv3plus-r101-d8-ade20k`: https://download.openmmlab.com/mmsegmentation/v0.5/deeplabv3plus/deeplabv3plus_r101-d8_512x512_160k_ade20k/deeplabv3plus_r101-d8_512x512_160k_ade20k_20200615_123232-38ed86bb.pth
- Pesos `fcn-r101-d8-ade20k`: https://download.openmmlab.com/mmsegmentation/v0.5/fcn/fcn_r101-d8_512x512_160k_ade20k/fcn_r101-d8_512x512_160k_ade20k_20200615_105816-fd192bd5.pth
- Pesos `hrnet-w48-fcn-ade20k`: https://download.openmmlab.com/mmsegmentation/v0.5/hrnet/fcn_hr48_512x512_160k_ade20k/fcn_hr48_512x512_160k_ade20k_20200614_214407-a52fc02c.pth
- Pesos `pspnet-r101-d8-ade20k`: https://download.openmmlab.com/mmsegmentation/v0.5/pspnet/pspnet_r101-d8_512x512_160k_ade20k/pspnet_r101-d8_512x512_160k_ade20k_20200615_100650-967c316f.pth
