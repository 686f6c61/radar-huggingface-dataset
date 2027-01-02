# momokokong/NemoChonk-Nano-95B-Heretic-DFlash2-zhTW-v2

## Resumen

NemoChonk-Nano-95B-Heretic-DFlash2-zhTW-v2 es un modelo borrador (*drafter*) de decodificación especulativa basada en difusión por bloques, con 5 capas, desarrollado por el usuario momokokong sobre el modelo base synthetic0x/NemoChonk-Nano-95B-A7B-Heretic. No es un modelo generativo completo, sino un componente auxiliar que predice bloques de tokens para acelerar la inferencia del modelo principal en el runtime spark.cu (versión v12.0.0-zhtw), orientado a hardware DGX Spark (GB10, arquitectura sm_121a).

Su relevancia actual radica en que combina entrenamiento con cuantización consciente (WHT16-NVFP4 QAT con STE fake-quant) que replica exactamente el comportamiento de cuantización del runtime de inferencia, eliminando la brecha de cuantización a NVFP4 hasta +0,0013 puntos. Está especializado en chino tradicional (zh-TW) y se distribuye en safetensors con licencia MIT.

Los metadatos del Hub registran 559.838.464 parámetros en los pesos completos y un tamaño de repositorio de 2,2 GB (frente a 1,04 GiB del safetensors principal), con 51 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion por bloques (block-diffusion) de 5 capas; block_size=16, window=2048, q=16, kv=2, inter=6144 |
| Parametros totales | 559.838.464 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Ventana de 2048 tokens (parametro window de config.json); contexto del modelo base no disponible |
| Tipos de cuantizacion | NVFP4 (WHT16-NVFP4 QAT con STE fake-quant); BF16 como referencia |
| Idiomas soportados | no disponibles en metadatos; entrenado y especializado en chino tradicional (zh-TW) segun la model card |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors, 1.119.685.712 bytes / 1,04 GiB) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa DFlash2 de 5 capas con arquitectura de difusión por bloques: genera bloques de 16 tokens simultáneamente (block_size=16), con ventana de atención de 2048 tokens, 16 cabezas de query, 2 de clave/valor y dimensión intermedia de 6144. Se utiliza como drafter junto a `--eagle3-mtp` y `--dflash` en el runtime spark.cu, y requiere la variable de entorno `SPARK_V12_START_EAGLE=1` y el preset `v12-crown` con `--zh-tw-bias -3.0`.

El entrenamiento se realizó con DDP en dos nodos DGX Spark (GB10 sm_121a, hosts gx10-65a9 y gx10-5f79) durante 6 épocas y 1.740 pasos, con un tiempo total de 2 h 30 min 15 s. El conjunto de datos proviene de `shard0.df5` (datos de destilación en chino tradicional y mixtos), dividido en 4.655 secuencias (2.327 por nodo). Las técnicas clave son: cuantización consciente WHT16-NVFP4 con STE fake-quant alineada 1:1 con `src/model.cu::load_dflash2()`; una pérdida ponderada `early_boost` que aplica un factor 1,75 a las posiciones 0-3 de cada bloque con decaimiento gamma=0,85; y EMA en FP32 en el rango 0 (0,995), evaluando Live QAT y EMA QAT en cada época. El ganador fue `live_ep6`.

En validación (`val.df5`, 7.840 bloques), el Step 0 en BF16 obtuvo AL_K15_T0 = 2,5992, AL_K15_T1 = 2,2260 y puntuación 2,4126; el Step 0 en QAT/NVFP4 obtuvo 2,5869 / 2,2157 / 2,4013 (brecha NVFP4 de -0,0113). El ganador final, Ep 6 Live QAT, alcanzó 2,7437 (+0,1568), 2,3701 (+0,1544) y 2,5569 (+0,1556), frente a la referencia BF16 de 2,7408 / 2,3704 / 2,5556, dejando la brecha NVFP4 en +0,0013. Los coeficientes `alpha_T0[0..4]` en Ep 6 Live QAT son [0,6480, 0,4804, 0,3897, 0,3311, 0,2800].

## Capacidades

- Decodificación especulativa por bloques: predice bloques de 16 tokens para acelerar el modelo principal NemoChonk-Nano-95B-A7B-Heretic.
- Especialización en chino tradicional: entrenado para reducir la deriva hacia chino simplificado (la model card reporta "0 簡體" en la variante soup70-v13 y Purity = 0/0).
- Soporte de decodificación EAGLE-3 MTP combinada con DFlash2 en el runtime spark.cu v12.0.0-zhtw.
- Cuantización NVFP4 nativa alineada con el runtime: entrenamiento con STE fake-quant que reproduce la cuantización de inferencia.
- Servicio de inferencia con prompts de sistema JSON estructurado (según la model card, `struct_json_en_t0 = 153,42` y `struct_json_zhtw_t0 = 125,86`).
- Integración con configuración de sesgo de idioma (`--zh-tw-bias -3.0`) en el runtime.
- No genera texto de forma autónoma: requiere el modelo base para la generación final.

