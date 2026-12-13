# dymoo/Qwen4-35B-A3B-DFlash2

## Resumen
Qwen4-35B-A3B-DFlash2 es un modelo borrador (draft model) de decodificación especulativa de tipo DFlash-2, publicado por el usuario dymoo bajo licencia Apache-2.0. No es un modelo generativo autónomo: se acopla a un modelo objetivo `Qwen/Qwen4-35B-A3B` (MoE de 35B parámetros totales y 3B activos) para proponer tokens candidatos que el modelo grande verifica en paralelo, acelerando así la inferencia sin alterar la distribución de salida.

El modelo tiene 395 millones de parámetros (395.158.784 según los safetensors) distribuidos en 5 capas causales, y se distribuye en dos variantes según el punto de extracción de features del modelo objetivo: Track B (`hc_mean`, compatible con llama.cpp estándar) y Track A (`attn_mix`, para SGLang, vLLM y forks parcheados de llama.cpp). Incluye pesos en safetensors y cuantizaciones GGUF en BF16 y Q8_0.

Su relevancia es práctica: reduce el coste de la decodificación especulativa en un factor de 4,7 frente a la cabeza MTP oficial (431 MB frente a 2.010 MB en Q8_0) y mejora la longitud media de aceptación por paso (AL) de forma notable, lo que se traduce en mayor throughput sobre el mismo hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal DFlash-2 (draft model de decodificación especulativa), 5 capas |
| Parametros totales | 395.158.784 (395M) |
| Parametros activos | no disponible (no es MoE; el modelo objetivo sí es MoE 35B-A3B) |
| Longitud de contexto | no disponible (evaluado hasta ~23K tokens de contexto en el modelo objetivo) |
| Tipos de cuantizacion | BF16 y Q8_0 (GGUF); safetensors en precisión de entrenamiento |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF (BF16 y Q8_0) |

## Arquitectura y entrenamiento
El borrador es un transformer causal de 5 capas con atención intra-bloque estrictamente causal (`is_causal=true`), lo que garantiza que los prefijos permanezcan invariantes para distintos valores de `n_max` (7, 11 y 15). Usa `block_size=16` con `n_max` hasta 15 y `selector_top_k=32`, e incorpora un mecanismo de selección de candidatos con codebooks (`candidate_selector.predecessor_codebook` y `successor_codebook`). La configuración de atención emplea 16 cabezas Q y 2 cabezas KV, y toma features de las capas objetivo con `target_layer_ids = [19, 23, 27, 31, 35]` (0-based), que en GGUF se mapean a `dflash.target_layers = [20, 24, 28, 32, 36]` (1-based).

El entrenamiento se realizó contra el profesor oficial `Qwen/Qwen4-35B-A3B-FP8` mediante destilación KL sobre logits FP8, con 6.491 rollouts on-policy balanceados de Qwen4-35B-A3B en cinco dominios (`math_stem`, `general_tech`, `agent_tools`, `swe_code`, `long_ctx_code`), con un 50% a temperatura 0.0 y un 50% a 0.8, y con `reasoning_effort` en high/low/off. Se añadió una calibración KL top-512 pura sobre contexto de 4K. No depende de LoRA: funciona contra el modelo objetivo estándar sin modificaciones.

## Capacidades
- Decodificación especulativa: propone bloques de hasta 15 tokens candidatos que el modelo objetivo verifica, acelerando la generación.
- Doble track de features: `hc_mean` (pre-capa, media de 4 streams HC) para llama.cpp estándar; `attn_mix` (post-`hc_attn_norm`) para SGLang, vLLM y forks parcheados.
- Compatibilidad con llama.cpp (`llama-server`, `llama-cli`), SGLang y vLLM.
- Nombres de tensores canónicos compatibles con SGLang, SpecForge y llama.cpp (81 tensores).
- No genera texto por sí mismo: su función es exclusivamente la propuesta de tokens para el modelo objetivo.
- Soporte de `reasoning_effort` alto/medio/desactivado heredado del entrenamiento contra el objetivo.
- No dispone de tool calling, visión, audio ni capacidades de agente propias; estas dependen del modelo objetivo.

