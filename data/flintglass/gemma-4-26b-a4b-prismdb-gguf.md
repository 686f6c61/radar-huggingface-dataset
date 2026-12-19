# flintglass/Gemma-4-26B-A4B-PrismDB-GGUF

## Resumen

Gemma-4-26B-A4B-PrismDB-GGUF es una distribucion en formato GGUF (cuantizacion `Q4_K_M`) del modelo especializado `flintglass/Gemma-4-26B-A4B-PrismDB`, un ajuste fino del modelo base `google/gemma-4-26b-a4b-it` de Google orientado a la generacion verificada de SQL y codigo ORM. El modelo emplea una arquitectura MoE con 25.233.142.046 parametros totales y aproximadamente 4B parametros activos por token, lo que permite inferencia con un coste computacional cercano a un modelo de 4B pese a su capacidad total de 26B.

El problema que aborda es la generacion de consultas SQL y codigo SQLAlchemy 2.0 ejecutables y sintacticamente correctas en tres motores concretos: DuckDB (OLAP), PostgreSQL 16/17 (con soporte de DDL y RLS) y SQLAlchemy 2.0 (ORM). Segun la model card, el ajuste eleva el macro Pass@1 en tareas held-out de 61,50% a 76,33% (+14,83 puntos) y reduce la longitud media de salida un 42,8% (de 825,1 a 471,8 tokens), lo que lo hace relevante para pipelines de generacion de codigo de base de datos donde la verificacion por ejecucion es parte del bucle.

La distribucion GGUF esta pensada para ejecucion local con llama.cpp y Ollama, con una sola linea de comando (`ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismDB-GGUF:Q4_K_M`). El repo ocupa 16,8 GB y se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun metadatos del modelo base `google/gemma-4-26b-a4b-it` |
| Parametros totales | 25.233.142.046 (~26B) |
| Parametros activos | ~4B (segun la model card: "26B MoE (4B active)") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `Q4_K_M` (GGUF); el repo contiene un build standalone `Q4_K_M` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp y Ollama) |
| Modelo base | `google/gemma-4-26b-a4b-it` |
| Tamano del repositorio | 16,8 GB |
| Datasets de entrenamiento | `flintglass/PrismSQL-DuckDB-Hard-Corpus`, `flintglass/PrismPostgres-Hard-Corpus`, `flintglass/PrismSQLAlchemy-Hard-Corpus` |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint instructivo `google/gemma-4-26b-a4b-it`, que emplea una arquitectura de mezcla de expertos (MoE) con 26B parametros totales y 4B activos. La model card no detalla la configuracion interna de la MoE (numero de expertos, top-k, dimension de capas), por lo que esos datos se consideran no disponibles.

El entrenamiento se realizo sobre tres corpus propietarios de Flintglass bajo licencia Apache-2.0: `PrismSQL-DuckDB-Hard-Corpus`, `PrismPostgres-Hard-Corpus` y `PrismSQLAlchemy-Hard-Corpus`. La verificacion de calidad combina ejecucion en vivo sobre bases de datos (DuckDB sobre dos snapshots, SQLAlchemy 2.0 sobre dos bases SQLite) y compilacion del SQL de PostgreSQL 16/17 mediante el parser C oficial `libpg_query` (via `pglast`). La seleccion del checkpoint se hizo solo sobre validacion, y la evaluacion compara base frente a entrenado bajo un protocolo identico de 1-shot con `temperature=0.0`. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Generacion de SQL para DuckDB (OLAP) y PostgreSQL 16/17, incluyendo DDL y clausulas RLS (Row-Level Security).
- Generacion de codigo SQLAlchemy 2.0 ORM con comprobaciones estrictas de sintaxis 2.0.
- Ajuste especifico por motor: el modelo ha sido entrenado para resolver tareas de cada uno de los tres motores con verificacion por ejecucion.
- Salidas mas concisas que el modelo base (reduccion del 42,8% en longitud media de salida).
- Ejecucion local via llama.cpp y Ollama; compatible con endpoints.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento o etiquetas think: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de consultas analiticas en DuckDB: el modelo produce SQL OLAP ejecutable sobre snapshots de bases de datos, lo que permite integrarlo en pipelines de analitica donde las consultas se validan en vivo antes de su uso.
- Migraciones y DDL en PostgreSQL 16/17: el ajuste cubre DDL y politicas RLS verificadas con `libpg_query`, adecuado para generar migraciones con comprobacion sintactica en el parser oficial.
- Generacion de codigo SQLAlchemy 2.0: el modelo emite codigo ORM compatible con la sintaxis estricta 2.0, util para scaffolding de modelos y consultas dentro de aplicaciones Python.
- Asistencia a desarrolladores en IDE o CLI: al ejecutarse en local con Ollama o llama.cpp, permite autocompletar y corregir SQL sin enviar el esquema a servicios externos.
- Generacion de consultas a partir de esquemas: el modelo puede recibir un esquema de base de datos en el prompt y devolver consultas adaptadas al dialecto objetivo (DuckDB, PostgreSQL o SQLAlchemy).
- Evaluacion y benchmarking interno: los corpus de Flintglass permiten reproducir la evaluacion de Pass@1 por motor y medir la ganancia frente al modelo base en tareas propias.
- Bots de soporte tecnico para bases de datos: con la ventana de contexto del modelo base (no disponible en la informacion) podria gestionar conversaciones multi-turno sobre errores de SQL y sugerir correcciones.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre tareas held-out `hard_test` (`n=600` en total, `n=200` por motor), comparando el modelo base `google/gemma-4-26b-a4b-it` con la version ajustada:

