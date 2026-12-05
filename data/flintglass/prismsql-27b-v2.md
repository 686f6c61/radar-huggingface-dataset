# flintglass/PrismSQL-27B-v2

## Resumen

PrismSQL-27B-v2 es un modelo de generación de SQL especializado en text-to-SQL sobre SQLite, desarrollado por flintglass. Se trata de un ajuste fino del modelo base Qwen/Qwen3.8-27B (27.781 millones de parámetros) entrenado mediante RLVR (Reinforcement Learning with Verifiable Rewards) con una variante de GRPO con recorte tipo PPO, en la que la recompensa se obtiene ejecutando cada consulta generada en bases de datos SQLite reales y comparando los conjuntos de resultados. El modelo se distribuye bajo licencia Apache-2.0.

El objetivo del modelo es convertir pares de esquema de base de datos y pregunta en lenguaje natural en consultas SQLite ejecutables, incluyendo consultas analíticas complejas con CTEs multi-paso, funciones de ventana, subconsultas correlacionadas, joins múltiples, operaciones de conjuntos y agregaciones complejas. Según la model card, alcanza un 90,38 % de precisión de ejecución en el conjunto OOD PrismSQL-Hard (717 consultas) y un 82,00 % en el conjunto original PrismSQL (1.000 consultas), con una media de dos suites del 86,19 %.

La relevancia actual del modelo reside en su enfoque de entrenamiento verificado por ejecución real (no solo por coincidencia de texto) y en la reducción del 30 % en tokens de salida respecto al modelo base (de 152,2 a 106,4 tokens medios en la suite difícil), lo que abarata la inferencia en pipelines de generación de SQL. El modelo se integra en el stack Prism de flintglass, que incluye cuantizaciones GGUF y un leaderboard propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; se usa la clase `AutoModelForImageTextToText` de transformers) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q6_K (repositorio separado); bfloat16 en el repo principal |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer de 27.781 millones de parámetros, y se ajusta mediante RLVR puramente on-policy. La recompensa es verificable: cada consulta generada se ejecuta contra bases de datos SQLite reales y se compara el conjunto de resultados con el esperado. El algoritmo de optimización es una variante de GRPO con recorte tipo PPO (PPO-Clipped GRPO). El entrenamiento combina cargas de trabajo SQLite estándar con el corpus flintglass/PrismSQL-Hard-Corpus, que contiene consultas con CTEs multi-paso, funciones de ventana, subconsultas correlacionadas, joins multi-tabla, operaciones de conjuntos y agregaciones complejas.

La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset más allá de la referencia al corpus. Tampoco se documentan fases de RLHF o DPO adicionales. La innovación técnica destacable es el uso de ejecución real en SQLite como señal de recompensa, lo que penaliza consultas sintácticamente plausibles pero no ejecutables o con resultados incorrectos; según la model card, el 100 % de las consultas generadas en la suite difícil son SQL ejecutable en bruto. La evaluación se realizó con decodificación greedy (`temperature=0.0`, `enable_thinking=False`).

## Capacidades

- Generación de consultas SQLite ejecutables a partir de un esquema de base de datos y una pregunta en lenguaje natural.
- Manejo de consultas analíticas complejas: CTEs multi-paso, funciones de ventana, subconsultas correlacionadas, joins múltiples, operaciones de conjuntos y agregaciones complejas.
- Salida restringida a SQL puro (sin explicaciones) cuando se usa el prompt de sistema recomendado; la model card reporta un 100 % de SQL ejecutable en bruto en la suite difícil.
- Modo de conversación mediante plantilla de chat (`apply_chat_template`) con soporte de la bandera `enable_thinking=False`.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (thinking) en la información disponible.
- Capacidad multilingüe limitada al inglés (idioma declarado: `en`).

## Casos de uso

- Asistentes de análisis de datos sobre SQLite: el modelo traduce preguntas de negocio en lenguaje natural a consultas ejecutables sobre esquemas SQLite embebidos, adecuado para aplicaciones de análisis local o de escritorio donde no hay un servidor SQL dedicado.
- Generación de SQL en pipelines de BI y ETL: integración en flujos que reciben un esquema y una pregunta y necesitan una consulta lista para ejecutar, con la ventaja de la reducción del 30 % en tokens de salida que abarata el coste por consulta.
- Herramientas de autocompletado y asistencia SQL en IDE: el modelo produce SQL ejecutable de forma consistente, lo que reduce la fricción de corregir sintaxis antes de ejecutar.
- Evaluación y benchmarking interno de text-to-SQL: el modelo y su leaderboard asociado sirven como referencia para comparar otros generadores de SQL sobre SQLite con métricas de ejecución real.
- Generación de consultas analíticas complejas en informes: para informes que requieren window functions y CTEs multi-paso, el modelo muestra precisiones del 83,61 % y 85,00 % respectivamente en la suite difícil.
- Prototipado de agentes de datos: al devolver SQL puro y ejecutable, el modelo se puede encadenar con un ejecutor SQLite dentro de un agente que itera sobre resultados, aunque el soporte de multi-step reasoning no está documentado explícitamente.
- Educación y formación en SQL: generación de consultas de referencia para ejercicios con esquemas SQLite, con la cautela de que el modelo solo está entrenado en inglés.

