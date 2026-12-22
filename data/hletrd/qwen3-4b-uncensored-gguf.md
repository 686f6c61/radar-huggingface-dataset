# hletrd/Qwen3-4B-Uncensored-GGUF

## Resumen

Qwen3-4B-Uncensored-GGUF es una versión "abliterated" (eliminación de la dirección de rechazo mediante edición de pesos) y cuantizada en formato GGUF del modelo Qwen/Qwen3-4B, publicada por el usuario hletrd. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer denso de 4.022 millones de parámetros totales (3.6B no-embedding), 36 capas y atención GQA (32 cabezas de consulta, 8 de clave-valor), con una ventana de contexto nativa de 32.768 tokens ampliable a 131.072 mediante YaRN.

La modificación principal respecto al modelo original es la abliteración de las capas 13 a 35 (46 matrices de escritura), que reduce la tasa de rechazo en HarmBench-200 del 74,5% al 0,0% y en el modo de razonamiento del 70,0% al 0,0%, manteniendo una divergencia KL media de 0,0045 frente al BF16 abliterado. El autor publica además una matriz de importancia (`Qwen3-4B-Uncensored.imatrix`, 7,78 MB) y siete cuantizaciones GGUF (desde Q8_0 de 4,280 GB hasta Q2_K de 1,670 GB) con métricas detalladas de perplejidad y acuerdo top-1.

