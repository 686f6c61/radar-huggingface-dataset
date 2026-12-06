# flintglass/PrismSQL-35B-A3B-v2

## Resumen

PrismSQL-35B-A3B-v2 es un modelo especializado en text-to-SQL para SQLite desarrollado por flintglass, un ajuste fino del modelo base Qwen/Qwen3.6-35B-A3B. Su proposito es convertir esquemas de bases de datos y preguntas en lenguaje natural en consultas SQL ejecutables, con especial enfasis en SQL analitico complejo: CTEs multi-paso, funciones de ventana, subconsultas correlacionadas, joins multiples y operaciones de conjuntos.

La arquitectura es un transformer de tipo mixture-of-experts (MoE) con 35.951.822.704 parametros totales y aproximadamente 3B parametros activos por token, lo que le permite decodificar a velocidad de un modelo de 3B manteniendo la capacidad de un modelo de 36B. El entrenamiento se realizo mediante RLVR (reinforcement learning con verificacion por ejecucion) puramente on-policy, usando PPO-clipped GRPO y ejecutando cada consulta generada contra bases SQLite reales para calcular la recompensa.

El modelo es relevante porque alcanza un 85,09% de precision de ejecucion en una macro-media de 1.717 consultas live-SQLite, con un 88,28% en el conjunto OOD PrismSQL-Hard, superando a su propio PrismSQL-9B-v2 en 10,60 puntos con velocidad de decodificacion de clase 3B. Se distribuye bajo licencia Apache-2.0 y esta pensado como componente de un stack agente/RAG de codigo abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), derivado de Qwen/Qwen3.6-35B-A3B |
| Parametros totales | 35.951.822.704 |
| Parametros activos | Aproximadamente 3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q5_K_M (repo separado); pesos originales en bfloat16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.6-35B-A3B, un transformer MoE con unos 36B parametros totales y aproximadamente 3B activos por token. El ajuste fino se realizo con RLVR (reinforcement learning from verifiable rewards) puramente on-policy: cada consulta SQL generada se ejecuta contra una base de datos SQLite real y la recompensa se calcula a partir de la coincidencia del conjunto de resultados. El algoritmo de optimizacion es PPO-clipped GRPO (group relative policy optimization con recorte tipo PPO).

El entrenamiento combino cargas de trabajo SQLite estandar con el corpus flintglass/PrismSQL-Hard-Corpus, orientado a consultas analiticas de varios pasos. La evaluacion se realizo con decodificacion greedy (temperature=0.0) y etiquetas think desactivadas (enable_thinking=False), midiendo precision de ejecucion live-SQLite, porcentaje de SQL crudo ejecutable y numero medio de tokens generados. El modelo base es Apache-2.0, y el modelo resultante conserva esa licencia.

## Capacidades

- Generacion de SQL ejecutable para SQLite a partir de esquema y pregunta en lenguaje natural.
- Razonamiento analitico SQL: CTEs multi-paso, funciones de ventana, subconsultas correlacionadas, joins multiples, operaciones de conjunto y agregaciones complejas.
- Salida de solo SQL (sin explicaciones) cuando se le indica via system prompt; alta tasa de SQL crudo ejecutable (100,0% en las suites evaluadas).
- Salida compacta: 26,4 tokens medios en la suite original y 106,4 en consultas analiticas complejas.
- Soporte de chat template con parametro enable_thinking (etiquetas think) desactivable.
- Capacidad multimodal declarada por la libreria (image-text-to-text / AutoModelForImageTextToText), aunque la model card no detalla uso de vision.
- No se documenta soporte de tool calling, function calling ni comportamiento agente multi-paso mas alla de la generacion de SQL.
- Capacidades multilingues limitadas al ingles segun la metadata del modelo.

## Casos de uso

- Asistente de analitica self-service: el modelo traduce preguntas de negocio en lenguaje natural a SQL analitico sobre esquemas SQLite, adecuado por su 97,50% en multiple_joins y 91,18% en set_operations.
- Generacion de informes automatizados: consultas con funciones de ventana y agregaciones complejas (83,61% y 82,20% respectivamente) para construir dashboards o extraer metricas periodicas.
- Integracion en pipelines de datos: generacion de SQL ejecutable con el 100,0% de SQL crudo valido, lo que reduce la necesidad de saneamiento o reintentos antes de ejecutar.
- Herramienta de desarrollo para analistas: autocompletado o generacion de consultas complejas sobre esquemas existentes, con salida directa sin explicaciones para pegar en el cliente SQLite.
- Componente de stack agente/RAG: al formar parte del Flintglass Prism Open-Source Agent & RAG Stack, puede actuar como modulo de traduccion pregunta-a-SQL dentro de un agente mayor.
- Despliegue en hardware modesto: gracias a sus 3B parametros activos y a las cuantizaciones GGUF Q4_K_M/Q5_K_M, es viable para servir consultas SQL en entornos con recursos limitados manteniendo precision de clase 36B.
- Evaluacion y benchmarking interno: util como referencia de text-to-SQL SQLite en pruebas de regresion de pipelines de datos o comparativas de modelos.

