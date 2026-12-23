# momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v9-DGX-Spark

## Resumen

NemoChonk-Nano-95B-Heretic-spark-cu-v9-DGX-Spark es un repositorio de binarios precompilados y parches de codigo fuente publicados por el usuario momokokong, no un modelo de pesos en si. Contiene una build de `aarch64` con CUDA 13.1.115 para arquitectura `sm_121a` del motor de inferencia `spark.cu` (version 9.0, commit `8957915333`) de andginja, con tres parches locales orientados a servir el modelo multimodal NemoChonk-Nano-95B-A7B-Heretic en un unico NVIDIA DGX Spark (GB10, 128 GB de memoria unificada LPDDR5X).

El modelo subyacente que este repositorio permite ejecutar es un Mixture-of-Experts de 95B parametros totales con aproximadamente 7B activos (segun la nomenclatura A7B), asociado al ecosistema Mistral 5, con soporte de vision (Pixtral) y decodificacion especulativa EAGLE3. Los parches incluidos corrigen el remuestreo de vision para OCR, amplian el limite de imagenes multiples a 65.536 tokens y anaden una lista corta por bandas para CJK, simbolos y emoji.

Su relevancia es practica: permite ejecutar un modelo de 95B con vision y contexto de hasta 262.144 tokens en hardware de escritorio de NVIDIA, con mejoras medidas de hasta el 34,7% en throughput de generacion en chino tradicional y una reduccion del 32% en RSS del proceso respecto a la version anterior. El repositorio tiene 0 descargas y 0 likes, y un tamano de 0,0 GB en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia `spark.cu` v9.0; modelo subyacente Mixture-of-Experts (nomenclatura A7B) del ecosistema Mistral 5 |
| Parametros totales | 95B (modelo subyacente) |
| Parametros activos | aproximadamente 7B (segun nomenclatura A7B) |
| Longitud de contexto | hasta 262.144 tokens (`max_seq=262144`, `kv_tokens=2097152`) |
| Tipos de cuantizacion | no disponible (se menciona FP8 para la torre de vision Pixtral, 1,67 GiB) |
| Idiomas soportados | no disponibles oficialmente; orientado a `zh-TW` (chino tradicional), ingles, japones y coreano; fallback completo para japones, coreano, cirilico y arabe |
| Licencia | MIT (codigo del motor y parches); los pesos del modelo se distribuyen por separado bajo Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | binario ejecutable `aarch64` (`spark-cu-v9-visfix-cjk-aarch64-sm121a-cu131`) y parches de codigo; pesos en safetensors (drafter EAGLE3 `eagle3_v7_heretic_zhtw_oc.safetensors`) y fichero `spectral_w1_hw1_v9.bin` (63 MiB) |

## Arquitectura y entrenamiento

El repositorio no distribuye pesos ni documenta el entrenamiento del modelo subyacente. Lo que describe es el motor de inferencia: `spark.cu` v9.0 es un runtime CUDA especializado para servir modelos MoE con decodificacion especulativa EAGLE3 (drafter de 3 taps) y un mecanismo de listas cortas espectrales (`spectral_w1_hw1_v9.bin`) que acelera la seleccion de tokens en bandas de vocabulario. La build esta compilada para `sm_121a` (GB10) con CUDA 13.1.115 sobre `aarch64`.

Los tres parches locales son: (1) correccion de OCR en la torre de vision Pixtral mediante remuestreo `cv2 INTER_CUBIC` con `a = -0.75` y propagacion de `PrefillResult::effective_prompt_tokens`; (2) ampliacion de `d_img_positions_` de 8192 a 65536 para soportar imagenes multiples hasta 65.536 tokens, con superficie de errores HTTP 500 en JSON y SSE cuando falla el scheduler o el prefill; (3) lista corta de Band 0 en cuatro segmentos para CJK, simbolos y emoji, con Band 0 = 156.546 y MTP hot = 80.939, KL de trunk 0.000 y fallback automatico a 262K completo para japones, coreano, cirilico y arabe. No se dispone de datos sobre el dataset de entrenamiento, tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y codigo en ingles y chino tradicional, con soporte de fallback para japones, coreano, cirilico y arabe.
- Vision multimodal mediante torre Pixtral, con OCR corregido y soporte de imagenes multiples hasta 65.536 tokens.
- Tool calling y function calling: el benchmark indica "Tool Calling & Uncensored: PASS".
- Decodificacion especulativa EAGLE3 de 3 taps mediante drafter separado (`eagle3_v7_heretic_zhtw_oc.safetensors`).
- Modo "uncensored" (modelo Heretic), segun la model card.
- Servido de imagenes y texto por HTTP con streaming SSE.
- Cache de prefijo (warm 8K prefix cache) para reutilizacion de contexto.
- Razonamiento multi-paso y agentes: no documentado de forma explicita en la informacion disponible.

