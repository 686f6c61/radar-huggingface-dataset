# fastforks/dedode

## Resumen

DeDoDe v2 es un modelo de emparejamiento denso de imágenes (dense matching) desarrollado originalmente por Edstedt et al. (3DV 2024, con detector v2 presentado en CVPR Workshops 2024) y empaquetado en este repositorio por fastforks. Su nombre resume su filosofía: "detect, don't describe, describe, don't detect". A diferencia de los enfoques clásicos que detectan keypoints y luego los describen, DeDoDe separa ambas tareas: una red VGG19 con refinadores convolucionales detecta hasta 10.000 keypoints por imagen, y una red descriptora independiente (VGG19, o VGG19 más un DINOv2 ViT-L/14 congelado en la variante -G) los describe. Las descripciones se emparejan como máximos mutuos de un dual softmax.

El modelo resuelve el problema de la correspondencia entre dos imágenes de una misma escena, devolviendo los conjuntos de keypoints, los pares de índices emparejados y su probabilidad. Es relevante para tareas de visión por computador como structure from motion, reconstrucción 3D, odometría visual o registro de imágenes. Esta ficha cubre únicamente la model card: el repositorio no aloja pesos, sino que fastforks descarga los pesos de los autores y los verifica contra hashes SHA-256.

La relevancia actual del paquete fastforks reside en su implementación optimizada: ofrece backends `portable` y `kernels`, con aceleraciones de hasta 2,0x frente al código original y reducciones notables de memoria, además de soporte para `torch.compile` y TensorRT. Está pensado como componente experimental dentro de un pipeline más amplio de emparejamiento y reconstrucción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector VGG19 con refinadores convolucionales + descriptor VGG19 (o VGG19 + DINOv2 ViT-L/14 congelado en -G); emparejamiento por dual softmax |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada de cualquier H x W >= 32, con padding a múltiplo de 32 |
| Tipos de cuantizacion | fp16 y fp32 (no se documentan otras) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT (código y pesos); DINOv2 con licencia propia (LICENSE-DINOv2) |
| Formato de pesos | .pth (PyTorch); pesos alojados por los autores, no en este repo |

## Arquitectura y entrenamiento

DeDoDe v2 emplea una arquitectura de dos etapas desacopladas. El detector es una red VGG19 con refinadores convolucionales que produce hasta 10.000 keypoints por imagen; la versión v2 del detector fue reentrenada respecto a la original. El descriptor es una red VGG19 independiente, o bien VGG19 combinada con un DINOv2 ViT-L/14 congelado en la variante -G. El emparejamiento se realiza como máximos mutuos de un dual softmax sobre las descripciones, lo que permite obtener correspondencias densas con una puntuación de certeza por par.

El entrenamiento se realizó sobre MegaDepth (colecciones de fotos de Internet con profundidad SfM/MVS). El detector v2 y los descriptores se entrenaron con MegaDepth, mientras que el DINOv2 congelado de la variante -G se preentrenó con LVD-142M de Meta. No se documentan en la información disponible el número de tokens ni detalles de RLHF/DPO, algo esperable en un modelo de visión. La innovación técnica principal es la separación explícita entre detección y descripción, que evita el compromiso habitual de los detectores-descriptores conjuntos y permite escalar el número de keypoints sin degradar la calidad de las descripciones.

## Capacidades

- Emparejamiento denso de imágenes: devuelve para cada píxel de la primera imagen su posición en la segunda y una certeza de visibilidad.
- Emparejamiento disperso: devuelve los keypoints de ambas imágenes y los pares de índices emparejados (compatible con matchers como LightGlue o XFeat).
- Detección de hasta 10.000 keypoints por imagen.
- Salidas estructuradas: `keypoints1`, `keypoints2`, `pairs` y `scores`.
- Procesamiento de imágenes de resolución arbitraria (H x W >= 32, con padding a múltiplo de 32).
- Backends `portable` y `kernels`, con soporte para `torch.compile` y TensorRT.
- No soporta tool calling, agentes, texto ni generación multimodal; es exclusivamente un modelo de correspondencia de imágenes.

## Casos de uso

- Structure from motion (SfM): el modelo proporciona correspondencias densas entre pares de imágenes de una escena, que alimentan la estimación de poses de cámara y la reconstrucción 3D. La documentación enlaza explícitamente a una guía de SfM.
- Reconstrucción 3D y fotogrametría: con hasta 10.000 keypoints por imagen y puntuaciones de certeza, permite generar nubes de puntos densas a partir de colecciones de fotos.
- Odometría visual y SLAM: el emparejamiento entre fotogramas consecutivos con certeza por píxel facilita el seguimiento de movimiento en robótica y vehículos autónomos.
- Registro de imágenes médicas o satelitales: la correspondencia densa con puntuación de visibilidad permite alinear imágenes de la misma zona captadas en momentos o modalidades distintas.
- Aumento de datos y verificación de pares: la certeza de visibilidad por píxel sirve para filtrar correspondencias fiables en pipelines de aumento o control de calidad de datasets.
- Integración en pipelines de visión en producción: los backends `kernels` y `torch.compile` reducen latencia (189 ms y 164 ms respectivamente en 768x1024 para `dedode-v2-b`) y memoria, lo que permite desplegarlo en GPUs de consumo como la RTX 5060 Ti de 16 GB.
- Benchmarking de matchers: al devolver salidas comparables con LightGlue, XFeat o LoFTR, sirve como referencia en evaluaciones de emparejamiento sobre MegaDepth-1500.

## Benchmarks y rendimiento

Rendimiento de emparejamiento sintético a 768x1024 (RTX 5060 Ti 16 GB, sm_120):