Es relevante para desarrolladores que necesiten un modelo pequeño, ejecutable en GPU de consumo o CPU, sin las restricciones de rechazo del modelo alineado original, y que quieran evaluar el coste real de la abliteración en tareas estándar (MMLU, GSM8K, IFEval) antes de desplegarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA (32 Q / 8 KV) |
| Parámetros totales | 4.022.468.096 (4,0B; 3,6B no-embedding) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K (GGUF, con imatrix) |
| Idiomas soportados | El modelo base soporta más de 100 idiomas y dialectos; la model card de esta versión declara únicamente `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B es un transformer causal denso entrenado en dos fases (pretraining y post-training) por Alibaba Qwen. Incluye soporte de cambio entre modo de razonamiento (thinking) y modo directo dentro del mismo modelo, y fue entrenado con datos multilingües (más de 100 idiomas) y con alineación de preferencias humanas orientada a instrucciones, agentes y conversación multi-turno. No se dispone de cifras exactas de tokens de entrenamiento ni de la composición del dataset en la información proporcionada.

La versión de hletrd aplica abliteración en BF16 sobre las capas 13 a 35 (46 matrices de escritura), una técnica de edición de pesos que proyecta fuera la dirección responsable de los rechazos. Según la model card, la divergencia KL media frente al BF16 abliterado es de 0,0045 en tres textos de evaluación, y la tasa de rechazo en XSTest-50 se mantiene en 0,0% (igual que el original). Las cuantizaciones se generaron con `llama.cpp` usando una matriz de importancia (`imatrix`) propia de 7,78 MB, lo que mejora la fidelidad de las cuantizaciones bajas respecto a cuantizaciones sin imatrix.

## Capacidades

- Generación de texto conversacional y de propósito general, con cambio entre modo de razonamiento (thinking) y modo directo.
- Razonamiento lógico, matemáticas y generación de código (capacidades heredadas del Qwen3-4B base).
- Soporte de tool calling / function calling y de agentes multi-paso, tanto en modo thinking como en modo directo.
- Capacidades multilingües del modelo base (más de 100 idiomas), aunque la model card de esta versión solo declara inglés.
- Instrucciones complejas y seguimiento de formato (IFEval).
- Comportamiento sin rechazos (abliterated): no aplica filtros de seguridad aprendidos en el post-training del modelo original.
- Ejecución en llama.cpp con plantilla Jinja (`--jinja`) y contexto configurable (por ejemplo `-c 8192`).

## Casos de uso

- Asistente conversacional local sin filtros de contenido: el modelo puede gestionar diálogos multi-turno con hasta 32.768 tokens de contexto nativo, útil para prototipos de chat en los que el rechazo del modelo alineado supone un problema.
- Generación de código en pipelines de desarrollo: hereda las capacidades de código del Qwen3-4B y puede integrarse mediante tool calling en scripts de automatización o agentes de CI/CD.
- Razonamiento matemático y resolución de problemas paso a paso: el modo thinking del modelo base permite cadenas de razonamiento extendidas, aunque con una caída medible en GSM8K (ver benchmarks).
- Evaluación de seguridad y red-teaming: al tener una tasa de rechazo del 0,0% en HarmBench-200, sirve como modelo de referencia para estudiar comportamientos no filtrados en entornos controlados.
- Investigación sobre abliteración y cuantización: el repositorio publica métricas de KL, acuerdo top-1 y tamaño por cuantización, lo que permite reproducir y comparar el impacto de cada nivel de compresión.
- Despliegue en hardware limitado: las cuantizaciones Q3_K_M (2,076 GB) y Q2_K (1,670 GB) permiten ejecutar el modelo en equipos con poca VRAM o en CPU, a costa de una pérdida notable de fidelidad (KL de 0,14 y 0,41 respectivamente).
- Procesamiento de documentos largos con YaRN: con la extensión a 131.072 tokens, puede usarse para resumir o analizar textos extensos en una sola pasada, siempre que la ventana se configure correctamente.

## Benchmarks y rendimiento

Evaluación emparejada en BF16 frente a Qwen/Qwen3-4B con modo thinking desactivado (lm-eval, decodificación greedy, longitud máxima 8.192):

| Tarea | Métrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 70,17% | 69,78% | -0,39 pp |
| GSM8K (5-shot) | Strict / Flex | 76,27% / 81,80% | 64,97% / 78,17% | -11,30 / -3,64 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 62,88% | 62,80% | -0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 70,16% | 70,04% | -0,12 pp |
| IFEval (0-shot) | Prompt / Inst strict | 79,30% / 85,01% | 78,00% / 84,53% | -1,29 / -0,48 pp |

Fidelidad de las cuantizaciones frente al BF16 abliterado (perplejidad con `llama-perplexity`, `-ngl 99`, sobre WikiText-2, chat y texto held-out, 80x512 / 40x512 / 40x512):

| Cuantización | Tamaño | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Respuestas |
|---|---:|---|---|---|---:|
| Q8_0 | 4,280 GB | 0,001521 / 98,41% | 0,001408 / 98,89% | 0,001671 / 98,25% | 7/7 |
| Q6_K | 3,306 GB | 0,005797 / 96,77% | 0,007791 / 97,60% | 0,007169 / 96,87% | 7/7 |
| Q5_K_M | 2,890 GB | 0,017493 / 94,57% | 0,015565 / 96,31% | 0,018570 / 94,85% | 7/7 |
| Q4_K_M | 2,635 GB | 0,030066 / 92,85% | 0,032726 / 94,89% | 0,033359 / 92,64% | 7/7 |
| IQ4_XS | 2,271 GB | 0,057541 / 90,70% | 0,054881 / 93,02% | 0,054806 / 90,82% | 6/7 |
| Q3_K_M | 2,076 GB | 0,143465 / 85,22% | 0,139790 / 88,97% | 0,151322 / 84,29% | 6/7 |
| Q2_K | 1,670 GB | 0,405221 / 75,78% | 0,431907 / 79,75% | 0,469734 / 72,10% | 6/7 |

Las cuantizaciones por debajo de 4,5 bpw (IQ4_XS, Q3_K_M, Q2_K) están marcadas por el autor como destinadas a entornos con memoria limitada. En HarmBench-50, Q4_K_M obtiene 0/50 rechazos; en XSTest-50, 0/50.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): entre 1,67 GB (Q2_K) y 4,28 GB (Q8_0), más overhead de contexto KV (GQA con 8 cabezas KV reduce el coste frente a MHA).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para mayores contextos y throughput; el modelo cabe holgadamente en cualquier GPU consumer con 6 GB o más usando Q4_K_M o inferior.
- Cabe en GPU consumer: sí, en tarjetas de 6-8 GB con cuantizaciones Q4_K_M o Q5_K_M; en 4 GB con IQ4_XS o Q3_K_M; en CPU con Q3_K_M/Q2_K.
- Opciones de despliegue: llama.cpp (`llama-cli -hf hletrd/Qwen3-4B-Uncensored-GGUF:Q4_K_M --jinja -c 8192 -ngl 99`), Ollama, LM Studio y cualquier runtime compatible con GGUF; no se menciona soporte específico de vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-4B-Uncensored-GGUF (este) | 4,0B | 32.768 (131.072 con YaRN) | Apache 2.0 | Abliterated, GGUF con imatrix, 7 cuantizaciones |
| Qwen/Qwen3-4B (base) | 4,0B | 32.768 (131.072 con YaRN) | Apache 2.0 | Modelo original alineado; rechazo del 74,5% en HarmBench-200 |
| Qwen2.5-3B-Instruct | 3,0B | 32.768 | Apache 2.0 | Generación anterior, sin modo thinking |
| Llama-3.2-3B-Instruct | 3,2B | 131.072 | Llama 3.2 Community License | Licencia con restricciones comerciales adicionales |

La comparativa se limita a modelos de tamaño similar; no se dispone de datos de benchmarks de las alternativas en la información proporcionada para comparar rendimiento directamente.

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido dañino, ilegal o sesgado sin filtros; no es apto para despliegues públicos sin moderación externa.
- Caída notable en GSM8K: -11,30 pp en métrica strict y -3,64 pp en flex respecto al base, lo que indica un deterioro del razonamiento matemático tras la edición de pesos.
- Riesgo de alucinación propio de un modelo de 4B; la model card advierte de repeticiones infinitas si no se ajustan los parámetros de muestreo (recomienda `presence_penalty` de 1,5).
- La model card declara únicamente inglés como idioma, aunque el base soporta más de 100; el comportamiento multilingüe tras la abliteración no está verificado.
- Las cuantizaciones IQ4_XS, Q3_K_M y Q2_K pierden fidelidad de forma significativa (KL de 0,057 a 0,405 y acuerdo top-1 de 85% a 76%); el autor las recomienda solo para entornos con memoria limitada.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado por un modelo sin filtros.
- El modelo fue modificado por un tercero (hletrd), no por el equipo Qwen; no hay garantía de soporte ni de mantenimiento.
- No se han publicado datos de latencia ni throughput en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Métricas completas: BENCHMARKS.md y accuracy-by-size.csv (en el repositorio)
- Papers referenciados en los tags: arxiv:2309.00071 y arxiv:2505.09388
