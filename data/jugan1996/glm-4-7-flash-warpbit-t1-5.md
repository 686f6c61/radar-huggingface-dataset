# Jugan1996/GLM-4.7-Flash-WarpBit-T1.5

## Resumen

GLM-4.7-Flash-WarpBit-T1.5 es una cuantización extrema de 1,5 bits por peso del modelo GLM-4.7-Flash de Zhipu AI, publicada por el usuario Jugan1996 bajo el runtime WarpBit v0.6. El modelo base es un transformer MoE con Multi-Head Latent Attention (MLA) de clase 30B (58,16 GiB en BF16), y esta versión lo comprime a 7,336 GiB en disco (factor de reducción de 7,93x), permitiendo su ejecución en GPUs de consumo de 8-12 GB sin offload.

La cuantización es completamente data-free (zero-calibration, zero-distillation): los expertos MoE enrutados se almacenan a 1,50 b/w con un esquema de 1024 estados, mientras que las capas críticas (bottlenecks MLA, routers, normas, proyecciones) se mantienen en BF16/FP32 sin pérdida. El checkpoint conserva la capa MTP nativa (47) para pipelines de decodificación especulativa.

Su relevancia radica en que demuestra que un modelo de razonamiento y código de clase 30B puede ejecutarse en una RTX 3060 12 GB con 80% de pass@1 en tests de código Python ejecutados en vivo y 14,38 tok/s en decodificación eager B=1, algo impensable con el checkpoint BF16 original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Multi-Head Latent Attention (MLA), 47 capas principales, 64 expertos enrutados + 1 compartido por capa, capa MTP nativa (47) |
| Parámetros totales | No disponible (modelo base de clase 30B; 28,39B en expertos MoE enrutados, 2,70B en capas densas/compartidas, 138,6M en bottlenecks MLA/routers/normas) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | WarpBit v0.6 T1.5: 1,50 b/w en expertos MoE (bits=3, 1024 estados, F2-FastReg-v3, 8,873 dB SQNR); 4,125 b/w H4-Chirp en capas densas/compartidas (19,877 dB SQNR); BF16/FP32 sin pérdida en bottlenecks MLA, routers y normas |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | MIT (pesos); runtime WarpBit: AGPL-3.0 / licencia comercial |
| Formato de pesos | safetensors (2 shards), 7,336 GiB en disco |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash emplea una arquitectura MoE con Multi-Head Latent Attention (MLA), con 47 capas principales, 64 expertos enrutados más 1 experto compartido por capa, y una capa MTP (Multi-Token Prediction) nativa en la posición 47. La cuantización WarpBit v0.6 es completamente data-free: no requiere calibración ni destilación, y aplica asignación de precisión consciente de la arquitectura. Los expertos MoE enrutados (28,39B parámetros) se comprimen a 1,50 b/w mediante un esquema de 1024 estados con 8,873 dB de SQNR; las capas densas, expertos compartidos, proyecciones q_b/kv_b/o_proj y lm_head (2,70B parámetros) usan 4,125 b/w H4-Chirp con 19,877 dB de SQNR; y los bottlenecks MLA (q_a_proj, kv_a_proj_with_mqa), routers, e_score_correction_bias y normas se mantienen en BF16/FP32 sin pérdida para proteger la compresión latente de MLA y RoPE.

El checkpoint original pesa 58,16 GiB en BF16; esta versión ocupa 7,336 GiB en disco, con 7,024 GiB residentes y 7,100 GiB de pico en VRAM. El runtime WarpBit incluye kernels CUDA compilados para sm_80-sm_120 (Ampere/Ada/Hopper/Blackwell) y soporte nativo para AMD ROCm/HIP (verificado en RX 7900 XTX/W7900D 48 GB gfx1100 y RX 9070 XT gfx1201).

## Capacidades

- Generación de texto conversacional y razonamiento (modelo nativo de razonamiento con etiquetas think)
- Generación de código con ejecución verificada: 80,0% (8/10) pass@1 en suite de tests Python con exec() real
- Modo de razonamiento controlable mediante enable_thinking (False para baja latencia en código y tool calls)
- Soporte de agentes y razonamiento multi-paso (etiqueta "agent" en el modelo)
- Capacidades multilingües limitadas a inglés y chino
- Decodificación especulativa mediante la capa MTP nativa preservada en el checkpoint
- Tool calling / function calling: no disponible en la información proporcionada

## Casos de uso