| Motor y verificador en vivo (`n=200` cada uno) | Base | PrismDB | Ganancia |
|---|---:|---:|---:|
| PrismSQL-DuckDB (SQL OLAP sobre doble DuckDB) | 18,50% | 47,00% | +28,50 pts |
| PrismPostgres (C `libpg_query` PG16/17 + RLS estricta) | 100,00% | 100,00% | +0,00 pts |
| PrismSQLAlchemy (ORM SQLAlchemy 2.0 sobre doble SQLite) | 66,00% | 82,00% | +16,00 pts |
| Macro 3 motores (`n=600`) | 61,50% | 76,33% | +14,83 pts |

Adicionalmente, la model card reporta una reduccion de la longitud media de salida de 825,1 a 471,8 tokens (-42,8%). Como referencia externa, se cita a `Gemma-4-31B-IT` con un 99,80% en PrismPostgres (`n=500`, zero-shot), sin dato comparable para DuckDB ni SQLAlchemy.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF `Q4_K_M` ocupa 16,8 GB, por lo que se necesita al menos ~17-18 GB de VRAM o memoria unificada para cargarlo completo en GPU; con descarga parcial a CPU el requisito baja pero la latencia aumenta.
- GPU recomendadas: A100 (40/80 GB), H100, RTX 4090 (24 GB) o RTX 3090 (24 GB) para ejecucion completa en GPU. En GPUs de 16 GB el modelo no cabe entero en `Q4_K_M`.
- Cabe en consumer GPU: si, en RTX 4090, RTX 3090 y GPUs con 24 GB o mas. En GPUs de 16 GB o menos requiere offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismDB-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento SQL/ORM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismDB-GGUF | 26B totales / 4B activos (MoE) | no disponible | 76,33% macro Pass@1 en 3 motores (`n=600`) | Apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-26b-a4b-it (base) | 26B / 4B activos | no disponible | 61,50% macro Pass@1 (`n=600`) | Apache-2.0 (segun el modelo base) | Hugging Face |
| Gemma-4-31B-IT | ~31B | no disponible | 99,80% en PrismPostgres (`n=500`, zero-shot) | no disponible | Hugging Face |

La informacion proporcionada no incluye comparativas con otros modelos especializados en SQL u ORM, por lo que la comparativa se limita al modelo base y a la referencia de Gemma-4-31B-IT citada en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: el modelo puede generar SQL sintacticamente valido pero semanticamente incorrecto; la propia model card recomienda evaluar contra esquemas y dialectos de produccion antes del despliegue.
- Limitaciones de contexto o idioma: solo soporta ingles (`en`) y la longitud de contexto del modelo base no se detalla en la informacion disponible.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, pero el modelo base `google/gemma-4-26b-a4b-it` tiene su propia licencia que debe verificarse por separado.
- Distribucion sintetica: los corpus de entrenamiento son sinteticos; la model card advierte explicitamente de este hecho y recomienda validar contra datos reales.
- Especializacion estrecha: el ajuste esta orientado a DuckDB, PostgreSQL 16/17 y SQLAlchemy 2.0; otros dialectos (MySQL, SQL Server, Oracle) no estan cubiertos por la evaluacion.
- Formato: la distribucion GGUF `Q4_K_M` introduce perdida de precision frente al modelo en punto flotante, no cuantificada en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia externa de adopcion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismDB-GGUF
- Modelo especializado original: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismDB
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Dataset DuckDB: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
- Dataset PostgreSQL: https://huggingface.co/datasets/flintglass/PrismPostgres-Hard-Corpus
- Dataset SQLAlchemy: https://huggingface.co/datasets/flintglass/PrismSQLAlchemy-Hard-Corpus
- Paper, blog y demos: no disponible en la informacion proporcionada.
