# flintglass/Gemma-4-E4B-PrismDB

## Resumen

Gemma-4-E4B-PrismDB es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base google/gemma-4-e4b-it, orientado a un nicho muy concreto: generacion y depuracion de SQL y codigo ORM en tres motores distintos (DuckDB para consultas OLAP, PostgreSQL 16/17 con Row Level Security estricta y SQLAlchemy 2.0). El adaptador se distribuye en formato safetensors con libreria peft y licencia Apache-2.0, con un tamano de repositorio de 0,6 GB.

El interes practico del modelo reside en que unifica tres dominios tecnicos que normalmente requieren prompts o modelos separados, y lo hace sobre un modelo base de clase 8B (etiquetado E4B por el autor), lo que permite despliegue local. Segun la model card, el entrenamiento se valido con ejecucion real contra bases de datos y con el parser C libpg_query, no solo con coincidencia textual, lo que reduce el riesgo de generar SQL sintacticamente plausible pero no ejecutable.

La relevancia actual es acotada pero clara: para equipos que necesitan un asistente local de SQL/ORM sin depender de APIs externas, este adaptador ofrece una mejora declarada de +23,56 puntos de Pass@1 macro en tareas held-out frente al modelo base, aunque solo cubre ingles y su evaluacion es sintetica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-e4b-it) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (el autor etiqueta el modelo como "8B (E4B)"; no se detalla el desglose) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en este repositorio; existe una version GGUF separada (flintglass/Gemma-4-E4B-PrismDB-GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria peft |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA montado sobre google/gemma-4-e4b-it, un transformer de la familia Gemma 4. No se han publicado detalles sobre la arquitectura interna del modelo base en la informacion disponible, ni sobre el rango, alpha o modulos objetivo del adaptador LoRA.

El entrenamiento se realizo sobre tres corpus propios del autor, todos Apache-2.0: PrismSQL-DuckDB-Hard-Corpus, PrismPostgres-Hard-Corpus y PrismSQLAlchemy-Hard-Corpus. La validacion combina ejecucion real (DuckDB OLAP SQL ejecutado sobre dos snapshots de base de datos, SQLAlchemy 2.0 ejecutado sobre dos bases SQLite) y compilacion con el parser C libpg_query (via pglast) para PostgreSQL 16/17 con RLS estricta. El protocolo de evaluacion es 1-shot con temperature=0.0, identico entre base y modelo entrenado, y la seleccion de checkpoint se hizo solo con validacion. El autor advierte explicitamente que los datos de entrenamiento son sinteticos y recomienda evaluar contra esquemas y dialectos propios antes de desplegar.

## Capacidades

- Generacion de SQL para DuckDB orientado a cargas OLAP (consultas analiticas, agregaciones, ventanas).
- Generacion de DDL, consultas y politicas de Row Level Security para PostgreSQL 16/17, validada con libpg_query.
- Generacion de codigo SQLAlchemy 2.0 ORM con comprobacion estricta de sintaxis 2.0.
- Reduccion de longitud de salida: la model card reporta una bajada del 24,6% en tokens generados (de 636,9 a 480,1 de media), lo que sugiere respuestas mas concisas.
- Capacidad de "ejecucion verificada" como criterio de entrenamiento, no como funcion en tiempo de inferencia.
- Multilingue: no; el modelo declara solo ingles.
- Tool calling, agentes, vision, audio o modo de razonamiento: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local de consultas analiticas sobre DuckDB: el modelo puede traducir preguntas de negocio a SQL OLAP ejecutable contra ficheros Parquet o bases DuckDB locales, util en pipelines de analitica sin salida a la nube.
- Generacion de politicas RLS en PostgreSQL: para equipos que necesitan crear o revisar politicas de Row Level Security en PostgreSQL 16/17, el adaptador esta entrenado y verificado con libpg_query, lo que reduce errores de sintaxis en DDL sensible.
- Migracion de SQL a SQLAlchemy 2.0: el salto de 15,00% a 72,33% en PrismSQLAlchemy sugiere un uso directo para convertir consultas o esquemas a codigo ORM moderno en proyectos que migran desde SQLAlchemy 1.x o SQL plano.
- Revision de codigo en CI/CD: integrado como paso de pre-commit o pipeline, puede validar que las consultas generadas por otros sistemas compilan con libpg_query o pasan comprobaciones de sintaxis 2.0 antes de mergear.
- Documentacion tecnica de esquemas: generar descripciones y ejemplos de consultas a partir de un esquema dado, aprovechando la concision de salida (-24,6% de tokens).
- Formacion interna de desarrolladores: como modelo local de bajo coste para practicar SQL y ORM en entornos aislados, sin depender de APIs externas.
- Prototipado de agentes de datos: base para un asistente que encadene generacion de consulta, ejecucion y correccion, aunque el adaptador no declara soporte especifico de tool calling.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre 900 tareas held-out de hard_test (300 por motor), con verificacion por ejecucion real o parser C:

| Motor y verificador | Base google/gemma-4-e4b-it | Gemma-4-E4B-PrismDB | Ganancia |
|---|---:|---:|---:|
| PrismSQL-DuckDB (DuckDB OLAP SQL, doble base) | 26,67% | 42,33% | +15,66 pts |
| PrismPostgres (libpg_query PG16/17 + RLS estricta) | 100,00% | 97,67% | -2,33 pts |
| PrismSQLAlchemy (SQLAlchemy 2.0 ORM, doble base) | 15,00% | 72,33% | +57,33 pts |
| Macro 3 motores (n=900) | 47,22% | 70,78% | +23,56 pts |

Longitud media de salida: 636,9 tokens en base frente a 480,1 en el modelo entrenado (-24,6%). Como referencia, la model card cita Gemma-4-31B-IT con 99,80% en PrismPostgres (n=500, zero-shot). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio pesa 0,6 GB (solo adaptador LoRA); la inferencia requiere cargar el modelo base google/gemma-4-e4b-it, cuyo tamano exacto no se detalla, aunque el autor lo etiqueta como "8B (E4B)".
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano declarado del base, cabria esperar despliegue en GPU de gama alta consumer o profesional, pero no se confirma.
- Cabe en GPU consumer: no confirmado; existe una version GGUF (flintglass/Gemma-4-E4B-PrismDB-GGUF) pensada para Ollama, llama.cpp y LM Studio, lo que sugiere viabilidad en equipos locales con cuantizacion.
- Opciones de despliegue: PEFT sobre transformers para el adaptador; Ollama, llama.cpp y LM Studio mediante la variante GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento SQL/ORM declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismDB | "8B (E4B)" (etiqueta del autor) | No disponible | Macro 70,78% en 3 motores (n=900) | Apache-2.0 | Hugging Face (adaptador PEFT y GGUF) |
| google/gemma-4-e4b-it (base) | "8B (E4B)" | No disponible | Macro 47,22% en el mismo set | Apache-2.0 (segun el adaptador) | Hugging Face |
| Gemma-4-31B-IT | 31B | No disponible | 99,80% en PrismPostgres (n=500) | No disponible en la informacion | Hugging Face (citado en la model card) |

No se dispone de datos de otros modelos comparables de la misma categoria (asistentes SQL especializados) en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento con datos sinteticos: el propio autor recomienda evaluar contra esquemas y dialectos de produccion antes de desplegar.
- Solo ingles: no hay soporte multilingue declarado, lo que limita su uso en entornos hispanohablantes sin prompts en ingles.
- Regresion en PostgreSQL: el rendimiento baja de 100,00% a 97,67% en PrismPostgres, es decir, el adaptador empeora ligeramente en ese motor respecto al base.
- Cobertura estrecha: solo DuckDB, PostgreSQL 16/17 con RLS y SQLAlchemy 2.0; no cubre MySQL, SQL Server, Oracle ni otras versiones de PostgreSQL.
- Riesgo de alucinacion en esquemas: aunque la evaluacion es por ejecucion, el modelo puede inventar nombres de tablas o columnas si el prompt no incluye el esquema completo.
- Licencia: Apache-2.0 en el adaptador; el uso comercial del modelo base depende de los terminos de google/gemma-4-e4b-it, no detallados aqui.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en produccion.
- Longitud de contexto no documentada: no se puede garantizar el manejo de esquemas muy extensos en un solo prompt.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismDB
- Version GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismDB-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset PrismSQL-DuckDB-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
- Dataset PrismPostgres-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismPostgres-Hard-Corpus
- Dataset PrismSQLAlchemy-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismSQLAlchemy-Hard-Corpus
