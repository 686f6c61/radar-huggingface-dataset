# fastforks/rtmdet

## Resumen

RTMDet es un detector de objetos en tiempo real de una sola etapa, desarrollado originalmente por el equipo de OpenMMLab (Lyu et al., 2022). Su arquitectura es completamente convolucional, con un backbone CSPNeXt (convoluciones depthwise 5x5), un cuello CSPNeXt-PAFPN y una cabeza que predice, por cada celda de los mapas de stride 8, 16 y 32, una puntuación por clase y las distancias a los cuatro bordes de la caja, aplicando NMS por clase. Los checkpoints disponibles cubren las 80 clases de COCO (variantes tiny, S, M, L y X) y detectores específicos de persona (nano y M) empleados por mmpose como fuente de cajas para RTMPose.

El repositorio `fastforks/rtmdet` no aloja pesos: es una model card que describe cómo la librería `fastforks` descarga los pesos originales de los autores y los verifica mediante SHA-256. La imagen se ajusta a 640x640 (320x320 en la variante nano) y el modelo está extraído de mmdetection sin dependencias de mmdet ni mmcv. Su relevancia actual reside en ofrecer detección e instancia-segmentación con licencia Apache-2.0 y kernels optimizados (backend `kernels`) que multiplican por 2 a 11 veces la velocidad respecto a la implementación original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Detector one-stage totalmente convolucional: backbone CSPNeXt + cuello CSPNeXt-PAFPN + cabeza de detección (clase + 4 distancias a bordes por celda, NMS por clase) |
| Parámetros totales | no disponible (no se indica el recuento en la información) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada de imagen H x W >= 32, rellenada a múltiplo de 32; tamaño de entrenamiento 640x640 (nano: 320x320) |
| Tipos de cuantización | no disponible (se reportan pruebas en fp16; no se listan formatos cuantizados) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache-2.0 (código y pesos de las variantes; uso comercial permitido según la card) |
| Formato de pesos | `.pth` (checkpoints PyTorch originales de OpenMMLab, descargados externamente y verificados por SHA-256) |

## Arquitectura y entrenamiento

RTMDet emplea un diseño completamente convolucional. El backbone CSPNeXt usa convoluciones depthwise de 5x5, seguido de un cuello CSPNeXt-PAFPN. La cabeza predice, para cada celda de los mapas de stride 8, 16 y 32, una puntuación por clase y las distancias a los cuatro bordes de la caja, con NMS por clase. El módulo `module()` portable expone la red completa (logits de clase y cajas decodificadas por celda) antes de la NMS. Existen dos backends: `portable` y `kernels` (kernels optimizados para el backend `kernels`).

El entrenamiento se realizó sobre COCO 2017 (anotaciones de instancias) durante 300 épocas, partiendo de backbones CSPNeXt preentrenados en ImageNet-1k (ILSVRC 2012). Los detectores de persona (nano y M) proceden de mmpose y se entrenaron sobre COCO con anotaciones de persona y Obj365. Las variantes disponibles son: `rtmdet-tiny-coco`, `rtmdet-s-coco`, `rtmdet-m-coco`, `rtmdet-l-coco`, `rtmdet-x-coco`, `rtmdet-m-person` y `rtmdet-nano-person`.

## Capacidades

- Detección de objetos en una sola etapa con salidas de `boxes`, `scores` y `labels`.
- Segmentación de instancias (la card indica máscaras de instancia como salida).
- Detección de las 80 clases de COCO en las variantes `-coco`.
- Detección específica de persona en las variantes `-person` (nano y M), usadas como fuente de cajas para RTMPose.
- Entrada de imagen RGB de cualquier tamaño H x W >= 32 (rellenada a múltiplo de 32); probado hasta 3000x4000.
- Dos backends de ejecución: `portable` y `kernels`, con aceleración de 2 a 11 veces en el backend `kernels`.
- Inferencia en CUDA/PyTorch (fp16 soportado en las pruebas de memoria).

## Casos de uso

