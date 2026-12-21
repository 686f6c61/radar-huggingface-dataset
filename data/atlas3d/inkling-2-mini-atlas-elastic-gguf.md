# Atlas3D/Inkling-2-Mini-Atlas-Elastic-GGUF

## Resumen

Inkling-2-Mini-Atlas-Elastic-GGUF es una colección de cuantizaciones GGUF publicada por Atlas3D sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un MoE de 26.070.385.152 parámetros totales con arquitectura "looped" (el mismo bloque se recorre varias veces). El repositorio ofrece siete cuantizaciones "loop-tiered" de un solo paso (rungs) que comprimen los 48,64 GiB en BF16 hasta ficheros de entre 7,90 GiB y 12,60 GiB, manteniendo mayor precisión en el núcleo de razonamiento (bloques `blk.6–17`, recorridos 3 veces) y en la coda de salida (`blk.20–23`).

La propuesta técnica es la "elastic quantization" con asignación por tiers de bucle: en lugar de cuantizar uniformemente todo el modelo, se aplican esquemas más agresivos (IQ3XXS, IQ3S) en las capas menos sensibles y se preserva IQ4_NL en las capas críticas. El autor reporta una reducción del 20,1 % en KLD sobre WikiText-2 (64 chunks) frente a una asignación de bucle invertida byte a byte (`Atlas-9G` vs `RevLoop-9G`).

El modelo está pensado para despliegue en `llama.cpp` mediante el fork Atlas Engine v7, con soporte de contexto de 64K y cuantización de KV cache en `f8_e4m3`. Es relevante ahora porque permite ejecutar un MoE de 26B en GPUs de consumo (objetivo 12–16 GB) con velocidades de decodificación de 113–120 tok/s en una RTX PRO 6000 Blackwell. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle iterativo (loop-tiered), tipo transformer; número de capas y expertos no disponible |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (64K) en la configuración medida |
| Tipos de cuantizacion | IQ3XXS, IQ3S, IQ4_NL, Q2_0 (rungs Q20Down); imatrix BF16 WikiText-2 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Atlas Engine v7) |

## Arquitectura y entrenamiento

El modelo base es un MoE "looped": un subconjunto de bloques (`blk.6–17`) se ejecuta tres veces por pasada de inferencia, lo que incrementa la profundidad efectiva sin aumentar el número de parámetros almacenados. La dimensión interna de las capas `ffn_down_exps` es 1152 (18 × 64), lo que impide usar cuantizaciones que requieran bloques de 256; por eso los rungs principales (`Atlas-8G..12G`) mantienen `ffn_down_exps` en IQ4_NL y los rungs opcionales `Q20Down` lo bajan a Q2_0 con mayor degradación (KLD 0,274–0,322 frente a 0,020–0,087).

La cuantización es "clean-room de un solo paso" desde BF16 sin cuantizar (48,64 GiB), usando una importance matrix BF16 de WikiText-2 (`atlas-inkling2-bf16-imatrix.gguf`, 512 × 128 chunks, 90,75 MB). No se dispone de información sobre el dataset de entrenamiento original, número de tokens, ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento multi-paso mediante el núcleo de bucle triple (`blk.6–17`).
- Exploración de bases de datos: el autor reporta resultados en CL-Bench `database_exploration` (DEV split, 40 ítems), con puntuaciones bare de 0,0203–0,0650 y 0,1793–0,3210 usando el harness externo `+Verified Ledger`.
- Contexto largo de hasta 65.536 tokens con KV cache cuantizada en `f8_e4m3`.
- Compatible con endpoints (`endpoints_compatible`).
- Capacidades de visión: no. El autor indica explícitamente "Text-only GGUFs (no `mmproj` vision projector)".
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue en GPU de consumo de 16 GB: el rung `Atlas-8G-Q20Down` (7,90 GiB de fichero, ~11,33 GiB de VRAM pico a 64K) está diseñado para caber en tarjetas de 12–16 GB, aunque el autor advierte que la medición real solo se hizo en RTX PRO 6000 Blackwell y el ajuste en 12/16 GB es una extrapolación.
- Servidor de chat con contexto largo: con 64K tokens de ventana y KV cache en `f8_e4m3`, el modelo puede mantener conversaciones multi-turno extensas en un único `llama-server` con `--parallel 1`.
- Exploración de bases de datos y agentes: los resultados en CL-Bench `database_exploration` (hasta 0,3210 con el harness `+Verified Ledger`) sugieren uso en tareas de consulta estructurada, aunque con alta varianza entre ejecuciones (SD hasta 0,1337).
- Evaluación de cuantizaciones: el repositorio incluye `SHA256SUMS.txt`, cuatro JSON de evaluación (`results/`) y tres figuras (`figures/`), lo que permite reproducir y comparar KLD entre rungs.
- Investigación sobre cuantización por tiers de bucle: el control `RevLoop-9G` (asignación invertida) y la comparación con `Uniform_IQ1S_8G` permiten estudiar el efecto de la asignación no uniforme de precisión en modelos MoE con bucle.
- Despliegue en pipelines de CI/CD para generación de texto: al ser GGUF con licencia Apache-2.0 y compatible con `llama.cpp`, se puede integrar en entornos con `llama-server` como endpoint HTTP local.

## Benchmarks y rendimiento

