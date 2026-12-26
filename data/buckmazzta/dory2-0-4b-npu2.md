# buckmazzta/Dory2.0-4B-NPU2

## Resumen

Dory2.0-4B-NPU2 es un port del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B (4B parámetros) a las NPU AMD Ryzen AI XDNA 2 (aie2p) mediante el runtime ROCm/FastFlowLM v1.0.17. El modelo base es una arquitectura híbrida de profundidad elástica y recurrencia (Gated DeltaProduct + full-attention NoPE + MLP ReLU²) orientada a razonamiento y tool calling, desarrollada por NVIDIA Labs. El port lo publica el usuario buckmazzta (repo `buckmazzta/Dory2.0-4B-NPU2`) e incluye tanto los pesos cuantizados en formato Q4NX como un motor C++20 MIT y un conversor `FLM_Q4NX_Converter`.

El modelo resuelve la ejecución local de un modelo híbrido de 4B sobre hardware NPU de AMD (Strix Point, Strix Halo, Krackan Point) sin necesidad de compilar bitstreams `.xclbin` propios, reutilizando el overlay `dflash2.xclbin` de FastFlowLM. La arquitectura Física comprende 52 capas (14 de entrada + 24 recurrentes compartidas + 14 de salida) con patrón híbrido M-M-M*-..., donde 'M' son bloques Gated DeltaProduct, '*' son bloques NoPE GQA full-attention y '-' son MLP ReLU². Soporta profundidad de bucle K ∈ {1,2,3,4} con compartición de KV cache (`last_loop`) y decodificación especulativa estructural sin pérdida (`LoopDraft`).

Es relevante ahora porque demuestra ejecución viable en NPU de consumo con 1,953 MiB de BO en dispositivo, 0,87–1,35 s de carga en frío y decodificación de 17,5–28,0 tok/s en código y tool calling, con paridad numérica codiciosa verificada frente a llama.cpp sobre el mismo peso Q4_K.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaProduct (recurrencia depthwise) + NoPE GQA full-attention + MLP ReLU², con profundidad elástica por bucle (K ∈ {1,2,3,4}) |
| Parámetros totales | 4B (según nombre del modelo; cifra exacta no disponible) |
| Parámetros activos | No es MoE; 52 capas físicas con 24 recurrentes compartidas (no disponible el desglose exacto por bloque) |
| Longitud de contexto | Hasta 128K (KV cache de 24 KiB/token; 768 MiB a 32K y 3,0 GiB a 128K según la model card) |
| Tipos de cuantización | Q4NX (Q4_K en bloques de 4736 bytes 32×256 para proyecciones pesadas; BF16 para embeddings, gates SSM y adaptadores de bucle; F32 para normas, conv1d causal y MLPs de condicionamiento) |
| Idiomas soportados | Inglés |
| Licencia | Pesos: OpenMDW-1.1; motor y conversor: MIT |
| Formato de pesos | Q4NX (`model.q4nx`, 3,2 GiB, 774 tensores); base en BF16 en el repo de NVIDIA |

## Arquitectura y entrenamiento

El modelo base Dory2.0-4B de NVIDIA Labs es un híbrido de atención y estado recurrente con profundidad elástica. Consta de 52 capas físicas: 14 de entrada, 24 recurrentes compartidas y 14 de salida, sobre el patrón `"M-M-M*-M-M-M*-..."`. Los bloques 'M' (Gated DeltaProduct, 23 físicos, 34 virtuales con K=2) emplean conv1d causal de 4 taps + SiLU con 11.264 canales, claves y consultas con normalización L2 (8 cabezas de clave difundidas 1:12 a 96 cabezas de valor), recurrencia Householder de 3 pasos con decaimiento `exp(softplus(α + dt_bias) · A)` en el paso 0 y decaimiento unitario en los pasos 1..2, gating de salida `SiLU(z)` y RMSNorm de 8 grupos (384d). Los bloques '*' (6 físicos, en las capas {5, 12, 19, 26, 33, 41}) son full-attention NoPE GQA con 24 cabezas Q, 8 cabezas KV, head_dim 128 y sin RoPE, con compartición de KV cache `last_loop` entre bucles. Los bloques '-' (23 físicos) son MLP ReLU² sin gating de 3072 → 12288 → 3072.

