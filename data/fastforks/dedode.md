# fastforks/dedode

## Resumen

DeDoDe v2 (fastforks) es una implementacion empaquetada del emparejador de imagenes DeDoDe v2 publicado por Edstedt et al. (3DV 2024; detector v2 en CVPR Workshops 2024), cuyo lema es "detect, don't describe, describe, don't detect". A diferencia de los emparejadores clasicos basados en detectores locales, DeDoDe separa la deteccion de puntos clave y su descripcion: un detector VGG19 con refinadores convolucionales localiza hasta 10.000 puntos clave por imagen, y una red descriptor independiente (VGG19, o VGG19 mas un DINOv2 ViT-L/14 congelado en la variante `-G`) produce los descriptores, que se emparejan como maximos mutuos de un dual softmax.

El paquete `fastforks/dedode` no aloja pesos: actua como model card y verificador, descargando los ficheros originales de los autores y comprobando su SHA-256. Devuelve los dos conjuntos de puntos clave, los pares de indices emparejados y las probabilidades asociadas. Es relevante para pipelines de vision por computador que necesitan correspondencias densas o dispersas de alta calidad (SfM, reconstruccion 3D, registro de imagenes) con un coste de inferencia medido y reproducible en GPU de consumo.

No es un modelo de lenguaje: no dispone de ventana de contexto, parametros de lenguaje ni soporte multilingue. El modelo esta en fase experimental ("Tier: experimental") dentro del ecosistema fastforks y se actualiza periodicamente (ultima actualizacion 2026-12-28).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales VGG19: detector con refinadores convolucionales + red descriptor (VGG19, o VGG19 + DINOv2 ViT-L/14 congelado en `-G`) |
| Parametros totales | No disponible (los ficheros de pesos son los de los autores; no se reporta el conteo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible (fp32, fp16 y TensorRT fp16 en benchmarks; no se documentan cuantizaciones GGUF/int8) |
| Idiomas soportados | No disponible (no es modelo de lenguaje) |
| Licencia | Otros ("mixed-see-variant-table"); por variante: `dedode-v2-b@1` MIT, `dedode-v2-g@1` MIT AND Apache-2.0; codigo MIT |
| Formato de pesos | `.pth` (PyTorch), descargados de los releases de los autores; el repo no aloja pesos |

## Arquitectura y entrenamiento

DeDoDe v2 combina dos subredes: un detector VGG19 con refinadores convolucionales que predice la posicion de hasta 10.000 puntos clave por imagen y una red descriptor independiente. En la variante `-G`, el descriptor se compone de VGG19 mas un DINOv2 ViT-L/14 congelado. Las descripciones se emparejan como maximos mutuos de un dual softmax. El resultado son dos conjuntos de puntos clave, los pares de indices integrados entre ambas imagenes y su probabilidad de emparejamiento. El pipeline admite resoluciones arbitrarias H x W >= 32, rellenadas (padded) a multiplos de 32.

Los pesos reportados son los entrenados por los autores originales. El detector v2 y los descriptores se entrenaron sobre MegaDepth (colecciones de fotos de Internet con profundidad SfM/MVS). El ViT-L/14 de DINOv2, congelado en la variante `-G`, se preentreno sobre LVD-142M (Meta). No se documenta el uso de RLHF/DPO (no aplica a un modelo de vision) ni otros detalles de composicion del dataset mas alla de MegaDepth y LVD-142M. La innovacion clave es la separacion deteccion/descripcion con refinadores convolucionales y un emparejamiento por dual softmax que permite devolver correspondencias escalables a 10.000 puntos por imagen.

## Capacidades

- Emparejamiento de imagenes (matching) denso y disperso: dada una pareja de imagenes RGB de una misma escena, devuelve puntos clave, pares de correspondencias y probabilidades.
- Deteccion de puntos clave de alta densidad: hasta 10.000 por imagen.
- Correspondencias de tipo "dense matching": para cada pixel de la primera imagen su posicion en la segunda y la certeza de visibilidad en ambas.
- Salidas: `keypoints1`, `keypoints2`, `pairs`, `scores`.
- Backends de inferencia: `portable` (PyTorch) y `kernels` (kernels CUDA optimizados), con soporte de `torch.compile` y TensorRT.
- Compatibilidad con SfM (structure from motion) para reconstruir poses de camara a partir de una carpeta de imagenes.
- No soporta generacion de texto, razonamiento simbolico, codigo, tool calling, agentes, capacidades multilingues, audio ni vision generativa. No dispone de "thinking mode" ni etiquetas think (conceptos ajenos a su dominio).

## Casos de uso

- Reconstruccion 3D / SfM a partir de colecciones de fotos: el emparejador devuelve correspondencias densas y probabilidades para un pipeline de estructura a partir del movimiento, aprovechando hasta 10.000 puntos por imagen para estabilidad en poses de camara.
- Registro de imagenes (image registration) en teledeteccion o inspeccion industrial: alinear fotos de satelite, drones o camaras fijas tomadas en momentos distintos, usando las correspondencias y su certeza para validar la superposicion.
- Vision por computador para roboces y navegacion: estimar correspondencias entre fotogramas consecutivos de una camara a bordo con latencia controlada (79,1 ms en 768x1024 en `dedode-v2-b` con kernels y RTX 5060 Ti 16 GB).
- Duplicado y verificacion de imagenes: comprobar si dos fotografias corresponden a la misma escena mediante pares de puntos clave y probabilidades de emparejamiento.
- Etiquetado asistido en datasets de vision: generar pseudo-campo de correspondencias (flujo de puntos) entre imagenes para aprendizaje auto-supervisado o aumento de datos.
- Investigacion experimental en emparejadores de caracteristicas: como banco de pruebas comparativo entre variantes `-b` y `-g`, backends `portable`/`kernels` y optimizaciones (compile, TensorRT), gracias a las metricas de tiempo y memoria publicadas.

## Benchmarks y rendimiento

Emparejamiento sintetico, 768x1024 (RTX 5060 Ti 16 GB, sm_120):

| Modelo | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Speed-up kernels vs original | Memoria pico portable (MiB alloc / reserved) | Memoria pico kernels (MiB alloc / reserved) |
|---|---|---|---|---|---|---|
| `dedode-v2-b` | 318 | 236 | 79.1 | 4.0x | 1010 / 1212 | 531 / 568 |
| `dedode-v2-g` | 666 | 381 | 164 | 4.1x | 1610 / 2134 | 1121 / 1148 |

Tiempo de carga y primera llamada:

| Modelo | Load original (s) | Load portable (s) | Load kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `dedode-v2-b` | 3.73 | 0.34 | 0.60 | 1.10 | 0.65 | 0.39 |
| `dedode-v2-g` | 6.36 | 0.72 | 0.68 | 1.51 | 0.75 | 0.44 |

torch.compile y TensorRT (768x1024):

| Modelo | Portable | Compile | TensorRT | Kernels | Preparacion compile (frio) | ONNX + engine build | Pico portable (MiB) | Pico compile (MiB) | Pico kernels (MiB) |
|---|---|---|---|---|---|---|---|---|---|
| `dedode-v2-b` | 236 ms | 164 ms | 494 ms (fp32) | 79.1 ms | 50.5 s | 67.8 s | 1010 / 1212 | 1893 / 2434 | 531 / 568 |
| `dedode-v2-g` | 381 ms | 330 ms | 1197 ms (fp32) | 164 ms | 86.4 s | 71.7 s | 1610 / 2134 | 2881 / 3316 | 1121 / 1148 |

Resoluciones fijas, tiempo (ms) / pico asignado / pico reservado (MiB):

| Modelo | Modo | 480x640 | 1080x1920 |
|---|---|---|---|
| `dedode-v2-b` | portable | 236.1 / 1152 / 2282 | 236.1 / 1193 / 2308 |
| `dedode-v2-b` | kernels | 159.7 / 965 / 1470 | 159.7 / 1006 / 1560 |
| `dedode-v2-g` | portable | 380.1 / 1754 / 2954 | 380.0 / 1794 / 3012 |
| `dedode-v2-g` | kernels | 303.1 / 1556 / 2148 | 303.3 / 1596 / 2314 |

No se han publicado resultados de benchmarks de calidad (por ejemplo precision de emparejamiento en MegaDepth) en la informacion disponible; las tablas anteriores son de velocidad y memoria. Las celdas de 720x1280 y 12 MP aparecen como "-" en la fuente.

## Requisitos de hardware

- VRAM estimada: la variante `dedode-v2-b` requiere entorno a 0.5-1.2 GiB de pico segun backend; `dedode-v2-g` entorno a 1.1-2.1 GiB, segun mediciones en 768x1024.
- En resolucion maxima probada (3000x4000, fp16, portable): `dedode-v2-b` 1.9 GiB de pico asignado / 3.8 GiB reservado; `dedode-v2-g` 2.5 GiB asignado / 4.5 GiB reservado.
- GPU recomendadas: RTX 5060 Ti 16 GB (hw de benchmark, sm_120). No hay datos publicados para A100, H100, RTX 4090 ni otras GPU.
- Cabe en GPU de consumo: si, segun los datos de una RTX 5060 Ti 16 GB; con 8 GB o menos no hay mediciones disponibles.
- Opciones de despliegue: PyTorch (backend `portable`), kernels CUDA propios (backend `kernels`, paquete `fastforks/kernel-libs`), `torch.compile` y TensorRT. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplica a modelo de vision).
- Latencia y throughput: en 768x1024, 79.1 ms/call (`dedode-v2-b` kernels) y 164 ms/call (`dedode-v2-g` kernels); en 480x640, 159.7 y 303.1 ms respectivamente. La primera llamada anade 0.39-0.44 s con kernels.