## Casos de uso
- Aceleración de inferencia en producción con llama.cpp: desplegar el GGUF `hc_mean-Q8_0` junto al objetivo Qwen4-35B-A3B en `llama-server` para elevar el throughput de 80 a ~130 tok/s en modo greedy, sin modificar el binario.
- Servido de alta concurrencia con SGLang o vLLM: usar el safetensors raíz o el GGUF `attn_mix` para integrar el borrador en pipelines de serving existentes y reducir la latencia por token en cargas interactivas.
- Razonamiento matemático y STEM: el borrador alcanza AL de 5,41 en GSM8K y 6,56 en MATH-500 a `n_max=11`, por lo que es idóneo para asistentes que resuelven problemas paso a paso donde la longitud de aceptación es crítica.
- Generación de código en CI/CD: con AL de 3,43 en código a `n_max=11`, se puede integrar en herramientas de autocompletado y revisión de código que necesiten baja latencia por token.
- Procesamiento de contexto largo: el borrador mantiene AL de 3,86 a `n_max=15` en la prueba de estrés de ~23K tokens, útil para resúmenes de documentos extensos y análisis de repositorios.
- Flujos agénticos con tool calling: aunque el borrador no ejecuta herramientas, acelera el objetivo en dominios `agent_tools` con AL de 2,71, mejorando la latencia de bucles multi-paso.
- Despliegue en hardware limitado: con 431 MB en Q8_0, el borrador añade un coste de VRAM mínimo frente a los 2.010 MB de la cabeza MTP oficial, lo que permite reservar más memoria al modelo objetivo.

## Benchmarks y rendimiento
Resultados sobre `llama-server` con NVIDIA A100-SXM4-80GB, objetivo `dymoo/Qwen4-35B-A3B-GGUF` SG-IQ4_XS v3.2 + `engram-IQ4_NL`, `-fa on -ctk q8_0 -ctv q8_0 -c 16384`, `--parallel 1`, 12 prompts balanceados y `max_tokens=384`.

Greedy (`T=0.0`):

| Drafter (Q8_0) | Tamano | n_max | AL agrupada | tok/s | GSM8K | MATH-500 | Code | Prose | Agentic | LongCtx |
|---|---|---|---|---|---|---|---|---|---|---|
| Autoregresivo (sin draft) | — | — | 1,0000 | 80,00 | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 |
| RadixArk (stock) | 431 MB | 7 | 2,7022 | 95,73 | 3,67 | 4,46 | 2,51 | 2,04 | 2,23 | 2,59 |
| incoai (stock) | 431 MB | 7 | 2,7640 | 111,40 | 3,73 | 4,54 | 2,56 | 2,06 | 2,27 | 2,72 |
| MTP oficial 1207 (K=3) | 2.010 MB | 3 | 2,9388 | 151,38 | 3,57 | 3,52 | 2,85 | 2,36 | 2,56 | 3,19 |
| Track B (hc_mean) | 431 MB | 7 | 3,3316 | 130,08 | 5,12 | 5,33 | 3,12 | 2,26 | 2,71 | 3,49 |
| Track B (hc_mean) | 431 MB | 11 | 3,4517 | 106,66 | 5,41 | 6,56 | 3,43 | 2,18 | 2,61 | 3,73 |
| Track B (hc_mean) | 431 MB | 15 | 3,4673 | 106,57 | 5,37 | 6,35 | 3,35 | 2,21 | 2,65 | 3,86 |

Estocástico (`T=1.0, top_p=0.95, top_k=20`):

| Drafter (Q8_0) | n_max | AL agrupada | tok/s | GSM8K | MATH-500 | Code | Prose | Agentic | LongCtx |
|---|---|---|---|---|---|---|---|---|---|
| RadixArk (stock) | 7 | 2,5917 | 96,69 | 3,46 | 4,22 | 2,50 | 1,93 | 1,97 | 2,76 |
| incoai (stock) | 7 | 2,6806 | 110,08 | 3,59 | 4,20 | 2,69 | 1,97 | 2,03 | 2,87 |
| MTP oficial 1207 (K=3) | 3 | 2,8029 | 144,88 | 3,31 | 3,41 | 2,80 | 2,13 | 2,50 | 3,13 |
| Track B (hc_mean) | 7 | 3,1156 | 124,86 | 4,80 | 4,92 | 2,98 | 2,12 | 2,31 | 3,64 |
| Track B (hc_mean) | 11 | 3,1605 | 94,54 | 4,57 | 5,82 | 3,16 | 2,05 | 2,30 | 3,73 |

