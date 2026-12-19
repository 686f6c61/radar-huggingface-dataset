# flintglass/PrismDB-4B-GGUF

## Resumen

PrismDB-4B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) de PrismDB-4B, un modelo especializado en generacion de SQL y codigo ORM desarrollado por flintglass. Se construye sobre el modelo base Qwen/Qwen3.5-4B, una arquitectura densa de 4.205.751.296 parametros, y se distribuye bajo licencia Apache-2.0. El modelo esta afinado especificamente para tres motores: DuckDB (SQL analitico OLAP), PostgreSQL 16/17 (con comprobacion estricta de Row-Level Security) y SQLAlchemy 2.0 (ORM en Python).

Su relevancia radica en que, partiendo de un modelo de 4B parametros, consigue una mejora agregada de +46,56 puntos porcentuales en la metrica de exito macro sobre tres motores, pasando del 26,55 % del modelo base al 73,11 %. El repo ocupa 2,7 GB y esta pensado para ejecutarse en local con llama.cpp u Ollama sin necesidad de GPU de gama alta. La evaluacion del autor se basa en verificacion por ejecucion real (bases de datos vivas y el parser C libpg_query), lo que reduce el riesgo de sobreestimar el rendimiento por coincidencia textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 (4B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tamano del repo: 2,7 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (fine-tune) del checkpoint Qwen/Qwen3.5-4B, de arquitectura transformer densa con 4.205.751.296 parametros. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque la model card indica que el entrenamiento se realizo estrictamente sobre corpus Apache-2.0 de Flintglass: PrismSQL-DuckDB-Hard-Corpus, PrismPostgres-Hard-Corpus y PrismSQLAlchemy-Hard-Corpus.

La innovacion tecnica destacada es el protocolo de evaluacion y filtrado por ejecucion real: las consultas DuckDB se ejecutan sobre dos snapshots de base de datos (muestra y base oculta de casos limite), las de PostgreSQL 16/17 se compilan con el parser C libpg_query (via pglast) y el codigo SQLAlchemy 2.0 se ejecuta sobre dos bases SQLite con comprobacion estricta de sintaxis 2.0. El autor declara seleccion de checkpoint solo con validacion y un protocolo identico de 1-shot con temperature=0.0 para comparar base y modelo entrenado. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de consultas SQL para DuckDB en escenarios OLAP.
- Generacion de DDL, consultas y politicas Row-Level Security para PostgreSQL 16/17.
- Generacion de codigo SQLAlchemy 2.0 en Python, con comprobacion de sintaxis estricta.
- Razonamiento sobre esquemas de bases de datos y traduccion de requisitos a SQL/ORM.
- Capacidad conversacional (tag `conversational` en el Hub).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidad de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles (`en`).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion asistida de consultas analiticas en DuckDB: el modelo puede traducir preguntas de negocio en SQL OLAP ejecutable sobre ficheros Parquet o bases DuckDB, aprovechando su entrenamiento especifico en el dialecto DuckDB y su verificacion por ejecucion.
- Migracion y revision de esquemas PostgreSQL: util para generar DDL, indices y politicas RLS conformes a PostgreSQL 16/17, con validacion previa mediante libpg_query antes de aplicar cambios.
- Implementacion de capas de acceso a datos con SQLAlchemy 2.0: el modelo produce codigo ORM con la sintaxis estricta de la version 2.0, reduciendo errores de migracion desde versiones anteriores.
- Copiloto de SQL en entornos de desarrollo: integrado via Ollama o llama.cpp en el IDE o en un servidor interno, permite autocompletar y corregir consultas sin enviar esquemas a la nube.
- Generacion de tests y consultas de verificacion: puede producir consultas de comprobacion sobre bases SQLite o DuckDB para validar resultados de pipelines de datos.
- Prototipado rapido de APIs de datos: al generar codigo SQLAlchemy junto con consultas SQL, acelera la creacion de endpoints CRUD y reportes sobre bases relacionales.
- Revision estatica de codigo SQL/ORM en pipelines de CI: el modelo puede utilizarse como paso previo a la ejecucion para detectar errores de sintaxis o de politicas RLS antes de desplegar cambios.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden a 900 tareas held-out `hard_test` (300 por motor), evaluadas con verificacion por ejecucion real y con un protocolo 1-shot a temperature=0.0:

| Motor / verificador en vivo (n=300 cada uno) | Base Qwen/Qwen3.5-4B | PrismDB-4B | Ganancia |
|---|---:|---:|---:|
| PrismSQL-DuckDB (SQL OLAP sobre DuckDB dual) | 15,00 % | 42,33 % | +27,33 pts |
| PrismPostgres (libpg_query PG16/17 + RLS estricta) | 61,33 % | 98,67 % | +37,34 pts |
| PrismSQLAlchemy (SQLAlchemy 2.0 ORM dual) | 3,33 % | 78,33 % | +75,00 pts |
| Macro 3 motores SQL/ORM (n=900) | 26,55 % | 73,11 % | +46,56 pts |

Ademas, la model card indica que la longitud media de salida pasa de 474,7 a 422,6 tokens (-11,0 %). Como referencia, el autor cita Gemma-4-31B-IT con un 99,80 % en el motor PrismPostgres (n=500, zero-shot), sin datos comparables para los otros dos motores. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,55 GB en Q4_K_M segun la model card (el repo GGUF ocupa 2,7 GB).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM; tambien cabe en CPU con llama.cpp u Ollama.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; tambien en Apple Silicon con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/flintglass/PrismDB-4B-GGUF:Q4_K_M`), y servidores compatibles con endpoints GGUF; vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismDB-4B-GGUF | 4B denso | no disponible | 73,11 % macro en 3 motores SQL/ORM (n=900) | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B denso | no disponible | 26,55 % macro en la misma evaluacion | Apache-2.0 | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 99,80 % en PrismPostgres (n=500, zero-shot) | no disponible en la informacion | no disponible en la informacion |

No se dispone de datos comparativos con otros modelos especializados en SQL de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el entrenamiento se limita a corpus sinteticos Apache-2.0 de Flintglass.
- Riesgo de alucinacion: el autor advierte explicitamente que el modelo se entrena sobre distribuciones sinteticas y recomienda evaluarlo contra esquemas y dialectos de produccion propios antes de desplegarlo.
- Limitaciones de contexto o idioma: solo soporta ingles (`en`); la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-4B.
- Caveat para produccion: los resultados de benchmarks provienen de evaluacion del propio autor con verificacion por ejecucion; no hay evaluacion independiente publicada. La cuantizacion Q4_K_M puede degradar ligeramente el rendimiento respecto al checkpoint original PrismDB-4B.
- El modelo esta orientado exclusivamente a SQL y ORM; no es adecuado para tareas generales de generacion de texto, vision o razonamiento abierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismDB-4B-GGUF
- Modelo base PrismDB-4B: https://huggingface.co/flintglass/PrismDB-4B
- Dataset PrismSQL-DuckDB-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
- Dataset PrismPostgres-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismPostgres-Hard-Corpus
- Dataset PrismSQLAlchemy-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismSQLAlchemy-Hard-Corpus
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
