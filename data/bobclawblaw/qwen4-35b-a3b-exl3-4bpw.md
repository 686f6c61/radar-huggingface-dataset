# BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw

## Resumen

Qwen4-35B-A3B-EXL3-4bpw es una cuantización híbrida EXL3 de 4 bits (codebook `mul1`, 4.00 bpw) del modelo oficial Qwen/Qwen4-35B-A3B, publicada por el usuario BobClawblaw. El modelo base es un transformer MoE de Qwen con arquitectura híbrida que combina Gated DeltaNet, atención QSA, hyper-connections y un cabezal de predicción multi-token (MTP) embebido, además de una torre de visión de 27 capas para tareas image-text-to-text. El checkpoint reduce el peso en disco de 105,87 GiB (BF16) a 41,91 GiB manteniendo el backbone, la visión y el MTP en BF16/F32 sin pérdida, cuantizando solo los expertos enrutados (30.720 matrices) a EXL3 4 bpw y la tabla PLE N-Gram a FP8 E4M3.

Su relevancia radica en que permite servir el modelo con contexto completo de 262.144 tokens en BF16 KV en hardware de consumo: Apple Silicon con Metal 4 NAX (64 GB o más de memoria unificada) y una NVIDIA RTX 5090 (32 GB, `sm_120`). Incluye recetas verificadas para ambas plataformas en el runtime TensorFold, con soporte de visión, salidas estructuradas, tool calling y decodificación especulativa (MTP integrado y DFlash2 externo). La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (Gated DeltaNet + atención QSA + hyper-connections + MTP embebido + torre de visión de 27 capas) |
| Parametros totales | 35B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | A3B (aproximadamente 3B activos, según nombre del modelo base; no verificado) |
| Longitud de contexto | 262.144 tokens (KV en BF16) |
| Tipos de cuantizacion | EXL3 4.00 bpw (`mul1` codebook) en expertos enrutados; BF16/F32 sin pérdida en backbone, visión y MTP; FP8 E4M3 en tabla PLE N-Gram |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model-00001..00003-of-00003.safetensors`, `backbone-bf16.safetensors`, `ple-fp8-01..05.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE de 40 capas con 256 expertos por capa y 3 matrices por experto (30.720 matrices enrutadas en total). El backbone incorpora Gated DeltaNet, atención QSA, hyper-connections, normas, embeddings, `lm_head`, expertos compartidos, una torre de visión de 27 capas (333 tensores) y un módulo MTP embebido (31 tensores). El checkpoint cuantizado mantiene el backbone, la visión y el MTP en BF16/F32 con bits idénticos al original (7,7 GiB), y solo los expertos enrutados se cuantizan a EXL3 4.00 bpw (15,2 GiB). La tabla PLE N-Gram (128 shards) se almacena en FP8 E4M3 (19,4 GiB), mapeada en RAM del host sin ocupar VRAM.

La calibración se realizó con 250 secuencias de 2048 tokens mediante Hessian, logrando una similitud coseno media por capa frente a BF16 de 0,999834, un SQNR medio de 50,35 dB y un error relativo de Frobenius medio del 1,22 %. El autor publica además un checkpoint v2 con calibración Empirical Bayes shrunk-Hessian, Sponge Healing BF16 en capas L24-L39 y PLE BF16 verbatim, que reduce la KL retenida un 11,2 % frente a BF16 con la misma huella de pesos en GPU (19,47 GiB). No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (thinking mode) desactivable, evaluado con una puerta lógica de 10 preguntas.
- Procesamiento image-text-to-text mediante torre de visión de 27 capas integrada, activable con el flag `--vision`.
- Salidas estructuradas y tool calling / function calling.
- Decodificación especulativa mediante MTP integrado sin pérdida y DFlash2 externo.
- Contexto largo de hasta 262.144 tokens en BF16 KV.
- Capacidades multilingües: no disponible.
- Soporte de agentes y razonamiento multi-paso: no se detalla explícitamente en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 262.144 tokens, manteniendo el historial completo sin truncado en entornos de soporte con documentación extensa.
- Generación de código en producción: el soporte de tool calling y salidas estructuradas permite integrarlo en pipelines de CI/CD para generar parches, revisar diffs o invocar herramientas del repositorio.
- Análisis de documentos e imágenes: la torre de visión integrada permite procesar capturas, diagramas o documentos escaneados junto con texto en un único pipeline image-text-to-text.
- Asistentes de razonamiento con modo thinking: útil en tareas de lógica, matemáticas o planificación donde conviene activar el modo de pensamiento y desactivarlo en consultas rápidas.
- Despliegue local en estaciones de trabajo Apple Silicon: con 64 GB o más de memoria unificada, el modelo cabe en un Mac con Metal 4 NAX y sirve contexto completo, adecuado para entornos de desarrollo sin GPU dedicada.
- Inferencia en GPU de consumo: en una RTX 5090 de 32 GB el checkpoint ocupa 23,15-23,27 GiB de pesos en GPU, permitiendo servir el modelo con visión y decodificación especulativa en una sola tarjeta.
- Generación aumentada por recuperación (RAG) con contexto extenso: la ventana de 262.144 tokens permite inyectar muchos fragmentos recuperados sin reordenación agresiva.
- Evaluación e investigación de cuantización: el checkpoint publica métricas detalladas de KL, perplejidad y fidelidad por capa, útil para estudiar el impacto de EXL3 4 bpw frente a BF16.

## Benchmarks y rendimiento

