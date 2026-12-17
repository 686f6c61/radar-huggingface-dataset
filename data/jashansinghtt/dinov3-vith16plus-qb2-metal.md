# jashansinghTT/dinov3-vith16plus-qb2-metal

## Resumen

DINOv3 ViT-H+/16 es un codificador de imagenes basado en Vision Transformer desarrollado por Meta AI, empaquetado por el usuario jashansinghTT para su ejecucion sobre un unico chip Tenstorrent Blackhole mediante la pila TTNN (version 0.84.0 de PyPI). El modelo original es `timm/vit_huge_plus_patch16_dinov3.lvd1689m` y esta orientado a extraccion de caracteristicas y generacion de embeddings de imagen, no a generacion de texto.

El bundle proporciona una implementacion config-driven en TTNN que sirve el modelo a traves de una API HTTP compatible con el endpoint `/v1/embeddings` de OpenAI, con soporte de pooling configurable (CLS, mean o patch-level) y normalizacion opcional. La arquitectura consta de 32 bloques, anchura 1280, 20 cabezas de atencion, SwiGLU, 4 register tokens y RoPE 2D axial. Los pesos originales se descargan en tiempo de ejecucion desde timm (3,36 GB en safetensors fp32) bajo la licencia DINOv3 de Meta.

La relevancia de este paquete radica en que demuestra la ejecucion de un ViT-H+/16 de gran tamano sobre hardware de inferencia alternativo (Tenstorrent Blackhole) con precision numerica verificada frente a la referencia en CPU fp32, alcanzando 170,7 img/s en dispositivo a 224 px con batch 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-H+/16), 32 bloques, anchura 1280, 20 cabezas, SwiGLU, 4 register tokens, RoPE 2D axial |
| Parametros totales | no disponible (pesos fp32 de 3,36 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion validada 224 px, 512 px validada para variante L) |
| Tipos de cuantizacion | bf16 (modo `accurate`), bfp8 (modo `fast`), fp32 en referencia CPU |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | dinov3-license (pesos, Meta); codigo del bundle Apache-2.0 |
| Formato de pesos | safetensors fp32 (descargados desde timm en el primer arranque) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tipo DINOv3 en su variante H+/16: 32 bloques transformer con anchura 1280 y 20 cabezas de atencion, activacion SwiGLU, 4 register tokens y RoPE 2D axial. El bundle adapta el codigo de `tt-metal` v0.84.0 (bloque DINOv2 de OpenVLA, atencion de vision de Pixtral) y la tabla RoPE de `eva.py` de timm 1.0.32. El codigo de inferencia es una implementacion TTNN config-driven que cubre toda la suite DINOv3 y sirve la variante H+.

En el modo `accurate` (por defecto) se usan pesos bf16, matmuls de atencion en HiFi4, matmuls de MLP en HiFi3, stream residual en fp32 (necesario porque DINOv3 presenta un outlier de ~1,6e5 en un register token), LayerScale plegado en los pesos, GELU fusionado de forma exacta y RoPE en HiFi2. El modo `fast` emplea pesos bfp8, HiFi2 y residual bf16, con cosine de CLS ~0,999 pero con la puerta kNN bajando a 13/16 en la variante L. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni proceso de RLHF/DPO del modelo original en la documentacion proporcionada.

## Capacidades

- Extraccion de caracteristicas de imagen y generacion de embeddings densos.
- Pooling configurable: `pooled` (token CLS tras la normalizacion final, por defecto), `cls`, `mean` (media de los patch tokens) y `patch` (un vector por patch, lista de listas).
- Normalizacion opcional de embeddings (`normalize` booleano).
- API HTTP compatible con OpenAI en `/v1/embeddings`, con micro-batching de imagenes de peticiones concurrentes.
- Endpoints de salud (`/health`) y listado de modelos (`/v1/models`).
- Entrada de imagenes como data URL, base64 o URL HTTP(S).
- No soporta entrada de texto: devuelve HTTP 400 ante input textual (modelo exclusivamente de imagen).
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Busqueda visual y recuperacion de imagenes por similitud: el modelo genera embeddings normalizados que permiten indexar y recuperar imagenes mediante kNN; la puerta de calidad del bundle garantiza top-5 identico al 90% o mas frente a la referencia timm.
- Clasificacion de imagenes por transferencia: los embeddings CLS o mean-pooled sirven de entrada a clasificadores lineales o cabezas ligeras en pipelines de vision industrial.
- Segmentacion y analisis denso: el pooling `patch` devuelve un vector por parche, util para tareas densas como segmentacion semantica o deteccion de anomalias a nivel de region.
- Moderacion de contenido visual: el embedding global permite comparar imagenes contra un conjunto de referencia de contenido no permitido con umbrales de similitud coseno.
- Deduplicacion y agrupacion de imagenes: la similitud entre embeddings CLS permite detectar duplicados cercanos o agrupar un corpus visual en clusters.
- Extraccion de caracteristicas en servidores de inferencia alternativos: el bundle permite desplegar el codificador sobre un chip Tenstorrent Blackhole con API HTTP, util en entornos donde no se quiere depender de GPU NVIDIA.
- Procesamiento por lotes de alto rendimiento: con 32 imagenes por peticion y 4 en vuelo se alcanzan 157,3 img/s por HTTP, adecuado para indexar grandes volumenes de imagenes.