## Comparativa con modelos similares

| Modelo | Tipo | Deteccion | Puntos clave | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeDoDe v2 (`b`/`g`, fastforks) | Emparejador denso/disperso | Separada (VGG19 + refinadores) | Hasta 10.000 | No aplica | MIT (y Apache-2.0 en `-g`) | Pesos en releases del repo original |
| LightGlue | Emparejador disperso | Requiere detectores aparte | No disponible en la fuente | No aplica | No disponible en la fuente | No disponible en la fuente |
| SuperGlue | Emparejador disperso basado en GNN | Requiere detectores aparte | No disponible en la fuente | No aplica | No disponible en la fuente | No disponible en la fuente |
| DINOv2 ViT-L/14 (usado en `-g`) | Modelo de caracteristicas | No aplica | No aplica | No aplica | Apache-2.0 | No disponible en la fuente |

No se dispone de metricas de calidad comparativas entre estos modelos en la informacion proporcionada; la comparativa se limita a caracteristicas documentadas en la card (LightGlue y SuperGlue se citan como ejemplos de emparejadores dispersos).

## Limitaciones y advertencias

- Modelo de vision, no de lenguaje: carece de ventana de contexto, generacion de texto, soporte multilingue, tool calling y capacidades de agente.
- Tier experimental: el propio paquete se etiqueta como "experimental"; no debe asumirse estabilidad de API ni de pesos.
- Licencia mixta y sensible: el modelo agrega la etiqueta "other" / "mixed-see-variant-table"; `dedode-v2-b@1` usa pesos MIT, mientras que `dedode-v2-g@1` combina MIT y Apache-2.0 con DINOv2. El codigo es MIT. Antes de cualquier uso distinto del de investigacion, conviene revisar los ficheros de licencia (`LICENSE`, `LICENSE-DINOv2`).
- El repo no aloja pesos: la inferencia depende de descargar ficheros externos y verificar su SHA-256. Si un enlace cambia o falla, el pipeline se rompe.
- Sesgos conocidos: no se documentan sesgos en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; en cambio, el emparejador puede producir correspondencias falsas. La salida `scores` (probabilidad) debe usarse como filtro.
- Limitaciones de resolucion: la entrada debe ser H x W >= 32 y multiple de 32 tras el padding; los benchmarks de velocidad cubren hasta 12 MP, pero no hay mediciones de calidad en escalas extremas.
- Caveats de produccion: no hay datos de calidad (precision/recall, F1) en la informacion disponible; las cifras de TensorRT publicadas usan motor fp32 y no superan a `kernels` en velocidad; el backend `kernels` depende de librerias CUDA especificas (`fastforks/kernel-libs`) y de arquitectura GPU compatible (probado en sm_120).

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/dedode
- Codigo fastforks: https://github.com/kleinicke/fastforks
- Kernels: https://huggingface.co/fastforks/kernel-libs
- Repo original DeDoDe (commit `6d156183f4dc`): https://github.com/Parskatt/DeDoDe
- Licencia original: https://github.com/Parskatt/DeDoDe/blob/6d156183f4dc84cd704ae779eebc8350995c5b06/README.md#license
- Fichero LICENSE original: https://github.com/Parskatt/DeDoDe/blob/6d156183f4dc84cd704ae779eebc8350995c5b06/LICENSE
- Pesos `dedode_detector_L_v2.pth`: https://github.com/Parskatt/DeDoDe/releases/download/v2/dedode_detector_L_v2.pth
- Pesos `dedode_descriptor_B.pth`: https://github.com/Parskatt/DeDoDe/releases/download/dedode_pretrained_models/dedode_descriptor_B.pth
- Pesos `dedode_descriptor_G.pth`: https://github.com/Parskatt/DeDoDe/releases/download/dedode_pretrained_models/dedode_descriptor_G.pth
- Pesos `dinov2_vitl14_pretrain.pth`: https://dl.fbaipublicfiles.com/dinov2/dinov2_vitl14/dinov2_vitl14_pretrain.pth
- `card.toml` con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/matching/models/dedode/card.toml
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Guia de SfM: ../sfm.md
