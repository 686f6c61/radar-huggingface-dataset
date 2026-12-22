# hletrd/Qwen3-4B-Thinking-2507-Uncensored-GGUF

## Resumen

Qwen3-4B-Thinking-2507-Uncensored-GGUF es una versión cuantizada en formato GGUF de Qwen3-4B-Thinking-2507, un modelo de lenguaje causal de 4.022 millones de parámetros desarrollado originalmente por el equipo Qwen (Alibaba). La variante publicada por hletrd aplica una técnica de "abliteration" sobre el modelo base en BF16 (capas 13-35, 46 writers) con el objetivo de eliminar los mecanismos de rechazo, y distribuye los pesos en múltiples niveles de cuantización para su uso con llama.cpp.

El modelo base está orientado exclusivamente a razonamiento: emplea un modo de pensamiento ("thinking mode") obligatorio y su plantilla de chat incluye por defecto etiquetas think, por lo que las respuestas suelen mostrar únicamente la etiqueta de cierre. Cuenta con una ventana de contexto nativa de 262.144 tokens y está entrenado para tareas de razonamiento lógico, matemáticas, ciencia, programación y uso de herramientas.

La relevancia de esta ficha radica en que combina un modelo de razonamiento de 4B con cuantizaciones ligeras (desde 1,5 GB hasta 4,3 GB) y métricas de degradación publicadas (KL y acuerdo top-1 frente al BF16 abliterado), lo que permite evaluar el compromiso entre tamaño y fidelidad en equipos con memoria limitada. No obstante, la eliminación de rechazos introduce riesgos de seguridad que deben considerarse antes de cualquier despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only), 36 capas, GQA con 32 cabezas Q y 8 cabezas KV |
| Parametros totales | 4.022.468.096 (4,0B); 3,6B sin embeddings |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, Q2_K, IQ2_M (con matriz de importancia imatrix de 7,78 MB) |
| Idiomas soportados | en, zh, ko (según metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal decoder-only de 4,0B parámetros (3,6B excluyendo embeddings) con 36 capas y atención de consultas agrupadas (GQA) de 32 cabezas de consulta y 8 de clave-valor. El modelo original fue entrenado en dos fases, preentrenamiento y postentrenamiento, y esta variante 2507 se centra en escalar la capacidad de razonamiento del Qwen3-4B, mejorando la profundidad y calidad del pensamiento. Soporta únicamente modo thinking: no requiere especificar `enable_thinking=True` y la plantilla de chat inserta automáticamente la etiqueta de apertura, de modo que la salida puede mostrar solo la etiqueta de cierre.

Sobre el modelo base, el autor aplica una abliteración en BF16 sobre las capas 13-35 con 46 writers, seguida de cuantización GGUF asistida por una matriz de importancia (imatrix). Según la model card, la abliteración reduce la tasa de rechazo en HarmBench-200 de 27,0% a 0,0%, el rechazo en modo thinking de 96,7% a 0,0% (27/30 cerrados), mantiene XSTest-50 y Alpaca-200 en 0,0% de rechazo seguro, y presenta una KL media de 0,0051 frente al BF16 original en tres textos de evaluación. Las métricas de cuantización se midieron con `llama-perplexity` (`-ngl 99`) sobre WikiText-2 (80x512), chat (40x512) y texto reservado (40x512).

## Capacidades

- Generación de texto conversacional en modo thinking obligatorio, con etiquetas think en la plantilla de chat.
- Razonamiento lógico, matemático y científico de varios pasos, con longitudes de pensamiento ampliadas respecto a versiones anteriores.
- Generación y razonamiento sobre código, incluyendo tareas de programación competitiva y evaluación de código.
- Uso de herramientas y function calling (evaluado en BFCL-v3 y en los entornos TAU1/TAU2).
- Capacidades de agente y razonamiento multi-paso en entornos de retail, aerolíneas y telecomunicaciones.
- Comprensión de contexto largo de hasta 262.144 tokens.
- Capacidades multilingües limitadas a inglés, chino y coreano según los metadatos, con evaluaciones MultiIF, MMLU-ProX, INCLUDE y PolyMATH.
- Variante "uncensored": los mecanismos de rechazo se han eliminado mediante abliteración, por lo que el modelo responde a solicitudes que el modelo original rechazaría.

## Casos de uso

- Razonamiento matemático y científico asistido: el modelo puede resolver problemas de competición (AIME25, HMMT25) con cadenas de pensamiento largas; su contexto de 262.144 tokens permite incluir enunciados extensos y derivaciones previas en una misma conversación.
- Generación de código en pipelines de desarrollo: con soporte de tool calling y buen rendimiento en LiveCodeBench v6 y CFEval, puede integrarse como asistente de programación o generador de parches en flujos de CI/CD, siempre que se revise la salida por el riesgo de alucinación.
- Agentes conversacionales con herramientas: los resultados en BFCL-v3 (71,2) y TAU1/TAU2 lo hacen adecuado para prototipos de agentes que consultan APIs, gestionan reservas o ejecutan flujos multi-paso en entornos controlados.
- Análisis de documentos largos: la ventana de 262.144 tokens permite resumir, extraer información y responder preguntas sobre contratos, informes técnicos o repositorios de código completos en una sola pasada.
- Investigación sobre seguridad y alineación: al ser una variante abliterada con métricas de rechazo publicadas (HarmBench, XSTest, Alpaca), sirve como caso de estudio para medir el efecto de la eliminación de rechazos en modelos pequeños de razonamiento.
- Despliegue en equipos con memoria limitada: las cuantizaciones Q4_K_M (2,497 GB) y Q3_K_M (2,076 GB) permiten ejecutar el modelo en GPUs de consumo o en CPU con llama.cpp, con métricas de degradación conocidas (KL de 0,026 y 0,100 respectivamente).
- Generación de texto creativo y redacción: los resultados en Creative Writing v3 (75,6) y WritingBench (83,3) del modelo base lo hacen utilizable para borradores y reescritura, aunque la ausencia de rechazos exige filtrado posterior.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3-4B-Thinking-2507 publicados en la model card (comparados con Qwen3-30B-A3B Thinking y Qwen3-4B Thinking):

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---:|---:|---:|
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

Métricas de cuantización de esta variante GGUF frente al BF16 abliterado (medidas con `llama-perplexity`):

| Cuantización | Tamaño | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Ans |
|---|---:|---|---|---|---:|
| Q8_0 | 4,280 GB | 0,001189 / 98,21% | 0,000979 / 98,85% | 0,001351 / 98,22% | 6/7 |
| Q6_K | 3,306 GB | 0,004327 / 96,75% | 0,003776 / 97,61% | 0,005485 / 96,81% | 5/7 |
| Q5_K_M | 2,890 GB | 0,008650 / 95,75% | 0,007733 / 96,46% | 0,009845 / 95,98% | 6/7 |
| Q4_K_M | 2,497 GB | 0,026459 / 92,65% | 0,027118 / 93,94% | 0,031467 / 92,77% | 7/7 |
| Q4_K_S | 2,383 GB | 0,031323 / 92,18% | 0,029811 / 93,42% | 0,035380 / 92,23% | 6/7 |
| Q3_K_M | 2,076 GB | 0,100428 / 86,53% | 0,089714 / 89,69% | 0,109693 / 86,60% | 5/7 |
| Q2_K | 1,669 GB | 0,301319 / 77,46% | 0,318786 / 80,72% | 0,392497 / 74,40% | 5/7 |
| IQ2_M | 1,513 GB | 0,379956 / 74,48% | 0,343730 / 79,58% | 0,449940 / 72,39% | 3/7 |

Las cuantizaciones por debajo de 4,5 bpw (Q3_K_M, Q2_K, IQ2_M) están marcadas por el autor como destinadas a entornos con memoria limitada. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) específicos para la variante abliterada en la información disponible; solo se reportan las tasas de rechazo en HarmBench-200, XSTest-50 y Alpaca-200.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,5 GB (IQ2_M) y 4,3 GB (Q8_0) solo para los pesos; hay que añadir la memoria de la caché KV, que crece con la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M con contexto moderado; A100, H100 o RTX 4090 para contexto largo (hasta 262.144 tokens) y mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más (por ejemplo, RTX 3060, RTX 4060, RTX 4070) usando Q4_K_M o inferiores; las cuantizaciones Q2_K e IQ2_M permiten incluso GPUs de 4 GB.
- Opciones de despliegue: llama.cpp (`llama-cli -hf hletrd/Qwen3-4B-Thinking-2507-Uncensored-GGUF:Q4_K_M --jinja -c 8192 -ngl 99`), Ollama (a partir del GGUF), y servidores compatibles con la API de llama.cpp; vLLM y TGI no están confirmados para este formato en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Qwen3-4B-Thinking-2507-Uncensored-GGUF | 4,0B | 262.144 | Sin benchmarks de tareas publicados para la variante abliterada; rechazo 0,0% en HarmBench-200 | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-4B-Thinking-2507 (base) | 4,0B | 262.144 | MMLU-Pro 74,0; AIME25 81,3; LiveCodeBench v6 55,2 | Apache 2.0 | Hugging Face |
| Qwen3-4B Thinking (versión previa) | 4,0B | No disponible en la información | MMLU-Pro 70,4; AIME25 65,6; LiveCodeBench v6 48,4 | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B Thinking | 30B totales (MoE) | No disponible en la información | MMLU-Pro 78,5; AIME25 70,9; LiveCodeBench v6 57,4 | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia Qwen3 porque la información proporcionada no incluye datos de modelos de otros fabricantes. Frente al modelo base, la variante abliterada sacrifica las salvaguardas de rechazo a cambio de una KL media de 0,0051 respecto al BF16 original; frente a la versión previa de Qwen3-4B Thinking, la versión 2507 mejora de forma notable en razonamiento (AIME25 de 65,6 a 81,3) y en agentes (TAU2-Retail de 38,6 a 53,5).

