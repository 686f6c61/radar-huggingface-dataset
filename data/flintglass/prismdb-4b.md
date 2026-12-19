# flintglass/PrismDB-4B

## Resumen

PrismDB-4B es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base Qwen/Qwen3.5-4B, especializado en generacion de SQL y ORM para tres motores concretos: DuckDB (OLAP), PostgreSQL 16/17 con Row Level Security estricta y SQLAlchemy 2.0. El autor lo presenta como un super-especialista local de bases de datos bajo licencia Apache-2.0, con un peso de 0.3 GB en el repositorio de adaptadores y una variante GGUF cuantizada Q4_K_M de 2,55 GB para Ollama, llama.cpp y LM Studio.

El problema que aborda es la baja fiabilidad de los modelos generalistas de 4B al generar SQL ejecutable y codigo ORM correcto sin supervisión: segun la model card, el modelo base obtiene un 26,55 % de Pass@1 macro en las tres tareas y el adaptador lo eleva al 73,11 % (+46,56 puntos) sobre 900 tareas held-out de dificultad alta. Es relevante porque demuestra que un ajuste LoRA de bajo coste sobre un modelo denso de 4B puede alcanzar cifras cercanas a modelos frontera en tareas acotadas de bases de datos, manteniendo el despliegue en hardware de consumo.

La informacion disponible es limitada: no hay datos de arquitectura interna del adaptador, ni de longitud de contexto, ni de cuantizaciones mas alla de la mencion Q4_K_M en la variante GGUF, y el repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso Qwen/Qwen3.5-4B |
| Parametros totales | 4B en el modelo base; tamano del adaptador no disponible (repo de 0,3 GB) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M en la variante GGUF (2,55 GB); otras no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante PEFT sobre Qwen/Qwen3.5-4B, un transformer denso de 4.000 millones de parametros. No se especifica en la informacion disponible el rango del adaptador, los modulos objetivo, la tasa de aprendizaje ni el numero de tokens de entrenamiento. El repositorio ocupa 0,3 GB, coherente con un adaptador LoRA de rango moderado sobre un modelo de 4B.

El entrenamiento se realizo sobre tres corpus propios bajo licencia Apache-2.0: flintglass/PrismSQL-DuckDB-Hard-Corpus, flintglass/PrismPostgres-Hard-Corpus y flintglass/PrismSQLAlchemy-Hard-Corpus. La evaluacion se hizo con verificacion en ejecucion real: SQL OLAP de DuckDB ejecutado contra dos instantaneas de base de datos (muestra y base oculta de casos limite), DDL/RLS/consultas de PostgreSQL 16/17 compiladas con el parser C oficial libpg_query (pglast) y codigo ORM de SQLAlchemy 2.0 ejecutado contra dos bases SQLite con comprobaciones estrictas de sintaxis 2.0. El protocolo compara base y modelo entrenado con 1-shot y temperatura 0,0, y la seleccion de checkpoint se hizo solo con validacion. El autor advierte explicitamente de que la distribucion de entrenamiento es sintetica.

## Capacidades

- Generacion de SQL OLAP para DuckDB, con verificacion de ejecucion contra dos bases de datos.
- Generacion de DDL, politicas de Row Level Security (RLS) y consultas para PostgreSQL 16/17, validadas con libpg_query.
- Generacion de codigo ORM para SQLAlchemy 2.0 con sintaxis estricta de la version 2.0.
- Tareas de esquema y modelado de datos en los tres motores (creacion de tablas, indices, restricciones, relaciones).
- Reduccion de longitud de salida: la model card reporta una media de 422,6 tokens frente a 474,7 del base (-11,0 %).
- Capacidades generales heredadas del modelo base Qwen/Qwen3.5-4B (razonamiento y generacion de texto) no documentadas en la informacion disponible.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia a desarrolladores en migraciones de esquema PostgreSQL: el modelo genera DDL y politicas RLS que se validan con libpg_query antes de aplicarse, lo que permite integrarlo en un paso de pre-commit que rechace SQL invalido.
- Generacion de consultas analiticas sobre DuckDB en pipelines de datos locales: se le pasa el esquema y la pregunta en lenguaje natural y devuelve SQL OLAP ejecutable, con la ventaja de que el modelo fue entrenado con verificacion en ejecucion contra dos bases de datos.
- Traduccion entre dialectos: convertir consultas o esquemas SQLAlchemy 2.0 a SQL de PostgreSQL o DuckDB y viceversa, aprovechando que el adaptador cubre los tres motores en un unico peso.
- Autocompletado y revision de codigo ORM en repositorios Python: el modelo puede revisar modelos declarativos de SQLAlchemy y proponer correcciones compatibles con la sintaxis 2.0, util en revisiones de PR automatizadas.
- Generacion de tests de base de datos: producir codigo SQLAlchemy y SQL de prueba que se ejecute contra SQLite o DuckDB en CI, con la ventaja de que el modelo reduce la longitud de salida un 11 %, lo que abarata el coste por peticion.
- Despliegue local en estaciones de trabajo sin GPU dedicada: la variante GGUF Q4_K_M de 2,55 GB cabe en CPU o en GPU de consumo mediante Ollama o llama.cpp, lo que permite ofrecer asistencia SQL sin enviar esquemas a servicios externos.
- Ensenanza y prototipado de RLS en PostgreSQL: generar y explicar politicas de seguridad a nivel de fila en un entorno de pruebas antes de llevarlas a produccion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 900 tareas held-out de dificultad alta (300 por motor), con verificacion en ejecucion real y protocolo 1-shot a temperatura 0,0:

| Motor y verificador | Qwen/Qwen3.5-4B base | PrismDB-4B | Ganancia | Referencia frontera zero-shot (n=500) |
|---|---:|---:|---:|---|
| PrismSQL-DuckDB (SQL OLAP dual-DB) | 15,00 % | 42,33 % | +27,33 pts | no disponible |
| PrismPostgres (libpg_query PG16/17 + RLS estricta) | 61,33 % | 98,67 % | +37,34 pts | Gemma-4-31B-IT (99,80 %) |
| PrismSQLAlchemy (ORM 2.0 dual-DB) | 3,33 % | 78,33 % | +75,00 pts | no disponible |
| Macro de los tres motores (n=900) | 26,55 % | 73,11 % | +46,56 pts | no disponible |

Longitud media de salida: 474,7 tokens en el base frente a 422,6 en PrismDB-4B (-11,0 %). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,6 GB con la cuantizacion Q4_K_M (2,55 GB de pesos) mas el overhead de contexto; en precision completa (fp16/bf16) del modelo base de 4B se situaria en torno a 8-9 GB, aunque la informacion proporcionada no detalla las cuantizaciones disponibles del adaptador.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM para Q4_K_M (RTX 3060, RTX 4060, RTX 4070); para precision completa, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, con la variante GGUF Q4_K_M en GPUs de 6 GB o mas; tambien puede ejecutarse en CPU.
- Opciones de despliegue: Ollama, llama.cpp y LM Studio con la variante GGUF (flintglass/PrismDB-4B-GGUF); vLLM o TGI requeririan fusionar el adaptador LoRA con el modelo base, paso no documentado en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismDB-4B | 4B (adaptador LoRA sobre Qwen3.5-4B) | no disponible | 73,11 % macro SQL/ORM; 98,67 % PostgreSQL | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | 26,55 % macro SQL/ORM; 61,33 % PostgreSQL | no disponible en la informacion | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 99,80 % en PostgreSQL zero-shot (n=500) | no disponible en la informacion | no disponible en la informacion |

No se dispone de datos de otros modelos especializados en SQL de tamano comparable en la informacion proporcionada.

## Limitaciones y advertencias

- Distribucion de entrenamiento sintetica: el propio autor recomienda evaluar contra esquemas y dialectos de produccion propios antes de desplegar.
- Cobertura de idiomas limitada al ingles; no se documenta soporte multilingue.
- Ambito muy acotado: solo DuckDB, PostgreSQL 16/17 y SQLAlchemy 2.0; no hay evidencia de generalizacion a MySQL, SQL Server, Oracle ni a versiones anteriores de SQLAlchemy.
- Riesgo de alucinacion en esquemas y nombres de columnas no vistos durante el entrenamiento; la verificacion en ejecucion del benchmark no garantiza correccion en produccion.
- Rendimiento desigual entre motores: 42,33 % en DuckDB frente a 98,67 % en PostgreSQL, por lo que DuckDB sigue siendo el punto debil.
- Licencia Apache-2.0 en el adaptador, pero la licencia y condiciones del modelo base Qwen/Qwen3.5-4B no se detallan en la informacion disponible y deben comprobarse antes de uso comercial.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni resultados de benchmarks generales.
- No hay informacion sobre longitud de contexto, sesgos conocidos ni latencia, lo que dificulta dimensionar despliegues en produccion.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/PrismDB-4B
- Variante GGUF: https://huggingface.co/flintglass/PrismDB-4B-GGUF
- Dataset DuckDB: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
- Dataset PostgreSQL: https://huggingface.co/datasets/flintglass/PrismPostgres-Hard-Corpus
- Dataset SQLAlchemy: https://huggingface.co/datasets/flintglass/PrismSQLAlchemy-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
