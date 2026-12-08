# BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw-v2

## Resumen

Qwen4-35B-A3B-EXL3-4bpw-v2 es una cuantizacion de 4 bits del modelo multimodal Qwen4-35B-A3B (arquitectura MoE con 32.742.714.003 parametros totales), publicada por el usuario BobClawblaw. El checkpoint emplea el formato EXL3 con codebook `mul1` a 4.00 bits por peso y esta optimizado especificamente para su ejecucion nativa en TensorFold sobre Apple Silicon con Metal 4 NAX, apuntando a equipos con 64 GB o mas de memoria unificada.

El modelo resuelve el problema de servir un MoE multimodal de gran tamano en hardware de consumo Apple reduciendo el peso en GPU de los expertos enrutados a 15,16 GiB (frente a los aproximadamente 60 GiB en BF16) mediante cuantizacion EXL3 con calibracion de Hessian reducido por Empirical Bayes. Mantiene en BF16 verbatim el backbone, la torre de vision de 27 capas, los routers y el modulo MTP, y conserva la tabla PLE N-Gram completa en BF16 mapeada desde RAM del host, con 0 GiB de VRAM adicional.

La relevancia de esta version radica en sus mejoras de calidad frente a la v1: reduce la KL media frente al BF16 original un 11,2 por ciento en cuatro benchmarks retenidos, con un tamano en GPU identico de 19,47 GiB, e incorpora soporte de decodificacion especulativa (DFlash2 y MTP integrado), salidas estructuradas, tool calling y vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrido con atencion Gated DeltaNet y QSA, hyper-connections y torre de vision de 27 capas; incluye modulo MTP |
| Parametros totales | 32.742.714.003 |
| Parametros activos | no disponible (modelo MoE con 256 expertos por capa y 40 capas) |
| Longitud de contexto | hasta 1.048.576 tokens de contexto KV en BF16 (segun model card, en TensorFold sobre Metal 4 NAX) |
| Tipos de cuantizacion | EXL3 4.00 bpw codebook `mul1` para expertos enrutados; BF16/F32 para backbone, vision, routers, lm_head y MTP; PLE en BF16 verbatim |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3 + BF16/F32), tokenizer tiktoken y chat template jinja incluidos |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE hibrido que combina atencion Gated DeltaNet con QSA, hyper-connections y una torre de vision de 27 capas, ademas de un modulo MTP (multi-token prediction) para decodificacion especulativa. La distribucion de expertos es de 40 capas por 256 expertos por 3 matrices (30.720 matrices enrutadas en total). Esta version cuantizada no reentrena el modelo base: aplica cuantizacion post-entrenamiento EXL3 a 4.00 bpw sobre los expertos enrutados y conserva el resto en BF16.

El proceso de cuantizacion de la v2 incluye tres innovaciones tecnicas: (1) calibracion de Hessian reducido por Empirical Bayes con shrinkage de traza (`lam_mean=0.70`, `lam_eye=0.20` sobre `H_down`; `lam_gu_eye=0.10` sobre `H_gu`), que eleva la SQNR de `down_proj` en +1,74 dB y la de `gate_up_proj` en +0,29 dB; (2) Sponge Healing en capas tardias (`L24..L39`) que ajusta solo 324,32 millones de parametros BF16 del backbone contra la distribucion Top-64 del profesor BF16 con ancla L2 proximal de 2e-2, manteniendo congeladas las capas `L00..L23`, los routers y `lm_head`; y (3) PLE N-Gram en BF16 verbatim mapeado desde RAM del host, junto con el modulo MTP completo en BF16 embebido. No se dispone de informacion sobre el dataset de entrenamiento original del modelo base ni sobre etapas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1.048.576 tokens en BF16.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante la torre de vision de 27 capas en BF16.
- Salidas estructuradas y tool calling / function calling.
- Decodificacion especulativa mediante DFlash2 y MTP integrado en BF16.
- Capacidades de codigo y matematicas (evaluado en los benchmarks `code_1024` y `gsm8k_1024`).
- Soporte multilingue: no disponible (los idiomas no estan declarados en la model card).
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Asistente multimodal local en Apple Silicon: el modelo puede procesar imagenes y texto de forma nativa en un Mac con 64 GB o mas de memoria unificada, gracias a que los pesos en GPU ocupan 19,47 GiB y la tabla PLE se mapea desde RAM.
- Analisis de documentos largos con vision: con contexto de hasta 1.048.576 tokens puede ingerir contratos, informes o expedientes completos junto con sus imagenes escaneadas y responder preguntas sobre ellos.
- Generacion de codigo asistida con tool calling: la combinacion de salidas estructuradas y decodificacion especulativa permite integrarlo en pipelines de desarrollo que invocan herramientas externas (compiladores, linters, APIs) con baja latencia.
- Agentes multi-paso: el soporte de function calling y el contexto largo lo hacen adecuado para flujos de agente que acumulan historial de herramientas y observaciones sin truncar.
- Despliegue en estaciones de trabajo sin GPU dedicada: al ejecutarse sobre Metal 4 NAX en macOS arm64, permite servir un MoE de 35B en un portatil o mini de Apple sin depender de NVIDIA.
- Prototipado e investigacion de tecnicas de cuantizacion: los checkpoints hermanos (v1, 8bpw) y los informes de evaluacion publicados permiten comparar el impacto de distintas estrategias de cuantizacion sobre la calidad.

