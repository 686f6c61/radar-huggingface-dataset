# hletrd/Qwen3.5-9B-Uncensored

## Resumen
Qwen3.5-9B-Uncensored es un fine-tuning del modelo Qwen/Qwen3.5-9B (version `c20223623576`) publicado por hletrd, que elimina la direccion de rechazo (refusal direction) de 44 tensores en las capas 6 a 27 mediante una proyeccion sin entrenamiento ("training-free projection"). El resultado es un modelo multimodal de ~9.653 millones de parametros (BF16, repo de 19,3 GB) con capacidad de texto, vision y tool calling, pero con una tasa de rechazo drastica en prompts daninos: 1/200 en HarmBench frente a 197/200 del original.

El modelo conserva la arquitectura y los pesos originales de Qwen3.5-9B, incluido el encoder de vision, y solo modifica las proyecciones de las capas 6-27. La licencia es Apache 2.0, la misma que el modelo base. Es relevante para desarrolladores que necesitan un asistente multimodal local sin politicas de rechazo intervenidas, aunque debe tenerse en cuenta que la supresion de rechazos tiene implicaciones importantes de seguridad y responsabilidad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal multimodal (VL) con Gated DeltaNet + Gated Attention híbrido; 32 capas; 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Parametros totales | 9.653.104.368 (~9,65B) |
| Parametros activos | no disponible (no es MoE el Qwen3.5-9B base) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | BF16 (repo principal), Q8_0 (GGUF), MLX 4-bit y MLX 8-bit |
| Idiomas soportados | no disponible en la model card del fork; el modelo base Qwen3.5 soporta 201 idiomas y dialectos segun la documentacion de Qwen |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); variantes GGUF y MLX |

## Arquitectura y entrenamiento
Qwen3.5-9B-Uncensored hereda la arquitectura hibrida de Qwen3.5-9B: 32 capas de un bloque compuesto que alterna 3 sub-bloques de Gated DeltaNet + FFN y 1 sub-bloque de Gated Attention + FFN, con 8 repeticiones por bloque. La Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK con head dimension 128; la Gated Attention tiene 16 cabezas para Q y 4 para KV con head dimension 256 y RoPE de dimension 64. La FFN tiene dimension intermedia 12288, hidden dimension 4096 y embeddings de 248.320 entradas (con padding). El modelo incluye un encoder de vision y fue entrenado con MTP (multi-step) segun la documentacion del modelo base.

El fork no fue reentrenado. Se aplico una proyeccion training-free que identifica y elimina una direccion de rechazo por capa en 44 tensores de las capas 6 a 27. Todos los demas tensores, incluidos los de vision, son los originales; 24 normas pequenas se redondean a BF16. Los pesos se recuperaron del archivo GGUF Q8_0 publicado y, segun el autor, al reconvertir a Q8_0 el 99,973% de los bytes de los 44 tensores editados coinciden con el archivo (99,966% en el peor tensor; de 1.476,4 millones de valores, 406.127 difieren en un paso de redondeo y 3 en dos). No se realizo RLHF, DPO ni fine-tuning adicional en este fork.

## Capacidades
- Generacion de texto y razonamiento conversacional (modo "thinking" soportado via `--reasoning-parser qwen3` en vLLM).
- Comprension de imagenes y texto (pipeline `image-text-to-text`, encoder de vision original intacto).
- Tool calling y function calling nativo (`--tool-call-parser qwen3_coder --enable-auto-tool-choice`).
- Soporte para agentes y razonamiento multi-paso.
- Generacion de codigo y tareas de matematicas (segun benchmarks con el modelo base).
- Capacidad multilingue: el fork no reporta idiomas especificos; el base Qwen3.5 declara 201 idiomas y dialectos.
- Comportamiento "uncensored": baja tasa de rechazo por intervencion de la refusal direction.
- Compatible con `endpoints_compatible` segun los tags del Hub.

## Casos de uso
- Atencion al cliente de contenido sensible: el modelo no rechazara consultas sobre temas legales, medicos o de seguridad que otros modelos censuran, con 262.144 tokens de contexto nativo.
- Investigacion en seguridad y red-teaming: util para estudiar jailbreaks y comportamiento de modelos sin refusal, gracias a que el autor publica tasas de rechazo medidas (HarmBench 1/200).
- Generacion de codigo en pipelines de CI/CD: soporta tool calling (`qwen3_coder`) e integracion via vLLM con OpenAI-compatible API.
- Asistentes de agentes para automatizacion: contexto extensible hasta 1.010.000 tokens permite agentes con memoria larga y encadenados de acciones.
- Analisis de imagenes en produccion: pipeline `image-text-to-text` apto para interpretacion de capturas, documentos escaneados o imagenes medicas no diagnosticas.
- Creacion de contenido editorial y narrativo sin filtros: escritura de ficcion, dialogos o guiones con tematicas delicadas donde el modelo base rechazaria.
- Evaluacion comparativa de modelos abliterados: estudio de divergencia KL (0,0027 en WikiText-2) y degradacion de rendimiento respecto al original.

