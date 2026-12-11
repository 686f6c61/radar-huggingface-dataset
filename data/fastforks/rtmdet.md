# fastforks/rtmdet

## Resumen

RTMDet es un detector de objetos de una sola etapa disenado para inferencia en tiempo real, publicado originalmente por Lyu et al. en 2022 dentro del ecosistema OpenMMLab (mmdetection). El repositorio `fastforks/rtmdet` no contiene pesos propios: es una model card que documenta y verifica los checkpoints oficiales de los autores, descargandolos desde los enlaces de OpenMMLab y validandolos contra hashes SHA-256. El paquete `fastforks` reimplementa la red de forma independiente, sin dependencias de mmdet ni mmcv.

La arquitectura es puramente convolucional: un backbone CSPNeXt con convoluciones depthwise de 5x5, un cuello CSPNeXt-PAFPN y una cabeza que predice, por cada celda de los mapas de stride 8, 16 y 32, una puntuacion por clase y las distancias a los cuatro bordes de la caja, seguidas de NMS por clase. Se ofrecen variantes tiny, S, M, L y X sobre COCO (80 clases), ademas de dos detectores especificos de persona (nano y M) usados como fuente de cajas para RTMPose.

Su relevancia practica reside en el rendimiento medido: sobre una RTX 5060 Ti de 16 GB, la variante L procesa una imagen de 800x1344 en 5,52 ms con el backend `kernels` (3,5 veces mas rapido que la implementacion original en fp32) con un pico de memoria de 149 MiB. La licencia Apache-2.0 de codigo y pesos permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de una etapa: backbone CSPNeXt + cuello CSPNeXt-PAFPN + cabeza densa por celda |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (vision); entrada de cualquier H x W >= 32, rellenada a multiplo de 32 |
| Tipos de cuantizacion | no disponible (se documenta ejecucion en fp16 y fp32) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | `.pth` (PyTorch) descargados desde OpenMMLab; el repo no aloja pesos |
| Tarea | Deteccion de objetos (pipeline `object-detection`) |
| Salidas | `boxes`, `scores`, `labels` e mascaras de instancia |
| Backends | `portable` y `kernels` |
| Entrada de prueba | 640x640 (nano: 320x320) en el entrenamiento; hasta 3000x4000 verificado |

## Arquitectura y entrenamiento

RTMDet es un detector totalmente convolucional sin componentes transformer. El backbone CSPNeXt emplea convoluciones depthwise de 5x5, que amplian el campo receptivo a bajo coste computacional. El cuello CSPNeXt-PAFPN agrega caracteristicas multiescala y la cabeza predice, de forma densa sobre los mapas de stride 8, 16 y 32, una puntuacion por clase y las cuatro distancias a los bordes de la caja; la supresion de no maximos se aplica por clase. La funcion `module()` del paquete devuelve la red completa (logits de clase y cajas decodificadas por celda) antes de NMS.

El entrenamiento parte de backbones preentrenados en ImageNet-1k (ILSVRC 2012) y ajusta sobre COCO 2017 train con anotaciones de instancia durante 300 epocas (100 epocas en los detectores de persona, que combinan COCO y Objects365 para la clase persona). Los checkpoints COCO cubren 80 clases. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un detector. La innovacion destacable del fork es la reimplementacion portable y el backend `kernels`, con aceleraciones de 1,6 a 4,0 veces frente al backend portable segun variante.

## Capacidades

