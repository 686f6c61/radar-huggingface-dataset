# chrisjcc/ask-the-database

## Resumen

AskTheDatabase es un modelo de generación de texto especializado en traducción de lenguaje natural a SQL (text-to-SQL) sobre SQLite, desarrollado por el usuario chrisjcc. Se trata de un ajuste fino del modelo base Qwen2.5-Coder-7B-Instruct, entrenado mediante aprendizaje por refuerzo con recompensas verificables (RLVR) y una variante de GRPO denominada harness_zero_grpo. El modelo aborda el problema de la generación de consultas SQL frágiles en esquemas desconocidos, evitando alucinaciones de esquema, fanouts de joins y derivas de dialecto mediante un enfoque agéntico de exploración interactiva.

En lugar de producir una consulta en un único paso greedy, el modelo intercala razonamiento con llamadas a herramientas: inspecciona esquemas DDL, muestrea valores de columnas y ejecuta consultas de prueba en un sandbox SQLite antes de comprometer la respuesta final. Esta capacidad de autocorrección basada en errores de ejecución es la innovación principal del ajuste.

El modelo tiene 7B parámetros (heredados del base), licencia Apache 2.0, soporte exclusivo de inglés y un tamaño de repositorio de 0.5 GB. Su relevancia radica en la combinación de RLVR con retroalimentación verificable de entorno, y en la publicación de un harness de evaluación de presupuesto cero con puertas de decisión pre-registradas. Los resultados en Spider Dev (20.99% EX) son modestos en términos absolutos, pero el modelo documenta exhaustivamente su proceso de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7B parámetros, y se ajusta mediante un paradigma de exploración agéntica multi-turno con retroalimentación verificable del entorno. La variante de entrenamiento se denomina harness_zero_grpo, una política GRPO (Group Relative Policy Optimization) con recompensas verificables (RLVR). El dataset principal es chrisjcc/ask-the-database, y el modelo se evalúa sobre Spider.

La innovación técnica central es el entrenamiento para intercalar pensamientos de razonamiento con llamadas a herramientas procedurales: `\schema [table_name]` para inspeccionar DDL, claves primarias y relaciones de clave foránea; `\sample [table_name] [column_name]` para inspeccionar valores categóricos distintos y evitar alucinaciones de valores; y `\sql [query]` para ejecutar consultas de prueba en un sandbox SQLite en proceso e inspeccionar planes de ejecución. El modelo aprende a autocorregir errores de ejecución antes de la respuesta final. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de SQL a partir de lenguaje natural sobre esquemas SQLite.
- Exploración autónoma de esquemas relacionales mediante la herramienta `\schema`.
- Muestreo de valores de columnas para prevenir alucinaciones de valores mediante `\sample`.
- Ejecución de consultas de prueba en sandbox SQLite y autocorrección de errores de ejecución mediante `\sql`.
- Razonamiento multi-paso agéntico con intercalación de pensamiento y llamadas a herramientas.
- Inspección de planes de ejecución (`EXPLAIN QUERY PLAN`) para detectar joins cartesianos no restringidos.
- Generación de texto conversacional en inglés.
- No se documenta soporte de tool calling genérico, visión, audio, ni modo thinking explícito más allá del razonamiento intercalado descrito.

## Casos de uso

- Asistente de analítica de negocio: el modelo traduce preguntas analíticas en lenguaje natural a consultas SQLite ejecutables, inspeccionando previamente el esquema para evitar alucinaciones de tablas y columnas.
- Integración en pipelines de BI: puede conectarse a bases de datos SQLite de producción para generar consultas de informes, con validación previa mediante ejecución en sandbox antes de comprometer la consulta final.
- Depuración de consultas existentes: el modelo puede ejecutar consultas de prueba y detectar errores de ejecución o joins cartesianos no restringidos antes de la entrega final.
- Educación en SQL: sirve como herramienta didáctica que muestra el proceso de exploración de esquema y validación de consultas paso a paso.
- Automatización de tareas de extracción de datos: para preguntas acotadas sobre bases de datos conocidas, el modelo puede generar y validar consultas de forma autónoma.
- Evaluación de investigación en RLVR: el harness de evaluación de presupuesto cero y las puertas de decisión pre-registradas permiten reproducir el proceso de validación del modelo en entornos de investigación.
- Prototipado de agentes text-to-SQL: sirve como política base para experimentar con exploración agéntica y recompensas verificables en dominios SQLite.

## Benchmarks y rendimiento

| Benchmark | Muestras totales | Execution Accuracy (EX) | Test Suite Accuracy (TS) | Valid Execution Rate (VA) |
|---|---|---|---|---|
| Spider Dev | 1034 | 20.99% | 19.92% | 30.56% |

Puertas de decisión del harness de evaluación de presupuesto cero (telemetría del clúster):
- Puerta 1 (presupuesto de latencia): 0.1268 s (126.80 ms) en 5 pasadas (objetivo ≤ 3.0 s) → superada.
- Puerta 2 (correlación de rangos): Spearman ρ = 1.0000 frente a Spider Dev (objetivo ρ ≥ 0.88) → superada.
- Puerta 3 (resolución diagnóstica): 100.0% de atribución, 100.0% de reducción de alucinaciones (de 10 a 0 fallos) → superada.
- Puerta 4 (sensibilidad a mutaciones): 100.0% de tasa de detección de bugs, 0.0% de tasa de escape en dos fixtures → superada.

Veredicto oficial: `MVE ADJUDICATION DECISION: GO`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; para un modelo de 7B en precisión completa se requieren aproximadamente 14-16 GB, y en cuantización de 8 bits alrededor de 8 GB, aunque estos valores no están confirmados por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card documenta uso con la librería transformers (`AutoModelForCausalLM`, `AutoTokenizer`) y un pipeline propio (`ask_the_database.inference.pipeline.TextToSQLPipeline`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: latencia de 0.1268 s (126.80 ms) en 5 pasadas según la Puerta 1 del harness de evaluación. No se documenta throughput.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. El modelo base es Qwen/Qwen2.5-Coder-7B-Instruct, pero no se proporcionan datos comparativos de rendimiento frente a alternativas text-to-SQL.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| chrisjcc/ask-the-database | 7B | no disponible | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-7B-Instruct (base) | 7B | no disponible | no disponible en la información | Hugging Face |
| Alternativas text-to-SQL | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento modesto en Spider Dev: 20.99% de Execution Accuracy, 19.92% de Test Suite Accuracy y 30.56% de Valid Execution Rate, lo que indica que la mayoría de consultas generadas no son correctas en un benchmark estándar.
- Soporte exclusivo de inglés: el modelo no está entrenado para otros idiomas.
- Dominio restringido a SQLite: el entrenamiento y las herramientas están orientados a SQLite, por lo que el rendimiento en otros dialectos SQL no está documentado.
- Riesgo de alucinación de esquema y valores: aunque el entrenamiento busca mitigarlo mediante herramientas de inspección, persiste el riesgo en esquemas no vistos.
- Dependencia de herramientas externas: el flujo agéntico requiere el sandbox SQLite y el pipeline de inferencia, lo que limita su uso en entornos sin esa infraestructura.
- Sin datos sobre sesgos: no se documentan sesgos conocidos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se documentan garantías ni soporte.
- Sin datos sobre contexto máximo ni cuantizaciones soportadas: no se puede confirmar su viabilidad en hardware de consumo sin pruebas adicionales.
- El modelo tiene 0 descargas y 1 like en el momento de la ficha, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chrisjcc/ask-the-database
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset: https://huggingface.co/datasets/chrisjcc/ask-the-database
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
