# fastforks/romav1

## Resumen

RoMa (Robust Matching) es un modelo de emparejamiento denso de características entre pares de imágenes, presentado por Edstedt, Sun, Bökman, Wadenbäck y Felsberg en CVPR 2024. El repositorio `fastforks/romav1` es una ficha de modelo gestionada por el proyecto fastforks que no aloja pesos, sino que descarga los pesos originales de los autores y los verifica mediante SHA-256. El modelo resuelve el problema de encontrar, para cada píxel de una imagen, su posición correspondiente en otra imagen del mismo escenario capturada desde cualquier punto de vista, devolviendo además una medida de certeza sobre la visibilidad.

La arquitectura combina un ViT-L/14 de DINOv2 congelado y un VGG19-BN para describir ambas imágenes. Sobre las características gruesas de DINOv2 se aplica un proceso gaussiano y un clasificador transformer que producen una deformación (warp) inicial, que luego se refina con refinadores convolucionales que operan sobre correlación local en strides 16, 8 y 4, hasta llegar a stride 1. El resultado es un mapa denso de correspondencias a resolución de píxel.

El modelo está pensado para tareas de reconstrucción 3D, structure from motion, estimación de pose relativa y emparejamiento de imágenes en general. Su relevancia radica en que ofrece un emparejamiento denso de alta calidad con una licencia de uso comercial permisiva (MIT y Apache-2.0 en los pesos), y en que el proyecto fastforks añade backends optimizados (`portable` y `kernels`) que aceleran la inferencia hasta 1.8x respecto al código original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: DINOv2 ViT-L/14 congelado + VGG19-BN + proceso gaussiano + transformer clasificador + refinadores convolucionales |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp16 (por defecto en GPU), fp32 |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Código MIT; pesos MIT AND Apache-2.0; uso comercial permitido |
| Formato de pesos | `.pth` (PyTorch) |

## Arquitectura y entrenamiento

RoMa emplea un esquema de matching denso en dos etapas. En la primera, un ViT-L/14 de DINOv2 congelado y un VGG19-BN extraen descripciones densas de ambas imágenes. Sobre las características gruesas de DINOv2 se ajusta un proceso gaussiano que, junto con un clasificador transformer, produce una deformación gruesa. En la segunda etapa, refinadores convolucionales calculan correlación local en strides 16, 8 y 4, y afinan la deformación hasta stride 1, primero a una resolución gruesa y después a una fina. La salida son dos tensores: `warp` (posición x, y en píxeles de cada píxel de la primera imagen en la segunda) y `certainty` (probabilidad de que el píxel sea visible en ambas).

El entrenamiento se realizó sobre MegaDepth, una colección de fotografías de Internet con profundidad estimada mediante SfM y MVS. La variante `roma_outdoor` es la que se distribuye en este repositorio. El DINOv2 congelado fue preentrenado por Meta sobre LVD-142M, un dataset que no se ha liberado públicamente. No se dispone de información sobre el número exacto de tokens de entrenamiento ni sobre si se aplicaron técnicas de RLHF o DPO (no procede en un modelo de visión). La innovación técnica principal es la combinación de un prior gaussiano sobre características de DINOv2 con refinamiento convolucional multi-escala, que permite obtener correspondencias densas robustas sin necesidad de keypoints dispersos.

## Capacidades

- Emparejamiento denso de características entre dos imágenes de cualquier punto de vista, devolviendo para cada píxel de la primera su posición en la segunda.
- Estimación de certeza por píxel sobre la visibilidad en ambas imágenes.
- Manejo de imágenes de entrada de cualquier tamaño H x W >= 32, con padding a múltiplo de 32.
- Procesamiento probado hasta 3000x4000 píxeles en fp16 sobre una RTX 5060 Ti de 16 GB (1.9 GiB de memoria pico asignada).
- Dos backends de ejecución: `portable` (PyTorch estándar) y `kernels` (kernels optimizados publicados en `fastforks/kernels`).
- Compatible con `torch.compile` (reduce el tiempo de 377 ms a 247 ms en 768x1024).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de emparejamiento.

## Casos de uso

- Reconstrucción 3D y structure from motion: el modelo proporciona correspondencias densas píxel a píxel entre pares de imágenes, que alimentan pipelines de estimación de pose de cámara y triangulación. Es adecuado porque la salida `warp` cubre todos los píxeles y la `certainty` permite filtrar correspondencias poco fiables antes del RANSAC.
- Estimación de pose relativa entre cámaras: con las correspondencias densas y una matriz esencial estimada por RANSAC (umbral 0.5 px), se obtiene la rotación y dirección de traslación entre dos vistas. El modelo alcanza AUC@5 de 62.6 en MegaDepth-1500, competitivo con matchers dispersos como LightGlue o LoFTR.
- Registro de imágenes médicas o satelitales: el emparejamiento denso permite alinear pares de imágenes del mismo escenario capturadas con sensores o ángulos distintos, usando la certeza para descartar zonas ocluidas.
- Aumento de datos y verificación de pares: en pipelines de visión por computador se puede usar para comprobar si dos imágenes corresponden al mismo escenario y generar máscaras de correspondencia para tareas de aumento o validación.
- Odometría visual y SLAM: integrado en un sistema de seguimiento, el modelo aporta correspondencias densas entre fotogramas consecutivos, y su backend `kernels` reduce la latencia a 218 ms en 768x1024, lo que permite procesar secuencias a pocos fotogramas por segundo en una GPU de consumo.
- Análisis de imágenes de alta resolución: al soportar entradas de hasta 3000x4000 píxeles en 16 GB de VRAM, es adecuado para emparejar fotografías aéreas o de gran formato donde los matchers dispersos pierden textura.
- Investigación en matching denso: el repositorio sirve como referencia reproducible con verificación SHA-256 de pesos y paridad numérica comprobada (max |diff| <= 4.3e-05 en CPU fp32 frente al código original).