| Metrica | Atlas-12G | Atlas-10G | Atlas-9G | Atlas-8G | Atlas-8G-Q20Down |
|---|---|---|---|---|---|
| Tamano fichero (GiB) | 12,60 | 11,22 | 10,46 | 9,68 | 7,90 |
| VRAM pico @ 64K (GiB) | 15,92 | 14,54 | 13,89 | 13,11 | 11,33 |
| Decode (tok/s, PRO 6000 Blackwell) | 113,6 | 116,5 | 117,3 | 119,4 | 120,3 |
| KLD WikiText-2 (64 chunks) | 0,020–0,087 (rango de rungs principales) | — | — | — | 0,274–0,322 (Q20Down) |

`Atlas-11G` (11,85 GiB, ~15,2 GiB VRAM estimada) y `Atlas-9G-Q20Down` (8,68 GiB, ~12,1 GiB estimada) no se ejecutaron en el barrido de VRAM/velocidad. Las puntuaciones CL-Bench `database_exploration` (40 ítems, DEV) son 0,0203–0,0650 en modo bare y 0,1793–0,3210 con `+Verified Ledger`. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de razonamiento, código, matemáticas, seguridad o contexto largo.

## Requisitos de hardware

- VRAM estimada para inferencia a 64K: 11,33 GiB (`Atlas-8G-Q20Down`) hasta 15,92 GiB (`Atlas-12G`) con `-ctk f8_e4m3 -ctv f8_e4m3` y `ATLAS_HYBRID_SWA_F16=1`.
- GPU medidas: RTX PRO 6000 Blackwell (única tarjeta usada en todos los logs).
- GPU recomendadas: no disponible; el autor no ejecutó pruebas en A100, H100, RTX 4090 ni otras.
- Cabe en GPU de consumo: extrapolado para 12 GB y 16 GB, pero no ejecutado en tarjetas físicas de 12/16/24 GB, Pascal–Ada, Windows, CPU-only ni Apple Silicon.
- Opciones de despliegue: `llama.cpp` con el fork Atlas Engine v7 (`Atlas3DSS/atlas-engine`, build `build-v7-multi`, commit sin fijar). No se mencionan vLLM, TGI, Ollama ni otras.
- Latencia y throughput: 113,6–120,3 tok/s de decodificación en RTX PRO 6000 Blackwell a 64K, `--parallel 1`, `-fa on`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Atlas-Elastic-GGUF | 26,07 B (MoE looped) | 64K | Apache-2.0 | GGUF | Cuantizaciones loop-tiered; solo texto |
| thinkingmachines/Inkling-2-Mini (BF16) | 26,07 B | no disponible | no disponible en la información | safetensors (BF16, 48,64 GiB) | Modelo base sin cuantizar |
| Atlas3D/Inkling-2-Mini-Omni-Platos-Keys | no disponible | no disponible | no disponible | no disponible | El autor indica que el emparejamiento con este repo no está evaluado |
| Uniform_IQ1S_8G | no disponible | no disponible | no disponible | GGUF | Control de cuantización uniforme (KLD 0,40856, dos pasos desde Q8_0) |
| RevLoop-9G | no disponible | no disponible | no disponible | GGUF | Control con asignación de bucle invertida (no incluido en el repo) |

No se han identificado en la información proporcionada otros modelos comparables de la misma categoría (MoE de ~26B con bucle y cuantización GGUF).

## Limitaciones y advertencias

- Evaluación muy estrecha: solo KLD de WikiText-2 (64 chunks, 32.768 tokens), drift de routing top-8 en 200 prompts frente a Q8_0 (manifiesto no publicado) y CL-Bench `database_exploration` (40 ítems, DEV). Sin benchmarks de razonamiento general, código, matemáticas, seguridad ni contexto largo 64K–1M.
- Cero ejecuciones en GPU de consumo físicas de 12, 16 o 24 GB, tarjetas Pascal–Ada, Windows, CPU-only o Apple Silicon. El ajuste en 12/16 GB es una extrapolación.
- `Atlas-11G` y `Atlas-9G-Q20Down` carecen de filas de VRAM/velocidad y CL-Bench.
- Las ganancias de CL-Bench (0,1793–0,3210) requieren el harness externo `+Verified Ledger`; las puntuaciones bare son 0,0203–0,0650, con SD de hasta 0,1337 y estimaciones no monótonas entre rungs adyacentes.
- `Uniform_IQ1S_8G` (KLD 0,40856) es una recuantización en dos pasos desde Q8_0, lo que confunde la procedencia de cuantización con el loop-tiering frente a `Atlas-8G-Q20Down` (un solo paso).
- Los controles (`RevLoop-9G`, `Q8_0_ref`, `IQ4_NL_ref`, controles uniformes), las recetas `llama-quantize` y el JSON A/B de KV `Q8_0`/`f16` (p=0,93) no están incluidos en el repo.
- Solo texto: no hay proyector de visión (`mmproj`).
- Idiomas soportados: no disponible.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Sesgos conocidos: no evaluados en la información proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base `thinkingmachines/Inkling-2-Mini` tiene licencia no especificada en la información disponible; conviene verificar la del modelo base antes de uso comercial.
- Requiere un build específico de `llama.cpp` (Atlas Engine v7) con commit sin fijar; no es compatible con `llama.cpp` upstream sin verificación.
- El autor declara explícitamente `certifies_zero_unknowns: false`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Atlas3D/Inkling-2-Mini-Atlas-Elastic-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Colección Atlas 3D Inkling-2-Mini (6 GB a 96 GB): https://huggingface.co/collections/Atlas3D/inkling-2-mini-atlas-3d-6-gb-to-96-gb-6b054702b9c8001bb2b06675
- Atlas Engine v7 (llama.cpp): https://github.com/Atlas3DSS/atlas-engine
- Repositorio relacionado mencionado: Atlas3D/Inkling-2-Mini-Omni-Platos-Keys (sin URL directa en la información proporcionada)
