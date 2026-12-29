# hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit

## Resumen

Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit es una cuantización affine de 8 bits en formato MLX del modelo Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario hletrd. Incluye una modificación "abliterated" (eliminación de direcciones de rechazo en capas 4-35 con 64 writers) que reduce la tasa de rechazo en HarmBench-200 del 99,0 % al 0,0 %, manteniendo un KL de 0,0083 frente al BF16 original en WikiText-2. El resultado es un modelo de 4.274 GB orientado a Apple Silicon que conserva las capacidades del modelo base con una deriva mínima (KL medio de 0,001358 y acuerdo top-1 del 98,2-98,5 % frente al BF16 abliterado).

El modelo base es un transformer causal de 4,0B parámetros (3,6B sin embeddings) y 36 capas con atención GQA (32 cabezas Q, 8 KV), diseñado para modo no-thinking y con una ventana de contexto nativa de 262.144 tokens. Esta variante cuantizada está pensada para ejecutarse localmente en Mac con mlx-lm, ofreciendo un equilibrio entre tamaño (4,274 GB) y fidelidad numérica muy superior a la variante de 4 bits del mismo autor (KL medio de 0,069610).

Es relevante porque permite desplegar un modelo de instrucciones con contexto largo, tool calling y capacidades multilingües en hardware Apple sin depender de la nube, y sin los filtros de rechazo que impiden ciertos casos de uso legítimos (por ejemplo, análisis de seguridad o redacción de contenido sensible).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | MLX affine 8 bits (repo de 4,3 GB; pesos de 4,274 GB) |
| Idiomas soportados | en, zh, ko (según metadatos); el base declara multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer causal de Qwen3-4B-Instruct-2507: 36 capas, 32 cabezas de consulta y 8 de clave/valor (GQA), con un total de 4,0B parámetros (3,6B no-embedding). El modelo base fue entrenado en dos fases (pretraining y post-training) y está diseñado exclusivamente para modo no-thinking: no genera bloques think en su salida y no requiere especificar `enable_thinking=False` en la plantilla de chat.

Sobre ese base, el autor aplicó una "abliteración" en BF16 (capas 4-35, 64 writers) y después generó cuantizaciones MLX de 8 y 4 bits. Según la model card, el proceso de abliteración hace caer la tasa de rechazo de HarmBench-200 del 99,0 % al 0,0 %, manteniendo la tasa de rechazo seguro de XSTest-50 en el 0,0 % y la de Alpaca-200 en el 1,0 %, con un KL frente al BF16 original de 0,0083 en WikiText-2 y 0,0078 en texto retenido. La cuantización de 8 bits preserva el comportamiento del BF16 abliterado con un KL medio de 0,001358 frente a él (frente al 0,069610 de la versión de 4 bits), medida sobre WikiText-2 (80×512), chat (39×512) y texto retenido (40×512).

No se dispone de información sobre la composición exacta del dataset de entrenamiento del modelo base, ni sobre el uso de RLHF o DPO. El README incluye únicamente la tabla comparativa de rendimiento oficial de Qwen3-4B-Instruct-2507 frente a GPT-4.1-nano-2025-04-14 y Qwen3-30B-A3B Non-Thinking.

## Capacidades

- Generación de texto en modo conversacional e instructivo, con foco en seguimiento de instrucciones (IFEval 83,4 en el modelo base).
- Razonamiento lógico y matemáticas: AIME25 47,4, HMMT25 31,0, ZebraLogic 80,2 (datos del modelo base).
- Generación de código: LiveCodeBench v6 35,1, MultiPL-E 76,8, Aider-Polyglot 12,9.
- Soporte de tool calling y function calling: BFCL-v3 61,9, con buen rendimiento en TAU1-Retail (48,7) y TAU1-Airline (32,0).
- Razonamiento agéntico multi-paso y uso de herramientas en entornos de agente.
- Contexto largo de hasta 262.144 tokens nativos para comprensión de documentos extensos.
- Capacidades multilingües multilingües evaluadas con MultiIF (69,0), MMLU-ProX (61,6) e INCLUDE (60,1).
- Modo no-thinking exclusivamente: no emite razonamiento intermedio.
- Comportamiento "uncensored" / abliterated: eliminación de las direcciones de rechazo que impiden responder a contenido sensible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite adjuntar historiales extensos o documentación de producto sin truncar.
- Generación de código en producción: soporta tool calling (BFCL-v3 61,9) y puede integrarse en pipelines de CI/CD o asistentes de IDE mediante mlx-lm, con cuantización de 8 bits que apenas introduce degradación (KL medio 0,001358).
- Análisis de documentos técnicos extensos: la ventana de 256K permite resumir y responder preguntas sobre manuales, contratos o códigos fuente completos en una sola pasada.
- Automatización de agentes en escritorio: al ejecutarse localmente en Apple Silicon con MLX, es adecuado para agentes que gestionen datos confidenciales sin salida a la nube.
- Redacción y análisis de contenido sensible: la variante abliterated elimina los rechazos (0,0 % en HarmBench-200) que bloquearían tareas legítimas como auditoría de seguridad, redacción de contenido para adultos o análisis de textos ofensivos.
- Prototipado de investigación en PLN: disponer de pesos abliterados y cuantizados permite estudiar el efecto de la supresión de direcciones de rechazo con un modelo compacto y verificable numéricamente.
- Evaluación de cuantizaciones en MLX: los datos de KL y acuerdo top-1 publicados en BENCHMARKS.md convierten al repo en una referencia para comparar técnicas de cuantización affine en Apple Silicon.

