# jdendres93/SphereLUT-Qwen3

## Resumen

SphereLUT-Qwen3 es un conjunto de checkpoints pre-cuantizados en formato `.slm` v1 para el runtime SphereLUT v2.2.0, un motor de inferencia C++20 sin dependencias que ejecuta modelos Qwen3 densos con decodificacion por tabla de busqueda (LUT) sobre reticulos algebraicos Kerdock K(4). Lo desarrolla Jordan D. Endres (jdendres93) y deriva del modelo base `Qwen/Qwen3-14B` (y de `Qwen/Qwen3-0.6B` como draft para decodificacion especulativa), ambos bajo licencia Apache-2.0.

El problema que resuelve es el coste de memoria y la latencia de la cuantizacion tradicional: en lugar de descomprimir pesos en tiempo de ejecucion, SphereLUT decodifica directamente indices LUT con operaciones sin multiplicacion, manteniendo `embed_tokens` en host (0 GiB de VRAM) y `lm_head` en GPU en BF16. El checkpoint principal de 14B ocupa 6,84 GiB en disco y requiere 6,26 GiB de VRAM activa con KV de 4K (7,30 GiB junto al draft de 0,6B), con una tasa de bits por dimension (bpd) de 2,5625.

Es relevante porque reporta paridad exacta 128/128 en decodificacion greedy frente a PyTorch FP32, un 91,2 % en GSM8K y hasta 231,6 tok/s en tareas de tool calling sobre una RTX 4070 Ti SUPER, superando a `llama.cpp` con cuantizaciones Q2_K e IQ2_XS en velocidad con calidad comparable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3 (base `Qwen/Qwen3-14B`), ejecutado con runtime LUT nativo de reticulo Kerdock K(4) |
| Parametros totales | 14B (modelo base); checkpoint draft de 0,6B incluido |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explicita; los benchmarks usan KV de 4K y `max_tokens=4096` en MATH-500 |
| Tipos de cuantizacion | `5x K(4)` QAT (2,5625 bpd) para 14B; `8x K(4)` PTQ (4,0625 bpd) para 0,6B; formato `.slm` v1 con cabecera SHA-256 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.slm` v1 (binario propietario del runtime SphereLUT); runtime en C++20 con backend CUDA `sm_89` y AVX-512 Zen 5 |

## Arquitectura y entrenamiento

El modelo base es el transformer denso Qwen3-14B de Alibaba, sobre el que se aplica cuantizacion por reticulo Kerdock K(4) con tablas de busqueda algebraicas sin multiplicacion. El checkpoint de 14B se genero mediante QAT (quantization-aware training) con `5x K(4)` a 2,5625 bpd; el de 0,6B se obtuvo por PTQ puro con `8x K(4)` a 4,0625 bpd. Los codebooks algebraicos K(4) estan congelados con 0,0 de deriva y 0,0 de paridad en la capa 0. El runtime integra RMSNorm por cabeza fusionada con RoPE, soporte para `q_dim != H`, embeddings atados, indices MIPS `OptLR32 1.0b` para `lm_head` y decodificacion especulativa con draft de 0,6B (`--draft-k 2 --draft-head-mode mips10`).

El proyecto incluye 32 teoremas auditados en Lean 4.36.0 (mas 7 controles negativos) y un preprint tecnico. El autor reporta un ablacion controlada en la que el PTQ puro de 0,6B supero a la destilacion hibrida off-policy en todas las suites contra el objetivo QAT de 14B (KG0 resweep: 145,83 vs 142,81 tok/s; GSM8K-6: 80,3 % vs 78,1 %; MATH-500-6: 72,4 % vs 72,2 %), atribuido a que Qwen3-0.6B ya fue destilado on-policy por el fabricante. No se detallan el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con etiquetas think nativas y campo `reasoning_content` compatible con OpenAI.
- Tool calling y function calling con soporte de `tools`, `tool_choice` y `parallel_tool_calls` en formato OpenAI.
- Decodificacion restringida por esquema JSON (`json-schema`, constrained decoding) y salida estructurada.
- Razonamiento matematico multi-paso (GSM8K, MATH-500) con CRANE Jump-Forward para saltos de razonamiento.
- Decodificacion especulativa con draft de 0,6B y cache de prefijos opcional sin VRAM (`--prefix-cache`).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se declaran capacidades de vision, audio ni agentes autonomos mas alla del tool calling.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling y salida JSON validada, y la cache de prefijos reduce el TTFT un 28,95x en turnos repetidos (10.789,4 ms a 372,7 ms con 2.771 tokens reutilizados).
- Generacion de codigo y llamadas a herramientas en produccion: con 231,6 tok/s en tareas de tools sobre una RTX 4070 Ti SUPER y 100 % de esquema correcto en Tools, es adecuado para pipelines que necesitan respuestas estructuradas de baja latencia.
- Razonamiento matematico asistido: alcanza 91,2 % en GSM8K y 75,0 % en MATH-500 con CRANE Jump-Forward a 3072 tokens de pensamiento, util para tutoria o verificacion de calculos.
- Despliegue en hardware de consumo: con 6,26 GiB de VRAM activa cabe en GPUs de 8-12 GB, permitiendo servir un modelo de 14B en estaciones de trabajo sin GPUs de datacenter.
- Evaluacion de instrucciones y agentes: 81,89 % en IFEval y 100 % en JSON-50 lo hacen apto para validar cumplimiento de instrucciones en entornos de investigacion.
- Investigacion en cuantizacion: los checkpoints con SHA-256 verificable y paridad greedy 128/128 frente a FP32 sirven como referencia reproducible para estudiar cuantizacion por reticulo.
- Servidores de inferencia de bajo consumo: el runtime C++20 sin dependencias y el backend AVX-512 permiten ejecutar en CPU Zen 5 con fallback escalar portable.

## Benchmarks y rendimiento

Resultados reportados por el autor en RTX 4070 Ti SUPER, `T = 0`, KV FP16, con `enable_thinking=false` en GSM8K/IFEval/Tools/JSON-50 y `true` en CRANE-64 y MATH-500:

| Motor | GSM8K (1.319) | IFEval (541) | Tools Sch / Exact (64) | JSON-50 | CRANE-64 | MATH-500 (500) | B=1 Tools / JSON+CRANE / Chat (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 Qwen3-14B (ref.) | 94,84 % | 84,84 % | 92,2 % / 92,2 % | 100,0 % | 23,4 % -> 43,8 % | 71,0 % (no trunc. 96,0 %) | 2,9 / 2,3 / 2,9 |
| SphereLUT v2.2 (5x K(4) + 0,6B) | 91,21 % | 81,89 % | 100,0 % / 93,75 % | 100,0 % | 1,6 % -> 78,1 % | 53,0 % (no trunc. 96,7 %) / 3072-JF 75,00 % | 231,6 / 149,9 / 123,5 |
| llama.cpp IQ2_XS (4,37 GiB) | 89,84 % | 79,85 % | 92,2 % / 90,6 % | 100,0 % | 3,1 % -> 76,6 % | 56,40 % (no trunc. 97,3 %) | 106,7 / 105,8 / 108,1 |
| llama.cpp Q2_K (5,36 GiB) | 92,65 % | 83,55 % | 92,2 % / 92,2 % | 100,0 % | 9,4 % -> 39,1 % | 59,80 % (no trunc. 96,4 %) | 94,9 / 93,2 / 94,9 |
| llama.cpp Q4_K_M (8,38 GiB) | 94,62 % | 84,47 % | 92,2 % / 92,2 % | 100,0 % | 21,9 % -> 34,4 % | 63,60 % (no trunc. 97,2 %) | 66,5 / 65,8 / 66,7 |

El autor reporta 0 discrepancias greedy en los 96 prompts y p-valor 0,0002 en el bootstrap emparejado; los speedups frente a `llama.cpp` son de 2,68x-4,30x en Tools, 1,58x-2,81x en JSON+CRANE y 1,14x-1,85x en Chat libre. En MATH-500, SphereLUT con `max_think_tokens=3072` y CRANE Jump-Forward alcanza 375/500 (75,00 %) con invariancia bit-exacta 5/5 en items no excedidos. El checkpoint de 0,6B reporta 28/28 en Cayley, alfa = 73,1 % en KG0 y 100 % en tools. Estos datos provienen exclusivamente de la model card y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM activa del checkpoint 14B: 6,26 GiB con KV de 4K; 7,30 GiB incluyendo el draft de 0,6B. Pesos en GPU: 5,39 GiB; `embed_tokens` en host (0 GiB GPU); `lm_head` BF16 en GPU (1,45 GiB).
- Disco: 6,84 GiB para el `.slm` de 14B y 0,81 GiB para el de 0,6B (7,65 GiB total).
- GPU objetivo: NVIDIA `sm_89` (RTX 4070 Ti SUPER es la plataforma de referencia). Cabe en GPUs consumer de 8 GB o mas.
- CPU: Zen 5 AVX-512 con fallback escalar C++20 portable.
- Despliegue: runtime propietario SphereLUT v2.2.0 (C++20, sin Python ni dependencias). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI; el formato `.slm` v1 es exclusivo de este runtime.
- Throughput medido a B=1 en RTX 4070 Ti SUPER: 231,6 tok/s en Tools, 149,9 tok/s en JSON+CRANE, 123,5 tok/s en chat libre; TTFT de 372,7 ms con cache de prefijos.

## Comparativa con modelos similares

| Modelo / formato | Parametros | Contexto | Calidad (GSM8K / IFEval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SphereLUT-Qwen3 14B (`.slm`) | 14B | no disponible (KV 4K en tests) | 91,21 % / 81,89 % | Apache-2.0 | Hugging Face, runtime C++20 |
| Qwen3-14B BF16 | 14B | no disponible | 94,84 % / 84,84 % | Apache-2.0 | Hugging Face, vLLM/llama.cpp |
| Qwen3-14B GGUF Q2_K | 14B | no disponible | 92,65 % / 83,55 % | Apache-2.0 | Hugging Face, llama.cpp |
| Qwen3-14B GGUF Q4_K_M | 14B | no disponible | 94,62 % / 84,47 % | Apache-2.0 | Hugging Face, llama.cpp |
| SphereLUT-Qwen3 0,6B (`.slm`) | 0,6B | no disponible | no disponible (100 % tools) | Apache-2.0 | Hugging Face, runtime C++20 |

Frente a las cuantizaciones GGUF de `llama.cpp`, SphereLUT ocupa menos VRAM que Q4_K_M (6,26 vs 8,38 GiB) con velocidad entre 1,14x y 4,30x mayor, a costa de una pequena perdida de calidad en GSM8K e IFEval y de requerir un runtime propio.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; no hay evaluacion multilingue.
- La calidad en GSM8K e IFEval es inferior a BF16 y a Q4_K_M (91,21 % vs 94,62 % en GSM8K), y en MATH-500 el resultado sin CRANE es notablemente menor (53,0 % vs 71,0 % de BF16), aunque el autor atribuye parte de la diferencia a truncamiento.
- El formato `.slm` v1 y el runtime SphereLUT son propietarios y no compatibles con vLLM, llama.cpp, Ollama o TGI; esto limita la portabilidad y el ecosistema de herramientas.
- El backend CUDA esta restringido a `sm_89`; otras arquitecturas NVIDIA requieren recompilacion o no estan soportadas segun la informacion disponible.
- Los resultados de benchmarks son autoinformados por un unico autor, con 0 descargas y 0 likes en el momento de la ficha; no hay replicacion independiente.
- Riesgo de alucinacion inherente a un modelo de 14B cuantizado a 2,5625 bpd; no se reportan evaluaciones de seguridad ni de sesgos.
- La fecha de creacion del repositorio (2026-12-20) y el estado experimental del runtime aconsejan validacion propia antes de uso en produccion.
- Licencia Apache-2.0 permite uso comercial, pero las dependencias y el runtime tienen licencia dual MIT OR Apache-2.0, a verificar por separado.

## Enlaces

- Hugging Face: https://huggingface.co/jdendres93/SphereLUT-Qwen3
- Repositorio del runtime: https://github.com/inSeas0n/SphereLUT
- Preprint tecnico: https://jordanendres.com/papers/spherelut.pdf
- DOI Zenodo: https://doi.org/10.5281/zenodo.25168960
- Checkpoints Qwen2.5 Instruct: https://huggingface.co/jdendres93/SphereLUT-Qwen2.5-Instruct
- Checkpoints Qwen2.5: https://huggingface.co/jdendres93/SphereLUT-Qwen2.5
- Explorador interactivo: https://jordanendres.com/spherelut
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- ORCID del autor: https://orcid.org/0009-0007-1081-324X
