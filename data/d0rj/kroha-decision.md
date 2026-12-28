# d0rj/Kroha-decision

## Resumen

Kroha-decision es un modelo de decisión y clasificación de texto en inglés y ruso, publicado el 28 de diciembre de 2026 por d0rj bajo licencia CC-BY 4.0. Es un modelo decoder-only de arquitectura mixture-of-experts con 71,7 millones de parámetros totales y un tamaño de repositorio de 0,3 GB. Su propósito no es generar texto libre, sino recibir una entrada de texto, una pregunta y entre 2 y 26 opciones, y puntuar cada opción en un único forward pass desplazando al modelo a modo de router, clasificador o sistema de generación aumentada por recuperación.

Se trata de un fine-tune del modelo base d0rj/Kroha-it-general, derivado mediante destilación de conocimiento de un Teacher de mayor tamaño y entrenado sobre un corpus masivo que incluye datasets de instrucciones, razonamiento, clasificación, NLI, matemáticas y tool calling, tanto en inglés como en ruso. Los tags del modelo señalan usos específicos: reranking, multiple-choice, decision-model y text-classification. La propuesta del autor es cubrir la brecha entre embeddings clásicos (que dan similaridad coseno sin instrucciones) y LLMs grandes (que razonan pero son lentos y costosos para clasificación o enrutado).

Su relevancia actual estriba en que los sistemas de agentes y pipelines RAG necesitan decisiones rápidas y ligeras (qué herramienta usar, qué documento es más relevante, qué sentimiento tiene un texto) y Kroha-decision las ofrece con un modelo de 71,7M en GPU consumer o incluso en CPU. El autor ha publicado comparativas frente a modelos de decisión similares de hasta 0,8B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer con mixture-of-experts (MoE testud) y normalización enrutada (kroha_routed_norm), implementación custom_code |
| Parametros totales | 71.685.904 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (safetensors en BF16 según el tamaño de repo) |
| Idiomas soportados | ingles (en), ruso (ru) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (librería transformers, requiere trust_remote_code por custom_code) |

## Arquitectura y entrenamiento

Kroha-decision es un modelo decoder-only con espina de transformer y capas de mixture-of-experts, coronado por la innovación propietaria que da nombre al pipeline: `kroha_routed_norm`. Esta normalización enrutada opera junto con el MoE para realizar scoring de opciones en un solo forward pass: la pregunta y las opciones comparten codificación y la decisión se emite como logits sobre el índice de opción, no como texto generado. El modelo reutiliza el base d0rj/Kroha-it-general y le añade una cabeza de decisión entrenada específicamente, lo que evita alucinación en el sentido de generar cadenas innecesarias: el output directo es un vector de puntuaciones de tamaño igual al número de opciones.

El entrenamiento se llevó a cabo mediante destilación de conocimiento (joaking knowledge distillation) desde un teacher mayor, con un dataset compuesto por más de 130 fuentes públicas listadas en la model card. Entre ellas se encuentran datasets de clasificación (clinc_oos, banking77, ag_news, dbpedia_14, yelp, sst2, imdb, toxic_russian_comments), NLI (snli, multi_nli, xnli, anli, ru-wanli), razonamiento y matemáticas (ai2_arc, math_qa, openbookqa, qasc, gsm8k-ru, mathematics_dataset, orca-math-word-problems), tool calling (Dolci-Instruct-SFT-Tool-Use, hermes-function-calling-v1, xlam-ru-tool-calling, ToolACE) y diálogo/RAG (msmarco, ru-marco, mmarco-hard-negatives, ru-law-retrieval, samsum, dialogsum). También figuran datasets propietarios del autor (d0rj/chgk, d0rj/curation-corpus, d0rj/ru-instruct, d0rj/samsum-ru) y corpora de decisión tipada que corresponden a experimentos previos del mismo autor (jev-decisions, typed-decisions, jevhome-decisions). No se han publicado detalles sobre el teacher, el número total de tokens de entrenamiento, la composición exacta de pesos por dataset ni si se aplicaron fases de RLHF, DPO o SFT adicionales más allá de la destilación.

## Capacidades

- Puntuación de opciones múltiples (multiple-choice) para inglés y ruso en un solo forward pass.
- Clasificación de texto (sentimiento, intención, tema, toxicidad, spam) mediante mapeo de etiquetas a opciones.
- Reranking de candidatos (documentos RAG, respuestas, productos) ordenando las puntuaciones.
- Enrutado de decisiones en pipelines de agentes (selección de herramienta, rama de workflow).
- Soporte de tool calling y function calling: las herramientas candidatas se presentan como opciones y el modelo elige la más probable.
- Puntuaciones calibradas: el estudio del autor reporta un ECE (Expected Calibration Error) de 2,39, notablemente mejor que la mayoría de los competidores evaluados.
- Capacidades multilingües: inglés y ruso; no se reporta cobertura de otras lenguas.
- No tiene capacidades de visión, audio ni generación libre de texto largo: es estrictamente un modelo de decisión.

## Casos de uso