## Benchmarks y rendimiento

Resultados de calidad medidos por el autor sobre Metal con KL FP64 de vocabulario completo (248.320 clases) en cuatro benchmarks retenidos (6.144 tokens totales, sin solapamiento de 16-gramas con los corpus de calibracion):

| Checkpoint | Pesos GPU | Tamano en disco | AvgKL | AvgTop1 | dPPL vs BF16 |
|---|---:|---:|---:|---:|---:|
| EXL3 4bpw v2 healed + BF16 PLE (este repo) | 19,47 GiB | 61,03 GiB | 0,02933 | 95,04% | -0,0589 |
| EXL3 4bpw v2 shrunk + BF16 PLE (pre-heal) | 19,47 GiB | 61,03 GiB | 0,02956 | 95,07% | -0,0149 |
| EXL3 4bpw v1 + BF16 PLE | 19,47 GiB | 60,5 GiB | 0,03133 | 95,25% | +0,0184 |
| EXL3 4bpw v1 + FP8 PLE | 19,47 GiB | 41,91 GiB | 0,03302 | 94,67% | +0,0037 |
| EXL3 8bpw + FP8 PLE | 34,47 GiB | 56,95 GiB | 0,01772 | 96,13% | +0,0078 |

Desglose por benchmark del checkpoint v2 healed (AvgKL): `multi_2048` 0,04579; `wiki_2048` 0,03879; `code_1024` 0,01909; `gsm8k_1024` 0,01367. Frente a la v1, la v2 reduce la KL media un 11,2 por ciento, la KL de WikiText-2 un 18,4 por ciento y la KL de GSM8K un 22,5 por ciento, superando en este ultimo al checkpoint de 8bpw (0,01367 frente a 0,01566). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K en formato exact-match) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: 64 GB o mas en Apple Silicon (macOS arm64) segun la model card; el peso en GPU es de 19,47 GiB y la tabla PLE (38,15 GiB) se mapea desde RAM del host.
- GPU compatibles: exclusivamente Apple Silicon con Metal 4 NAX (probado en Apple M5 Ultra); no hay soporte documentado para CUDA.
- GPU de consumo: no aplica en el sentido tradicional; el modelo esta pensado para Macs con memoria unificada de 64 GB o superior.
- Despliegue: TensorFold en la rama `feat/qwen4-metal4-unified`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card referencia mediciones con `recipe-harness logic` a 65.536 tokens de contexto con vision y DFlash2, pero los valores numericos no estan incluidos en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pesos GPU | AvgKL | Licencia |
|---|---|---:|---:|---:|---|
| Qwen4-35B-A3B-EXL3-4bpw-v2 (este) | 32,74B | 1.048.576 | 19,47 GiB | 0,02933 | apache-2.0 |
| Qwen4-35B-A3B-EXL3-8bpw | 32,74B | no disponible | 34,47 GiB | 0,01772 | apache-2.0 |
| Qwen4-35B-A3B-EXL3-4bpw (v1) | 32,74B | no disponible | 19,47 GiB | 0,03302 | apache-2.0 |

No se dispone de informacion sobre otros modelos comparables de la misma categoria fuera de los checkpoints hermanos del mismo autor.

## Limitaciones y advertencias

- La cuantizacion a 4 bpw introduce perdida de calidad frente al BF16 original; el AvgKL de 0,02933 y el AvgTop1 del 95,04 por ciento implican que aproximadamente un 5 por ciento de las predicciones top-1 difieren del modelo de referencia.
- El checkpoint esta disenado y probado exclusivamente para TensorFold sobre Apple Silicon con Metal 4 NAX; no hay garantias de funcionamiento en otros runtimes ni en GPUs NVIDIA.
- La decodificacion especulativa DFlash2 y el MTP integrado pueden alterar la distribucion de salida si no se configuran correctamente; el autor preserva los routers y `lm_head` en BF16 precisamente para evitar flip de routers, pero no se documentan pruebas fuera de ese entorno.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de veracidad en la informacion disponible.
- No se declaran los idiomas soportados, por lo que el rendimiento multilingue es incierto.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de las dependencias (TensorFold, tokenizer tiktoken).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un particular: no hay validacion independiente de los resultados reportados.
- El modelo se publico con fecha futura (2026-12-08) en los metadatos, lo que sugiere que los datos pueden ser preliminares o sinteticos.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint hermano v1: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw
- Checkpoint hermano 8bpw: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-8bpw
- Receta Metal: https://github.com/BobClawblaw/qwen4-35b-a3b-exl3-metal
- TensorFold (rama Metal 4): https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-metal4-unified
- Informe de ejecucion: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-a3b-exl3-m5/20261208-083844-logic/
- Logic gate de 10 preguntas: https://bobclawblaw.github.io/recipe-harness/logic/qwen4-35b-a3b-exl3-m5/
- Ledger de estadisticas: https://github.com/BobClawblaw/recipe-harness/blob/main/stats/qwen4-35b-a3b-exl3-m5.md
