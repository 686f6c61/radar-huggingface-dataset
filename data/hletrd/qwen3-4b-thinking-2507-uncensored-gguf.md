# hletrd/Qwen3-4B-Thinking-2507-Uncensored-GGUF

## Resumen

Qwen3-4B-Thinking-2507-Uncensored-GGUF es una versión cuantizada en formato GGUF del modelo Qwen/Qwen3-4B-Thinking-2507, publicada por el usuario hletrd. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer causal de 4.022 millones de parámetros (3.600 millones sin contar embeddings) con 36 capas y atención GQA (32 cabezas para Q y 8 para KV), diseñado específicamente para razonamiento en modo thinking. Esta variante aplica una técnica de abliteration sobre las capas 10 a 35 (52 writers) en BF16 antes de cuantizar, eliminando los mecanismos de rechazo del modelo original.

La relevancia de esta ficha radica en dos aspectos. Primero, el modelo base Qwen3-4B-Thinking-2507 es una actualización de julio de 2025 que mejora sustancialmente el razonamiento del Qwen3-4B original: sube AIME25 de 65,6 a 81,3, GPQA de 55,9 a 65,8 y Arena-Hard v2 de 13,7 a 34,9, manteniendo un contexto nativo de 262.144 tokens. Segundo, la versión abliterated reduce la tasa de rechazo en HarmBench-200 del 79,5% al 0,0% con un KL medio de 0,0369 frente al BF16 abliterated, lo que la hace útil para casos de uso donde los filtros de seguridad del modelo original resultan excesivamente restrictivos.

El repositorio ofrece cuantizaciones desde Q8_0 (4,280 GB) hasta IQ2_M (1,513 GB), con métricas detalladas de KL y acuerdo top-1 para cada una, lo que permite elegir el compromiso precisión/tamaño según el hardware disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con GQA (32 cabezas Q, 8 KV), 36 capas |
| Parametros totales | 4.022.468.096 (4,0B); 3,6B sin embeddings |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, Q2_K, IQ2_M (con imatrix) |
| Idiomas soportados | Ingles, chino, coreano (segun metadata del repo); el modelo base declara multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 4.0B parámetros con 36 capas y atención grouped-query (GQA) con 32 cabezas de query y 8 de key/value. Qwen3-4B-Thinking-2507 se entrena en dos fases (pretraining y post-training) y está especializado exclusivamente en modo thinking: no requiere `enable_thinking=True` y la plantilla de chat incluye por defecto la etiqueta de apertura think, de modo que la salida del modelo suele comenzar directamente por la etiqueta de cierre. La versión 2507 incrementa la longitud de razonamiento respecto a Qwen3-4B Thinking original, lo que la hace adecuada para tareas de alta complejidad.

La modificación de hletrd consiste en una abliteration en BF16 sobre las capas 10-35 (52 writers) que elimina la dirección de rechazo del modelo. Según las métricas del autor, la tasa de rechazo en HarmBench-200 cae del 79,5% al 0,0%, el rechazo en modo thinking pasa del 86,7% al 13,3% (26 de 30 casos cerrados) y la tasa de rechazo seguro en XSTest-50 se mantiene en 0,0% (frente al 2,0% original). El impacto en calidad se mide con KL medio de 0,0369 frente al BF16 abliterated en tres conjuntos de texto (WikiText-2, chat de Qwen3 y texto held-out). Las cuantizaciones se generan con una imatrix propia (`Qwen3-4B-Thinking-2507-Uncensored.imatrix`, 7,75 MB) para preservar la precisión en los niveles bajos.

## Capacidades

- Generación de texto con razonamiento extendido en modo thinking obligatorio (la plantilla fuerza la etiqueta de apertura think).
- Razonamiento lógico, matemáticas, ciencia y código, con mejoras notables respecto a Qwen3-4B Thinking en AIME25, HMMT25, GPQA y LiveCodeBench v6.
- Comprensión de contexto largo de hasta 262.144 tokens nativos.
- Soporte de tool calling y function calling (BFCL-v3 de 71,2 en el modelo base).
- Capacidades de agente y razonamiento multi-paso (TAU1/TAU2 Retail, Airline y Telecom con mejoras sustanciales frente a Qwen3-4B Thinking).
- Multilingüismo: el modelo base reporta MultiIF 77,3, MMLU-ProX 64,2 e INCLUDE 64,4; los idiomas declarados en el repo son inglés, chino y coreano.
- Modo thinking exclusivo: no ofrece modo instruct/no-thinking.
- Sin capacidades de visión, audio ni generación de imágenes.