- Enrutado de preguntas en atención al cliente: el modelo recibe la consulta del usuario y un conjunto de entre 2 y 26 intenciones de negocio predefinidas (facturación, devolución, soporte técnico, etc.) y devuelve directamente la etiqueta correcta, sin necesidad de generar texto intermedio. Es adecuado por su coste computacional mínimo y su ECE de 2,39, que permite fijar umbrales de confianza fiables.
- Reranking en pipelines RAG: dada una query y una lista de hasta 26 fragmentos candidatos recuperados por un retriever denso o BM25, Kroha-decision puntúa cada fragmento en un único forward pass y los ordena por relevancia. Su naturaleza de 71,7M lo hace apto para ser ejecutado en cada consulta sin cuello de botella de latencia.
- Clasificación de sentimiento y toxicidad en tiempo real: para moderación de comentarios o clasificación de reseñas (tanto en inglés como en ruso, según los datasets de entrenamiento como Toxic_Russian_Comments, RuSentimentUnion o Romjiik/Russian_bank_reviews), el modelo devuelve puntuaciones por etiqueta y permite operar en lotes grandes con un solo modelo ligero.
- Selección de herramientas en agentes: en un agente con docenas de herramientas expuestas via function calling (por ejemplo, un asistente de calendario o un bot de comercio), Kroha-decision recibe la instrucción del usuario y la lista de herramientas como opciones y elige la herramienta más probable antes de proceder a la invocación, reduciendo el coste frente a usar un LLM grande en cada paso.
- Clasificación de documentos legales o médicos en ruso: el modelo puede servir como filtro previo para clasificar contratos, sentencias o informes médicos en categorías predefinidas, aprovechando su entrenamiento en datasets rusos como Ru-Legal-QA, medical_qa_ru_data o ru-scibench-oecd.
- Aplicaciones en dispositivos o entornos con presupuestos muy ajustados: al ser un modelo de 71,7M, puede desplegarse en portátiles o incluso CPU y usarse en tareas de triage (selección de qué modelo mayor invocar) en pipelines híbridos.
- Evaluación de respuestas generadas (LLM-as-a-judge ligero): el modelo puede rankear 2–26 candidatos de respuesta producidos por distintos modelos en un benchmark interno, seleccionando la mejor opción en una pasada.

## Benchmarks y rendimiento

El autor publicó una comparativa sobre 49.094 de 50.000 ejemplos (excluyó 301 elementos marcados por posible solapamiento con datos de entrenamiento y 605 del conjunto "long_context"). A continuación se reproducen los resultados:

| Modelo | Macro | RU | EN | Acc | MRR | Razvilka | Jev | Zero | ECE ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Kroha-decision | 64.58 | 67.18 | 61.99 | 72.13 | 84.57 | 62.72 | 47.10 | 33.89 | 2.39 |
| T-Decision-1-0.8B | 79.82 | 81.35 | 78.30 | 80.59 | 91.44 | 84.35 | 74.20 | 52.06 | 0.59 |
| Adjudex 0.8B v6 | 78.33 | 79.39 | 77.27 | 77.70 | 90.79 | 83.13 | 72.35 | 51.84 | 1.10 |
| GLiDE 0.8B | 77.78 | 78.78 | 76.78 | 78.76 | 90.00 | 80.14 | 70.95 | 49.31 | 5.99 |
| StartLux 0.8B Instant | 76.09 | 76.48 | 75.70 | 77.10 | 88.88 | 78.50 | 74.20 | 49.85 | 3.58 |
| Karpo Decision 0.8B | 73.76 | 73.61 | 73.90 | 76.18 | 88.27 | 74.01 | 68.95 | 48.53 | 2.34 |
| FRIDA-Decisions | 62.60 | 72.50 | 52.71 | 60.77 | 83.87 | 89.12 | 40.60 | 50.75 | 12.01 |
| Vela Pico 150M | 61.50 | 54.27 | 68.73 | 65.44 | 82.64 | 55.10 | 63.45 | 35.42 | 8.76 |
| Tasksource Decider Nano | (datos truncados en la informacion proporcionada) | | | | | | | | |

Interpretación rápida: Kroha-decision, pese a ser el más pequeño de su grupo (71,7M frente a 150M–0,8B), queda por encima de FRIDA-Decisions y Vela Pico 150M en macro-media, y su principal ventaja es la calibración (ECE 2,39), solo superada por Karpo Decision 0.8B (2.34) y T-Decision-1-0.8B (0.59). En "Razvilka" queda por debajo de FRIDA-Decisions, y en el bloque "Jev" y "Zero" bastante por debajo de los modelos de 0,8B. En benchmarks clásicos (MMLU, HumanEval, GSM8K) no se han publicado resultados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada como cifra explícita. Dado un modelo de 71,7M de parámetros en BF16 (~143 MB de pesos) más el sobrecoste de KV cache y activaciones, se puede inferir en menos de 1 GB de VRAM; en cuantización a 8 bits o 4 bits ocuparía decenas de MB.
- GPU recomendadas: no se han publicado recomendaciones oficiales. Por tamaño, cualquier GPU consumer actual (RTX 3060/4060 en adelante, incluso RTX 3050) cabe con margen amplio; una A100 o H100 sería sobredimensionada salvo por throughput masivo en lotes grandes.
- Cabe en consumer GPU y también en CPU (con latencia mayor). Con un modelo de esta escala, es viable ejecutarlo en un portátil sin GPU dedicada para tareas de baja concurrencia.
- Opciones de despliegue: transformers con `trust_remote_code=True` (necesario por `custom_code`). vLLM, llama.cpp, Ollama o TGI no tienen soporte oficial documentado en la información disponible; Ollama/llama.cpp requerirían conversión a GGUF no publicada por el autor.
- Latencia y throughput: no se han publicado cifras. En una GPU consumer se esperan latencias del orden de decenas de milisegundos por petición con secuencias cortas; en CPU pueden ser del orden de cientos de ms.