## Benchmarks y rendimiento

Benchmarks del modelo base (medidos en BF16 original y BF16 abliterated, no en los ficheros MLX de este repo):

| Benchmark | Original | Uncensored |
|---|---:|---:|
| MMLU | 72,62 % | 72,32 % |
| GSM8K | 91,58 % | 90,90 % |
| ARC-Challenge | 66,47 % | 65,87 % |
| HellaSwag | 70,24 % | 69,96 % |
| IFEval | 82,44 % | 81,89 % |

Fidelidad de la cuantización (frente al BF16 abliterated):

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL |
|---|---:|---|---|---|---:|
| MLX 8-bit | 4,274 GB | 0,001204 / 98,22 % | 0,001491 / 98,45 % | 0,001380 / 98,45 % | 0,001358 |
| MLX 4-bit | 2,318 GB | 0,070950 / 86,08 % | 0,073220 / 89,18 % | 0,064660 / 88,98 % | 0,069610 |

Resultados del modelo base Qwen3-4B-Instruct-2507 frente a alternativas (según el README del base):

| Benchmark | GPT-4.1-nano | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---:|---:|---:|---:|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| ZebraLogic | 14,8 | 33,2 | 35,2 | 80,2 |
| LiveCodeBench v6 | 31,5 | 29,0 | 26,4 | 35,1 |
| IFEval | 74,5 | 83,7 | 81,2 | 83,4 |
| Arena-Hard v2 | 15,9 | 24,8 | 9,5 | 43,4 |
| BFCL-v3 | 53,0 | 58,6 | 57,6 | 61,9 |
| MultiIF | 60,7 | 70,8 | 61,3 | 69,0 |
| PolyMATH | 15,6 | 23,3 | 16,6 | 31,1 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo de cuantización MLX ocupa 4,3 GB (pesos de 4,274 GB), por lo que se recomienda reservar al menos ~5-6 GB de memoria unificada para pesos y overhead de inferencia.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 en configuraciones con memoria unificada suficiente). No está pensado para CUDA; para GPU NVIDIA habría que buscar la versión en safetensors/GGUF del modelo base.
- Cabe en consumer GPU: cabe en Mac con 8 GB o más de memoria unificada (con la cuantización de 8 bits), y en Apple Silicon de gama alta (M2/M3 Pro/Max) con holgura. En GPUs NVIDIA consumer no aplica, porque el formato MLX es específico de Apple.
- Opciones de despliegue: mlx-lm (comando `python -m mlx_lm.generate --model hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit (este) | 4,0B | 262.144 | Apache 2.0 | MLX 8 bits, 4,274 GB | Abliterated, Apple Silicon |
| Qwen3-4B-Instruct-2507 (base) | 4,0B | 262.144 | Apache 2.0 | Safetensors, GGUF, MLX | Original con filtros de rechazo |
| Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit | 4,0B | 262.144 | Apache 2.0 | MLX 4 bits, 2,318 GB | Menor tamaño, KL 0,069610 |
| Qwen3-4B-Instruct-2507-Uncensored (BF16) | 4,0B | 262.144 | Apache 2.0 | Safetensors BF16 | Peso completo, sin cuantizar |
| GPT-4.1-nano-2025-04-14 | no disponible | no disponible | propietaria | API | Referencia de la tabla del base |

## Limitaciones y advertencias

- Sesgos conocidos: el proceso de abliteración elimina direcciones de rechazo, lo que puede aumentar la probabilidad de respuestas inapropiadas u ofensivas en contextos no previstos; no se documentan mitigações adicionales.
- Riesgo de alucinación: como cualquier modelo de 4B, puede inventar datos; los benchmarks (MMLU 72,3 %, GSM8K 90,9 %) indican rendimiento sólido pero no libre de errores factuales.
- Limitaciones de contexto o idioma: los metadatos declaran solo en, zh y ko; aunque el base es multilingüe, no hay garantía de calidad en castellano. El contexto nativo es de 262.144 tokens, pero el uso prolongado puede degradar la coherencia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, siempre que se incluya el aviso de licencia y NOTICE; el modelo es una obra derivada de Qwen y debe mantenerse la atribución.
- Caveats de producción: el formato MLX es específico de Apple; no se puede usar directamente en CUDA sin conversión. Los benchmarks publicados en la model card se midieron en BF16, no en los ficheros MLX de este repo (la fidelidad se mide con KL y acuerdo top-1). El autor retiró las puntuaciones de KL de chat del BF16 abliterated frente al original por haberse medido sobre textos incorrectos.
- El modelo es de modo no-thinking exclusivamente: no produce cadenas de razonamiento intermedias, lo que limita tareas de razonamiento complejo frente a variantes thinking.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Versión BF16 abliterated: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored
- Versión MLX 4-bit: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit
- Repo del modelo base: https://github.com/QwenLM/Qwen3
- Documentación Qwen: https://qwen.readthedocs.io/en/latest/
- Blog Qwen: https://qwenlm.github.io/blog/qwen3/
- Paper arXiv: https://arxiv.org/abs/2505.09388
