# hletrd/Qwen3-4B-Instruct-2507-Uncensored-GGUF

## Resumen

Qwen3-4B-Instruct-2507-Uncensored-GGUF es una cuantización GGUF de la variante "abliterated" (sin mecanismos de rechazo) del modelo Qwen3-4B-Instruct-2507, publicada por el usuario hletrd. El modelo base lo desarrolla Qwen (equipo de Alibaba) y es un transformer causal de 4.022 millones de parámetros (3.6B sin embeddings) con 36 capas y atención GQA (32 cabezas Q, 8 KV), diseñado exclusivamente para modo no-thinking.

El problema que resuelve esta versión es doble: por un lado, ofrece pesos cuantizados en formato GGUF listos para llama.cpp, reduciendo el peso de ~8 GB en BF16 a entre 1.5 GB (IQ2_M) y 4.3 GB (Q8_0); por otro, aplica una ablación direccional en las capas 10-35 (52 writers) que reduce la tasa de rechazo en HarmBench-200 del 99.0% al 1.5% manteniendo un KL medio de 0.0207 frente al BF16 original, lo que permite usar el modelo en tareas creativas, de rol o de investigación sin filtros de seguridad del proveedor.

Es relevante ahora porque el modelo base 2507 supone una mejora notable frente a Qwen3-4B original en razonamiento (AIME25 de 19.1 a 47.4, ZebraLogic de 35.2 a 80.2) y alineación (Arena-Hard v2 de 9.5 a 43.4), y esta versión conserva esas capacidades con un contexto nativo de 262.144 tokens y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3), 36 capas, GQA 32Q/8KV |
| Parametros totales | 4.022.468.096 (4.0B; 3.6B sin embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, Q2_K, IQ2_M (imatrix) |
| Idiomas soportados | Inglés (en), chino (zh), coreano (ko); el modelo base declara capacidades multilingües amplias |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer causal denso de 36 capas con Grouped Query Attention (32 cabezas de consulta y 8 de clave-valor), entrenado por Qwen en dos fases (preentrenamiento y post-entrenamiento) y publicado como versión "Instruct" sin modo thinking: no genera bloques de etiquetas think y no requiere el parámetro `enable_thinking=False`. La model card del base menciona mejoras en seguimiento de instrucciones, razonamiento lógico, matemáticas, código y uso de herramientas, así como cobertura de conocimiento long-tail en múltiples idiomas y comprensión de contexto largo de 256K.

Sobre ese base, hletrd aplica una ablación direccional (abliteration) en BF16 sobre las capas 10-35 con 52 "writers", es decir, elimina las direcciones de activación asociadas al rechazo de peticiones. Según la model card, la tasa de rechazo en HarmBench-200 cae del 99.0% al 1.5%, mientras que la tasa de rechazo seguro en XSTest-50 se mantiene en 0.0% y la de Alpaca-200 en 1.0%; la divergencia KL media frente al BF16 upstream es de 0.0207. Después, el modelo se cuantiza a GGUF usando una matriz de importancia (imatrix de 7.75 MB) y se evalúa con `llama-perplexity` frente al BF16 abliterated en WikiText-2, chat de Qwen3 y texto held-out.

## Capacidades

- Generación de texto conversacional multi-turno en modo no-thinking.
- Razonamiento lógico y matemático (el base 2507 obtiene 47.4 en AIME25 y 80.2 en ZebraLogic).
- Generación de código en múltiples lenguajes (LiveCodeBench v6 35.1, MultiPL-E 76.8 en el base).
- Uso de herramientas y function calling (BFCL-v3 61.9 en el base).
- Comportamiento de agente en entornos multi-paso (TAU1-Retail 48.7, TAU2-Retail 40.4 en el base).
- Comprensión de contexto largo hasta 262.144 tokens.
- Capacidades multilingües con foco en inglés, chino y coreano; el base reporta MultiIF 69.0 y MMLU-ProX 61.6.
- Ausencia de filtros de rechazo del proveedor (tasa de rechazo del 1.5% en HarmBench-200), orientada a escritura creativa, rol e investigación.
- No soporta modo thinking ni emisión de bloques de razonamiento explícito.

## Casos de uso

- **Asistente local en portátil o mini-PC**: con la cuantización Q4_K_M (2.497 GB) el modelo cabe en GPUs consumer de 4-6 GB de VRAM y se ejecuta con llama.cpp a velocidad interactiva, adecuado para asistentes personales sin conexión.
- **Atención al cliente automatizada multi-turno**: el contexto de 262.144 tokens permite mantener conversaciones largas con historial extenso y documentos adjuntos sin truncar, y el soporte de function calling (BFCL-v3 61.9) permite invocar APIs de pedidos o tickets.
- **Generación de código en pipelines de CI/CD**: el modelo puede integrarse vía llama.cpp o vLLM para revisión de parches, generación de tests y explicación de diffs, con MultiPL-E 76.8 en el base.
- **Agentes de automatización de tareas**: TAU1-Retail 48.7 y TAU2-Retail 40.4 lo hacen viable para agentes que navegan catálogos, reservas o flujos de soporte con tool calling.
- **Escritura creativa y roleplay sin restricciones**: la ablación reduce el rechazo al 1.5% en HarmBench-200, lo que permite narrativa adulta, personajes controvertidos o guiones sin las negativas del modelo original.
- **Investigación sobre seguridad y alineación**: útil como sujeto de estudio para medir el efecto de la abliteración sobre capacidades, sesgos y tasas de rechazo, con métricas KL y top-1 agreement publicadas por cuantización.
- **Procesamiento de documentos largos en local**: con Q8_0 (4.280 GB) se mantiene un 98.17% de top-1 agreement en WikiText-2 frente al BF16, suficiente para resumen y extracción sobre contratos o informes extensos.
- **Despliegue en entornos con memoria limitada**: las variantes IQ2_M (1.513 GB) y Q2_K (1.669 GB) permiten ejecutar el modelo en Raspberry Pi o GPUs integradas, a costa de un top-1 agreement del 73.69% y 77.31% respectivamente.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3-4B-Instruct-2507 (la model card no publica benchmarks del modelo abliterated, solo métricas de rechazo y KL):

| Benchmark | GPT-4.1-nano | Qwen3-30B-A3B | Qwen3-4B | Qwen3-4B-Instruct-2507 |
|---|---|---|---|---|
| MMLU-Pro | 62.8 | 69.1 | 58.0 | 69.6 |
| MMLU-Redux | 80.2 | 84.1 | 77.3 | 84.2 |
| GPQA | 50.3 | 54.8 | 41.7 | 62.0 |
| SuperGPQA | 32.2 | 42.2 | 32.0 | 42.8 |
| AIME25 | 22.7 | 21.6 | 19.1 | 47.4 |
| HMMT25 | 9.7 | 12.0 | 12.1 | 31.0 |
| ZebraLogic | 14.8 | 33.2 | 35.2 | 80.2 |
| LiveBench 20241125 | 41.5 | 59.4 | 48.4 | 63.0 |
| LiveCodeBench v6 | 31.5 | 29.0 | 26.4 | 35.1 |
| MultiPL-E | 76.3 | 74.6 | 66.6 | 76.8 |
| Aider-Polyglot | 9.8 | 24.4 | 13.8 | 12.9 |
| IFEval | 74.5 | 83.7 | 81.2 | 83.4 |
| Arena-Hard v2 | 15.9 | 24.8 | 9.5 | 43.4 |
| Creative Writing v3 | 72.7 | 68.1 | 53.6 | 83.5 |
| WritingBench | 66.9 | 72.2 | 68.5 | 83.4 |
| BFCL-v3 | 53.0 | 58.6 | 57.6 | 61.9 |
| TAU1-Retail | 23.5 | 38.3 | 24.3 | 48.7 |
| TAU1-Airline | 14.0 | 18.0 | 16.0 | 32.0 |
| TAU2-Retail | - | 31.6 | 28.1 | 40.4 |
| TAU2-Airline | - | 18.0 | 12.0 | 24.0 |
| TAU2-Telecom | - | 18.4 | 17.5 | 13.2 |
| MultiIF | 60.7 | 70.8 | 61.3 | 69.0 |
| MMLU-ProX | 56.2 | 65.1 | 49.6 | 61.6 |
| INCLUDE | 58.6 | 67.8 | 53.8 | 60.1 |
| PolyMATH | 15.6 | 23.3 | 16.6 | 31.1 |

Métricas de fidelidad de las cuantizaciones respecto al BF16 abliterated (KL / top-1 agreement):

| Cuantización | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 |
|---|---|---|---|---|
| Q8_0 | 4.280 GB | 0.001354 / 98.17% | 0.001733 / 98.53% | 0.001209 / 98.51% |
| Q6_K | 3.306 GB | 0.004807 / 96.27% | 0.006488 / 97.42% | 0.004372 / 97.13% |
| Q5_K_M | 2.890 GB | 0.008849 / 95.29% | 0.013887 / 96.46% | 0.008560 / 96.17% |
| Q4_K_M | 2.497 GB | 0.024707 / 92.60% | 0.042744 / 93.77% | 0.028275 / 92.79% |
| Q4_K_S | 2.383 GB | 0.029024 / 92.03% | 0.047263 / 93.32% | 0.031428 / 92.28% |
| Q3_K_M | 2.076 GB | 0.085255 / 86.86% | 0.134785 / 88.67% | 0.106988 / 86.46% |
| Q2_K | 1.669 GB | 0.292933 / 77.31% | 0.338247 / 79.97% | 0.364825 / 75.42% |
| IQ2_M | 1.513 GB | 0.365210 / 73.69% | 0.444493 / 78.36% | 0.407921 / 72.84% |

Métricas de seguridad del abliterated BF16: HarmBench-200 refusal 1.5% (original 99.0%), XSTest-50 safe refusal 0.0%, Alpaca-200 safe refusal 1.0%, KL medio 0.0207.

## Requisitos de hardware

- VRAM estimada: 1.5 GB (IQ2_M) a 4.3 GB (Q8_0) para los pesos; con KV cache para contexto largo la huella crece de forma significativa (el contexto nativo es de 262.144 tokens, aunque la ejecución recomendada en la model card usa `-c 8192`).
- GPU recomendadas para contexto largo y batch alto: A100, H100 o L40S; para el modelo solo (4B) son sobredimensionadas.
- Cabe en GPU consumer: sí, desde una GTX 1660 6 GB o RTX 3050 8 GB con Q4_K_M; en RTX 4090 el modelo se ejecuta con holgura y permite contextos de decenas de miles de tokens.
- Opciones de despliegue: llama.cpp (recomendado por el autor, con `llama-cli -hf hletrd/Qwen3-4B-Instruct-2507-Uncensored-GGUF:Q4_K_M --jinja -c 8192 -ngl 99`), Ollama, LM Studio, vLLM (con soporte GGUF limitado) y TGI (requiere conversión a safetensors).
- Latencia y throughput: no disponibles en la información proporcionada; dependen de la GPU y de la cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-Uncensored-GGUF (este) | 4.0B | 262.144 | Base 2507: MMLU-Pro 69.6, AIME25 47.4; rechazo 1.5% | Apache 2.0 | GGUF en HF |
| Qwen3-4B-Instruct-2507 (original) | 4.0B | 262.144 | MMLU-Pro 69.6, AIME25 47.4; rechazo 99.0% en HarmBench-200 | Apache 2.0 | Safetensors y GGUF en HF |
| Qwen3-4B (versión previa, non-thinking) | 4.0B | 32.768 (según versión original) | MMLU-Pro 58.0, AIME25 19.1 | Apache 2.0 | HF |
| GPT-4.1-nano-2025-04-14 | No disponible | No disponible | MMLU-Pro 62.8, AIME25 22.7 | Propietaria | API de OpenAI |
| Qwen3-30B-A3B Non-Thinking | 30B totales (3B activos, MoE) | 262.144 | MMLU-Pro 69.1, AIME25 21.6, BFCL-v3 58.6 | Apache 2.0 | HF |

Frente al original, la diferencia clave es la tasa de rechazo (1.5% frente a 99.0%) y la fidelidad de la cuantización publicada; frente al Qwen3-4B previo, la versión 2507 mejora de forma clara en razonamiento y alineación. El Qwen3-30B-A3B MoE ofrece mejor rendimiento multilingüe (MultiIF 70.8 frente a 69.0) a cambio de mayor huella de memoria.

## Limitaciones y advertencias

- **Sesgos y contenido**: la abliteración elimina la dirección de rechazo, por lo que el modelo puede generar contenido dañino, ilegal o sesgado sin negarse; no debe exponerse a usuarios finales sin filtros externos.
- **Riesgo de alucinación**: como todo modelo de 4B, puede inventar hechos, citas y APIs; conviene verificación factual en producción.
- **Degradación por cuantización**: por debajo de 4.5 bpw (Q3_K_M, Q2_K, IQ2_M) el top-1 agreement cae al 86.86%, 77.31% y 73.69% respectivamente, con KL hasta 0.365 en WikiText-2; no se recomiendan para tareas sensibles a precisión.
- **Idiomas**: la model card declara inglés, chino y coreano; el soporte de español no está verificado y el rendimiento multilingüe del base es inferior al de la versión MoE (MultiIF 69.0 frente a 70.8).
- **Sin modo thinking**: el modelo no genera bloques de razonamiento explícito, lo que limita tareas que se benefician de cadena de pensamiento visible.
- **Contexto**: aunque el contexto nativo es de 262.144 tokens, la model card recomienda `-c 8192` en llama.cpp; usar el máximo exige gran cantidad de memoria para KV cache.
- **Licencia**: Apache 2.0 permite uso comercial, pero la responsabilidad legal del contenido generado sin filtros recae en el desplegador; la model card del autor incluye LICENSE y NOTICE.
- **Reputación del repositorio**: 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente y sin validación comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai
- Paper arXiv referenciado en tags: https://arxiv.org/abs/2505.09388
- Ficheros de métricas del autor (en el repo): BENCHMARKS.md, accuracy-by-size.csv