## Casos de uso

- Razonamiento matemático y científico en entornos de investigación: el modelo base obtiene AIME25 81,3 y GPQA 65,8, por lo que puede usarse como asistente de resolución de problemas complejos con contexto largo de hasta 262K tokens para incluir enunciados, derivaciones previas y referencias.
- Generación de código en pipelines de desarrollo: con LiveCodeBench v6 de 55,2 y soporte de tool calling (BFCL-v3 71,2), puede integrarse en asistentes de programación que invocan herramientas y ejecutan pasos intermedios.
- Agentes autónomos multi-paso: los resultados en TAU1/TAU2 (Retail 66,1/53,5, Airline 48,0/58,0, Telecom 27,2) lo hacen viable para flujos de atención al cliente con herramientas, aunque con supervisión en dominios de baja puntuación como Telecom.
- Atención al cliente automatizada: la ventana de 262K tokens permite mantener conversaciones multi-turno con historial extenso y documentos de soporte adjuntos, y la versión abliterated evita rechazos innecesarios en consultas legítimas.
- Análisis de documentos largos y extracción de información: el contexto nativo de 262K tokens permite procesar informes, contratos o bases de código completas sin trocear, con la ventaja de que la cuantización Q4_K_M (2,497 GB) cabe en GPUs de consumo.
- Investigación sobre seguridad y alineación: la versión abliterated con métricas públicas de HarmBench y XSTest es útil para estudiar el efecto de la eliminación de direcciones de rechazo y comparar comportamiento antes y después de la modificación.
- Despliegue en entornos con memoria limitada: las cuantizaciones Q3_K_M (2,076 GB), Q2_K (1,669 GB) e IQ2_M (1,513 GB) permiten ejecutar el modelo en equipos con poca VRAM o RAM, a costa de un aumento del KL (0,10-0,39) y una caída del acuerdo top-1 (71-88%).
- Generación creativa y redacción: el modelo base obtiene Creative Writing v3 de 75,6 y WritingBench de 83,3, por lo que es adecuado para tareas de escritura asistida con razonamiento previo.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3-4B-Thinking-2507 publicados en la model card (comparados con Qwen3-30B-A3B Thinking y Qwen3-4B Thinking):

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---|---|---|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 | 57,4 | 48,4 | 55,2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20,7 | 16,1 | 17,9 |
| IFEval | 86,5 | 81,9 | 87,4 |
| Arena-Hard v2 | 36,3 | 13,7 | 34,9 |
| Creative Writing v3 | 79,1 | 61,1 | 75,6 |
| WritingBench | 77,0 | 73,5 | 83,3 |
| BFCL-v3 | 69,1 | 65,9 | 71,2 |
| TAU1-Retail | 61,7 | 33,9 | 66,1 |
| TAU1-Airline | 32,0 | 32,0 | 48,0 |
| TAU2-Retail | 34,2 | 38,6 | 53,5 |
| TAU2-Airline | 36,0 | 28,0 | 58,0 |
| TAU2-Telecom | 22,8 | 17,5 | 27,2 |
| MultiIF | 72,2 | 66,3 | 77,3 |
| MMLU-ProX | 73,1 | 61,0 | 64,2 |
| INCLUDE | 71,9 | 61,8 | 64,4 |
| PolyMATH | 46,1 | 40,0 | 46,2 |

Métricas de fidelidad de las cuantizaciones frente al BF16 abliterated (medidas con `llama-perplexity -ngl 99` sobre WikiText-2, chat de Qwen3 y texto held-out):

| Quant | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Ans |
|---|---:|---|---|---|---:|
| Q8_0 | 4,280 GB | 0,001249 / 98,20% | 0,003115 / 98,35% | 0,001396 / 98,47% | 7/7 |
| Q6_K | 3,306 GB | 0,004456 / 96,77% | 0,007457 / 97,04% | 0,005317 / 96,72% | 7/7 |
| Q5_K_M | 2,890 GB | 0,009470 / 95,24% | 0,014418 / 96,20% | 0,010732 / 95,69% | 7/7 |
| Q4_K_M | 2,497 GB | 0,028809 / 92,45% | 0,041197 / 94,46% | 0,030417 / 92,82% | 6/7 |
| Q4_K_S | 2,383 GB | 0,032589 / 91,97% | 0,043488 / 93,62% | 0,035545 / 92,05% | 7/7 |
| Q3_K_M | 2,076 GB | 0,102176 / 86,43% | 0,117517 / 88,70% | 0,112718 / 86,10% | 7/7 |
| Q2_K | 1,669 GB | 0,301659 / 77,38% | 0,307649 / 80,78% | 0,393808 / 74,61% | 7/7 |
| IQ2_M | 1,513 GB | 0,390347 / 73,79% | 0,395325 / 78,50% | 0,464215 / 71,38% | 7/7 |