- Generación de código en producción con latencia baja: con enable_thinking=False, el modelo alcanza 80% pass@1 en tests unitarios Python ejecutados en vivo, adecuado para asistentes de código en entornos con GPUs de 8-12 GB.
- Despliegue en estaciones de trabajo con GPU de consumo: cabe en RTX 3060 12 GB con 7,02 GiB residentes y 7,10 GiB de pico, sin offload, lo que permite inferencia local de un modelo de clase 30B.
- Agentes autónomos en entornos con VRAM limitada: la preservación de la capa MTP y el soporte de modo agente permiten pipelines de razonamiento multi-paso en hardware modesto.
- Evaluación e investigación de cuantización extrema: sirve como referencia reproducible de cuantización data-free a 1,5 b/w con métricas de SQNR y PPL documentadas.
- Asistentes conversacionales en inglés y chino: el modelo soporta ambos idiomas y puede gestionar diálogos multi-turno, aunque la longitud de contexto no está documentada.
- Prototipado de decodificación especulativa: la capa MTP nativa (47) preservada en el checkpoint permite integrar el modelo en pipelines de speculative decoding para mejorar throughput.
- Inferencia en GPUs AMD: el mismo checkpoint funciona en ROCm/HIP (RX 7900 XTX, RX 9070 XT) mediante el runtime WarpBit, útil para entornos sin NVIDIA.

## Benchmarks y rendimiento

| Benchmark | Resultado | Protocolo |
|---|---|---|
| Live Python exec() Coding pass@1 | 80,0% (8/10) | Suite real de unit tests con exec(), enable_thinking=False |
| Velocidad de decodificación eager B=1 | 14,38 tok/s | Generación de 128 tokens de razonamiento y código, sin CUDA Graph |
| WikiText-2 Test PPL | 23,5063 | No estándar: 16.352 tokens, ctx=512, split Parquet wikitext-2-raw-v1 (checkpoint con RLHF de razonamiento) |
| VRAM residente / pico | 7,02 / 7,10 GiB | Medido en NVIDIA RTX 3060 12 GB |

No se han publicado resultados de benchmarks comparativos con modelos similares (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 7,024 GiB residentes y 7,100 GiB de pico (medido en RTX 3060 12 GB), sin offload.
- GPU recomendadas: NVIDIA RTX 3060 12 GB (verificada), RTX 4090, RTX 5090; kernels CUDA para sm_80-sm_120 (Ampere, Ada, Hopper, Blackwell).
- Cabe en GPU de consumo: sí, en GPUs de 8 GB y 12 GB (zero-offload según el autor).
- Soporte AMD: ROCm/HIP verificado en RX 7900 XTX / W7900D 48 GB (gfx1100) y RX 9070 XT (gfx1201).
- Opciones de despliegue: runtime WarpBit v0.6 (compilación de kernels CUDA con warpbit build o csrc/build_hip.sh para HIP). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 14,38 tok/s en decodificación eager B=1 en RTX 3060 12 GB, sin CUDA Graph.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash-WarpBit-T1.5 | Clase 30B (cuantizado a 1,5 b/w, 7,34 GiB) | No disponible | 80% pass@1 código; 14,38 tok/s en RTX 3060 | MIT (pesos) | Hugging Face, ModelScope |
| GLM-4.7-Flash (BF16 original) | Clase 30B (58,16 GiB) | No disponible | No disponible en la información | MIT | Hugging Face (zai-org) |
| Alternativas de cuantización extrema (1,5-2 bits) de modelos MoE de clase 30B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo base GLM-4.7-Flash es un modelo de razonamiento nativo: en modo thinking puede requerir al menos 768 tokens de salida para funcionar correctamente; para código o tool calls de baja latencia debe usarse enable_thinking=False.
- La cuantización a 1,50 b/w en expertos MoE introduce pérdida (SQNR de 8,873 dB); la PPL de WikiText-2 (23,5063) se midió con protocolo no estándar (16.352 tokens, ctx=512) y no es directamente comparable con evaluaciones estándar.
- Solo soporta inglés y chino; no hay datos sobre otros idiomas.
- La longitud de contexto no está documentada en la información disponible.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de sesgos en la información disponible.
- Restricción de licencia: los pesos son MIT, pero el runtime WarpBit y los kernels CUDA están bajo AGPL-3.0 o licencia comercial; el uso en producción con el runtime requiere revisar los términos comerciales (contacto: founder@lishudijun.com).
- El modelo depende del runtime WarpBit v0.6; no se menciona compatibilidad con ecosistemas estándar como llama.cpp, vLLM u Ollama, lo que limita la portabilidad.
- Los datos de rendimiento se midieron en una única RTX 3060 12 GB; el rendimiento en otras GPUs no está documentado.
- El checkpoint conserva la capa MTP pero no se documenta su uso efectivo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/GLM-4.7-Flash-WarpBit-T1.5
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial WarpBit: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Telemetría de evaluación (Raw JSON): https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/eval_wave3_moes.json
- Documentación de hardware: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/HARDWARE.md
- Espejo en ModelScope: https://modelscope.cn/models/jugan96/GLM-4.7-Flash-WarpBit-T1.5
