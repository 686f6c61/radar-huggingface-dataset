# flintglass/Gemma-4-E4B-PrismSQL

## Resumen

Gemma-4-E4B-PrismSQL es un ajuste fino (fine-tuning) especializado en text-to-SQL analítico sobre el modelo multimodal `google/gemma-4-e4b-it`, publicado por el usuario flintglass bajo licencia Apache-2.0. Su proposito es convertir un modelo de proposito general de 7.941.100.832 parametros en un generador de consultas SQLite ejecutables, orientado a entornos de borde (edge) donde el coste computacional y la huella de memoria son criticos. El modelo resuelve el problema de la baja precision de los LLM genericos en SQL analitico complejo (CTEs multi-paso, funciones de ventana, subconsultas correlacionadas, joins multiples), un escenario habitual en herramientas de business intelligence y agentes de datos.

La propuesta de valor se apoya en una mejora medida sobre bases de datos SQLite reales: +50,28 puntos de media en dos suites de evaluacion (1.717 consultas) y +75,45 puntos en el conjunto out-of-distribution `PrismSQL-Hard`, alcanzando un 86,33% de precision con SQL crudo ejecutable al 100%. El autor reporta que este modelo de 4B supera a su propio `PrismSQL-9B-v2` (77,68%) en el conjunto dificil, con menor longitud de salida (155,6 tokens de media frente a 191,1 del base).