- Detección de personas en pipelines de estimación de pose: las variantes `rtmdet-nano-person` y `rtmdet-m-person` actúan como fuente de cajas para RTMPose, adecuadas por su bajo consumo de memoria (9-13 MiB asignados en portable/kernels a 800x1344) y latencia de 1,15-7,54 ms.
- Videovigilancia y análisis de afluencia en tiempo real: la variante `rtmdet-tiny-coco` ofrece 1,61 ms por inferencia en el backend `kernels` a 800x1344, lo que permite procesar múltiples flujos de vídeo por GPU.
- Detección de objetos en imágenes de alta resolución: el modelo admite entradas hasta 3000x4000 con un pico de memoria de 0,4-0,7 GiB en fp16, útil para inspección industrial o teledetección.
- Sistemas embebidos y de borde: la variante `rtmdet-nano-person` consume 12-13 MiB de pico y 1,15 ms por inferencia con kernels, viable en GPUs de gama media o dispositivos con CUDA.
- Automatización de inventario y logística: las variantes COCO detectan las 80 clases estándar, aplicables a conteo de productos y control de stock con NMS por clase.
- Segmentación de instancias en flujos de anotación: la salida incluye máscaras de instancia, útil para generar etiquetas automáticas en pipelines de entrenamiento de otros modelos.
- Análisis de escenas con múltiples objetos: el cuello PAFPN y los mapas de stride 8/16/32 permiten detectar objetos de distintos tamaños en una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (mAP, MMLU, etc.) en la información disponible. La card proporciona datos de velocidad y memoria en detección sintética a 800x1344:

| Modelo | Tiempo original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Pico memoria kernels (MiB asignados/reservados) |
|---|---|---|---|---|---|---|
| `rtmdet-l-coco` | 19,5 | 20,4 | 9,50 | 4,18 | 4,7x | 155 / 250 |
| `rtmdet-m-coco` | 14,7 | 17,8 | 7,54 | 2,82 | 5,2x | 81 / 212 |
| `rtmdet-m-person` | 14,1 | 16,3 | 7,27 | 2,47 | 5,7x | 81 / 210 |
| `rtmdet-nano-person` | 12,9 | 16,0 | 7,54 | 1,15 | 11,2x | 13 / 48 |
| `rtmdet-s-coco` | 12,1 | 14,5 | 6,09 | 1,87 | 6,5x | 43 / 122 |
| `rtmdet-tiny-coco` | 10,7 | 13,8 | 5,80 | 1,61 | 6,7x | 33 / 100 |
| `rtmdet-x-coco` | 32,2 | 24,2 | 12,9 | 6,29 | 3,8x | 235 / 338 |

Tiempos de carga (s) y primera llamada (s): `rtmdet-l-coco` carga en 0,68 s (original), 0,71 s (portable) y 0,87 s (kernels); primera llamada de 0,32 s (original), 0,33 s (portable) y 0,0 s (kernels, dato incompleto en la card).

## Requisitos de hardware

- VRAM estimada para inferencia: entre 12 y 585 MiB de pico asignado según variante y backend a 800x1344; probado hasta 3000x4000 con 0,4-0,7 GiB de pico en fp16.
- GPU recomendadas: RTX 5060 Ti 16 GB (usada en las pruebas de la card); cualquier GPU CUDA con al menos 1 GiB de VRAM libre es suficiente para las variantes pequeñas.
- Cabe en GPU de consumo: sí; la variante `rtmdet-nano-person` requiere 12-13 MiB de pico y `rtmdet-tiny-coco` 33-48 MiB.
- Opciones de despliegue: backends `portable` y `kernels` de la librería `fastforks` (PyTorch/CUDA). No se mencionan vLLM, llama.cpp, Ollama ni TGI (son modelos de visión, no de lenguaje).
- Latencia y throughput: 1,15-6,29 ms por inferencia en backend `kernels` a 800x1344 según variante; el modelo más rápido es `rtmdet-nano-person` (1,15 ms).

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la información proporcionada. Como referencia de la misma familia, las variantes de RTMDet difieren en tamaño y velocidad:

| Variante | Tiempo kernels (ms) | Pico memoria (MiB) | Licencia |
|---|---|---|---|
| `rtmdet-nano-person` | 1,15 | 13 | Apache-2.0 |
| `rtmdet-tiny-coco` | 1,61 | 33 | Apache-2.0 |
| `rtmdet-s-coco` | 1,87 | 43 | Apache-2.0 |
| `rtmdet-m-coco` | 2,82 | 81 | Apache-2.0 |
| `rtmdet-l-coco` | 4,18 | 155 | Apache-2.0 |
| `rtmdet-x-coco` | 6,29 | 235 | Apache-2.0 |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; el entrenamiento sobre COCO 2017 puede heredar los sesgos de ese conjunto (clases desbalanceadas, contextos urbanos occidentales).
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje; en detección existe riesgo de falsos positivos y falsos negativos, mitigado por NMS por clase.
- Limitaciones de contexto o idioma: no aplica (modelo de visión sin componente textual); la entrada debe ser H x W >= 32 y se rellena a múltiplo de 32.
- Restricciones de licencia: Apache-2.0 en código y pesos, con uso comercial permitido según la card; la card advierte que las cadenas de código original se registran tal cual y deben revisarse antes de otros usos.
- Caveats para producción: el repositorio no aloja pesos (se descargan de enlaces externos de OpenMMLab y se verifican por SHA-256); la variante `rtmdet-nano-person` usa entrada de 320x320 en lugar de 640x640; los datos de primera llamada para `kernels` están incompletos en la card; no se listan formatos cuantizados ni resultados de precisión (mAP).

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/rtmdet
- Código fastforks: https://github.com/kleinicke/fastforks
- Kernels: https://huggingface.co/fastforks/kernel-libs
- Código original mmdetection (commit 44ebd17b145c): https://github.com/open-mmlab/mmdetection
- Configuración RTMDet (evidencia de licencia): https://github.com/open-mmlab/mmdetection/blob/44ebd17b145c2372c4b700bfb9cb20dbd28ab64a/configs/rtmdet/README.md
- Pesos `rtmdet-l-coco`: https://download.openmmlab.com/mmdetection/v3.0/rtmdet/rtmdet_l_8xb32-300e_coco/rtmdet_l_8xb32-300e_coco_20220719_112030-5a0be7c4.pth
- Pesos `rtmdet-m-coco`: https://download.openmmlab.com/mmdetection/v3.0/rtmdet/rtmdet_m_8xb32-300e_coco/rtmdet_m_8xb32-300e_coco_20220719_112220-229f527c.pth
- Pesos `rtmdet-m-person`: https://download.openmmlab.com/mmpose/v1/projects/rtmpose/rtmdet_m_8xb32-100e_coco-obj365-person-235e8209.pth
- Pesos `rtmdet-nano-person`: https://download.openmmlab.com/mmpose/v1/projects/rtmpose/rtmdet_nano_8xb32-100e_coco-obj365-person-05d8511e.pth
- Pesos `rtmdet-s-coco`: https://download.openmmlab.com/mmdetection/v3.0/rtmdet/rtmdet_s_8xb32-300e_coco/rtmdet_s_8xb32-300e_coco_20220905_161602-387a891e.pth
- Pesos `rtmdet-tiny-coco`: https://download.openmmlab.com/mmdetection/v3.0/rtmdet/rtmdet_tiny_8xb32-300e_coco/rtmdet_tiny_8xb32-300e_coco_20220902_112414-78e30dcc.pth
- Pesos `rtmdet-x-coco`: https://download.openmmlab.com/mmdetection/v3.0/rtmdet/rtmdet_x_8xb32-300e_coco/rtmdet_x_8xb32-300e_coco_20220715_230555-cc79b9ae.pth
- card.toml con hashes SHA-256 completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/detection/models/rtmdet/card.toml