## Benchmarks y rendimiento

Precision frente a la referencia `timm` en fp32 sobre CPU (16 fotos reales):

| Resolucion | Batch | Precision | CLS cos min | Patch PCC min | Mean cos min | kNN top-5 | Puertas |
|---|---|---|---|---|---|---|---|
| 224 | 4 | accurate (MLP HiFi3) | 0,99988 | 0,9976 | 0,99997 | 16/16 | pass |

Rendimiento (un chip, medido sobre el codigo del bundle):

| Escenario | img/s |
|---|---|
| Dispositivo, 224 px, batch 4, accurate (activaciones en L1) | 170,7 |
| HTTP, 224 px, accurate, peticiones de 32 imagenes, una a la vez | 138,7 |
| HTTP, 224 px, accurate, peticiones de 32 imagenes, 4 en vuelo | 157,3 |
| HTTP, 224 px, accurate, 32 peticiones concurrentes de 1 imagen | 156,5 |
| Referencia CPU fp32 (timm, 8 hilos), 224 px | 1,97 |

No se han publicado resultados de benchmarks estandar (ImageNet, MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- Un chip Tenstorrent Blackhole (validado en un chip de un QuietBox 2; un p150 usa el mismo chip).
- SFPI >= 8.4.0 en el host (`/opt/tenstorrent/sfpi`); un QuietBox 2 de fabrica trae 7.83.0, insuficiente. Se puede apuntar a un arbol SFPI 8.4.0 alternativo con `TT_MODEL_SFPI_DIR`.
- Red en el primer arranque para descargar los pesos (3,36 GB, safetensors fp32) salvo que `HF_HOME` ya los contenga.
- Entorno Python creado con `uv venv` con `ttnn==0.84.0` y cierre de dependencias fijado en `constraints.txt`.
- No cabe en GPU consumer: el destino es exclusivamente hardware Tenstorrent Blackhole.
- Despliegue mediante `tt serve`, `tt-model serve` o los scripts `install.sh` / `run.sh`; el servidor expone API HTTP en el puerto 8000.
- Throughput medido: 170,7 img/s en dispositivo (batch 4) y hasta 157,3 img/s por HTTP con 4 peticiones en vuelo de 32 imagenes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv3 ViT-H+/16 (este bundle) | no disponible (3,36 GB fp32) | 224 px (512 px validada en L) | 170,7 img/s en Blackhole; CLS cos 0,99988 vs timm | dinov3-license | Hugging Face (bundle) |
| `timm/vit_huge_plus_patch16_dinov3.lvd1689m` | no disponible | 224 px | referencia CPU fp32: 1,97 img/s | dinov3-license | timm / Hugging Face |
| DINOv2 ViT-H/14 | no disponible | 224 px | no disponible | Apache-2.0 (DINOv2) | Hugging Face / timm |
| OpenVLA DINOv2 block | no disponible | no disponible | no disponible | no disponible | tt-metal |

La comparativa con DINOv2 se incluye por ser el predecesor directo de la familia; no se dispone de datos de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de imagen: cualquier entrada de texto devuelve HTTP 400.
- Los pesos no estan incluidos en el bundle; se descargan desde timm en el primer arranque y su uso implica aceptar la DINOv3 License de Meta, que no es Apache-2.0 y puede restringir el uso comercial.
- El modo `fast` (bfp8) reduce la fidelidad: la puerta kNN baja a 13/16 en la variante L, por lo que no es recomendable para tareas sensibles a la similitud fina.
- Requiere SFPI >= 8.4.0; un QuietBox 2 de fabrica (7.83.0) no compila los kernels de ttnn 0.84.0 sin actualizar o redirigir `TT_MODEL_SFPI_DIR`.
- Dependencia de hardware Tenstorrent Blackhole: no es desplegable en GPU NVIDIA ni en CPU con el mismo codigo.
- El modelo presenta un outlier de ~1,6e5 en un register token, lo que obliga a mantener el stream residual en fp32 en modo `accurate`; reducir precision puede degradar la salida.
- No se dispone de informacion sobre sesgos del modelo original ni sobre su comportamiento fuera de las resoluciones validadas (224 px; 512 px solo validada para la variante L).
- El bundle tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/jashansinghTT/dinov3-vith16plus-qb2-metal
- Modelo base en timm: https://huggingface.co/timm/vit_huge_plus_patch16_dinov3.lvd1689m
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- Repositorio tt-metal: no disponible en la informacion proporcionada
- Paper de DINOv3: no disponible en la informacion proporcionada