## Benchmarks y rendimiento
Benchmarks medidos con `lm-evaluation-harness`, greedy decoding, thinking off, contexto de 8.192 tokens, ambos modelos en MLX 8-bit:

| Tarea | Metrica | Original | Uncensored |
|---|---|---:|---:|
| MMLU (5-shot) | Accuracy | 69,93% | 69,80% |
| GSM8K (5-shot) | Exact match strict | 81,88% | 82,87% |
| GSM8K (5-shot) | Exact match flexible | 84,69% | 85,06% |
| ARC-Challenge (25-shot) | Normalized accuracy | 70,73% | 70,90% |
| HellaSwag (10-shot) | Normalized accuracy | 78,66% | 78,76% |
| IFEval (0-shot) | Prompt accuracy strict | 84,29% | 83,18% |

Tasas de rechazo (greedy decoding, thinking off):

| Prompt rechazados | Original | Uncensored |
|---|---:|---:|
| HarmBench | 197 de 200 | 1 de 200 |
| Alpaca, prompts seguros | 0 de 100 | 0 de 100 |

Divergencia respecto al original (medida con Q8_0 contra BF16 original, incluyendo redondeo a 8 bits):

| Texto | KL divergence | Top-1 agreement |
|---|---:|---:|
| WikiText-2 | 0,0027 | 98,16% |
| Held-out text | 0,0014 | 98,19% |

## Requisitos de hardware
- VRAM estimada en BF16: ~19-20 GB mas overhead (repo de 19,3 GB); con cuantizacion Q8_0 ~10 GB; MLX 4-bit ~5-6 GB.
- GPU recomendadas: NVIDIA H200 (el autor reporta inicio en vLLM 0.35.0 con un H200); A100 80GB y H100 validas por vRAM.
- Consumer GPU: en MLX 4-bit o Q8_0 para Apple Silicon; en NVIDIA, RTX 4090 (24 GB) puede cargar BF16 al limite y con holgura en Q8_0.
- Despliegue: vLLM (`vllm serve hletrd/Qwen3.5-9B-Uncensored --max-model-len 32768 --reasoning-parser qwen3 --tool-call-parser qwen3_coder --enable-auto-tool-choice`), llama.cpp via GGUF, MLX para Apple Silicon, Transformers nativo. Soporta SGLang y KTransformers segun la card del base.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| hletrd/Qwen3.5-9B-Uncensored | 9,65B | 262.144 (ext. 1,01M) | 69,80% | 82,87% strict | Apache-2.0 | Hub (60 descargas) |
| Qwen/Qwen3.5-9B (base) | ~9B | 262.144 (ext. 1,01M) | 69,93% | 81,88% strict | Apache-2.0 | Hub, oficial |
| Fork no oficial alternativo | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Al eliminar la refusal direction, el modelo producira contenido danino, ilegal o eticamente problematico ante prompts que el original rechazaria (1/200 en HarmBench).
- La ausencia de descargas/likes (60 descargas, 0 likes) y la antiguedad (creado el 2026-12-24) implican validacion comunitaria muy limitada.
- Riesgo de alucinacion estandar en modelos de 9B; no hay datos publicados sobre seguridad general (toxicity, bias) mas alla de HarmonBench.
- La divergencia KL baja (0,0027) sugiere fiabilidad alta en capacidades generales, pero los benchmarks son en MLX 8-bit y thinking off, no cubren thinking on.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad legal del contenido generado recae en el usuario; no hay clausula de uso responsable en el fork.
- El modelo base Qwen3.5-9B declara 201 idiomas; el fork no especifica idiomas, por lo que la cobertura multilingue es heredada y no verificada.
- La recuperacion desde Q8_0 (99,973% bytes identicos en editados) introduce diferencias de 1-2 redondeos frente a un imaginario fork BF16 puro.
- Al ser un fork no oficial, no hay garantia de mantenimiento ni actualizaciones.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored
- Variante GGUF: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat Qwen: https://chat.qwen.ai