## Requisitos de hardware
- VRAM del borrador: 431 MB en Q8_0 y 801 MB en BF16; se suma a la memoria del modelo objetivo.
- GPU recomendadas: NVIDIA A100-SXM4-80GB para las pruebas publicadas; H100 y RTX 4090 son viables para el borrador, pero el modelo objetivo de 35B-A3B condiciona el requisito real de VRAM.
- En GPU de consumo: el borrador cabe en cualquier GPU con más de 1 GB libre; el objetivo cuantizado IQ4_XS requiere aproximadamente 20 GB, por lo que encaja en RTX 4090 (24 GB) y en configuraciones con offload.
- Despliegue: llama.cpp (`llama-server`, `llama-cli`), SGLang, vLLM; el track `attn_mix` requiere el PR #33695 de llama.cpp o forks parcheados.
- Throughput observado: 130,08 tok/s en greedy a `n_max=7` frente a 80,00 tok/s en autoregresivo; 124,86 tok/s en estocástico a `n_max=7`.
- Latencia: no se publican mediciones de latencia por token (TTFT/TPOT).

## Comparativa con modelos similares

| Modelo | Parametros | Tamano Q8_0 | n_max | AL greedy | AL estocastico | Licencia | Compatibilidad |
|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFlash2 (este) | 395M | 431 MB | 7/11/15 | 3,3316 (n=7) | 3,1156 (n=7) | Apache-2.0 | llama.cpp stock (hc_mean), SGLang/vLLM (attn_mix) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | 431 MB | 7 | 2,7022 | 2,5917 | no disponible | llama.cpp stock |
| incoai/Qwen4-35B-A3B-DFlash2 | no disponible | 431 MB | 7 | 2,7640 | 2,6806 | no disponible | llama.cpp stock |
| MTP oficial 1207 | no disponible | 2.010 MB | 3 | 2,9388 | 2,8029 | no disponible | llama.cpp |

## Limitaciones y advertencias
- No es un modelo generativo: requiere el modelo objetivo Qwen4-35B-A3B y no produce respuestas por sí solo.
- El track `attn_mix` no funciona correctamente en llama.cpp estándar: los checkpoints solo `attn_mix` pierden ~0,95 tokens por paso; es necesario usar el track `hc_mean` o un fork parcheado.
- La ganancia de throughput no es monotónica con `n_max`: a `n_max=11` y 15 el AL sube pero los tok/s bajan (106,66 y 106,57 frente a 130,08 a `n_max=7`).
- En prosa el borrador no supera a la MTP oficial en greedy (2,26 frente a 2,36 a `n_max=7`), por lo que la aceleración depende del dominio.
- Los benchmarks se limitaron a 12 prompts y `max_tokens=384`; no hay datos publicados sobre otros idiomas, tareas multimodales ni cargas con alta concurrencia.
- Riesgo de alucinación: el borrador no verifica sus propias propuestas; la corrección depende del mecanismo de verificación del objetivo, por lo que la calidad final es la del modelo grande.
- Licencia Apache-2.0 permite uso comercial, pero las licencias de los modelos comparados no están disponibles y deben verificarse por separado.
- No se dispone de información sobre sesgos, idiomas soportados ni comportamiento fuera de los dominios de entrenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dymoo/Qwen4-35B-A3B-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Profesor FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Objetivo cuantizado usado en benchmarks: https://huggingface.co/dymoo/Qwen4-35B-A3B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- PR de llama.cpp con tap `attn_mix`: https://github.com/ggml-org/llama.cpp/pull/33695
- Resultados crudos de benchmarks: https://huggingface.co/dymoo/Qwen4-35B-A3B-DFlash2/blob/main/benchmarks/release_gate_results.json
- GGUF track `hc_mean`: https://huggingface.co/dymoo/Qwen4-35B-A3B-DFlash2/tree/main/gguf
- Comparativas: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2 y https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