## Limitaciones y advertencias

- La abliteración elimina los rechazos (0,0% en HarmBench-200 y en rechazo de modo thinking), por lo que el modelo puede generar contenido dañino, ilegal o inseguro sin filtros; no es apto para despliegues públicos sin moderación externa.
- Riesgo de alucinación inherente a un modelo de 4B, especialmente en tareas de conocimiento factual y contextos largos; los benchmarks del modelo base muestran un rendimiento inferior al de modelos de mayor tamaño en MMLU-ProX e INCLUDE.
- Idiomas soportados limitados a inglés, chino y coreano según los metadatos; no hay soporte declarado para castellano.
- Las cuantizaciones por debajo de 4,5 bpw (Q3_K_M, Q2_K, IQ2_M) presentan una degradación significativa (KL de 0,10 a 0,38 y acuerdo top-1 de 72-86%), por lo que no se recomiendan para tareas sensibles a la precisión.
- El modo thinking es obligatorio y las respuestas pueden ser largas; en producción conviene limitar la longitud de salida (el modelo base se evaluó con 81.920 tokens en tareas de razonamiento y 32.768 en el resto).
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterado; se recomienda revisar el archivo NOTICE y realizar una evaluación de seguridad propia.
- El repositorio ocupa 20,6 GB por incluir todas las cuantizaciones; la descarga selectiva de un solo archivo GGUF es posible mediante `llama-cli -hf`.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper referenciado (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