| Metrica | BF16 original | EXL3 4bpw + FP8 PLE | Delta |
|---|---:|---:|---:|
| Perplejidad WikiText-2 (100 x 2048 = 204.800 tokens) | 7,4817 | 7,4741 | -0,0076 (-0,10 %) |
| Ground-Truth en Top-1 | 56,50 % | 56,52 % | +0,02 pp |
| Ground-Truth en Top-5 | 79,50 % | 79,50 % | 0,00 pp |
| Coincidencia exacta Top-1 greedy | - | 92,18 % | - |
| KL media `KL(EXL3 || BF16)` | - | 0,0393 (mediana 0,0128, p90 0,0849) | - |
| KL media `KL(BF16 || EXL3)` | - | 0,0393 | - |

| Confianza del token BF16 | Proporción de tokens | KL media | KL mediana |
|---|---:|---:|---:|
| [0,95, 1,00] | 25,9 % | 0,00385 | 0,00028 |
| [0,75, 0,95) | 15,2 % | 0,03054 | 0,00826 |
| [0,50, 0,75) | 19,2 % | 0,04906 | 0,01729 |
| [0,25, 0,50) | 25,9 % | 0,05836 | 0,02606 |
| [0,00, 0,25) | 13,8 % | 0,06609 | 0,03501 |

Fidelidad de calibración por capa (40 capas, 30.720 matrices de expertos): similitud coseno media 0,999834 (rango 0,000035-0,000305 de error), SQNR medio 50,35 dB (rango 42,25-75,60 dB), error relativo de Frobenius medio 1,22 % (0,0044-0,0297) y `proxy_err` medio por experto 0,00245.

Rendimiento verificado en Apple M5 Ultra con Metal 4 NAX, `--vision` y DFlash2 (contexto 65.536): puerta lógica de 10 preguntas superada 10/10 (100,0 %). El prefill Metal 4 NAX con filas de 2048 alcanza 6.601 tok/s en estado estacionario, 7,17 veces más rápido que con 16 filas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Peso en disco del repositorio: 45,1 GB (41,91 GiB de pesos).
- Huella de pesos en GPU: 23,15-23,27 GiB.
- VRAM adicional: la tabla PLE FP8 (19,4 GiB) se mapea en RAM del host y no ocupa VRAM.
- Apple Silicon: requiere 64 GB o más de memoria unificada con Metal 4 NAX (macOS arm64). Verificado en Apple M5 Ultra.
- NVIDIA: RTX 5090 de 32 GB (`sm_120`) con CUDA, sirviendo contexto completo de 262.144 tokens en BF16 KV.
- No cabe en GPUs de consumo con menos de 24 GB de VRAM.
- Opciones de despliegue: runtime TensorFold (ramas `feat/qwen4-metal4-unified` para Metal y `qwen4-35b-5090-exl3` para CUDA). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 6.601 tok/s en estado estacionario en Apple M5 Ultra con filas de 2048; no se publican cifras de decodificación ni de latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-4bpw (este) | 35B MoE (A3B, no verificado) | 262.144 | EXL3 4 bpw + FP8 PLE | Apache 2.0 | Hugging Face, 109 descargas |
| Qwen4-35B-A3B-EXL3-4bpw-v2 | 35B MoE (A3B, no verificado) | 262.144 | EXL3 4 bpw con PLE BF16 verbatim | Apache 2.0 | Hugging Face (checkpoint hermano) |
| Qwen4-35B-A3B-EXL3-8bpw | 35B MoE (A3B, no verificado) | 262.144 | EXL3 8 bpw | Apache 2.0 | Hugging Face (checkpoint hermano) |
| Qwen/Qwen4-35B-A3B (BF16) | 35B MoE (A3B, no verificado) | 262.144 | BF16 (105,87 GiB) | Apache 2.0 | Hugging Face (modelo base) |

No se dispone de datos de benchmarks comparativos frente a modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros (35B totales, 3B activos) proviene del nombre del modelo y no está verificado; no debe inferirse VRAM ni tamaño de pesos a partir de él.
- La cuantización EXL3 4 bpw introduce divergencia frente a BF16: KL media de 0,0393 y coincidencia greedy Top-1 del 92,18 %, con mayor error en tokens de baja confianza (KL media 0,06609 en el rango [0,00, 0,25)).
- Los idiomas soportados no están documentados en la información disponible.
- El checkpoint v1 usa PLE en FP8 E4M3 con `weight_scale=0,00512695`; el autor recomienda v2 para Apple Silicon por su menor KL retenida.
- El despliegue verificado depende del runtime TensorFold y de ramas específicas del repositorio; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Requiere hardware específico (Apple Silicon con 64 GB o más, o RTX 5090 de 32 GB); no es desplegable en GPUs de consumo con menos de 24 GB de VRAM.
- Riesgo de alucinación y sesgos del modelo base: no disponible en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen/Qwen4-35B-A3B no se detallan en la información disponible.

## Enlaces

- Hugging Face (checkpoint v1): https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint v2: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw-v2
- Checkpoint 8 bpw: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-8bpw
- Receta Apple Silicon Metal: https://github.com/BobClawblaw/qwen4-35b-a3b-exl3-metal
- Receta NVIDIA RTX 5090 CUDA: https://github.com/BobClawblaw/qwen4-35b-a3b-exl3-5090
- Ejecución v2 Metal (20261208-083844-logic): https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-a3b-exl3-m5/20261208-083844-logic/
- Ejecución v1 Metal (20261207-150929-logic): https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-a3b-exl3-m5/20261207-150929-logic/
- Ledger de resultados: https://github.com/BobClawblaw/recipe-harness/blob/main/stats/qwen4-35b-a3b-exl3-m5.md
- Telemetría RTX 5090: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-a3b-exl3-5090/
- TensorFold rama Metal 4 NAX: https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-metal4-unified
- TensorFold rama CUDA: https://github.com/BobClawblaw/TensorFold/tree/qwen4-35b-5090-exl3