- Deteccion de objetos en una sola pasada sobre imagenes RGB, con cajas, etiquetas y puntuaciones de confianza.
- Segmentacion de instancias (la model card declara salida de mascaras de instancia).
- Deteccion de 80 clases COCO en las variantes `-coco`.
- Deteccion especifica de personas en las variantes `-person` (nano y M), pensadas como fuente de cajas para estimacion de pose con RTMPose.
- Entrada de resolucion arbitraria (H x W >= 32, rellenada a multiplo de 32), verificada hasta 3000x4000.
- Ejecucion en fp16 y fp32; dos backends intercambiables (`portable` y `kernels`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.

## Casos de uso

- Videovigilancia y conteo de personas: las variantes `rtmdet-nano-person` y `rtmdet-m-person` detectan exclusivamente la clase persona con latencias de 1,82 ms y 3,89 ms respectivamente (800x1344, backend `kernels`), lo que permite procesar flujos de video en tiempo real en una sola GPU de consumo.
- Pipeline de estimacion de pose: `rtmdet-m-person` actua como fuente de cajas para RTMPose, formando una cadena deteccion-pose documentada por el propio ecosistema OpenMMLab.
- Deteccion general en produccion con las variantes COCO: `rtmdet-s-coco` o `rtmdet-tiny-coco` ofrecen 2,75 ms y 2,46 ms por imagen de 800x1344 con picos de 38 y 29 MiB, adecuados para servicios de alta concurrencia.
- Analisis de imagenes de alta resolucion: al aceptar entradas hasta 3000x4000 con solo 0,4-0,7 GiB de pico, sirve para inspeccion industrial, teledeteccion o analisis de documentos donde los objetos son pequenos.
- Moderacion de contenido visual: deteccion de personas y objetos en imagenes subidas por usuarios antes de su publicacion.
- Automatizacion de inventario y retail: deteccion de productos y personas en camaras de tienda o estanterias, con la variante L si se prioriza precision sobre latencia.
- Integracion en pipelines de datos: como paso de preprocesado para recortar regiones de interes antes de pasarlas a modelos de clasificacion o reconocimiento.

## Benchmarks y rendimiento

La model card no publica metricas de precision (mAP) sobre COCO. Si documenta latencia y memoria medidas en una RTX 5060 Ti de 16 GB con entrada sintetica de 800x1344:

| Modelo | Original fp32 (ms) | Portable (ms) | Kernels (ms) | Aceleracion vs portable | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|
| rtmdet-l-coco | 19,5 | 9,59 | 5,52 | 1,7x | 170 / 210 | 149 / 286 |
| rtmdet-m-coco | 14,7 | 7,50 | 4,27 | 1,8x | 92 / 112 | 75 / 182 |
| rtmdet-m-person | 14,1 | 7,18 | 3,89 | 1,8x | 92 / 112 | 75 / 182 |
| rtmdet-nano-person | 12,9 | 7,39 | 1,82 | 4,0x | 9 / 28 | 9 / 52 |
| rtmdet-s-coco | 12,1 | 6,13 | 2,75 | 2,2x | 49 / 82 | 38 / 94 |
| rtmdet-tiny-coco | 10,7 | 5,74 | 2,46 | 2,3x | 36 / 56 | 29 / 66 |
| rtmdet-x-coco | 32,2 | 13,1 | 8,30 | 1,6x | 254 / 298 | 229 / 378 |

Tiempos de carga y primera llamada (segundos):

| Modelo | Carga original | Carga portable | Carga kernels | Primera llamada original | Primera llamada portable | Primera llamada kernels |
|---|---|---|---|---|---|---|
| rtmdet-l-coco | 0,68 | 0,99 | 2,43 | 0,32 | 1,29 | 1,17 |

No se han publicado resultados de benchmarks de precision (mAP COCO) en la informacion disponible.

## Requisitos de hardware

- VRAM: los picos medidos van de 9 MiB (`rtmdet-nano-person`) a 254 MiB (`rtmdet-x-coco`) con el backend portable en 800x1344; con entradas de 3000x4000 el pico maximo es de 0,7 GiB (`rtmdet-x-coco`).
- GPU recomendadas: cualquier GPU con soporte CUDA; las mediciones se realizaron en una RTX 5060 Ti de 16 GB. Para produccion de alta concurrencia, A100 o H100 permiten mayor paralelismo, aunque el modelo es lo bastante ligero para GPUs de consumo.
- Cabe holgadamente en GPU de consumo: incluso la variante X ocupa menos de 1 GiB en las resoluciones probadas.
- Opciones de despliegue: paquete `fastforks` con backends `portable` y `kernels`; el codigo original es compatible con mmdetection. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia: de 1,82 ms (`rtmdet-nano-person`) a 8,30 ms (`rtmdet-x-coco`) por imagen de 800x1344 con el backend `kernels`.
- Arranque: carga entre 0,68 s y 2,43 s; primera llamada entre 0,32 s y 1,29 s.

## Comparativa con modelos similares

La informacion proporcionada no incluye datos de otros detectores, por lo que la comparacion cuantitativa con alternativas como YOLO, YOLOX o DINO no esta disponible. A continuacion se comparan las variantes internas entre si:

| Variante | Clases | Entrada de entrenamiento | Latencia kernels (ms, 800x1344) | Memoria pico (MiB) | Licencia |
|---|---|---|---|---|---|
| rtmdet-tiny-coco | 80 COCO | 640x640 | 2,46 | 29 / 66 | Apache-2.0 |
| rtmdet-s-coco | 80 COCO | 640x640 | 2,75 | 38 / 94 | Apache-2.0 |
| rtmdet-m-coco | 80 COCO | 640x640 | 4,27 | 75 / 182 | Apache-2.0 |
| rtmdet-l-coco | 80 COCO | 640x640 | 5,52 | 149 / 286 | Apache-2.0 |
| rtmdet-x-coco | 80 COCO | 640x640 | 8,30 | 229 / 378 | Apache-2.0 |
| rtmdet-nano-person | persona | 320x320 | 1,82 | 9 / 52 | Apache-2.0 |
| rtmdet-m-person | persona | 640x640 | 3,89 | 75 / 182 | Apache-2.0 |

## Limitaciones y advertencias

- El repositorio no aloja pesos: la descarga depende de los enlaces de OpenMMLab, lo que introduce un punto de fallo externo (mitigado por la verificacion SHA-256).
- No se publican metricas de precision (mAP) en la model card; la evaluacion de calidad queda a cargo del usuario.
- Las variantes `-coco` estan limitadas a las 80 clases de COCO; las variantes `-person` solo detectan personas.
- El rendimiento medido corresponde a una unica GPU (RTX 5060 Ti); en otros hardware las cifras pueden variar.
- La documentacion de licencia advierte que el paquete original es de uso de investigacion y recomienda revisar las cadenas de licencia antes de otros usos, aunque codigo y pesos se declaran Apache-2.0.
- Riesgo de falsos positivos y negativos inherente a los detectores de una etapa, especialmente en objetos pequenos u ocluidos; no se documentan sesgos especificos.
- No apto para tareas de lenguaje, razonamiento ni agentes.
- La fecha de creacion del repositorio (2026-11-15) y su bajo numero de descargas (13) sugieren poca validacion comunitaria; conviene verificar los hashes antes de desplegar.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/rtmdet
- Codigo del paquete fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernels
- Codigo original (mmdetection, commit 44ebd17b145c): https://github.com/open-mmlab/mmdetection
- README de configuraciones RTMDet (evidencia de licencia): https://github.com/open-mmlab/mmdetection/blob/44ebd17b145c2372c4b700bfb9cb20dbd28ab64a/configs/rtmdet/README.md
- Pesos rtmdet-l-coco: https://download.openmmlab.com/mmdetection/v3.0/rtmdet/rtmdet_l_8xb32-300e_coco/rtmdet_l_8xb32-300e_coco_20220719_112030-5a0be7c4.pth
- Pesos rtmdet-m-coco: https://download.openmmlab.com/mmdetection/v3.0/rtmdet/rtmdet_m_8xb32-300e_coco/rtmdet_m_8xb32-300e_coco_20220719_112220-229f527c.pth
- Pesos rtmdet-m-person: https://download.openmmlab.com/mmpose/v1/projects/rtmpose/rtmdet_m_8xb32-100e_coco-obj365-person-235e8209.pth
- Pesos rtmdet-nano-person: https://download.openmmlab.com/mmpose/v1/projects/rtmpose/rtmdet_nano_8xb32-100e_coco-obj365-person-05d8511e.pth
- Pesos rtmdet-s-coco: https://download.openmmlab.com/mmdetection/v3.0/rtmdet/rtmdet_s_8xb32-300e_coco/rtmdet_s_8xb32-300e_coco_20220905_161602-387a891e.pth
- Pesos rtmdet-tiny-coco: https://download.openmmlab.com/mmdetection/v3.0/rtmdet/rtmdet_tiny_8xb32-300e_coco/rtmdet_tiny_8xb32-300e_coco_20220902_112414-78e30dcc.pth
- Pesos rtmdet-x-coco: https://download.openmmlab.com/mmdetection/v3.0/rtmdet/rtmdet_x_8xb32-300e_coco/rtmdet_x_8xb32-300e_coco_20220715_230555-cc79b9ae.pth