La condicionamiento de bucle se precalcula al cargar el modelo (embeddings sinusoidales de progreso y presupuesto, escalas/desplazamientos/gates afines de 3072d para K ∈ {1,2,3,4}, adaptadores de rango 256), sin coste por token. El despliegue en NPU usa un único buffer BO de 1,953 MiB con el 95,0% del tiempo en NPU y <5,0% en glue AVX-512 del Zen 5. La decodificación especulativa LoopDraft combina un drafter N-gram de sufijo de prompt/sesión (<10 µs, cero lecturas a NPU en miss) con snapshots de `conv_state`/`gdp_state` por token para verificar hasta 8 tokens en un único stream de K=2, garantizando paridad total con K=2. No se dispone de información en la búsqueda sobre el dataset de entrenamiento, número de tokens, composición ni uso de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento con modo de profundidad elástica (K ∈ {1,2,3,4}) que ajusta el cómputo al presupuesto.
- Soporte de tool calling / function calling (tag `tool-calling`).
- Razonamiento multi-paso implícito por la arquitectura recurrente de profundidad可变.
- Decodificación especulativa sin pérdida (`LoopDraft`) para acelerar código y tool calls estructurados.
- Caché de prefijo híbrida (`flm_state_api` v2) con 34 estados virtuales GDP+conv (29,9 MiB fijos) y 6 KV caches BF16 `last_loop` (24 KiB/token), con volcado a NVMe.
- Ejecución nativa en NPU AMD XDNA 2 (`aie2p`) mediante FastFlowLM.
- No dispone de capacidades de visión, audio ni multimodalidad según la información disponible.

## Casos de uso

- Agentes locales de tool calling en PC con NPU: el modelo puede ejecutar llamadas a funciones estructuradas con LoopDraft, que alcanza 17,5–28,0 tok/s en código y salidas estructuradas, adecuado para automatización de escritorio sin GPU discreta.
- Asistente de código integrado en IDE sobre portátil Ryzen AI: con 128K de contexto y KV de 24 KiB/token, mantiene conversaciones largas con múltiples ficheros abiertos y caché de prefijo persistente entre turnos.
- Chat conversacional offline en dispositivos Strix Point/Strix Halo/Krackan Point: la carga en frío de 0,87–1,35 s y el BO único de 1,953 MiB permiten arranque casi instantáneo en arranque de aplicación.
- Servidor de inferencia multi-modelo en NPU compartida: la API `flm_state_api` con `--kv-spill-dir` permite hot-swap de 26 ms entre Dory2.0-4B y otros modelos NPU como `bonsai:8b` o `nemotron3.5-bolt-dflash:e4b`, útil en escenarios de memoria unificada limitada.
- Razonamiento con presupuesto de cómputo ajustable: para consultas simples se usa K=1, y para problemas complejos de código o matemáticas se escala a K=2–4, aprovechando el condicionamiento de bucle precalculado sin overhead por token.
- Evaluación e investigación de arquitecturas híbridas recurrentes: el port incluye el motor C++20 MIT y el conversor Q4NX, lo que permite reproducir y auditar el comportamiento de Gated DeltaProduct y la compartición `last_loop` sobre silicio aie2p.

## Benchmarks y rendimiento

La model card reporta métricas de sistema medidas en AMD Ryzen AI 5 340 (Krackan 1, XDNA 2, Ubuntu 26.04.1, Linux 7.0, XRT 2.23.0, NPU FW 1.1.2.64, 8 columnas aie2p, 22 GB LPDDR5x UMA):