## Casos de uso

- Servicio de OCR multilingue en local: el parche de vision Pixtral con remuestreo INTER_CUBIC y soporte de hasta 65.536 tokens de imagenes permite procesar capturas de pantalla y documentos con caracteres CJK y emoji en un unico DGX Spark, sin depender de APIs externas.
- Atencion al cliente en chino tradicional: el modelo alcanza 103,21 tok/s de mediana en prosa `zh-TW` con `t0`, lo que permite conversaciones multi-turno fluidas con contexto de hasta 262.144 tokens.
- Generacion de codigo en pipelines de CI/CD: con tool calling operativo y 85,58 tok/s en `zh_code_t1` y 93,60 tok/s en `en_code_t0`, es viable integrarlo como asistente de revision o generacion de parches en un servidor dedicado.
- Agentes con uso de herramientas: el estado "Tool Calling & Uncensored: PASS" y el drafter EAGLE3 orientado a `zh-TW` + tool calling lo hacen adecuado para flujos agenticos con llamadas a funciones en entornos controlados.
- Procesamiento de documentos con cache de prefijo: la mejora de 3,26x en warm 8K prefix cache (56,4 ms frente a 184,0 ms) reduce la latencia en escenarios donde se reutiliza un mismo contexto largo, como analisis repetido de un manual o base de conocimiento.
- Despliegue en hardware de escritorio de NVIDIA: con 47,4-49,0 GiB de `MemAvailable` sobre 128 GB de UMA y 702 MiB de RSS del proceso, cabe en un unico DGX Spark junto con el resto de servicios del equipo.
- Servicio concurrente de bajo volumen: 131,51 tok/s agregados en 4 streams concurrentes en chino permiten atender varias sesiones simultaneas en una sola maquina.

## Benchmarks y rendimiento

Los datos provienen de la comparativa A/B publicada en la model card, ejecutada en 1x DGX Spark (GB10 `sm_121a`, 128 GB UMA) con los mismos pesos, el mismo drafter EAGLE3 y la misma configuracion (`max_seq=262144`, `kv_tokens=2097152`, `max_batch=8`). No hay benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | v7-lossless (Run 3) | v9-lossless (Run 4) | Delta |
|---|---:|---:|---:|
| `zh_prose_low_t0` (mediana / pico) | 76,64 / 77,95 tok/s | 103,21 / 104,32 tok/s | +34,7% |
| `zh_prose_high_t0` | 65,97 tok/s | 79,13 tok/s | +19,9% |
| `openclaw_zh_emoji_t1` (mediana / pico) | 67,08 / 72,26 tok/s | 78,70 / 83,30 tok/s | +17,3% |
| `zh_code_t1` | 74,39 tok/s | 85,58 tok/s | +15,0% |
| `en_code_t0` | 80,02 tok/s | 93,60 tok/s | +17,0% |
| `ja_fallback_t0` | 62,09 tok/s | 69,94 tok/s | +12,6% |
| `conc_4_zh` (4 streams agregados) | 118,31 tok/s agg | 131,51 tok/s agg | +11,2% |
| Tech2Wild C1 mediana (10 categorias) | 100,72 tok/s | 115,63 tok/s | +14,8% |
| Cold 8K prefill (7.957 tokens) | 1.709,6 ms (4.654 tok/s) | 1.398,1 ms (5.691 tok/s) | +22,3% |
| Warm 8K prefix cache | 184,0 ms (43.252 tok/s) | 56,4 ms (141.123 tok/s) | 3,26x |
| `MemAvailable` (128 GB UMA) | 33,5-34,3 GiB | 47,4-49,0 GiB | +13,8 a +14,7 GiB |
| RSS del proceso | 1.031 MiB | 702 MiB | -32% |
| OCR Pixtral Vision (`fp8=1`, 1,67 GiB) | 4/4 PASS | Single/Adjacent/OC PASS (`oc +30%`); smoke de captura en vivo `misses=[]` | — |
| Tool Calling y Uncensored | PASS | PASS | Paridad |

