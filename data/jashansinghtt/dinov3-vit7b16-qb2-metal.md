# jashansinghTT/dinov3-vit7b16-qb2-metal

## Resumen

DINOv3 ViT-7B/16 es un codificador de imágenes basado en Vision Transformer desarrollado por Meta, empaquetado aquí por el usuario jashansinghTT para su ejecución sobre un único chip Tenstorrent Blackhole mediante la pila TTNN. El modelo original (ViT-7B/16 con parches de 16x16) produce embeddings de imagen de alta calidad, útiles para recuperación, clasificación, segmentación y tareas de visión por computador en las que se necesita una representación densa y semánticamente rica.

Este paquete concreto no contiene los pesos: el servidor los descarga en el primer arranque desde `timm/vit_7b_patch16_dinov3.lvd1689m` (copia sin gating de los pesos de Meta bajo la DINOv3 License). La implementación TTNN es una única base de código configurable que cubre toda la familia DINOv3, y este bundle sirve la variante de 7B. Expone una API HTTP compatible con el formato de embeddings de OpenAI (`POST /v1/embeddings`), lo que facilita su integración en pipelines existentes.

La relevancia práctica es doble: por un lado, permite ejecutar un codificador de 7B parámetros en hardware no-GPU (un chip Blackhole con 34 GB de DRAM); por otro, valida numéricamente la fidelidad frente a la implementación de referencia en fp32 sobre CPU, con puertas de precisión explícitas (coseno CLS >= 0,99, PCC de tokens de parche >= 0,98).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-7B/16), 40 bloques, ancho 4096, 32 cabezas, SwiGLU, 4 tokens de registro, RoPE 2D axial |
| Parametros totales | 7B (variante ViT-7B/16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; resolución de entrada 224 px, 512 px validada para variante L) |
| Tipos de cuantizacion | bf16 (por defecto en chip), bfp8 (opción `fast`), fp32 en checkpoint de origen |
| Idiomas soportados | no disponible (modelo de imagen, sin entrada de texto) |
| Licencia | DINOv3 License (pesos, Meta); Apache-2.0 (código del bundle) |
| Formato de pesos | safetensors fp32 (26,9 GB) descargados desde timm en el primer arranque |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de 7B parámetros con 40 bloques, anchura 4096 y 32 cabezas de atención. Incorpora SwiGLU en el MLP, cuatro tokens de registro (register tokens) y RoPE 2D axial para codificar la posición espacial de los parches. La implementación TTNN reproduce esta arquitectura de forma configurable y sirve la variante 7B/16 con parches de 16x16 píxeles.

El bundle no entrena el modelo: carga los pesos preentrenados de Meta publicados en `timm/vit_7b_patch16_dinov3.lvd1689m` (revisión `b40f6c827cb02b13c7a23a76cf598489bb0f94e5`). La innovación técnica destacable está en la implementación: precisión mixta controlada (pesos bf16, matmuls de atención en HiFi4, matmuls de MLP en HiFi3, flujo residual en fp32 para absorber un valor atípico de ~1,6e5 en un token de registro), LayerScale plegado en los pesos, GELU fusionado de forma exacta y RoPE en HiFi2. El modo `accurate` (por defecto) supera todas las puertas de fidelidad; el modo `fast` (bfp8, HiFi2, residual bf16) reduce la calidad de vecinos más cercanos a 13/16 en la variante L.

## Capacidades

- Extracción de características de imagen (image feature extraction) como tarea principal.
- Generación de embeddings con cuatro modos de pooling: `pooled` (token CLS tras la normalización final, por defecto), `cls`, `mean` (media de los tokens de parche) y `patch` (un vector por parche, lista de listas).
- Normalización opcional de los embeddings (`normalize: true`).
- Micro-batching automático de imágenes de peticiones concurrentes.
- API HTTP compatible con el esquema OpenAI `POST /v1/embeddings`, con entrada en data URL, base64 o URL http(s).
- Endpoints de servicio: `GET /health` (200 tras carga, warm-up y trace), `GET /v1/models`.
- No soporta entrada de texto: las peticiones de texto devuelven HTTP 400.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un codificador de imágenes).

## Casos de uso

- Búsqueda y recuperación de imágenes por similitud: generar embeddings normalizados con pooling `pooled` o `mean` e indexarlos en un motor vectorial; la ventana de contexto no aplica, pero la representación densa de 4096 dimensiones permite búsqueda kNN eficiente sobre catálogos grandes.
- Clasificación zero-shot y few-shot: usar los embeddings como entrada de un clasificador ligero o de un kNN; el gate de vecinos más cercanos (16/16 en modo `accurate`) garantiza que el ranking de similitud coincide con la referencia fp32.
- Segmentación y tareas densas: el pooling `patch` devuelve un vector por parche, adecuado para segmentación semántica, detección densa o correspondencia de puntos entre imágenes.
- Deduplicación y control de calidad en pipelines de datos: comparar embeddings de imágenes casi idénticas para detectar duplicados o imágenes corruptas antes de entrenar otros modelos.
- Moderación y filtrado visual: clasificar imágenes por similitud con conjuntos de referencia etiquetados, aprovechando el throughput de ~24 img/s en un solo chip.
- Servicio de embeddings en infraestructura Tenstorrent: desplegar el endpoint OpenAI-compatible detrás de un orquestador existente sin cambiar el código cliente, útil en entornos donde no hay GPU disponible.
- Análisis de imágenes médicas o industriales: extraer representaciones para inspección visual o agrupamiento no supervisado, con la ventaja de ejecutarse en hardware de bajo consumo frente a una GPU de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, ImageNet) en la información disponible. Sí se publican métricas de fidelidad frente a la referencia timm en fp32 sobre CPU (16 fotos reales) y de throughput:

| Resolución | Batch | Precisión | CLS cos min | Patch PCC min | Mean cos min | kNN top-5 | Puertas |
|---|---|---|---|---|---|---|---|
| 224 | 16 | accurate (MLP HiFi3) | 0,99992 | 0,9975 | 0,99996 | 16/16 | pass |

| Escenario | img/s |
|---|---|
| Dispositivo, 224 px, batch 16, accurate (activaciones en DRAM) | 24,9 |
| HTTP, 224 px, accurate, peticiones de 32 imágenes, una a una | 23,9 |
| HTTP, 224 px, accurate, peticiones de 32 imágenes, 4 en vuelo | 24,8 |
| HTTP, 224 px, accurate, 32 peticiones concurrentes de 1 imagen | no disponible (dato truncado en la model card) |

Puertas de aceptación declaradas: PCC y coseno de CLS >= 0,99, PCC de tokens de parche >= 0,98, coseno de mean-pooled >= 0,99, top-5 de vecinos más cercanos idéntico para >= 90% de las imágenes y PCC por bloque >= 0,999.

## Requisitos de hardware

- Un chip Tenstorrent Blackhole (validado en un chip de QuietBox 2; una p150 usa el mismo chip).
- DRAM del chip: 34 GB; se cargan 13,4 GB de pesos bf16 en el chip y el checkpoint fp32 de 26,9 GB se lee en RAM del host al arrancar (~30 s con caché HF caliente).
- SFPI >= 8.4.0 en el host (`/opt/tenstorrent/sfpi`); un QuietBox 2 de fábrica trae 7.83.0 y requiere instalar SFPI 8.4.0 o apuntar `TT_MODEL_SFPI_DIR` a un árbol 8.4.0.
- Red en el primer arranque para descargar los pesos (26,9 GB, safetensors fp32) salvo que `HF_HOME` ya los contenga.
- Despliegue: `tt serve jashansinghTT/dinov3-vit7b16-qb2-metal` o `tt-model serve ...`; el bundle usa `ttnn==0.84.0` de PyPI con un entorno `uv` y restricciones fijadas en `constraints.txt`.
- No cabe en GPU de consumo: está diseñado exclusivamente para el chip Blackhole; no se ofrecen rutas GGUF, llama.cpp, Ollama, vLLM ni TGI.
- Throughput medido: 24,9 img/s en dispositivo y 23,9-24,8 img/s por HTTP en 224 px con lotes de 32 imágenes.
- Variables de entorno relevantes: `DINOV3_VARIANT`, `DINOV3_RES` (224; 512 validada para L), `DINOV3_PRECISION` (`accurate`/`fast`), `DINOV3_BATCH_BUCKETS` (1,16), `DINOV3_L1`, `DINOV3_SHARDED_BUCKETS`, `DINOV3_BATCH_WAIT_MS` (5), `DINOV3_TRACE` (1), `DINOV3_DECODE_THREADS` (8).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv3 ViT-7B/16 (este bundle, Tenstorrent) | 7B | Imagen 224 px (512 validada en L) | 24,9 img/s en 1 chip Blackhole; CLS cos 0,99992 vs referencia | DINOv3 License (pesos) + Apache-2.0 (código) | Hugging Face, requiere chip Blackhole y SFPI >= 8.4.0 |
| DINOv3 ViT-7B/16 (referencia timm, CPU/GPU) | 7B | Imagen 224 px | No disponible en esta ficha | DINOv3 License | `timm/vit_7b_patch16_dinov3.lvd1689m` |
| DINOv2 ViT-g/14 | ~1,1B | Imagen 224-518 px | No disponible en esta ficha | Apache-2.0 (código) / licencia de pesos de Meta | Hugging Face y timm |

No se dispone de datos de benchmarks comparativos publicados en la información proporcionada para establecer diferencias de calidad frente a DINOv2 u otros codificadores. La comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo solo de imagen: cualquier entrada de texto devuelve HTTP 400.
- La licencia de los pesos es la DINOv3 License de Meta, no Apache-2.0; el uso comercial está sujeto a los términos de dicha licencia y el servidor descarga los pesos en el primer arranque, lo que implica aceptarla.
- El bundle no incluye los pesos: sin red en el primer arranque y sin caché HF, el servicio no arranca.
- Requiere hardware específico (chip Blackhole) y SFPI >= 8.4.0; no hay soporte para GPU, CPU ni otros aceleradores en este paquete.
- El modo `fast` (bfp8) reduce la fidelidad de vecinos más cercanos a 13/16 en la variante L; para aplicaciones sensibles al ranking conviene el modo `accurate`.
- El flujo residual en fp32 es necesario por un valor atípico de ~1,6e5 en un token de registro; no se documenta el comportamiento si se fuerza bf16 en el residual.
- La resolución de entrada por defecto es 224 px; 512 px solo está validada para la variante L, no para 7B.
- No se publican datos de sesgo, robustez ante dominios fuera de distribución ni evaluación multilingüe (no aplica al ser un modelo visual).
- El throughput HTTP con 32 peticiones concurrentes de una imagen aparece truncado en la model card; no se dispone del valor.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta; es un paquete reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jashansinghTT/dinov3-vit7b16-qb2-metal
- Modelo base en timm: https://huggingface.co/timm/vit_7b_patch16_dinov3.lvd1689m
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- Repositorio tt-metal (referencia de código): no disponible como URL explícita en la información proporcionada
- Paper de DINOv3: no disponible en la información proporcionada
- Demo o blog del autor: no disponible en la información proporcionada