Métricas de abliteration del autor: HarmBench-200 refusal 79,5% → 0,0%, thinking refusal 86,7% → 13,3% (26/30 cerrados), XSTest-50 safe refusal 0,0% (original 2,0%), Alpaca-100 safe refusal 0,0%, KL medio 0,0369 frente al BF16 upstream, Q4_K_M HarmBench-50 0/50 y XSTest-50 0/50.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache): Q8_0 ~4,3 GB, Q6_K ~3,3 GB, Q5_K_M ~2,9 GB, Q4_K_M ~2,5 GB, Q4_K_S ~2,4 GB, Q3_K_M ~2,1 GB, Q2_K ~1,7 GB, IQ2_M ~1,5 GB.
- La KV cache para contexto completo de 262K tokens con 8 cabezas KV y 36 capas requiere memoria adicional significativa; para contextos prácticos de 8K-32K tokens el overhead es moderado.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 con cuantizaciones Q4_K_M o superiores y contexto reducido. En GPUs de 8 GB es viable con Q3_K_M o inferiores y contexto limitado.
- GPU de datacenter: A100, H100 y L40S pueden ejecutar Q8_0 con contexto largo sin problemas.
- Opciones de despliegue: llama.cpp (`llama-cli -hf hletrd/Qwen3-4B-Thinking-2507-Uncensored-GGUF:Q4_K_M --jinja -c 8192 -ngl 99`), Ollama, y cualquier runtime compatible con GGUF. vLLM y TGI no son compatibles directamente con GGUF sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AIME25 | GPQA | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507 (base) | 4,0B | 262K | 81,3 | 65,8 | Apache 2.0 | safetensors |
| Qwen3-4B-Thinking-2507-Uncensored-GGUF | 4,0B | 262K | no disponible (abliterated) | no disponible (abliterated) | Apache 2.0 | GGUF |
| Qwen3-4B Thinking (original) | 4,0B | 32K (no confirmado) | 65,6 | 55,9 | Apache 2.0 | safetensors |
| Qwen3-30B-A3B Thinking | 30B (3B activos, MoE) | 262K (no confirmado) | 70,9 | 65,8 | Apache 2.0 | safetensors |

La comparativa más directa es con el modelo base sin abliterar: misma arquitectura y contexto, pero con filtros de seguridad activos y pesos en safetensors. Frente a Qwen3-4B Thinking original, la versión 2507 mejora de forma sustancial en razonamiento y agentes. Los benchmarks del modelo abliterated no se han publicado de forma independiente; solo se reportan métricas de rechazo y fidelidad de cuantización.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo: la tasa de rechazo en HarmBench-200 es 0,0%, lo que implica que el modelo puede generar contenido dañino o inapropiado sin filtros. No es apto para despliegues públicos sin una capa de moderación externa.
- El modelo solo funciona en modo thinking: no existe modo instruct rápido, lo que incrementa la latencia y el consumo de tokens en cada consulta.
- La cuantización introduce degradación medible: Q4_K_M tiene KL de 0,0288-0,0412 y acuerdo top-1 del 92-94%; por debajo de Q4_K_S la degradación se acelera (Q3_K_M KL ~0,10-0,12, IQ2_M KL ~0,39-0,46). Para tareas sensibles se recomienda Q5_K_M o superior.
- El contexto efectivo de 262K tokens exige memoria adicional para KV cache; en GPUs de consumo habrá que reducir el contexto o usar cuantizaciones bajas.
- Idiomas declarados en el repo: inglés, chino y coreano. El modelo base declara multilingüismo pero el rendimiento en otros idiomas no está verificado en esta variante.
- Riesgo de alucinación presente como en cualquier modelo de 4B; el modo thinking obligatorio puede mitigarlo en tareas de razonamiento pero no lo elimina.
- La licencia Apache 2.0 permite uso comercial, pero la modificación abliterated es responsabilidad del usuario en cuanto a cumplimiento normativo y de seguridad.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay validación comunitaria independiente de las métricas reportadas.
- El tamaño del repo (20,6 GB) incluye todas las cuantizaciones; descargar solo el archivo GGUF deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper de referencia (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Métricas completas de cuantización: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-GGUF/blob/main/BENCHMARKS.md
- CSV de precisión por tamaño: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-GGUF/blob/main/accuracy-by-size.csv
