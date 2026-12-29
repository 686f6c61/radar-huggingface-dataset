# keptn/muse-glimmer-1.5-30b-uncensored-ktq

## Resumen

Muse-Glimmer-1.5-30B-Uncensored KTQ es una cuantización multimodal de tipo image-text-to-text del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicada por el usuario keptn. Se distribuye en formato KTQ-v1 (Knapsack Trellis Quant) con precisión mixta y pasos fraccionarios de 1/8 bits por peso, pensada específicamente para el runtime Radiance sobre GPUs AMD RDNA 4 (RX 9070 de 16 GiB y R9700 de 32 GiB). El repositorio ofrece siete variantes de cuantización (de 18,99 GiB a 29,85 GiB) con distintos compromisos entre fidelidad y memoria, además del borrador especulativo DFlash-2 de 1,94 GiB.

Su relevancia radica en que permite ejecutar un modelo multimodal de 30B parámetros con torre de visión y vídeo en GPUs de consumo AMD mediante ROCm, manteniendo intactas las 609 matrices BF16 de la torre de visión y vídeo, el `token_embd` y las 104 proyecciones GQA `attn_k`/`attn_v`. Las métricas publicadas en wikitext-2 muestran una degradación muy contenida frente a la referencia BF16 (delta KLD de +0,00058 a +0,02783 según el nivel).

La versión "uncensored" implica que el modelo base ha sido modificado para eliminar o reducir los rechazos de contenido, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atención GQA; cuantización híbrida trellis `cub` + `mad` |
| Parametros totales | 30B (según nombre del modelo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1M tokens con KV en BF16 en configuraciones TP2; ~475K con KV i8 en 1x 32 GiB; ~256K BF16 KV en 1x 24 GiB |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant), precisión mixta con `cub` FP16 continuo (K4.5..K8.0) y `mad` (K <= 4.375), pasos de 1/8 bpw; activaciones `f16` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores `.rad` para Radiance (KTQ-v1); no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base más allá de señalar que es multimodal (image-text-to-text) con torre de visión y vídeo, embeddings `token_embd` y proyecciones GQA `attn_k`/`attn_v`. Las 609 matrices de la torre de visión y vídeo, el `token_embd` y las 104 proyecciones GQA se mantienen en BF16 dentro de los contenedores KTQ. Se incluye el borrador especulativo DFlash-2 (1,94 GiB) para decodificación especulativa.

La cuantización KTQ-v1 emplea un esquema híbrido trellis: `cub` continuo en FP16 para K entre 4.5 y 8.0, y `mad` para K <= 4.375, lo que elimina el techo de saturación de búsqueda INT8 de ~6,7 bits. La LM head usa un trellis con padding en orden natural (`pad=202240`) que reduce hasta 10,6x la distorsión de la cabeza de salida y permite sharding por filas en TP1, TP2 y TP4 sin `all_gather` entre rangos. Por defecto se usa decodificación y prefill en `f16` exacto; existe una opción experimental `i8g128` para prefill más rápido. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto e imagen-texto a texto (pipeline image-text-to-text).
- Procesamiento de visión y vídeo (torre de visión y vídeo en BF16).
- Razonamiento con modo de pensamiento activable y desactivable (se valida con las pruebas `thinking_on_off`).
- Llamada a herramientas y funciones (`tool_call`).
- Manejo de contextos largos (probado con `needle_32k` y configuraciones de hasta 1M tokens con KV BF16).
- Decodificación especulativa con DFlash-2 (paridad 3/3 en modo greedy según las pruebas del autor).
- Capacidades multilingües: no disponible.
- Modelo "uncensored": sin las restricciones de contenido habituales del modelo base.

## Casos de uso

- Asistente multimodal local en escritorio con GPU AMD: el modelo puede procesar imágenes y texto en una sola máquina con RX 9070 16 GiB usando el tier m335 (18,99 GiB, con embeddings y visión en RAM) y DFlash-2 para reducir latencia de decodificación.
- Atención al cliente con adjuntos visuales: gestionar conversaciones multi-turno con capturas, fotos de producto o documentos escaneados, aprovechando los ~475K tokens de KV con cuantización i8 en 32 GiB.
- Análisis de vídeo en lote: procesar clips y generar descripciones o resúmenes estandarizados con la torre de visión y vídeo BF16, que minimiza la pérdida de calidad visual frente a cuantizar la parte multimodal.
- Generación de código con tool calling en pipelines locales: integrar el modelo mediante llamadas a funciones en flujos de CI/CD o automatización, validado con la prueba `tool_call` del autor.
- Investigación en modelos sin censura: estudiar comportamiento y sesgos de variantes "uncensored" en entornos controlados donde el rechazo de contenido sea un impedimento para la evaluación.
- Evaluación de cuantizaciones en formato KTQ: usar los siete tiers publicados (m695 a m335) para medir el compromiso calidad/memoria en wikitext-2 y comparar con la referencia BF16.
- Servicio de inferencia con contexto muy largo: consultas sobre documentos de hasta 1M tokens usando TP2 en dos R9700 32 GiB con KV BF16 (tier m695).

