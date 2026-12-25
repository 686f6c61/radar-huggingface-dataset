# hletrd/Qwen3-4B-Instruct-2507-Uncensored-GGUF

## Resumen

Qwen3-4B-Instruct-2507-Uncensored-GGUF es una versión cuantizada en formato GGUF del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, a la que el usuario hletrd ha aplicado una ablación de pesos (abliteration) para eliminar los mecanismos de rechazo y publicada con licencia Apache 2.0. El modelo base es un transformer causal de 4.022 millones de parámetros con 36 capas, atención GQA (32 cabezas Q, 8 KV) y una ventana de contexto nativa de 262 144 tokens, optimizado para modo no-thinking.

La relevancia de esta variante radica en que combina un modelo compacto de 4B —ejecutable en GPU de consumo— con una abliteración medida y documentada: los pesos BF16 modificados (capas 4-35, 64 escritores) reducen la tasa de rechazo en HarmBench-200 del 99,0 % al 0,0 % con un coste medio de KL de 0,0117 frente al BF16 original. El repositorio publica además un imatrix propio (7,78 MB) y métricas de precisión para 8 cuantizaciones distintas.

El modelo resuelve el problema de desplegar localmente un asistente conversacional sin filtros de contenido manteniendo las capacidades del Qwen3-4B-Instruct-2507 base (razonamiento, código, matemáticas, tool calling), y lo hace en formatos que van desde 1,513 GB (IQ2_M) hasta 4,280 GB (Q8_0) para llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con GQA (32 cabezas Q / 8 KV), 36 capas, modo no-thinking |
| Parámetros totales | 4 022 468 096 (4,0B; 3,6B no-embedding) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262 144 tokens nativos (256K) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, Q2_K, IQ2_M |
| Idiomas soportados | en, zh, ko (metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 en el repo hermano hletrd/Qwen3-4B-Instruct-2507-Uncensored |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer causal de 36 capas con atención por grupos de consulta (GQA) de 32 cabezas de consulta y 8 de clave/valor, 4,0B parámetros totales (3,6B sin embeddings) y una ventana nativa de 262 144 tokens. Pertenece a la iteración 2507 del modo no-thinking de Qwen3: no genera bloques entre etiquetas think y no requiere el parámetro `enable_thinking=False`. El entrenamiento incluye preentrenamiento y postentrenamiento, con mejoras declaradas en seguimiento de instrucciones, razonamiento lógico, matemáticas, ciencia, código, uso de herramientas y conocimiento multilingüe de cola larga.

Esta variante añade una abliteración en BF16 aplicada sobre las capas 4-35 con 64 escritores de dirección, según el autor. El proceso cifra el efecto en HarmBench-200 (rechazo del 99,0 % al 0,0 %), XSTest-50 (0,0 %) y Alpaca-200 (1,0 % de rechazo seguro), con una divergencia KL media de 0,0117 entre tres textos frente al BF16 upstream. La cuantización GGUF se genera con un imatrix específico (`Qwen3-4B-Instruct-2507-Uncensored.imatrix`, 7,78 MB), y el autor publica la tabla de degradación por tamaño con `llama-perplexity` sobre WikiText-2, chat y texto reservado, apoyada en el repo hermano de pesos BF16.

## Capacidades

- Generación de texto y conversación multi-turno en modo instruct, sin bloques de razonamiento entre etiquetas think.
- Razonamiento lógico, matemáticas (benchmarks AIME25 y HMMT25 del modelo base), conocimiento (MMLU-Redux, GPQA, SuperGPQA) y comprensión de texto largo hasta 262 144 tokens.
- Generación y reparación de código en múltiples lenguajes (LiveCodeBench v6, MultiPL-E, Aider-Polyglot de la evaluación base).
- Soporte de tool calling / function calling —el modelo base declara mejoras en "tool usage"—, aunque la model card de esta cuantización no documenta un formato específico.
- Seguimiento de instrucciones según IFEval (83,4 en el base; 83,92 % en la medición del autor para la versión uncensored).
- Capacidades multilingües centradas en inglés, chino y coreano según los metadatos del Hub.
- Abliteración: eliminación medida de los rechazos en conjuntos de prueba de seguridad (HarmBench, XSTest, Alpaca).

## Casos de uso

- Asistente local en GPU de consumo: un Q4_K_M (2,497 GB) corre en una RTX 3060/4070 o en Apple Silicon con Metal, permitiendo un chatbot privado sin conexión con 262K de contexto.
- Investigación sobre alineamiento y abliteración: el modelo ofrece resistencia cero a rechazos y KL documentado (0,0117), lo que sirve para estudiar la supresión de direcciones de rechazo sin rediseñar el entrenamiento.
- Análisis de documentos largos: los 262 144 tokens nativos permiten resumir informes, contratos o repositorios completos en una sola ventana sin segmentación ni RAG.
- Generación de código en pipelines offline: el modelo base rinde en LiveCodeBench v6 (35,1) y MultiPL-E (76,8), y el GGUF Q6_K (3,306 GB) es ejecutable con `llama-cli` o `llama-server` en entornos CI sin acceso a la red.
- Chat multilingüe (en/zh/ko): útil para prototipos de atención al cliente en coreano o chino con un único modelo cuantizado en Q5_K_M (2,949 GB).
- Evaluación de seguridad de modelos: la ausencia de rechazos facilita pruebas de jailbreak o red-teaming sin sesgo de filtro, con métricas de KL/top-1 para cuantificar cuánto cambia cada cuantización (por ejemplo, Q3_K_M cae a 87,28 % de top-1 en WikiText-2 frente a 98,28 % de Q8_0).
- Prototipado de agentes que requieren tool calling en un solo nodo con 8 GB de VRAM: Q4_K_M deja ~2,5 GB para el contexto KV-cache y cumple requisitos de RAM accesible.

## Benchmarks y rendimiento

Evaluación de capacidades del modelo abliterado en BF16 (decuantizado desde MLX 8-bit) frente al Qwen3-4B-Instruct-2507 original, greedy decoding y `max_length=8192`:

| Tarea | Métrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 72,55 % | 72,34 % | -0,21 pp |
| GSM8K (5-shot) | Strict / Flex | 77,79 % / 80,52 % | 76,12 % / 79,61 % | -1,67 / -0,91 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 66,89 % | 66,13 % | -0,77 pp |
| HellaSwag (10-shot) | Acc (norm) | 70,24 % | 69,95 % | -0,30 pp |
| IFEval (0-shot) | Prompt / Inst strict | 82,81 % / 88,37 % | 83,92 % / 88,97 % | +1,11 / +0,60 pp |

Degradación por cuantización frente al BF16 abliterado (KL y top-1 medio; 7/7 respuestas correctas salvo indicación):

| Quant | Tamaño | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Resp. |
|---|---:|---|---|---|---:|
| Q8_0 | 4,280 GB | 0,001275 / 98,28 % | 0,001090 / 98,75 % | 0,001251 / 98,54 % | 7/7 |
| Q6_K | 3,306 GB | 0,004865 / 96,47 % | 0,004302 / 97,22 % | 0,004212 / 97,39 % | 7/7 |
| Q5_K_M | 2,949 GB | 0,008372 / 95,41 % | 0,009251 / 96,18 % | 0,007891 / 96,16 % | 7/7 |
| Q4_K_M | 2,497 GB | 0,025318 / 92,96 % | 0,031692 / 93,60 % | 0,027799 / 92,91 % | 7/7 |
| Q4_K_S | 2,454 GB | 0,028064 / 92,44 % | 0,034371 / 93,41 % | 0,030438 / 92,57 % | 7/7 |
| Q3_K_M | 2,076 GB | 0,085186 / 87,28 % | 0,098817 / 89,07 % | 0,104645 / 86,55 % | 6/7 |
| Q2_K | 1,669 GB | 0,288937 / 77,55 % | 0,314414 / 80,88 % | 0,350691 / 76,01 % | 6/7 |
| IQ2_M | 1,513 GB | 0,369336 / 73,92 % | 0,355935 / 78,90 % | 0,411019 / 72,68 % | 5/7 |

La model card advierte que las cuantizaciones por debajo de 4,5 bpw están pensadas para equipos con memoria limitada.

Benchmarks del Qwen3-4B-Instruct-2507 base (selección de la model card upstream):

| Tarea | Qwen3-4B-Instruct-2507 | Qwen3-4B Non-Thinking | GPT-4.1-nano |
|---|---:|---:|---:|
| MMLU-Pro | 69,6 | 58,0 | 62,8 |
| MMLU-Redux | 84,2 | 77,3 | 80,2 |
| GPQA | 62,0 | 41,7 | 50,3 |
| SuperGPQA | 42,8 | 32,0 | 32,2 |
| AIME25 | 47,4 | 19,1 | 22,7 |
| HMMT25 | 31,0 | 12,1 | 9,7 |
| ZebraLogic | 80,2 | 35,2 | 14,8 |
| LiveBench 20241125 | 63,0 | 48,4 | 41,5 |
| LiveCodeBench v6 (25.02-25.05) | 35,1 | 26,4 | 31,5 |
| MultiPL-E | 76,8 | 66,6 | 76,3 |
| Aider-Polyglot | 12,9 | 13,8 | 9,8 |
| IFEval | 83,4 | 81,2 | 74,5 |

## Requisitos de hardware

- Tamaño de fichero por cuantización entre 1,513 GB (IQ2_M) y 4,280 GB (Q8_0); con overhead de contexto KV, sumar ~0,5-1,5 GB adicionales según longitud.
- Q4_K_M (2,497 GB) o Q5_K_M (2,949 GB) caben en GPUs de consumo de 6-8 GB (RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070 12 GB) y en Apple Silicon de 16 GB.
- Q8_0 (4,280 GB) requiere 6-8 GB de VRAM/SRAM para una ventana corta; con 8192 de contexto funciona sobrado en RTX 3070/3080/4090.
- El modelo base (BF16, ~8 GB) entra en una RTX 4090 24 GB o en un A100/H100 si se quiere contexto completo de 262K tokens; la versión GGUF permite ventanas largas con offload mixto en `llama.cpp`.
- Opciones de despliegue: llama.cpp (`llama-cli -hf hletrd/Qwen3-4B-Instruct-2507-Uncensored-GGUF:Q4_K_M --jinja -c 8192 -ngl 99`), `llama-server`; el repo hermano BF16 permite vLLM; también es compatible con Ollama, LM Studio y cualquier runtime que consuma GGUF. La model card no documenta latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Qwen3-4B-Instruct-2507-Uncensored-GGUF (este) | 4,0B | 262 144 | Apache 2.0 | GGUF + BF16 en HF | Abliterado, sin rechazos; KL 0,0117 |
| Qwen/Qwen3-4B-Instruct-2507 | 4,0B | 262 144 | Apache 2.0 | HF, vLLM, Ollama | Modelo base, alineado con filtros |
| Qwen3-4B (Non-Thinking) | 4,0B | 32 768 | Apache 2.0 | HF | Predecesor; peor en AIME25 (19,1 vs 47,4) |
| GPT-4.1-nano-2025-04-14 | No disponible | No disponible | API comercial | API | MMLU-Pro 62,8 vs 69,6; no ejecutable local |

Nota: el benchmark comparativo de la model card upstream solo incluye Qwen3-4B-Instruct-2507, Qwen3-4B Non-Thinking, Qwen3-30B-A3B y GPT-4.1-nano; no se aportan datos de otros modelos abliterados.

## Limitaciones y advertencias

- La abliteración suprime deliberadamente los rechazos: la model card reporta 0,0 % en HarmBench-200 y 0,0 % en XSTest-50. El modelo no debería usarse en producción orientada al público sin filtros de salida o moderación externa.
- Riesgo de alucinación habitual en un modelo de 4B, agravado por las cuantizaciones bajas: IQ2_M baja a 5/7 respuestas correctas y KL 0,369 frente al BF16.
- Las cuantizaciones por debajo de 4,5 bpw (Q3_K_M, Q2_K, IQ2_M) degradan el top-1 hasta 73,92 % en WikiText-2; se recomienda al menos Q4_K_M para tareas de razonamiento o código.
- Idiomas oficiales del Hub: en, zh, ko. El rendimiento en castellano no está documentado y no se recomienda en producción multilingüe en español sin evaluación propia.
- El modelo base no genera bloques de reflexión (no usa etiquetas think); aplicaciones que esperen un modo thinking deben usar otro checkpoint.
- Licencia Apache 2.0 heredada: permite uso comercial con atribución, pero el autor recomienda conservar LICENSE y NOTICE; la modificación (abliteration) no está avalada por Alibaba Qwen.
- Aider-Polyglot del modelo base (12,9) está por debajo del Qwen3-30B-A3B (24,4), por lo que tareas de edición autónoma de repositorios pueden ser menos fiables que con modelos mayores.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-GGUF
- Pesos BF16 abliterados: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Imatrix y benchmark files: BENCHMARKS.md, accuracy-by-size.csv (dentro del repo)
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repo GitHub: https://github.com/QwenLM/Qwen3
- Documentación: https://qwen.readthedocs.io/en/latest/
- Paper referenciado en tags: https://arxiv.org/abs/2505.09388