Pruebas unitarias: `test_spec_tree` paso 4/4 (BIT-EXACT); el `test_suffix_automaton` upstream tiene un desajuste de asercion preexistente en la linea 79 (`d4.match_len == 4 && d4.len == 5`).

## Requisitos de hardware

- VRAM estimada: el modelo subyacente de 95B con 7B activos cabe en los 128 GB de memoria unificada de un DGX Spark; con la configuracion de la model card quedan 47,4-49,0 GiB de `MemAvailable`. La torre de vision Pixtral en FP8 ocupa 1,67 GiB. No se indica el consumo exacto de VRAM para inferencia de texto.
- GPU recomendadas: NVIDIA DGX Spark con GB10 (`sm_121a`), 128 GB de UMA. El binario es `aarch64` y esta compilado para `sm_121a`, por lo que no es portable a GPUs x86 (A100, H100, RTX 4090) sin recompilar.
- Cabe en consumer GPU: no disponible para GPUs de consumo convencionales; el binario esta orientado exclusivamente a GB10.
- Opciones de despliegue: binario precompilado `spark-cu-v9-visfix-cjk-aarch64-sm121a-cu131` con script `scripts/launch_heretic_v9.sh`; requiere descargar por separado los pesos `NemoChonk-Nano-95B-A7B-Heretic`, el fichero `spectral_w1_hw1_v9.bin` y el drafter `eagle3_v7_heretic_zhtw_oc.safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 103,21 tok/s de mediana en generacion `zh_prose_low_t0`; 5.691 tok/s en cold prefill de 8K; 141.123 tok/s en warm 8K prefix cache; 131,51 tok/s agregados con 4 streams concurrentes.

## Comparativa con modelos similares

| Modelo / build | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-Heretic `spark.cu v9` (este repo) | 95B totales, ~7B activos | hasta 262.144 tokens | 103,21 tok/s `zh_prose_low_t0`; 115,63 tok/s Tech2Wild C1 | MIT (motor); pesos bajo Mistral 5 Ecosystem Open-Weight License | Binario en HF; pesos por separado |
| NemoChonk-Nano-95B-Heretic `spark.cu v7` | 95B totales, ~7B activos | no disponible | 76,64 tok/s `zh_prose_low_t0`; 100,72 tok/s Tech2Wild C1 | MIT (motor) | Binario en HF |
| NemoChonk-Nano-95B-Heretic-EAGLE3-3Tap-zhTW (drafter) | no disponible | no disponible | Drafter para tool calling y `zh-TW` | no disponible | En HF |
| Mistral-5-Nano-95B-A7B-EAGLE3-3Tap (upstream) | 95B totales, ~7B activos | no disponible | Base del drafter y del fichero espectral | no disponible | En HF |

La comparativa se limita a variantes del mismo modelo y su drafter, ya que no hay datos de modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo: es necesario descargar `NemoChonk-Nano-95B-A7B-Heretic` por separado y aceptar la Mistral 5 Ecosystem Open-Weight License, distinta de la MIT del codigo.
- El binario esta compilado exclusivamente para `aarch64` y `sm_121a` (GB10); no funcionara en GPUs x86 como A100, H100 o RTX 4090 sin recompilacion.
- El modelo esta marcado como "Heretic" y "Uncensored"; no se documentan las implicaciones de seguridad ni las salvaguardas eliminadas.
- La lista corta de Band 0 solo cubre CJK, simbolos y emoji; para japones, coreano, cirilico y arabe se activa un fallback completo a 262K, lo que puede degradar el throughput.
- Existe un desajuste de asercion preexistente en el `test_suffix_automaton` upstream (linea 79), no corregido en esta build.
- No hay datos publicados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni de sesgos conocidos.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0,0 GB en el momento de la consulta, lo que sugiere que los artefactos pueden no estar subidos o que el repositorio es muy reciente.
- No se documentan los idiomas oficialmente soportados ni el proceso de entrenamiento del modelo subyacente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v9-DGX-Spark
- Codigo fuente y parches: https://github.com/momokokong/spark.cu (rama `v9-heretic-visfix-cjk` / `main`)
- Motor upstream: https://github.com/andginja/spark.cu
- Drafter EAGLE3 `zh-TW` + Tool Calling: https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-EAGLE3-3Tap-zhTW
- Binario `v7` anterior: https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v7-DGX-Spark
- Base espectral W1: https://huggingface.co/andginja/Mistral-5-Nano-95B-A7B-EAGLE3-3Tap
