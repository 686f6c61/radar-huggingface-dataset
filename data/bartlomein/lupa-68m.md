# bartlomein/lupa-68m

## Resumen

Lupa 68M es un reranker (cross-encoder) de código abierto de 68 millones de parámetros, desarrollado por el usuario independiente bartlomein. Su función es puntuar y reordenar fragmentos de código recuperados por un motor de búsqueda, de forma que un agente de programación reciba en primer lugar los archivos o fragmentos más relevantes para la tarea. Está entrenado a partir de Ettin Reranker 68M v1 de cross-encoder, un modelo basado en arquitectura ModernBERT.

El modelo se distribuye como un ajuste fino del reranker base para el dominio de código, con entrada de una pregunta y un fragmento compuesto por ruta de archivo más código, y salida de una puntuación única por fragmento. Tiene una ventana máxima de 1.024 tokens (pregunta y código juntos), licencia Apache-2.0 y un tamaño de repositorio de 0,3 GB, lo que permite ejecutarlo en local en un portátil sin clave de API.

Su relevancia reside en el coste: según la evaluación publicada por el autor junto al motor de búsqueda Oko, el uso del tapón Lupa reduce entre un 22 % y un 33 % los tokens consumidos por agente en SWE-bench Verified y entre un 18 % y un 26 % el coste por fallo en el mismo conjunto, con una tasa de resolución de fallos prácticamente idéntica. En el Agent Retrieval Bench, el ajuste eleva el MRR de 0,208 (modelo base) a 0,420.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en ModernBERT (base: cross-encoder/ettin-reranker-68m-v1) |
| Parametros totales | 68.144.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (pregunta y código concatenados) |
| Tipos de cuantizacion | no disponible (el repositorio distribuye pesos en safetensors) |
| Idiomas soportados | inglés y código |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-ranking |
| Libreria | sentence-transformers |
| Tamano del repositorio | 0,3 GB (273 MB según la model card) |
| Modelo base | cross-encoder/ettin-reranker-68m-v1 (fine-tune) |
| Descargas y likes (metadatos Hub) | 34 descargas, 0 likes |
| Fechas (creado / actualizado) | 2026-12-22 / 2026-12-26 |

## Arquitectura y entrenamiento

Lupa 68M es un cross-encoder de 68 millones de parámetros derivado de Ettin Reranker 68M v1, un modelo comercializado por cross-encoder y construido sobre la arquitectura ModernBERT. En un cross-encoder, la pregunta y cada candidato se procesan de forma conjunta en una única pasada del transformer, lo que produce una puntuación de relevancia contextualizada por par (pregunta, fragmento). La entrada esperada es una pregunta seguida de una ruta de archivo con su contenido de código; el modelo devuelve una puntuación por fragmento donde valores más altos indican mayor relevancia. El autor recomienda anteponer el prefijo `find code: ` cuando la pregunta es corta y pegar los errores o incidencias largas tal cual.

El entrenamiento consistió en un ajuste fino sobre el reranker base Ettin 68M v1 dirigido al dominio de código. Los detalles concretos del proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO, hiperparámetros y régimen de aprendizaje) no están disponibles en la información proporcionada. El autor sí publica los registros de evaluación completos en un dataset de Hugging Face (lupa-68m-eval-runs) y un informe de evaluación en formato Markdown. En el Agent Retrieval Bench, el ajuste mejora el MRR de 0,208 a 0,420, lo que indica que el dominio de entrenamiento especializó al modelo en recuperación de código para agentes.

## Capacidades

- Ranking de fragmentos de código: puntúa pares (pregunta, fragmento) y permite ordenar los resultados de una búsqueda por palabras clave o embeddings.
- Recuperación para agentes de programación: se integra como etapa de reordenación en el motor de búsqueda Oko y puede usarse de forma independiente con `sentence-transformers`.
- Entrada de errores e incidencias largas: el autor indica que las descripciones de errores e issues extensas pueden pegarse directamente como pregunta.
- Funcionamiento en local sin clave de API: el modelo se ejecuta en un portátil.
- Compatibilidad con Text Embeddings Inference (endpoints compatibles) y con la API `CrossEncoder` de `sentence-transformers`.
- Generación de texto: no aplica; el modelo solo emite puntuaciones de relevancia, no texto.
- Soporte de tool calling / function calling: no disponible (no es una capacidad de un reranker).
- Capacidades multilingües: limitadas a inglés y código; sin fila específica para español­­.
- No dispone de modo de razonamiento ni capacidades de visión o audio.

## Casos de uso