## Benchmarks y rendimiento

### Precisión en MegaDepth-1500 (AUC de pose relativa @5 / @10 / @20 grados)

| Variante | original fp32 | original fp16 | portable | portable fp32 | kernels |
|---|---|---|---|---|---|
| Todos los pares | no disponible | 62.6 / 76.6 / 86.3 | 62.6 / 76.6 / 86.4 | no disponible | 62.4 / 76.4 / 86.2 |
| Cada 10.º par | 67.6 / 80.1 / 88.2 | 66.4 / 79.5 / 88.1 | 68.2 / 80.8 / 88.8 | 66.5 / 79.7 / 88.0 | 67.5 / 80.0 / 88.2 |

### Velocidad y memoria (768x1024, RTX 5060 Ti 16 GB)

| Modelo | Tiempo original fp32 | Tiempo original | Tiempo portable | Tiempo kernels | Aceleración kernels vs original | Memoria pico portable (MiB) |
|---|---|---|---|---|---|---|
| `romav1` | no disponible | 386 ms | 377 ms | 218 ms | 1.8x | 1597 / 1738 |

### Arranque y primera llamada

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `romav1` | 6.28 | 2.34 | 3.17 | 2.57 | 0.92 | 1.03 |

### torch.compile

| Modelo | Entrada | portable | compile | kernels | Preparación compile (primera llamada en frío) |
|---|---|---|---|---|---|
| `romav1` | 768x1024 | 377 ms | 247 ms | 218 ms | 698 s |

## Requisitos de hardware

- VRAM estimada: 1597 MiB asignados (1738 MiB reservados) en 768x1024 con el backend portable; 1.9 GiB pico asignados y 2.2 GiB reservados en 3000x4000 en fp16.
- GPU recomendadas: RTX 5060 Ti 16 GB (probada), cualquier GPU con al menos 4 GB de VRAM para resoluciones moderadas; A100 o H100 para lotes grandes o resoluciones extremas.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más para resoluciones estándar; 16 GB para entradas de hasta 3000x4000.
- Opciones de despliegue: PyTorch con los backends `portable` o `kernels` del proyecto fastforks; soporte de `torch.compile`; TensorRT no disponible en la API pública según la ficha.
- Latencia y throughput: 218 ms por par en 768x1024 con backend `kernels`; 377 ms con `portable`; 247 ms con `torch.compile`. La primera llamada tarda entre 0.92 y 2.57 s según backend, y la carga del modelo entre 2.34 y 6.28 s.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | Precisión MegaDepth-1500 AUC@5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RoMa (romav1) | Matching denso | no disponible | cualquier H x W >= 32 | 62.6 | MIT AND Apache-2.0 | Hugging Face (ficha) + GitHub |
| LightGlue | Matching disperso | no disponible | keypoints | no disponible en esta ficha | no disponible | GitHub |
| LoFTR | Matching denso | no disponible | imágenes | no disponible en esta ficha | no disponible | GitHub |
| DeDoDe | Matching disperso | no disponible | keypoints | no disponible en esta ficha | no disponible | GitHub |

La ficha original menciona LightGlue, LoFTR, DeDoDe y XFeat como matchers comparables en el protocolo de evaluación, pero no incluye sus resultados numéricos en la información disponible.

## Limitaciones y advertencias

- El repositorio no aloja pesos: la descarga depende de enlaces externos de los autores y de la verificación SHA-256; si esos enlaces caen, el modelo no se puede cargar.
- La licencia es "other" con nombre "see-model-card"; el uso comercial está permitido según la tabla de variantes (MIT AND Apache-2.0), pero conviene revisar los ficheros de licencia antes de cualquier uso en producción.
- El DINOv2 ViT-L/14 se distribuye bajo Apache-2.0 de Meta, pero su preentrenamiento usó LVD-142M, un dataset no liberado, lo que puede plantear dudas sobre la procedencia de los datos.
- El modelo está entrenado sobre MegaDepth (fotografías de Internet con profundidad SfM/MVS), por lo que su rendimiento puede degradarse en dominios muy distintos (imágenes médicas, satelitales, microscopía) sin fine-tuning.
- La certeza devuelta es una probabilidad de visibilidad, no una garantía: en zonas ocluidas o con textura repetitiva puede producir correspondencias erróneas con certeza alta.
- No es un modelo de texto: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- El backend TensorRT no está disponible en la API pública; la compilación con `torch.compile` tarda 698 s en frío, lo que puede ser problemático en entornos efímeros.
- El estado del modelo es "experimental" según la ficha, lo que desaconseja su uso en producción sin validación adicional.
- No se han publicado datos sobre sesgos, alucinación (no aplica en el sentido textual) ni evaluación en idiomas, al ser un modelo puramente visual.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/fastforks/romav1
- Código del proyecto fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de RoMa: https://github.com/Parskatt/RoMa (commit `77f8d6880352`)
- Licencia original: https://github.com/Parskatt/RoMa/blob/77f8d68803526dcddfd9b7a46bc76125bdc25f15/README.md#license
- Pesos `roma_outdoor.pth`: https://github.com/Parskatt/storage/releases/download/roma/roma_outdoor.pth
- Pesos DINOv2 ViT-L/14: https://dl.fbaipublicfiles.com/dinov2/dinov2_vitl14/dinov2_vitl14_pretrain.pth
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Fichero de hashes `card.toml`: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/matching/models/romav1/card.toml
