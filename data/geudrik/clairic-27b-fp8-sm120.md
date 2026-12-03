# geudrik/clairic-27b-fp8-sm120

## Resumen

`clairic-27b-fp8-sm120` es un checkpoint cuantizado en FP8 de `Cloudflare/clairic`, un modelo multimodal de tipo image-text-to-text con arquitectura híbrida Qwen3.5 (atención completa combinada con capas Gated DeltaNet de atención lineal). Lo publica el usuario geudrik y está optimizado específicamente para servir en GPUs NVIDIA RTX PRO 6000 Blackwell (arquitectura SM120), con 27.781 millones de parámetros y un peso total de repositorio de 31,2 GB.

El modelo resuelve un problema muy concreto: servir de forma concurrente tareas de extracción estructurada multimodal (facturas, tablas, JSON tabular) y de lectura tipada mediante la cabeza `ClairicHead`, que produce salidas tipadas de `compute`, `duration`, `estimate` y `forecast`. La cuantización Block-128 dinámica W8A8 en `float8_e4m3fn` reduce el peso de los safetensors de 51,75 GiB a 28,75 GiB (1,80x) sin necesidad de dataset de calibración, manteniendo paridad con la referencia BF16 en 51/51 campos de la suite de selección y 79/79 campos del conjunto held-out.

Es relevante porque demuestra que la cuantización FP8 dinámica por bloques es viable para servir modelos híbridos multimodales en hardware Blackwell consumer/prosumer, con throughput medido de 1,318 req/s a concurrencia 8 y cero fallos en pruebas de batching concurrente donde la variante NVFP4 de 4 bits falla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5: atención completa con GQA (head_dim 256) + capas Gated DeltaNet de atención lineal; ViT de 27 capas para visión |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 W8A8 dinámico (`float8_e4m3fn`) con escalas BF16 128x128 en 407 matrices lineales 2D; componentes sensibles en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 + BF16/FP32 mixtos), servido con sglang |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido de la familia Qwen3.5 que combina bloques de atención completa con GQA (64 matrices `q_proj`, `k_proj`, `v_proj`, `o_proj` con `head_dim = 256`) y bloques de Gated DeltaNet con proyecciones de atención lineal (`in_proj_qkv`, `in_proj_z`, `out_proj`) y recurrencias (`in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias`). Incluye además un ViT de 27 capas para procesamiento visual, un `lm_head` y una cabeza auxiliar `ClairicHead` de 72,6 millones de parámetros en FP32 que produce lecturas tipadas.

El checkpoint no incluye información sobre el dataset de entrenamiento original (número de tokens, composición, RLHF/DPO); esos datos corresponden al modelo base `Cloudflare/clairic` y no se detallan en la información disponible. La innovación técnica de esta ficha es la cuantización: 407 matrices lineales 2D cuyas dimensiones son divisibles por 128 (1024, 4096, 5120, 6144, 10240, 12288, 17408) se cuantizan a FP8 con escalas BF16 128x128 y esquema de activación dinámico por token-grupo. Se preservan en BF16 el `lm_head`, `embed_tokens`, el ViT completo, las recurrencias Gated DeltaNet y las proyecciones `in_proj_a`/`in_proj_b` (48 filas de salida, no divisibles por 128). La capa MTP inactiva (`mtp_num_hidden_layers: 0`) se mantiene cuantizada. No requiere calibración.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text).
- Extracción estructurada: parsing de JSON tabular, tablas y campos tipados.
- Lectura tipada mediante `ClairicHead`: salidas `compute`, `duration`, `estimate` y `forecast` con confianza calibrada (`confidence`, `p_null`, `read_slots`).
- Procesamiento de imágenes y OCR a través del ViT de 27 capas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada (no se mencionan etiquetas think).
- Inferencia concurrente de alta densidad con batching (hasta 48 peticiones en vuelo según los defaults del CLI).

## Casos de uso

- Extracción estructurada de facturas en producción: el modelo procesa imágenes de facturas y devuelve JSON tabular con campos tipados, validado contra 51/51 campos de la suite de selección y 79/79 del conjunto held-out, lo que lo hace adecuado para pipelines de contabilidad automatizada.
- Procesamiento concurrente de documentos mixtos: con 1,318 req/s a concurrencia 8 y 0/30 fallos en el test de batching concurrente de facturas mixtas, sirve para colas de digitalización donde llegan documentos heterogéneos en paralelo.
- Lectura tipada de magnitudes con incertidumbre: la `ClairicHead` produce `estimate` y `forecast` con diferencias de confianza calibradas (0,0064 de media absoluta en la suite de selección), útil para sistemas que necesitan propagar incertidumbre en lugar de solo valores puntuales.
- Extracción de tablas de informes financieros: el ViT de 27 capas y el parsing JSON permiten convertir tablas escaneadas en estructuras consultables, con paridad de precisión frente a la referencia BF16.
- Sustitución de un endpoint BF16 por uno FP8 en GPUs RTX PRO 6000: el checkpoint reduce el peso de 51,75 GiB a 28,75 GiB (1,80x), lo que permite liberar VRAM para caché KV y aumentar la concurrencia sin recalibrar.
- Servicio de OCR estructurado con sglang: desplegado con `lmsysorg/sglang:v0.5.23-cu130` y los defaults del CLI (`--mem-fraction-static 0.80`, `--max-running-requests 48`, `--chunked-prefill-size 16384`), ofrece p50 de 5,60 s y p95 de 11,08 s a concurrencia 8.
- Evaluación comparativa de esquemas de cuantización: sirve como referencia FP8 frente a la variante NVFP4 (`geudrik/clairic-27b-nvfp4-sm120`) para decidir el compromiso entre tamaño (21,12 GiB vs 28,75 GiB) y estabilidad en batching concurrente.