- Búsqueda de código para agentes de programación: el agente lanza una consulta al motor de búsqueda, que recupera una lista amplia de fragmentos candidatos; Lupa puntúa todos los candidatos y reordena para entregar al agente solo los primeros (en Oko, el top 3). Según el autor, en Oko con Lupa se recuperan 60 fragmentos por búsqueda y se pasa al agente el top 3; el coste por fallo en SWE-bench Verified baja a 4,8 centavos, frente a 6,2 del agente solo.
- Reducción de coste por tarea en pipelines de corrección de errores: al entregar al agente solo fragmentos relevantes, disminuyen los tokens y las llamadas a herramientas. En las mediciones del autor con GPT-6.2 Sol, los tokens caen entre un 26 % y un 35 % y las llamadas a herramientas entre un 52 % y un 62 % en SWE-bench Verified, ContextBench y SWE-bench Multilingual.
- Búsqueda de código asistida en el IDE o en el terminal: el usuario escribe una pregunta como "¿dónde se mapean los códigos de estado HTTP a frases de razón?" y Lupa ordena los fragmentos por relevancia.
- Reranking en un servicio de búsqueda propio con Text Embeddings Inference: los endpoints compatibles permiten desplegar el cross-encoder en un servidor de inferencia.
- Integración en pipelines de CI/CD o herramientas de revisión de código: reordenar resultados de búsqueda para localizar archivos relacionados con un fallo de test antes de ejecutar un agente de corrección automática.
- Evaluación de calidad de recuperación: el autor publica el dataset de ejecuciones (lupa-68m-eval-runs) y el informe de evaluación para reproducir los resultados en el Agent Retrieval Bench con 345 preguntas (MRR 0,420, Recall@20 0,648, BCY@8k 0,511).
- Filtro previo a la generación de código: Lupa puede actuar como primera etapa para separar fragmentos relevantes de código de ruido (tests, utilidades) antes de pasar contexto a un modelo generador.

## Benchmarks y rendimiento

El autor publica resultados de campo (con el agente solo frente al agente con Oko y Lupa) y del Agent Retrieval Bench. No se han publicado resultados de benchmarks académicos estándar como MMLU, HumanEval o GSM8K en la información disponible.

| Conjunto | Agente solo | Con Oko + Lupa | Tokens | Llamadas a herramientas | Coste | Tiempo |
|---|---|---|---|---|---|---|
| GPT-6.2 Sol / SWE-bench Verified | 80,8 % | 80,6 % | −33 % | −62 % | −22 % | −17 % |
| GPT-6.2 Sol / ContextBench | 59,4 % | 63,4 % | −26 % | −52 % | −18 % | −13 % |
| GPT-6.2 Sol / SWE-bench Multilingual | 77,1 % | 74,7 % | −35 % | −55 % | −22 % | −16 % |
| Gemini 4 Neon / SWE-bench Verified | 86,6 % | 86,2 % | −18 % | −24 % | −12 % | −7 % |
| Gemini 4 Neon / ContextBench | 56,5 % | 56,5 % | −17 % | −22 % | −10 % | −6 % |
| Gemini 4 Neon / SWE-bench Multilingual | 83,9 % | 82,9 % | −20 % | −24 % | −11 % | −8 % |

Comparativa de rankers a través de Oko en SWE-bench Verified (tasa de resolución aproximadamente 80 % en todos: Lupa 79,5 %–80,7 %):

| Ranker | Coste por fallo |
|---|---|
| Lupa 68M | 4,8 céntimos |
| Jev 1.16 | 5,0 céntimos |
| Gemini Decision 2 | 5,4 céntimos |
| Oko solo (sin ranker) | 5,4 céntimos |
| OpenAI (sin nombre de modelo en la información) | 5,9 céntimos |
| Agente solo (sin Oko) | 6,2 céntimos |
| Clef 2 | 6,7 céntimos |

Agent Retrieval Bench (345 preguntas, métricas MRR / Recall@20 / BCY@8k):

| Ranker o herramienta | MRR | Recall@20 | BCY@8k |
|---|---|---|---|
| Gemini Decision 2 | 0,463 | 0,680 | 0,572 |
| Lupa 68M | 0,420 | 0,648 | 0,511 |
| Clef 2 | 0,394 | 0,637 | 0,475 |
| Jev 1.16 | 0,378 | 0,681 | 0,493 |
| OpenAI (sin nombre de modelo en la información) | 0,377 | 0,618 | 0,477 |
| Qwen3-Embedding-4B | 0,238 | 0,631 | 0,341 |
| Qwen3-Embedding-8B | 0,234 | 0,703 | 0,373 |
| pplx-embed-v1-4b | 0,227 | 0,607 | 0,355 |
| RepoMap | 0,216 | 0,633 | 0,379 |
| nomic-embed-code | 0,199 | 0,524 | 0,278 |
| jina-code-embeddings-0.5b | 0,191 | 0,482 | 0,278 |
| Oko solo (sin ranker) | 0,188 | 0,421 | no disponible |