## Comparativa con modelos similares

La comparativa siguiente se centra en los modelos de decisión en inglés y ruso presentes en la evaluación del autor:

| Modelo | Parámetros | Contexto | Resultado principal (Macro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kroha-decision | 71,7M | no disponible | 64,58 | cc-by-4.0 | Hugging Face |
| T-Decision-1-0.8B | 0,8B | no disponible | 79,82 | no disponible en la información | Hugging Face |
| Adjudex 0.8B v6 | 0,8B | no disponible | 78,33 | no disponible en la información | Hugging Face |
| GLiDE 0.8B | 0,8B | no disponible | 77,78 | no disponible en la información | Hugging Face |
| StartLux 0.8B Instant | 0,8B | no disponible | 76,09 | no disponible en la información | Hugging Face |
| Karpo Decision 0.8B | 0,8B | no disponible | 73,76 | no disponible en la información | Hugging Face |
| FRIDA-Decisions | no disponible en la información | no disponible | 62,60 | no disponible en la información | Hugging Face |
| Vela Pico 150M | 150M | no disponible | 61,50 | no disponible en la información | Hugging Face |

Kroha-decision es el modelo más pequeño de la comparativa (71,7M) y queda por debajo de los 0,8B en rendimiento bruto (hasta 15 puntos de macro-media de diferencia con T-Decision), pero compensa con un ECE muy competitivo (2,39 frente a 12,01 de FRIDA o 5,99 de GLiDE) y una huella de almacenamiento de 0,3 GB. Alternativas con al menos diez veces más parámetros rinden claramente mejor, por lo que la elección depende de si el despliegue requiere el mínimo tamaño o si se puede asumir un modelo de 0,8B.

## Limitaciones y advertencias

- El modelo solo puntúa entre 2 y 26 opciones; usos fuera de ese rango (1 opción, más de 26, generación libre) no están soportados según la model card.
- No es un generador de texto: no debe emplearse para redactar respuestas ni para chat abierto, pese a que hereda del base d0rj/Kroha-it-general.
- Cobertura lingüística limitada a inglés y ruso; el rendimiento en otras lenguas no está evaluado y probablemente sea deficiente.
- Riesgo moderado de alucinación en decisiones: aunque el ECE es bajo, en la dimensión "Jev" el modelo obtiene 47,10 frente a 74,20 de modelos de 0,8B, lo que sugiere un rendimiento claramente inferior en algunos subtipos de tarea de decisión.
- No se reportan resultados en benchmarks generales (MMLU, HumanEval, GSM8K); cualquier expectativa de capacidades generalistas debe considerarse no validada.
- La licencia CC-BY 4.0 permite uso comercial con atribución; sin embargo, se recomienda revisar la cadena completa de licencias de los datasets de entrenamiento (varios con licencias mixtas o no comerciales) si el producto se comercializa en jurisdicciones exigentes.
- Requiere `trust_remote_code=True` por `custom_code`; esto implica auditar o confiar en el código de implementación del modelo antes de ejecutarlo en producción.
- La información sobre el teacher, contexto y configuración de cuantización no está publicada.
- Al ser un modelo publicado en diciembre de 2026 con 0 descargas y 0 likes en el momento de esta ficha, la madurez comunitaria y soporte de la comunidad todavía son incipientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d0rj/Kroha-decision
- Model card en ruso: https://huggingface.co/d0rj/Kroha-decision/blob/main/README.ru.md
- Modelo base: https://huggingface.co/d0rj/Kroha-it-general
- T-Decision-1-0.8B: https://huggingface.co/t-tech/T-Decision-1-0.8B
- Adjudex 0.8B v6: https://huggingface.co/newsbang/adjudex-0.8b-v6
- GLiDE 0.8B: https://huggingface.co/fastino/GLiDE-0.8B
- StartLux 0.8B Instant: https://huggingface.co/startlux-models/StartLux-Decision-v1.1-0.8B-Instant
- Karpo Decision 0.8B: https://huggingface.co/MachinePulseAI/karpo-decision-0.8B
- FRIDA-Decisions: https://huggingface.co/ai-forever/FRIDA-Decisions
- Vela Pico 150M: https://huggingface.co/vllm-sr/vela3.1-pico-150m
