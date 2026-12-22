# hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo Qwen4-35B-A3B de Qwen, modificada por el usuario hletrd para eliminar los mecanismos de rechazo (abliteration) y distribuida bajo licencia Apache 2.0. El modelo base es un transformer MoE (Mixture of Experts) de la familia Qwen4, con arquitectura hibrida de atencion lineal y atencion dispersa, orientado a inferencia eficiente en secuencias largas y a tareas agenticas de horizonte extendido.

La modificacion aplica una ortogonalizacion ortogonal en dos pasadas sobre las capas 10-39 (90 tensores), dejando intactos los embeddings, las capas 0-9, la tabla PLE y la torre de vision. Segun la model card, esto reduce la tasa de rechazo en HarmBench-200 del 97,5% al 1,5%, con un coste de degradacion muy bajo en benchmarks estandar (MMLU -0,40 pp, GSM8K -0,45 pp, ARC-Challenge -0,09 pp).

Es relevante ahora porque permite ejecutar un modelo MoE de 35B parametros totales en Apple Silicon con mlx-lm, con un peso de repositorio de 47,1 GB, y porque incluye un drafter MTP opcional de 8 bits (912,9 MB) para decodificacion especulativa en oMLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion lineal + atencion dispersa), con n-gram embeddings y tabla PLE |
| Parametros totales | 35B (segun nombre del modelo; no verificado) |
| Parametros activos | 3B (segun nombre del modelo; no verificado) |
| Longitud de contexto | 1.000.000 tokens (contexto nativo del modelo base Qwen4) |
| Tipos de cuantizacion | 6 bits MLX (esta version); el autor publica tambien 8-bit, 4-bit y 3-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), mas `model-mtp.safetensors` opcional de 912,9 MB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con una combinacion hibrida de atencion lineal y atencion dispersa, disenada para reducir la huella de cache KV y acelerar la inferencia en secuencias largas, lo que permite un contexto nativo de 1.000.000 de tokens. Incorpora ademas n-gram embeddings y una tabla PLE (probablemente positional/positional-length embedding) que mejora la calidad sin incrementar el coste computacional ni la memoria del acelerador. El modelo base esta post-entrenado y es compatible con Transformers, vLLM, SGLang y TokenSpeed.

La version Uncensored aplica una ortogonalizacion ortogonal que preserva la norma en dos pasadas sobre las capas 10-39 (90 tensores), sin tocar embeddings, capas 0-9, tabla PLE ni torre de vision. La model card reporta una divergencia KL media frente al base BF16 de 0,0641 en tres textos, y una tasa de rechazo en HarmBench-200 del 1,5% (3/200), con 0,0% en modo thinking. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y matematicas (GSM8K 89,54% strict en la version abliterada BF16).
- Generacion de codigo y tareas de instruccion (IFEval 78,74% prompt strict).
- Modo thinking (la model card menciona etiquetas think y reporta tasas de rechazo en modo thinking).
- Capacidades de vision: la model card menciona una torre de vision que la abliteracion no modifica, aunque no se detalla el alcance multimodal en esta ficha.
- Contexto largo nativo de hasta 1.000.000 de tokens, adecuado para tareas agenticas de horizonte extendido.
- Decodificacion especulativa mediante drafter MTP de 8 bits opcional en oMLX >= 0.8.6rc1.
- No se documenta explicitamente soporte de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Asistente local en Apple Silicon: ejecucion con mlx-lm en Macs con memoria unificada suficiente (el repo ocupa 47,1 GB), sin depender de la nube, para tareas de generacion de texto y chat.
- Analisis de documentos largos: el contexto nativo de 1.000.000 de tokens permite procesar libros, expedientes o bases de codigo completas en una sola pasada, con menor huella de cache KV gracias a la atencion lineal.
- Generacion de codigo en local: el modelo mantiene un IFEval de 78,74% prompt strict tras la abliteracion, por lo que es util para autocompletado y explicacion de codigo en entornos sin conexion.
- Investigacion sobre seguridad y alineacion: la reduccion de rechazo a 1,5% en HarmBench-200 lo convierte en una referencia para estudiar el efecto de la abliteracion sobre la utilidad y el sesgo.
- Prototipado de agentes de horizonte extendido: el contexto de 1M tokens y el drafter MTP permiten cadenas largas de razonamiento multi-paso con latencia reducida en oMLX.
- Evaluacion comparativa de cuantizaciones: el autor publica tablas de KL y top-1 para 8, 6, 4 y 3 bits, utiles para decidir el compromiso memoria/calidad en despliegues limitados.
- Despliegue en memoria restringida: la version 4-bit (35,3 GB) y la 3-bit (28,7 GB) permiten ejecutar el modelo en equipos con menos RAM, a costa de mayor divergencia KL (0,0915 y 0,1547 respectivamente).