## Benchmarks y rendimiento

Evaluacion live-SQLite con decodificacion greedy (temperature=0.0, enable_thinking=False), ejecutando cada consulta contra bases SQLite reales:

| Suite | Consultas | Precision de ejecucion | SQL crudo ejecutable | Tokens medios |
|---|---:|---:|---:|---:|
| Suite de test original PrismSQL | 1.000 | 81,90% (+0,80 pts vs base) | 100,0% | 26,4 |
| OOD PrismSQL-Hard (analitico) | 717 | 88,28% | 100,0% | 106,4 |
| Macro-media de 2 suites | 1.717 | 85,09% | 100,0% | — |

Desglose por categoria en PrismSQL-Hard (717 consultas OOD):

| Categoria | Precision de ejecucion |
|---|---:|
| multiple_joins (160) | 97,50% |
| set_operations (68) | 91,18% |
| correlated_subqueries (129) | 88,37% |
| cte_multi_step (120) | 85,00% |
| window_functions (122) | 83,61% |
| complex_aggregation (118) | 82,20% |

Comparativa citada en la model card: supera a PrismSQL-9B-v2 (77,68% en PrismSQL-Hard) en +10,60 puntos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 72 GB para los pesos completos (tamano del repo: 71,9 GB), mas overhead de activaciones y KV cache; requiere multiples GPU o GPU de gran memoria.
- Cuantizaciones GGUF Q4_K_M y Q5_K_M disponibles en flintglass/PrismSQL-35B-A3B-v2-GGUF, que reducen sustancialmente el requisito de VRAM (el valor exacto no se detalla en la informacion disponible).
- GPU recomendadas para bf16: A100 80GB, H100 80GB o configuraciones multi-GPU; para cuantizaciones GGUF, GPU consumer de gama alta con VRAM suficiente segun la cuantizacion.
- Al ser un MoE con unos 3B parametros activos, el throughput de decodificacion es de clase 3B, lo que favorece el despliegue en entornos con recursos limitados frente a un modelo denso de 36B.
- Opciones de despliegue: transformers (soporte nativo, AutoModelForImageTextToText), llama.cpp/Ollama mediante los GGUF publicados; vLLM y TGI no se mencionan explicitamente en la informacion disponible.
- Latencia y throughput exactos: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision text-to-SQL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSQL-35B-A3B-v2 | 35,95B totales / ~3B activos | no disponible | 85,09% macro (1.717 consultas); 88,28% PrismSQL-Hard | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| PrismSQL-9B-v2 | no disponible (9B nominal) | no disponible | 77,68% en PrismSQL-Hard | no disponible | Hugging Face (citado en la model card) |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B totales / ~3B activos | no disponible | 81,10% en suite original PrismSQL | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos text-to-SQL comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en SQLite: no se documenta soporte para otros dialectos SQL (PostgreSQL, MySQL, etc.).
- Solo soporta ingles segun la metadata del modelo; las preguntas en otros idiomas pueden degradar la calidad.
- La longitud de contexto no esta documentada, lo que dificulta planificar el uso con esquemas de base de datos muy grandes.
- Riesgo de alucinacion en esquemas desconocidos o preguntas ambiguas; aunque el SQL crudo es ejecutable en el 100,0% de los casos evaluados, la correccion semantica no es total (81,90% en la suite original).
- Rendimiento inferior en categorias como complex_aggregation (82,20%) y window_functions (83,61%) frente a joins multiples (97,50%).
- El modelo esta disenado para generar solo SQL; no se documentan capacidades de explicacion, tool calling ni razonamiento agente.
- Aunque la licencia es Apache-2.0 y permite uso comercial, conviene verificar las condiciones del modelo base Qwen3.6-35B-A3B y de las cuantizaciones GGUF.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su validacion por la comunidad es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismSQL-35B-A3B-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismSQL-35B-A3B-v2-GGUF
- Modelo hermano PrismCode-35B-A3B-v2: https://huggingface.co/flintglass/PrismCode-35B-A3B-v2
- Coleccion Flintglass Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