## Benchmarks y rendimiento

Condiciones: 1x NVIDIA RTX PRO 6000 Blackwell Server Edition (driver 620.70.06, 2.430 MHz), `lmsysorg/sglang:v0.5.23-cu130` (sglang 0.5.23, torch 2.14.1+cu130, triton 3.8.0, flashinfer 0.7.2), 3 repeticiones, N = 32 peticiones por nivel de concurrencia.

| Metrica | Resultado |
|---|---|
| Paridad con referencia BF16 (suite de seleccion) | 51/51 campos, 3/3 repeticiones |
| Paridad con referencia BF16 (held-out disjunto) | 79/79 campos, 3/3 repeticiones |
| Campos `estimate`/`forecast` dentro de tolerancia | 11/11 dentro del 1,86% de la referencia BF16 |
| Puntuacion ground-truth (seleccion) | 45/47 (igual que BF16) |
| Puntuacion ground-truth (held-out) | 66/71 (igual que BF16) |
| Fallos en test concurrente C=2 (facturas mixtas) | 0/30 (0,0%) |
| Diferencia media absoluta de confianza (seleccion) | 0,0064 (mediana 3 runs; max 0,1408; 0/47 flips a 0,50) |
| Diferencia media absoluta de confianza (held-out) | 0,0125 (mediana 3 runs; max 0,2597; 1/72 flip a 0,50) |
| Diferencia media absoluta de `p_null` | 0,00005 (seleccion) / 0,00687 (held-out) |
| Throughput a C=8 | 1,318 req/s [1,298–1,323], 8,40 campos/s |
| Throughput a C=8 sin sampler greedy fusionado | 1,339 req/s [1,328–1,342] |
| Aceleracion frente a TransformersEngine (0,225 req/s) | 5,87x |
| Latencia a C=8 | p50 = 5,60 s, p95 = 11,08 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 28,75 GiB (30,87 GB) en safetensors FP8, más 276,95 MiB (290,41 MB) de `clair_head.safetensors` en FP32; con `--mem-fraction-static 0.80` sobre 95,03 GiB visibles quedan aproximadamente 76 GiB para pesos y caché KV.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition (SM120, 95,03 GiB GDDR7) es el objetivo declarado; requiere arquitectura SM120 para los kernels Triton personalizados.
- Cabe en consumer GPU: no en RTX 4090 (24 GiB) ni en GPUs de 32 GiB con margen para caché KV; requiere al menos ~48 GiB efectivos para servir con concurrencia.
- Opciones de despliegue: sglang 0.5.23 (recomendado, con los defaults del CLI publicado en `geudrik/clairic-sm120-serve`); llama.cpp, Ollama y TGI no están soportados de forma nativa para este checkpoint FP8 SM120.
- Latencia y throughput: 1,318 req/s a C=8 (p50 5,60 s, p95 11,08 s); 8,40 campos/s; 5,87x sobre TransformersEngine.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Throughput C=8 | Notas |
|---|---|---|---|---|---|---|
| `geudrik/clairic-27b-fp8-sm120` | 27,78 mil M | no disponible | FP8 W8A8 + BF16/FP32 | Apache 2.0 | 1,318 req/s | 0/30 fallos en C=2 concurrente; 51/51 y 79/79 paridad |
| `geudrik/clairic-27b-nvfp4-sm120` | 27,78 mil M | no disponible | NVFP4 + FP8 mixto | Apache 2.0 | 1,768 req/s | 21,12 GiB totales; falla en batching concurrente por amplificación de paso E2M1 |
| `Cloudflare/clairic` (BF16) | 27,78 mil M | no disponible | BF16 | Apache 2.0 | no disponible | Referencia de precisión; 51,75 GiB de pesos |
| `TransformersEngine` (referencia) | 27,78 mil M | no disponible | BF16 | Apache 2.0 | 0,225 req/s | Baseline de comparación del autor |

## Limitaciones y advertencias

- Específico de hardware: los kernels Triton y la cuantización están optimizados para SM120 (RTX PRO 6000 Blackwell); no funciona en arquitecturas anteriores (Ampere, Hopper) sin recompilación y posible pérdida de rendimiento.
- Sesgos conocidos: no disponible en la información proporcionada; hereda los del modelo base `Cloudflare/clairic`.
- Riesgo de alucinación: no cuantificado en la información disponible; la paridad con BF16 en campos estructurados (51/51, 79/79) reduce pero no elimina el riesgo en entradas fuera de distribución.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se detallan; la model card no los menciona.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `Cloudflare/clairic` y de los componentes derivados.
- Caveat de producción: el checkpoint depende del repositorio `geudrik/clairic-sm120-serve` para el motor de servicio, el CLI y el patch set; sin él, la carga estándar en sglang puede no reproducir los benchmarks publicados.
- La capa MTP está inactiva (`mtp_num_hidden_layers: 0`), por lo que no hay decodificación especulativa nativa en este checkpoint.
- El repositorio tiene 176 descargas y 0 likes, con fecha de creación 2026-11-29; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/geudrik/clairic-27b-fp8-sm120
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Repositorio de serving, CLI y cuantización: https://huggingface.co/geudrik/clairic-sm120-serve
- Informe técnico completo: https://huggingface.co/geudrik/clairic-sm120-serve/blob/main/ENGINEERING_REPORT.md
- Checkpoint NVFP4 alternativo: https://huggingface.co/geudrik/clairic-27b-nvfp4-sm120
- Benchmarks JSON y respuestas candidatas: https://huggingface.co/buckets/geudrik/clairic-sm120-work