El modelo conserva los encoders de vision y audio del Gemma-4 original congelados, por lo que mantiene la compatibilidad multimodal de la familia, aunque su entrenamiento se centra exclusivamente en la generacion de SQL. Esta pensado para despliegues ligeros (cuantizacion Q4_K_M de 5,0 GB) y para integrarse en pipelines de agentes y RAG del stack Prism del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Gemma-4 (image-text-to-text); encoders de vision y audio congelados |
| Parametros totales | 7.941.100.832 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (5,0 GB), Q5_K_M (5,4 GB), Q8_0 (7,5 GB); bfloat16 en transformers |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo separado `flintglass/Gemma-4-E4B-PrismSQL-GGUF`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-e4b-it`, un transformer multimodal de la familia Gemma-4 con capacidad de procesar imagen y texto. El ajuste fino se aplico sobre el corpus `flintglass/PrismSQL-Hard-Corpus`, compuesto por consultas verificadas contra bases de datos SQLite reales y con licencia Apache-2.0. El autor declara que los encoders de vision y audio permanecen congelados y sin modificar, de modo que la unica parte entrenada es la responsable de la generacion de texto/SQL. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal es el enfoque de evaluacion y entrenamiento sobre ejecucion real: cada consulta generada se ejecuta en SQLite y se compara el conjunto de resultados, en lugar de medir similitud textual. El modelo se evalua con decodificacion greedy (`temperature=0.0`) y `enable_thinking=False`, lo que sugiere que el autor prioriza respuestas directas y cortas (30,9 tokens de media en la suite original) frente a cadenas de razonamiento largas. No se detallan innovaciones arquitectonicas adicionales como atencion lineal o decodificacion especulativa.

## Capacidades

- Generacion de SQLite ejecutable a partir de un esquema de base de datos y una pregunta en lenguaje natural.
- SQL analitico complejo: CTEs multi-paso, funciones de ventana, subconsultas correlacionadas, joins de multiples tablas, operaciones de conjuntos (UNION, INTERSECT, EXCEPT) y agregaciones complejas.
- Salida de SQL crudo con tasa de ejecutabilidad del 100% en las dos suites evaluadas.
- Modo conversacional con plantilla de chat (`apply_chat_template`) y soporte de `enable_thinking=False` para respuestas directas.
- Compatibilidad multimodal heredada de Gemma-4 (vision y audio) al mantener los encoders congelados, aunque no se documenta su uso en tareas SQL.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el modelo esta orientado a generacion de una unica consulta por turno.
- Capacidades multilingues: limitadas al ingles.

## Casos de uso

- Business intelligence self-service: el modelo traduce preguntas de negocio en lenguaje natural a consultas SQLite analiticas con funciones de ventana y CTEs, permitiendo a analistas no tecnicos obtener resultados directamente de la base de datos sin escribir SQL.
- Agentes de datos en entornos edge: con cuantizacion Q4_K_M de 5,0 GB puede desplegarse en dispositivos con recursos limitados para generar consultas sobre bases SQLite locales, sin depender de la nube.
- Generacion de informes automatizados: a partir de un esquema y una pregunta, produce la consulta que alimenta dashboards o pipelines de reporting, con salida corta (30,9 tokens de media) que reduce coste de inferencia.
- Asistentes de analitica integrados en aplicaciones: el modelo se incorpora en un backend que recibe el esquema de la base de datos y la pregunta del usuario y devuelve SQL ejecutable, con la ventaja de su alta tasa de ejecutabilidad (100%).
- Migracion y validacion de consultas: util para generar consultas equivalentes sobre SQLite en procesos de refactorizacion o para comparar resultados entre motores, gracias a su entrenamiento sobre ejecucion real.
- Educacion y formacion en SQL: el modelo puede generar ejemplos de consultas complejas (joins multiples, subconsultas correlacionadas) a partir de descripciones, sirviendo como herramienta de aprendizaje.
- Pipelines de RAG sobre datos estructurados: integrado en el stack Prism del autor, el modelo actua como componente de traduccion pregunta-a-SQL dentro de un agente que recupera y sintetiza respuestas a partir de bases de datos.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy (`temperature=0.0`, `enable_thinking=False`) ejecutando cada consulta en SQLite real y comparando conjuntos de resultados:

| Modelo | Parametros | PrismSQL (1.000) | PrismSQL-Hard (717, OOD) | Media 2 suites | SQL crudo % | Tokens medios (orig / hard) |
|---|---:|---:|---:|---:|---:|---:|
| `google/gemma-4-e4b-it` (base) | E4B | 55,90% | 10,88% | 33,39% | 71,7% / 13,5% | 37,3 / 191,1 |
| `flintglass/PrismSQL-9B-v2` | 9B | 82,70% | 77,68% | 80,19% | no disponible | no disponible |
| **`flintglass/Gemma-4-E4B-PrismSQL`** | **E4B** | **81,00%** | **86,33%** | **83,67%** | **100,0% / 100,0%** | **30,9 / 155,6** |
| Delta vs base | — | +25,10 pts | +75,45 pts | +50,28 pts | +28,3 / +86,5 | -17% / -19% |

Desglose por categoria en `PrismSQL-Hard` (717 consultas OOD):

| Categoria | Base | Gemma-4-E4B-PrismSQL | Delta |
|---|---:|---:|---:|
| `multiple_joins` (160) | 0,00% | 92,50% | +92,50 pts |
| `window_functions` (122) | 23,77% | 88,52% | +64,75 pts |
| `correlated_subqueries` (129) | 6,98% | 85,27% | +78,29 pts |
| `cte_multi_step` (120) | 12,50% | 84,17% | +71,67 pts |
| `complex_aggregation` (118) | 0,85% | 83,90% | +83,05 pts |
| `set_operations` (68) | 35,29% | 77,94% | +42,65 pts |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB para los 7.941.100.832 parametros, mas overhead de activaciones y KV cache.
- Cuantizacion GGUF: Q4_K_M requiere unos 5,0 GB, Q5_K_M unos 5,4 GB y Q8_0 unos 7,5 GB de memoria.
- GPU recomendadas: A100 o H100 para bfloat16 sin cuantizar; RTX 4090 (24 GB) para bfloat16; RTX 3090/4080 o GPUs con 8-12 GB para cuantizaciones GGUF.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superiores con Q4_K_M/Q5_K_M; en GPUs de 8 GB con Q4_K_M ajustando el contexto.
- Opciones de despliegue: transformers (con `AutoModelForImageTextToText`), llama.cpp y Ollama mediante los GGUF publicados; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. El modelo genera salidas cortas (30,9 tokens de media en la suite original), lo que reduce el coste por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PrismSQL-Hard (OOD) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `flintglass/Gemma-4-E4B-PrismSQL` | 7.941.100.832 | no disponible | 86,33% | apache-2.0 | Hugging Face, GGUF |
| `flintglass/PrismSQL-9B-v2` | 9B | no disponible | 77,68% | no disponible | Hugging Face |
| `google/gemma-4-e4b-it` (base) | E4B | no disponible | 10,88% | Gemma (no apache-2.0 en origen) | Hugging Face |

El modelo especializado supera al base en 75,45 puntos en el conjunto dificil y a `PrismSQL-9B-v2` en 8,65 puntos pese a tener menos parametros, segun los datos del autor. No se dispone de comparacion con otros modelos text-to-SQL de la industria en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente para SQLite: el SQL generado puede no ser portable a PostgreSQL, MySQL u otros dialectos sin adaptacion.
- Solo soporta ingles; las preguntas en otros idiomas pueden degradar la precision.
- Riesgo de alucinacion en esquemas desconocidos: si el esquema no se proporciona de forma completa o correcta, el modelo puede inventar tablas o columnas.
- No se documentan sesgos especificos, pero al derivar de Gemma-4 hereda los sesgos del modelo base en tareas de lenguaje general.
- El modelo prioriza respuestas cortas y directas (`enable_thinking=False`); no esta disenado para razonamiento explicito multi-paso ni para justificar la consulta generada.
- Licencia Apache-2.0 en el ajuste, pero el modelo base `google/gemma-4-e4b-it` tiene su propia licencia Gemma; conviene verificar las condiciones de uso comercial del modelo original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de los resultados reportados por el autor.
- No se especifican la longitud de contexto ni el numero de tokens de entrenamiento, lo que limita la planificacion de despliegues con esquemas muy grandes.
- Los encoders de vision y audio estan congelados y no fueron entrenados para tareas SQL; su uso en produccion para consultas multimodales no esta validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSQL
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSQL-GGUF
- Modelo hermano PrismExtract: https://huggingface.co/flintglass/Gemma-4-E4B-PrismExtract
- Coleccion Flintglass Prism Open Agent and RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