| Modelo | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|
| `dedode-v2-b` | 318 | 236 | 189 | 1,7x | 1160 / 1292 | 1197 / 1246 |
| `dedode-v2-g` | 666 | 379 | 332 | 2,0x | 1761 / 2114 | 1787 / 1984 |

Arranque y primera llamada:

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `dedode-v2-b` | 3,73 | 0,67 | 0,55 | 1,10 | 0,75 | 0,84 |
| `dedode-v2-g` | 6,36 | 1,12 | 3,01 | 1,51 | 1,04 | 0,68 |

`torch.compile` y TensorRT (768x1024):

| Modelo | Portable (ms) | Compile (ms) | TensorRT (ms) | Kernels (ms) | Compilación en frío (s) | Construcción ONNX + engine (s) |
|---|---|---|---|---|---|---|
| `dedode-v2-b` | 236 | 164 | 494 (fp32) | 189 | 50,5 | 67,8 |
| `dedode-v2-g` | 379 | 330 | 1197 (fp32) | 332 | 86,4 | 71,7 |

Precisión en datasets públicos: la model card describe el protocolo (5000 matches por par muestreados del warp por certeza; RANSAC de matriz esencial OpenCV con umbral 0,5 px; AUC del mayor error de rotación y dirección de traslación; pares redimensionados a 768x1024) pero los resultados numéricos quedan truncados en la información proporcionada. No se han publicado resultados completos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: `dedode-v2-b` alcanza 1,9 GiB pico asignado (3,8 reservado) a 3000x4000 en fp16; `dedode-v2-g` alcanza 2,5 GiB pico asignado (4,5 reservado) a la misma resolución.
- GPU recomendadas: RTX 5060 Ti 16 GB es la hardware de referencia de los benchmarks; cualquier GPU con al menos 6-8 GB de VRAM debería ser suficiente para resoluciones habituales.
- Cabe en GPU de consumo: sí, con holgura en tarjetas de 8 GB o más.
- Opciones de despliegue: backends `portable` y `kernels` del paquete fastforks, `torch.compile` y TensorRT (conversión vía ONNX). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 189-236 ms por par a 768x1024 según backend para `dedode-v2-b`; 332-379 ms para `dedode-v2-g`. La primera llamada tarda entre 0,68 y 1,10 s; la compilación en frío con `torch.compile` requiere 50-86 s y la construcción de engine TensorRT 68-72 s.

## Comparativa con modelos similares

| Modelo | Tipo | Keypoints | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeDoDe v2 (`dedode-v2-b` / `-g`) | Denso + disperso | Hasta 10.000 | Detección y descripción separadas | MIT | Pesos en GitHub de los autores; paquete fastforks |
| LightGlue | Disperso | Según detector | Emparejamiento de keypoints existentes | no disponible en la información | no disponible en la información |
| XFeat | Disperso | no disponible | Detector-descriptor ligero | no disponible en la información | no disponible en la información |
| LoFTR | Denso | no disponible | Emparejamiento denso sin detector | no disponible en la información | no disponible en la información |

La model card cita LightGlue, XFeat, LoFTR y DeDoDe como matchers de referencia en su protocolo de evaluación, pero no proporciona sus especificaciones completas ni resultados comparativos numéricos en la información disponible.

## Limitaciones y advertencias

- Modelo exclusivamente de visión: no procesa texto, audio ni lenguaje; no soporta tool calling ni razonamiento multi-step.
- Nivel "experimental" según la propia model card: no debe asumirse estabilidad de API ni de resultados en producción sin validación previa.
- El repositorio no aloja pesos: depende de enlaces externos de los autores y de la verificación SHA-256; si esos enlaces cambian, el paquete puede fallar.
- La variante -G incorpora DINOv2 ViT-L/14 con licencia propia (LICENSE-DINOv2), que debe revisarse además de la MIT.
- La licencia MIT se aplica al código y a los pesos según la evidencia enlazada, pero la model card advierte que es un paquete de uso de investigación y recomienda comprobar las licencias antes de cualquier otro uso.
- Los resultados de precisión en datasets públicos están truncados en la información disponible; no se pueden verificar numéricamente.
- TensorRT en fp32 resultó más lento que el backend `kernels` en los benchmarks (494 ms frente a 189 ms en `-b`), por lo que no es una vía de aceleración fiable en esta configuración.
- El emparejamiento asume dos imágenes RGB de una misma escena; no se documenta comportamiento en escenas sin solapamiento ni en dominios muy distintos de MegaDepth.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/dedode
- Repositorio de código fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de DeDoDe: https://github.com/Parskatt/DeDoDe (commit `6d156183f4dc`)
- Pesos del detector v2: https://github.com/Parskatt/DeDoDe/releases/download/v2/dedode_detector_L_v2.pth
- Pesos del descriptor B: https://github.com/Parskatt/DeDoDe/releases/download/dedode_pretrained_models/dedode_descriptor_B.pth
- Pesos del descriptor G: https://github.com/Parskatt/DeDoDe/releases/download/dedode_pretrained_models/dedode_descriptor_G.pth
- Pesos de DINOv2 ViT-L/14: https://dl.fbaipublicfiles.com/dinov2/dinov2_vitl14/dinov2_vitl14_pretrain.pth
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Guía de structure from motion: https://github.com/kleinicke/fastforks/blob/main/docs/sfm.md
- Evidencia de licencia (README de DeDoDe): https://github.com/Parskatt/DeDoDe/blob/6d156183f4dc84cd704ae779eebc8350995c5b06/README.md#license
- Fichero LICENSE de DeDoDe: https://github.com/Parskatt/DeDoDe/blob/6d156183f4dc84cd704ae779eebc8350995c5b06/LICENSE