## Benchmarks y rendimiento

Evaluacion de capacidad frente al base BF16 (lm-evaluation-harness, greedy, thinking off, max_len=8192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,45% | 82,05% | -0,40 pp |
| GSM8K (5-shot) | Strict / Flex | 89,99% / 90,67% | 89,54% / 90,52% | -0,45 / -0,15 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,53% | 72,44% | -0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 85,25% | 85,16% | -0,09 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,41% / 86,09% | 78,74% / 85,49% | -1,66 / -0,60 pp |

Calidad de cuantizacion MLX (KL medio y top-1 frente a logits BF16 de referencia, contexto 512):

| Cuantizacion | Tamano | KL medio | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| MLX 8-bit | 60,259 GB | 0,063476 | 0,066533 / 89,35% | 0,047174 / 92,00% | 0,076720 / 90,21% |
| MLX 6-bit | 47,086 GB | 0,067831 | 0,070374 / 89,02% | 0,048998 / 91,75% | 0,084122 / 89,88% |
| MLX 4-bit | 35,255 GB | 0,091522 | 0,090478 / 87,75% | 0,065661 / 91,04% | 0,118427 / 88,32% |
| MLX 3-bit | 28,669 GB | 0,154670 | 0,149274 / 85,04% | 0,107956 / 88,59% | 0,206780 / 84,85% |

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 47,1 GB en 6 bits; la model card recomienda activar `qwen4_ple_ssd_offload` si los pesos superan el 70% de la RAM disponible.
- GPU recomendadas: Apple Silicon con memoria unificada (formato MLX); no se documentan requisitos para GPU NVIDIA en esta version.
- Cabe en consumer GPU: si, en Macs con memoria unificada suficiente (orientativamente 64 GB o mas para 6 bits; 48 GB o mas para 4 bits).
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`) y oMLX >= 0.8.6rc1 (`omlx serve --model-dir ./models` con `mtp_enabled = true`). El modelo base es compatible con Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantizacion concreta es MLX.
- Latencia y throughput: no disponible; la model card remite a BENCHMARKS.md para comparativas MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-6bit (este) | 35B totales / 3B activos (no verificado) | 1.000.000 | Apache 2.0 | MLX safetensors | Abliterado, 47,1 GB, drafter MTP opcional |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos (no verificado) | 1.000.000 | Apache 2.0 | Transformers safetensors | Sin abliterar; MMLU 82,45%, GSM8K 89,99% |
| Qwen4-35B-A3B-Uncensored-MLX-8bit | 35B totales / 3B activos (no verificado) | 1.000.000 | Apache 2.0 | MLX safetensors | 60,3 GB, KL medio 0,0635 |
| Qwen4-35B-A3B-Uncensored-MLX-4bit | 35B totales / 3B activos (no verificado) | 1.000.000 | Apache 2.0 | MLX safetensors | 35,3 GB, KL medio 0,0915 |

## Limitaciones y advertencias

- La abliteracion elimina los mecanismos de rechazo (HarmBench-200: 1,5%), lo que implica que el modelo puede generar contenido danino o inapropiado sin filtros; no es apto para despliegues publicos sin moderacion adicional.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la divergencia KL frente al base (0,0641 en tres textos) sugiere cambios de distribucion que pueden afectar a la fidelidad.
- La evaluacion de capacidad se realizo sobre checkpoints BF16 abliterados, no sobre la cuantizacion MLX 6-bit; el rendimiento real en 6 bits puede diferir.
- El contexto nativo de 1.000.000 tokens no esta verificado en esta cuantizacion concreta; las evaluaciones de KL se hicieron a contexto 512.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterado en produccion.
- No se documentan idiomas soportados ni soporte explicito de tool calling en la informacion disponible.
- El recuento de parametros (35B/3B) proviene del nombre del modelo y no ha sido verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version 8-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Version 4-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Version 3-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- BENCHMARKS.md: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit/blob/main/accuracy-by-size.csv