El modelo base Ettin Reranker 68M v1 obtuvo 0,208 MRR en el mismo benchmark antes del ajuste. El autor advierte que estas cifras provienen de sus propias ejecuciones y que pruebas más pequeñas con otros agentes y modelos ahorraron menos, y a veces nada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato publicado. Con 68,1 millones de parámetros en fp32 serían unos 0,27 GB de pesos; en fp16/bf16 unos 0,14 GB; en cuantización de 8 bits unos 0,07 GB. El repositorio ocupa 0,3 GB en safetensors.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre es suficiente; no se publican recomendaciones específicas de A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: sí, cabe en prácticamente cualquier GPU de consumo moderna e incluso en portátiles sin GPU dedicada para inferencia por lotes moderados.
- Opciones de despliegue: `sentence-transformers` con la clase `CrossEncoder`; Text Embeddings Inference (etiqueta `text-embeddings-inference` y compatibilidad de endpoints); integración en Oko (`brew install bartlomein/tap/oko`, seguido de `oko setup --client opencode`, `claude`, `codex`, `cursor`, `pi` o `all`). No se mencionén llama.cpp ni Ollama en la información disponible.
- Latencia y throughput: el autor publica 42,6 segundos por fallo con Lupa dentro del bucle completo del agente, frente a 39,8–41,7 segundos con rankers en la nube y 51,4 segundos del agente solo; no se publica latencia aislada del modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | MRR (Agent Retrieval Bench) | Coste por fallo (SWE-bench Verified vía Oko) | Licencia / disponibilidad |
|---|---|---|---|---|---|---|
| Lupa 68M | Cross-encoder de código, open | 68 M | 1.024 tokens | 0,420 | 4,8 céntimos | Apache-2.0, pesos abiertos en HF |
| Jev 1.16 | Reranker alojado (TypeSafe) | no disponible | no disponible | 0,378 | 5,0 céntimos | Alojado, no abierto |
| Gemini Decision 2 | Ranker alojado (Gemini) | no disponible | no disponible | 0,463 | 5,4 céntimos | Alojado, propietario |
| Clef 2 | Ranker alojado | no disponible | no disponible | 0,394 | 6,7 céntimos | Alojado, no disponible detalles |
| Oko solo (sin ranker) | Motor de búsqueda | no disponible | no disponible | 0,188 | 5,4 céntimos | Oko en GitHub |
| Qwen3-Embedding-4B / 8B | Embeddings de código | 4 B / 8 B | no disponible | 0,238 / 0,234 | no disponible | no disponible en la información |

En resumen: Lupa es el único de la comparativa con pesos abiertos y 68 M de parámetros, ofreciendo el coste por fallo más bajo en las pruebas del autor, aunque Gemini Decision 2 obtiene mejor MRR y Recall@20. Open AI (nombre genérico en la información) y Clef 2 quedan por detrás en coste.

## Limitaciones y advertencias

- El modelo solo puntúa relevancia; no genera texto ni resuelve tareas por sí mismo, por lo que debe integrarse con un motor de búsqueda y un agente.
- Ventana de contexto de 1.024 tokens: los fragmentos de código largos deben recortarse o dividirse, y la pregunta más el fragmento deben caber juntos.
- Idiomas: solo inglés y código; sin soporte declarado para español.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el modelo no genera texto, por lo que no aplica de forma directa; el riesgo está en reordenar mal y entregar al agente fragmentos irrelevantes.
- El autor advierte que sus resultados son ejecuciones propias y que pruebas más pequeñas con otros agentes y modelos ahorraron menos, y a veces nada.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; sin restricciones adicionales conocidas.
- En las evaluaciones por conjuntos, la tasa de resolución de fallos baja ligeramente en algunos casos (por ejemplo, SWE-bench Multilingual con GPT-6.2 Sol cae de 77,1 % a 74,7 %); el modelo prioriza ahorro de coste sobre exactitud marginal.
- Los detalles de entrenamiento (datos utilizados, licencia de los dataset o procedencia del corpus) no están disponibles, lo que limita la evaluación de riesgos de datos.
- Fecha de creación 2026-12-22 y 34 descargas en el Hub en el momento de la consulta: proyecto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bartlomein/lupa-68m
- Repositorio Oko en GitHub: https://github.com/bartlomein/oko
- Informe de evaluación: https://huggingface.co/datasets/bartlomein/lupa-68m-eval-runs/blob/main/EVALUATION.md
- Dataset de ejecuciones de evaluación: https://huggingface.co/datasets/bartlomein/lupa-68m-eval-runs
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-68m-v1
- Agent Retrieval Bench: https://github.com/eyuansu62/agent-retrieval-bench
