# jashansinghTT/siglip-so400m-384-qb2-metal

## Resumen
`jashansinghTT/siglip-so400m-384-qb2-metal` es un paquete de despliegue (bundle `tt-model` v6, `kind: tt-dit-server`) que porta el modelo multimodal `google/siglip-so400m-patch14-384` de Google a una única chip Tenstorrent Blackhole mediante el stack `ttnn`. Incluye tanto la torre de visión como la de texto, los 27 + 27 bloques transformer, el patch embedding y la cabeza de attention-pooling (MAP), con el código del modelo en `extra_code/siglip_tt/` y los pesos apuntando al repositorio de Hugging Face en la revisión `9fdffc58afc957d1a03a25b10dba0329ab15c2a3`.

El modelo base SigLIP so400m-patch14-384 es un encoder visión-lenguaje de 400 millones de parámetros con parches de 14x14 a resolución 384, pensado para clasificación zero-shot y extracción de características. Este bundle lo expone detrás de una API compatible con OpenAI (`/v1/embeddings`, `/v1/classify`, `/v1/models`) y reporta 136 imágenes/s en la torre de visión y 1.270 prompts/s en la torre de texto, frente a 1,0 imágenes/s de la referencia en CPU fp32.

Su relevancia radica en ser un ejemplo funcional de inferencia multimodal de SigLIP sobre aceleradores Tenstorrent con `ttnn==0.84.0` de PyPI, con trazas capturadas en el arranque y precisión mixta (pesos bfloat8_b, activaciones bf16, flujo residual fp32 en los primeros 4 bloques).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de dos torres (visión y texto) SigLIP, 27 + 27 bloques, patch embedding 14x14 a 384 px, cabeza MAP (attention pooling) |
| Parametros totales | ~400 millones (so400m, según el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 729 tokens de imagen (parches reales; el kernel enmascara el padding de tiles); longitud de texto no disponible |
| Tipos de cuantizacion | Pesos bfloat8_b, activaciones bf16, flujo residual fp32 en los primeros 4 bloques, matmuls HiFi2 con acumulación fp32, entradas de atención bf8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (pesos de Google y código) |
| Formato de pesos | Bundle `tt-model` v6 con pesos referenciados desde Hugging Face (revisión fijada); ~3,5 GB en disco |

## Arquitectura y entrenamiento
El modelo es un SigLIP de dos torres: una torre de visión que procesa la imagen en parches de 14x14 a 384 px (729 tokens reales) y una torre de texto, cada una con 27 bloques transformer. La cabeza de pooling es MAP (multi-head attention pooling), no hay token CLS (la API devuelve 400 si se solicita `cls`). En la implementación sobre Blackhole, la atención usa flash SDPA sobre los 729 tokens reales y, en los bloques bf16, el flujo residual, las salidas de LayerNorm, QKV y la atención permanecen en L1. Las trazas de `ttnn` se capturan en el arranque para batches de visión 1, 4 y 8 y de texto 1 y 16.

Solo la decodificación/redimensionado de imagen (con el `SiglipImageProcessor` de referencia), la tokenización y la búsqueda en la tabla de tokens se ejecutan en el host. No se proporcionan datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades
- Clasificación zero-shot de imágenes mediante `/v1/classify`, con puntuaciones sigmoid por etiqueta: `score = sigmoid(cos(img, txt) * exp(logit_scale) + logit_bias)`.
- Extracción de embeddings de imagen y de texto en el mismo espacio vectorial, normalizados L2 por defecto.
- Pooling configurable: `pooled` (cabeza MAP), `mean` (media de los 729 tokens de parche) y `patch` (729 x 1152 tokens por imagen).
- Caché de embeddings de texto por prompt (4.096 prompts por defecto).
- Micro-batching en el servidor y clientes concurrentes vía HTTP.
- Entrada de imagen como data URL, base64 crudo o URL http(s) (configurable con `SIGLIP_ALLOW_URLS`).
- No se documentan capacidades de generación de texto, tool calling, agentes ni visión generativa: es un modelo de representación y clasificación.

## Casos de uso
- Etiquetado automático de imágenes en segundo plano: enviando varios imágenes por petición se alcanzan 119 imágenes/s, adecuado para pipelines de catalogación masiva con etiquetas definidas por el usuario.
- Búsqueda semántica multimodal: los embeddings de imagen y texto comparten espacio, lo que permite indexar imágenes y consultar con descripciones en lenguaje natural.
- Moderación de contenido por categorías: `/v1/classify` con plantillas como `"a photo of a {}."` permite puntuar etiquetas de forma zero-shot sin reentrenamiento.
- Clasificación zero-shot en producción con API compatible con OpenAI: se integra en servicios existentes que ya consumen `/v1/embeddings` sin cambiar el cliente.
- Extracción de características para modelos posteriores: el pooling `patch` devuelve 729 x 1152 tokens por imagen para tareas densas (segmentación, detección) que necesiten representaciones por parche.
- Procesamiento en el borde con aceleradores Tenstorrent: el bundle cabe en una sola chip Blackhole con ~6 GB de disco para el entorno y 3,5 GB de pesos, útil en despliegues con restricciones de GPU NVIDIA.
- Deduplicación y clustering de imágenes: los embeddings normalizados permiten calcular similitud coseno a gran escala.

## Benchmarks y rendimiento
Precisión frente a `SiglipModel` de `transformers` en fp32 sobre CPU (16 imágenes de COCO val2017, 16 prompts), medida a través de la API HTTP en una QuietBox 2 (Blackhole p300c, chip 0):

| Comprobación | Umbral | Medido (peor de 16) |
|---|---|---|
| PCC / coseno del embedding de imagen | >= 0,99 | 0,9989 / 0,9989 |
| PCC de tokens de parche (`last_hidden_state`) | >= 0,98 | 0,9812 |
| Coseno del embedding de texto | >= 0,99 | 0,9995 |
| Top-1 zero-shot (mismas 16 etiquetas) | idéntico | 16 / 16 |
| Cada bloque del encoder con entrada de referencia | PCC >= 0,999 | 0,99992 |

Rendimiento de la torre de visión en una chip (con trazas):

| Batch | Imágenes/s | ms/imagen |
|---|---|---|
| 1 | 92,3 | 10,8 |
| 2 | 124,9 | 8,0 |
| 4, 8, 16, 32 | 136 | 7,35 |

A través de HTTP con imágenes en base64 y micro-batching: 105 imágenes/s con peticiones de una imagen y 119 imágenes/s con peticiones de 8 imágenes. La torre de texto procesa 1.270 prompts/s a batch 16 (12,6 ms por ejecución). La referencia en CPU (fp32, 8 hilos en el mismo host) rinde 1,0 imágenes/s. Con `ttnn==0.79.0` (SFPI 7.78.0) el mismo código pasa todas las comprobaciones pero es más lento: 113,5 frente a 136 imágenes/s a batch 8 y 65 frente a 92 a batch 1.

## Requisitos de hardware
- Una chip Tenstorrent Blackhole (validado en p300c dentro de una QuietBox 2; KMD 2.11.0, firmware 19.15.0).
- SFPI >= 8.4.0 en el host para compilar los kernels de `ttnn==0.84.0`; las QuietBox 2 con SFPI 7.83.0 requieren actualización o `TT_MODEL_SFPI_DIR` apuntando a un árbol SFPI 8.4.0.
- Disco: ~6 GB para el entorno virtual y 3,5 GB para los pesos (descargados en `$HF_HOME` al primer arranque).
- No cabe en GPU de consumo: el bundle está diseñado exclusivamente para Tenstorrent Blackhole con `ttnn`.
- Despliegue: `tt serve jashansinghTT/siglip-so400m-384-qb2-metal` (puerto 8000) o `tt-model serve`; también `bash install.sh` y `bash run.sh --port 8000`.
- Variables de entorno relevantes: `TT_VISIBLE_DEVICES`, `SIGLIP_VISION_BATCHES` (1,4,8), `SIGLIP_TEXT_BATCHES` (1,16), `SIGLIP_BATCH_WAIT_MS` (5), `SIGLIP_DEVICE_ID` (0), `SIGLIP_TEXT_CACHE` (4096), `SIGLIP_PREP_WORKERS` (4), `SIGLIP_ALLOW_URLS` (1).
- Latencia y throughput: 10,8 ms/imagen a batch 1 y 7,35 ms/imagen a batch >= 4 en la torre de visión; 12,6 ms por ejecución de texto a batch 16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jashansinghTT/siglip-so400m-384-qb2-metal` (este) | ~400 M | 729 tokens de imagen | Apache-2.0 | Bundle para Tenstorrent Blackhole |
| `google/siglip-so400m-patch14-384` | ~400 M | 729 tokens de imagen | Apache-2.0 | Hugging Face, `transformers` (CPU/GPU) |
| `google/siglip-base-patch16-224` | ~200 M | 196 tokens de imagen | Apache-2.0 | Hugging Face, `transformers` |
| `openai/clip-vit-large-patch14-336` | ~428 M | 576 tokens de imagen | MIT | Hugging Face, `transformers` |

No se han publicado resultados de benchmarks comparativos frente a estas alternativas en la información disponible; los únicos datos de rendimiento son los de precisión y throughput de este bundle frente a la referencia fp32 en CPU.

## Limitaciones y advertencias
- Es un modelo de representación y clasificación; no genera texto ni mantiene conversaciones.
- No hay token CLS: la API devuelve 400 si se solicita `cls`.
- La longitud de contexto es de 729 tokens de imagen (parches reales); la longitud de texto no está documentada.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación del modelo base en la documentación proporcionada.
- Con `SIGLIP_ALLOW_URLS=1` (valor por defecto) el servidor descarga imágenes desde URLs en nombre del cliente: debe exponerse solo en redes de confianza.
- Requiere hardware Tenstorrent Blackhole y SFPI >= 8.4.0; no es desplegable en GPU NVIDIA ni en CPU con este bundle.
- El bundle fija `ttnn==0.84.0`; versiones anteriores funcionan pero con menor rendimiento.
- Licencia Apache-2.0 tanto para pesos como para código; el bloque del encoder está adaptado de tt-metal (Apache-2.0).

## Enlaces
- Hugging Face: https://huggingface.co/jashansinghTT/siglip-so400m-384-qb2-metal
- Modelo base: https://huggingface.co/google/siglip-so400m-patch14-384
- Revisión de pesos referenciada: `9fdffc58afc957d1a03a25b10dba0329ab15c2a3` en `google/siglip-so400m-patch14-384`
- Repositorio tt-metal (mencionado como origen del bloque del encoder): no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