## Benchmarks y rendimiento

Evaluados en wikitext-2-raw-v1 (488 chunks, 287.883 posiciones, top-512 + cola, KV BF16, 0 tokens especulativos) frente a la referencia Radiance BF16 (PPL 7,8566).

| Tier | Tamaño | KLD medio | Delta KLD vs BF16 | Top-1 | PPL |
|---|---:|---:|---:|---:|---:|
| Radiance BF16 | 55,46 GiB | 0,00000 | +0,00000 | 100,00% | 7,8566 |
| m695 | 29,85 GiB | 0,00058 | +0,00058 | 99,05% | 7,8585 |
| m650 | 28,38 GiB | 0,00078 | +0,00078 | 98,73% | 7,8589 |
| m595 | 26,68 GiB | — | +0,00132 | 98,55% | 7,8613 |
| m545 | 25,25 GiB | — | +0,00209 | 98,06% | 7,8638 |
| m470 | 22,99 GiB | — | +0,00493 | 97,15% | 7,8780 |
| m405 | 21,02 GiB | — | +0,01160 | 95,68% | 7,9056 |
| m335 | 18,99 GiB | — | +0,02783 | 93,22% | 7,9907 |

Todas las variantes publicadas superan las pruebas de verificación del autor: `system_role`, `thinking_on_off`, `vision_dual_png`, `tool_call`, `needle_32k` y paridad greedy 3/3 con DFlash-2. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 18,99 GiB (m335) y 29,85 GiB (m695), más el borrador DFlash-2 de 1,94 GiB.
- GPU recomendadas: AMD RDNA 4. RX 9070 16 GiB para el tier m335 (con embeddings y visión en RAM); 1x 24 GiB para m470/m545 (ALL-VRAM en m470, visión en RAM en m545); 1x 32 GiB (R9700) para m595 (recomendado) o m650 (embeddings en RAM); 2x 32 GiB en TP2 para m695 con hasta 1M de contexto BF16; 2x 16 GiB TP2 para m470/m405.
- Cabe en GPU de consumo: sí, en RX 9070 16 GiB con el tier m335 y en 2x RX 9070 con TP2 (m470, m405).
- Opciones de despliegue: runtime Radiance `stilldeadcode/radiance:2.13.0` o superior con el plugin `ktquant/radiance-ktq` (mínimo `ktq-2.13.0-r0.7.9`; `r0.7.16+` para prefill `f16` por defecto). No se indican soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se dispone de decodificación especulativa DFlash-2 y de la opción de prefill `i8g128` para acelerar prompts largos.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored (BF16) | 30B (55,46 GiB en Radiance) | hasta 1M (KV BF16) | PPL 7,8566 en wikitext-2 (referencia) | Apache 2.0 | Hugging Face |
| Este modelo (KTQ-v1) | 30B (18,99 a 29,85 GiB) | 256K a 1M según tier y KV | Delta KLD +0,00058 a +0,02783 | Apache 2.0 | Hugging Face |
| Alternativas GGUF del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables públicos en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": no aplica los filtros de contenido habituales; en producción puede generar contenido sensible, ilegal o dañino sin rechazo, con implicaciones legales y reputacionales.
- Riesgo de alucinación y de degradación: los tiers pequeños (m335, m405) muestran un delta KLD de hasta +0,02783 y una caída de Top-1 de 6,78 puntos porcentuales frente a BF16.
- El repositorio pesa 844,5 GiB al contener siete variantes; hay que descargar solo el tier necesario.
- Requiere el runtime Radiance y el plugin `ktquant/radiance-ktq` en versiones concretas; no hay soporte documentado para vLLM, llama.cpp ni Ollama.
- Compatibilidad restringida a AMD RDNA 4 y ROCm según las etiquetas del autor; no se garantiza funcionamiento en otras GPUs o CUDA.
- El prefill en `f16` es el modo por defecto; usar `i8g128` degrada la KLD del prefill a cambio de velocidad.
- El uso comercial está permitido por la licencia Apache 2.0, pero el comportamiento del modelo "uncensored" puede incumplir políticas de proveedores o normativa si no se aplica moderación adicional.
- Idiomas soportados y sesgos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/keptn/muse-glimmer-1.5-30b-uncensored-ktq
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Releases del plugin: https://git.stilldeadco.de/ktquant/radiance-ktq/releases
- Config TP1: https://git.stilldeadco.de/ktquant/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp1.yaml
- Config TP2/TP4: https://git.stilldeadco.de/ktquant/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp2.yaml