## Benchmarks y rendimiento

Resultados de precisión de ejecución en SQLite real reportados en la model card (decodificación greedy, `enable_thinking=False`):

| Modelo | PrismSQL original (1.000) | PrismSQL-Hard OOD (717) | Media 2 suites | Tokens medios en Hard | SQL ejecutable en bruto (Hard) |
|---|---:|---:|---:|---:|---:|
| Qwen/Qwen3.8-27B (base, NoThink) | 79,50 % | 90,52 % | 85,01 % | 152,2 | no disponible |
| flintglass/PrismSQL-27B (v1) | 81,90 % | 89,26 % | 85,58 % | 103,8 | no disponible |
| flintglass/PrismSQL-27B-v2 | 82,00 % | 90,38 % | 86,19 % | 106,4 | 100,0 % |

Desglose por categoría en PrismSQL-Hard (717 consultas OOD) para PrismSQL-27B-v2:

| Categoría | Consultas | Precisión de ejecución |
|---|---:|---:|
| multiple_joins | 160 | 96,88 % |
| set_operations | 68 | 94,12 % |
| correlated_subqueries | 129 | 91,47 % |
| complex_aggregation | 118 | 89,83 % |
| cte_multi_step | 120 | 85,00 % |
| window_functions | 122 | 83,61 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55,6 GB solo para pesos (tamaño del repo), más overhead de activaciones y caché KV; se recomienda al menos 64 GB de VRAM para inferencia cómoda.
- Cuantizaciones GGUF disponibles (Q4_K_M, Q5_K_M, Q6_K) en el repositorio flintglass/PrismSQL-27B-v2-GGUF; Q4_K_M reduce sustancialmente el requisito de memoria y permite despliegue en GPUs de consumo con suficiente VRAM.
- GPUs recomendadas: A100 80 GB, H100 80 GB o H200 para bfloat16 sin cuantización; en consumer, GPUs con 24 GB o más (RTX 3090, RTX 4090) pueden ejecutar cuantizaciones Q4_K_M o Q5_K_M con contexto limitado.
- Opciones de despliegue: transformers (según la model card), llama.cpp u Ollama mediante los GGUF publicados; vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponibles. La model card solo reporta la longitud media de salida (106,4 tokens en la suite difícil, 27,9 tokens medios en la suite original), lo que reduce el coste por consulta frente al modelo base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión de ejecución (PrismSQL-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismSQL-27B-v2 | 27,78 B | no disponible | 90,38 % | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| flintglass/PrismSQL-27B (v1) | no disponible | no disponible | 89,26 % | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27,78 B | no disponible | 90,52 % | Apache-2.0 | Hugging Face |
| flintglass/PrismSQL-9B-v2 | no disponible | no disponible | 77,68 % | Apache-2.0 | Hugging Face |

La comparativa se limita a los modelos incluidos en la propia model card; no se dispone de datos de otros modelos text-to-SQL de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado y declarado únicamente para inglés; no se garantiza un comportamiento correcto con preguntas en castellano u otros idiomas.
- El dominio está restringido a SQLite: no se ha validado su comportamiento en PostgreSQL, MySQL, SQL Server u otros dialectos SQL.
- Riesgo de alucinación: aunque la model card reporta un 100 % de SQL ejecutable en bruto en la suite difícil, la precisión de ejecución no es del 100 % (90,38 % en Hard, 82,00 % en el conjunto original), por lo que algunas consultas pueden ejecutarse pero devolver resultados incorrectos.
- Las categorías con peor rendimiento son window_functions (83,61 %) y cte_multi_step (85,00 %), por lo que conviene revisar consultas de ese tipo en producción.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a esquemas malformados o preguntas ambiguas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.8-27B debe verificarse por separado; la model card indica que el entrenamiento parte de una base Apache-2.0.
- El modelo no soporta tool calling ni agentes multi-paso de forma documentada; su uso en pipelines de agentes requiere orquestación externa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismSQL-27B-v2
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismSQL-27B-v2-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus
- Leaderboard PrismBench: https://huggingface.co/spaces/flintglass/PrismBench-Leaderboard
- Colección del stack Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