## Casos de uso

- Aceleración de inferencia en chino tradicional en DGX Spark: se despliega como drafter junto a NemoChonk-Nano-95B-A7B-Heretic en spark.cu v12.0.0-zhtw con `--preset v12-crown`; según la model card, en Arm 27 se obtuvieron 104,96 tok/s de media diagnóstica y 93,08 tok/s en prosa zh-TW.
- Servicio concurrente multi-usuario: la model card reporta 180,46 tok/s con 4 vías concurrentes en chino (conc_4_zh) y hasta 229,03 tok/s en C4 de Tech2Wild, adecuado para despliegues con sesiones simultáneas.
- Generación JSON estructurada en producción: el drafter mantiene la longitud de bloque de 16 tokens en salidas JSON, con 153,42 tok/s en JSON en inglés y 125,86 tok/s en JSON zh-TW.
- Prefill de prompts largos: prefill de 9.509,4 / 10.769,6 / 10.673,4 tok/s para 8k / 32k / 64k tokens, útil para cargas con entrada larga.
- Herramientas y llamadas a funciones: la model card reporta Tools = 3/3 en pruebas de tool calling, por lo que sirve en pipelines de agentes que requieran aceleración especulativa.
- Variante soup70-v13 para máxima concurrencia: fusiona 0,70 del DFlash2-zhTW-v2 con 0,30 de andginja/NemoChonk-Nano-95B-A7B-DFlash2-v13, con 195,65 tok/s en conc_4_zh y 372,97 tok/s en diag.c8_zh, útil en servidores de alto rendimiento.
- Despliegue en evaluaciones de visión: la model card registra Vision all_vision_passed = True al combinarse con el modelo base, apropiado para tareas multimodales en chino tradicional.

## Benchmarks y rendimiento

Los resultados de la model card son métricas de validación y de rendimiento del runtime, no benchmarks estándar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks estándar en la información disponible.

Validación `val.df5` (7.840 bloques):

| Fase | AL_K15_T0 | AL_K15_T1 | Puntuación (T0+T1)/2 | Brecha NVFP4 |
|---|---:|---:|---:|---:|
| Step 0 (BF16) | 2,5992 | 2,2260 | 2,4126 | — |
| Step 0 (QAT / NVFP4) | 2,5869 | 2,2157 | 2,4013 | -0,0113 |
| Ep 1 (Live / EMA QAT) | 2,5829 / 2,6202 | 2,2285 / 2,2501 | 2,4057 / 2,4352 | — |
| Ep 2 (Live / EMA QAT) | 2,6143 / 2,6482 | 2,2692 / 2,2863 | 2,4417 / 2,4672 | — |
| Ep 3 (Live / EMA QAT) | 2,6643 / 2,6792 | 2,3203 / 2,3194 | 2,4923 / 2,4993 | — |
| Ep 4 (Live / EMA QAT) | 2,7136 / 2,7097 | 2,3420 / 2,3448 | 2,5278 / 2,5273 | — |
| Ep 5 (Live / EMA QAT) | 2,7287 / 2,7324 | 2,3619 / 2,3603 | 2,5453 / 2,5464 | — |
| Ep 6 Live QAT (ganador) | 2,7437 (+0,1568) | 2,3701 (+0,1544) | 2,5569 (+0,1556) | +0,0013 |
| Referencia BF16 | 2,7408 | 2,3704 | 2,5556 | — |

Rendimiento medido en spark.cu v12.0.0-zhtw (Arm 27, `SPARK_V12_START_EAGLE=1`):

| Prueba | Valor |
|---|---:|
| diag_mean | 104,96 tok/s |
| zh_tw_prose_t1 | 93,08 tok/s |
| struct_json_en_t0 | 153,42 tok/s |
| struct_json_zhtw_t0 | 125,86 tok/s |
| struct_json_zhtw_t1 | 118,01 tok/s |
| conc_4_zh | 180,46 tok/s |
| Tech2Wild C1 / C2 / C3 / C4 | 141,02/128,40 / 169,84 / 205,54 / 229,03 tok/s |
| Prefill 8k / 32k / 64k | 9.509,4 / 10.769,6 / 10.673,4 tok/s |