| Métrica | Valor |
|---|---|
| Carga en frío | 0,87–1,35 s (`mmap` zero-copy + BO NPU de 1,953 MiB) |
| Volcado NVMe (escritura) | 82 MiB (2 snapshots) en 26 ms |
| Volcado NVMe (lectura) | 30 MiB en 15 ms |
| Decodificación con LoopDraft | 17,5–28,0 tok/s en código y tool calls estructurados |
| Ejecución en NPU | 95,0% del tiempo; <5,0% host AVX-512 |
| Paridad codiciosa | Verificada token/char a token/char frente a llama.cpp (`ggml-org/llama.cpp#32766`, PURE-Q4_K.gguf, K=2, last_loop) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Silicio objetivo: NPU AMD Ryzen AI XDNA 2 (`aie2p`) en Strix Point, Strix Halo y Krackan Point, con 8 columnas aie2p.
- VRAM/RAM unificada: BO en dispositivo de 1,953 MiB; pesos en disco `model.q4nx` de 3,2 GiB; KV cache de 24 KiB/token (768 MiB a 32K, 3,0 GiB a 128K); estados fijos de 29,9 MiB.
- GPU recomendada: NPU XDNA 2; no requiere GPU discreta. El modelo base puede ejecutarse en GPU NVIDIA o AMD vía llama.cpp/Vulkan (referencia Radeon 840M iGPU Vulkan0 en la comparativa de la model card).
- Cabe en hardware de consumo: sí, en APUs Ryzen AI con 22 GB LPDDR5x UMA como en la medición reportada.
- Opciones de despliegue: FastFlowLM v1.0.17 con librería `libdory2_npu.so` y frontend `Dory2`; `llama.cpp` (build PR 32766) con GGUF PURE-Q4_K para comparación/ejecución en GPU; el repo incluye el conversor `FLM_Q4NX_Converter` para generar Q4NX.
- Latencia y throughput: prefill y decode para NPU en la model card (fila superior de la tabla truncada en la información proporcionada no queda completa); decodificación reportada de 17,5–28,0 tok/s con LoopDraft; carga en frío de 0,87–1,35 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory2.0-4B-NPU2 (este port) | 4B | Hasta 128K | Híbrido GDP + NoPE attention, NPU XDNA 2 | Pesos OpenMDW-1.1, motor MIT | Hugging Face, FastFlowLM |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4B | Hasta 128K | Base BF16 del mismo modelo | No disponible en la información | Hugging Face |
| `bonsai:8b` | No disponible | No disponible | Modelo NPU citado en FastFlowLM para hot-swap | No disponible | FastFlowLM |
| `nemotron3.5-bolt-dflash:e4b` | No disponible | No disponible | Modelo NPU citado en FastFlowLM | No disponible | FastFlowLM |

Otros modelos comparables del mismo tamaño (p. ej. Qwen2.5-3B/7B, Llama 3.2 3B) no figuran en la información proporcionada; los datos de rendimiento comparativo no están disponibles.

## Limitaciones y advertencias

- Solo soporta inglés; el rendimiento en castellano u otros idiomas no está documentado.
- No están publicados resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que no se puede evaluar su calidad frente a alternativas sin probarlo empíricamente.
- La licencia de pesos OpenMDW-1.1 y la del motor MIT deben revisarse para uso comercial; la model card enlaza a https://openmdw.ai/license/1-1/.
- El repo asume FastFlowLM v1.0.17 sin backend `dory2` oficial; requiere el motor y conversor incluidos en `flm-extension/` y reutiliza un `.xclbin` ajeno (`dflash2.xclbin`), lo que puede requerir cambios de versión de FastFlowLM.
- La paridad codiciosa se ha verificado contra una build no fusionada de llama.cpp (PR 32766); cambios en esa build pueden romper la comparación.
- El uso de K mayor que 2 altera la profundidad efectiva y el comportamiento; no se han publicado evaluaciones de calidad por profundidad.
- La decodificación LoopDraft depende del patrón del texto: en miss llega a <10 µs de coste, pero el throughput reportado (17,5–28,0 tok/s) se refiere a código y tool calls estructurados, no a texto libre.
- Riesgo de alucinación típico de modelos de 4B; no se han publicado evaluaciones de calibración ni de seguridad.
- El despliegue en NPU exige kernel XRT 2.23.0 y firmware NPU 1.1.2.64 en la configuración medida; versiones distintas no están garantizadas.

## Enlaces

- Hugging Face del port: https://huggingface.co/buckmazzta/Dory2.0-4B-NPU2
- Modelo base NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Runtime FastFlowLM (ROCm): https://github.com/ROCm/FastFlowLM
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Paper citado en tags: arxiv:2610.12582
- PR de llama.cpp de referencia: `ggml-org/llama.cpp#32766`