Variante soup70-v13 en spark.cu v12.1.0-zhtw (Arm 29c): conc_4_zh 195,65 tok/s (vs zhTW-v2 183,17 y v13 179,05); diag.c8_zh 372,97 tok/s (vs 329,46 y 335,44); T2W C1 agg 130,39 tok/s; openclaw_zh_emoji_t1 91,50 tok/s; tb32_980 = True; Purity 0/0 (cn_it = 2).

## Requisitos de hardware

- Hardware objetivo: DGX Spark con GB10 (sm_121a). La model card no documenta otros aceleradores.
- El drafter pesa 559.838.464 parámetros; el repositorio completo ocupa 2,2 GB y `model.safetensors` 1,04 GiB. El modelo base al que acompaña (95B-A7B) no está incluido en este repositorio.
- Modos numéricos soportados: BF16 (referencia de entrenamiento) y NVFP4 (cuantización de inferencia con QAT).
- Cabe en GPU de consumo: no disponible; la model card no documenta compatibilidad con RTX 4090 u otras GPUs consumidoras.
- Opciones de despliegue: runtime propietario `spark.cu` (repositorio HF `momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v12-DGX-Spark` y fork en GitHub `momokokong/spark.cu`, rama `v12.0.0-heretic-visfix-cjk`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: ver tabla de benchmarks (104,96 tok/s de media diagnóstica en single-stream; hasta 372,97 tok/s en 8 vías concurrentes con soup70-v13).
- Entrenamiento: 2 nodos DGX Spark (GB10 sm_121a) con DDP; el script `train_dflash2_zhtw_v2_ddp.py` está incluido en el repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / bloque | Rendimiento (conc_4_zh / diag.c8_zh) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlash2-zhTW-v2 (este repo, raíz) | 559.838.464 | Ventana 2048, bloque 16 | 183,17 / 329,46 tok/s | MIT | Hugging Face |
| soup70-v13 (subdirectorio de este repo) | No disponible (fusión 70/30) | No disponible | 195,65 / 372,97 tok/s | MIT | Hugging Face |
| andginja/NemoChonk-Nano-95B-A7B-DFlash2-v13 | No disponible | No disponible | 179,05 / 335,44 tok/s | No disponible | Hugging Face |
| Modelo base: synthetic0x/NemoChonk-Nano-95B-A7B-Heretic | No disponible en esta ficha | No disponible | No aplica (modelo generativo) | No disponible | Hugging Face |

Las cifras de rendimiento comparativo proceden de los experimentos Arm 29c vs 29a/29b en spark.cu v12.1.0-zhtw documentados en la model card. No hay datos disponibles de otros drafters de la misma categoría fuera de la familia NemoChonk.

## Limitaciones y advertencias

- No es un modelo generativo: es un drafter de decodificación especulativa; su uso requiere el modelo base NemoChonk-Nano-95B-A7B-Heretic y el runtime spark.cu.
- Dependencia estricta del runtime: la cuantización WHT16-NVFP4 QAT se entrenó para replicar `src/model.cu::load_dflash2()`; su uso fuera de spark.cu podría degradar la calidad o no funcionar.
- Especialización en chino tradicional: los idiomas oficialmente soportados no están declarados en los metadatos del Hub; la model card indica enfoque zh-TW con recurso de sesgo de idioma (`--zh-tw-bias -3.0`).
- Licencia MIT, sin restricción documentada para uso comercial; sin embargo, el modelo base tiene una licencia no documentada en esta información, por lo que conviene verificarla antes de un despliegue comercial.
- Sesgos conocidos: no disponibles (la model card no documenta evaluación de sesgos).
- Riesgo de alucinación: no disponible como evaluación; está acotado por el modelo base, no por el drafter.
- Ventana de atención limitada a 2048 tokens en el drafter; el contexto efectivo depende del modelo base.
- Documentación y examen limitados: 51 descargas, 1 like, sin pipeline declarado; el autor no publica tarjetas de evaluación con benchmarks estándar.
- La variante soup70-v13 convive en el mismo repositorio y se fusiona con un tercero (andginja/...-v13) cuyo SHA-256 está publicado; la raíz conserva el DFlash2-zhTW-v2 original (mayor en single-stream, DIAG MEAN 109,50).

## Enlaces

- Hugging Face del modelo: https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-DFlash2-zhTW-v2
- Repositorio del runtime spark.cu v12 (HF): https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v12-DGX-Spark
- Fork de spark.cu (GitHub, rama v12.0.0-heretic-visfix-cjk): https://github.com/momokokong/spark.cu/tree/v12.0.0-heretic-visfix-cjk
- Modelo base: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Modelo DFlash2-v13 usado en soup70-v13: https://huggingface.co/andginja/NemoChonk-Nano-95B-A7B-DFlash2-v13
