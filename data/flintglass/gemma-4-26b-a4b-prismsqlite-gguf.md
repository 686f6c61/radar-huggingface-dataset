# flintglass/Gemma-4-26B-A4B-PrismSQLite-GGUF

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismSQLite-GGUF` es la distribucion en formato GGUF (cuantizacion Q4_K_M, 15,64 GB) del ajuste fino `flintglass/Gemma-4-26B-A4B-PrismSQLite`, un modelo especializado en sistemas de bases de datos SQLite 3.40+ desarrollado por el autor flintglass (Wave 61) a partir del modelo base `google/gemma-4-26b-a4b-it`. El ajuste se realizo sobre el corpus sintetico `flintglass/PrismSQLite-Hard-Corpus`, con verificacion por ejecucion real de cada consulta y script DDL/DML/trigger contra dos bases de datos SQLite aisladas: una visible y otra oculta y adversarial.

El modelo resuelve el problema de la generacion de SQL correcto y ejecutable en esquemas no triviales (claves foraneas, FTS5, JSON1, funciones de ventana, CTEs recursivas, tablas `STRICT`, `UPSERT ... RETURNING` y triggers). Segun la model card, mejora el Pass@1 en la suite `hard_test` (n=500) del 46,40% del modelo base al 79,20% (+32,80 puntos), manteniendo una tasa de "higiene" del 100% y reduciendo la media de tokens de salida de 1144,0 a 413,6 (-63,8%).

La relevancia practica reside en que el modelo base es un MoE de 26B con 4B parametros activos, por lo que la version cuantizada Q4_K_M queda por debajo de los 16 GB y puede desplegarse en GPU de consumo alto o en entornos con VRAM limitada mediante llama.cpp u Ollama. La licencia es Apache-2.0 en todo el pipeline (modelo base, corpus sintetico y ajuste).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) densa en activacion parcial, derivada de Gemma 4 26B A4B |
| Parametros totales | 25.233.142.046 (25,23B) |
| Parametros activos | 4B (segun el identificador A4B y la model card) |
| Longitud de contexto | No disponible para el modelo ajustado; el ejemplo de arranque usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado, 15,64 GB) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | google/gemma-4-26b-a4b-it |
| Tamano del repositorio | 16,8 GB |
| Fecha de publicacion | 2026-12-30 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mixture of Experts del base Gemma 4 26B A4B: 25,23B parametros totales con aproximadamente 4B activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. La model card lo describe como un "SQLite 3.40+ Database Systems Specialist" y declara que el ajuste se realizo en dos fases logicas: un adaptador PEFT LoRA (`flintglass/Gemma-4-26B-A4B-PrismSQLite`) y su posterior exportacion a GGUF con cuantizacion Q4_K_M.

El dato de entrenamiento clave es la verificacion por ejecucion: cada consulta y cada script DDL/DML/trigger del corpus `flintglass/PrismSQLite-Hard-Corpus` se ejecuto en vivo contra SQLite 3.40+ con `PRAGMA foreign_keys = ON`, extensiones FTS5 y JSON1, funciones de ventana, CTEs recursivas, tablas `STRICT`, `UPSERT ... RETURNING` y triggers, en dos entornos separados (base visible y base oculta adversarial). La seleccion de checkpoint se hizo estrictamente sobre el conjunto de validacion, con `best_epoch=2`. No se informa del numero de token de entrenamiento, de la composicion detallada del dataset ni del uso de RLHF o DPO.

## Capacidades

- Generacion de SQL para SQLite 3.40+ con soporte de DDL, DML, triggers y consultas de analisis.
- Manejo de caracteristicas avanzadas de SQLite: FTS5, JSON1, funciones de ventana, CTEs recursivas, tablas `STRICT`, `UPSERT ... RETURNING` y claves foraneas.
- Robustez frente a esquemas ocultos: el entrenamiento con base visible y base oculta adversarial busca que el modelo no sobreajuste al esquema mostrado en el prompt.
- Formato conversacional: el modelo esta etiquetado como `conversational` y `endpoints_compatible` en el Hub.
- Compatible con el ecosistema llama.cpp y Ollama, lo que habilita ejecucion local y despliegue mediante `llama-server`.
- Reduccion de verbosidad: la model card reporta una media de 413,6 tokens de salida frente a los 1144,0 del modelo base, con un 100% de "higiene" (sin artefactos de formato).
- Capacidades generales heredadas del base Gemma 4 26B A4B: no estan documentadas de forma especifica en la informacion disponible para esta version ajustada.

## Casos de uso

- Migracion de esquemas: el modelo genera scripts DDL completos con tablas `STRICT`, claves foraneas y triggers; al haberse entrenado con ejecucion real contra SQLite 3.40+, el SQL producido es directamente aplicable sin depuracion manual.
- Generacion de consultas analiticas: soporta funciones de ventana, CTEs recursivas y JSON1, lo que permite construir informes complejos sobre bases SQLite embebidas en aplicaciones moviles o de escritorio.
- Busqueda de texto completo en aplicaciones locales: el dominio FTS5 permite redactar consultas de ranking y coincidencia sobre indices virtuales, util en asistentes de notas o buscadores offline.
- Agentes de datos en pipelines de CI/CD: el modelo puede integrarse como generador de consultas dentro de un servidor `llama-server` local (por ejemplo, `-c 8192`), verificando cada salida contra una base de pruebas antes de aplicarla.
- Asistentes conversacionales con acceso a base de datos: el formato conversacional y el etiquetado `conversational` permiten usarlo en bucle multi-turno para explorar un esquema y refinar consultas.
- Automatizacion de tareas de mantenimiento: generacion de scripts de migracion, limpieza o auditoria con triggers y UPSERT, con menor consumo de tokens de salida (413,6 de media) que el modelo base.
- Herramientas de desarrollo local sin conexion: la cuantizacion Q4_K_M de 15,64 GB permite ejecutar el modelo en estaciones de trabajo con GPU de consumo, sin depender de APIs externas.

## Benchmarks y rendimiento

Resultados de la model card sobre `hard_test` (n=500), comparando el modelo base con el ajuste y con modelos de referencia:

| Modelo | All-SQLite Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/Gemma-4-26B-A4B-PrismSQLite (26B MoE, 4B activos) | 79,20% | 100,0% | 79,8% | 79,2% | 413,6 |
| Qwen3.8-27B | 67,00% | 100,0% | 67,6% | 67,0% | 452,4 |
| Gemma-4-31B-IT | 57,80% | 100,0% | 58,6% | 57,8% | 568,1 |
| GPT-OSS-120B | 52,20% | 100,0% | 52,4% | 52,2% | 699,3 |
| Qwen3.6-35B-A3B | 51,20% | 100,0% | 51,6% | 51,2% | 612,0 |
| DeepSeek-V3.2 | 48,40% | 100,0% | 49,2% | 48,4% | 642,9 |
| Gemma-4-26B-A4B-IT (base identico) | 46,40% | 100,0% | 46,6% | 46,4% | 1144,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card advierte que los benchmarks son tareas SQLite de memoria sin adjuntos en disco ni extensiones C cargables.

## Requisitos de hardware

- VRAM estimada para inferencia: el unico fichero publicado pesa 15,64 GB (Q4_K_M), por lo que se necesita aproximadamente 16-20 GB de VRAM contando la cache KV; con contexto de 8192 tokens la huella aumenta en funcion del numero de capas y cabezas, no detallado en la informacion disponible.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para ejecucion holgada en una sola GPU; en GPUs de 16 GB el modelo no cabe completo en un unico dispositivo con esa cuantizacion.
- GPU de consumo: cabe en RTX 4090, RTX 5090 y GPUs con 24 GB o mas de VRAM; en tarjetas de 16 GB seria necesario descargar capas a CPU (offload parcial) mediante llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/...`), y cualquier runtime compatible con GGUF; el Hub lo marca como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El hecho de ser un MoE con 4B parametros activos sugiere un coste de decodificacion inferior al de un modelo denso de 25B, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 SQLite (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/Gemma-4-26B-A4B-PrismSQLite | 25,23B totales / 4B activos | No disponible | 79,20% | Apache-2.0 | GGUF en Hugging Face; adaptador LoRA separado |
| Qwen3.8-27B | 27B (no se especifica si MoE) | No disponible | 67,00% | No disponible | No disponible |
| Gemma-4-31B-IT | 31B | No disponible | 57,80% | No disponible | No disponible |
| GPT-OSS-120B | 120B | No disponible | 52,20% | No disponible | No disponible |
| Qwen3.6-35B-A3B | 35B totales / 3B activos | No disponible | 51,20% | No disponible | No disponible |
| DeepSeek-V3.2 | No disponible | No disponible | 48,40% | No disponible | No disponible |

La comparativa se limita a los datos de la model card; no se dispone de contexto, licencia ni formato de pesos del resto de modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste esta especializado exclusivamente en SQLite 3.40+; no hay evidencia de transferencia a PostgreSQL, MySQL u otros dialectos SQL.
- Los benchmarks se realizaron sobre bases de datos en memoria sin adjuntos en disco ni extensiones C cargables; el rendimiento con esas caracteristicas no esta verificado.
- La model card declara un corpus sintetico generado con `google/gemma-4-26b-a4b-it`; existe el riesgo de heredar sesgos y errores del modelo generador en el dataset.
- No se informa de la longitud de contexto soportada por la version ajustada ni de los idiomas cubiertos; el ejemplo de despliegue usa `-c 8192`.
- No se aportan datos sobre alucinacion fuera del dominio SQLite; fuera de ese ambito el comportamiento no esta caracterizado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.
- El fichero GGUF Q4_K_M introduce perdida de precision respecto al adaptador PEFT original; no se publican metricas comparativas entre ambas versiones.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-26b-a4b-it` y del corpus sintetico antes de un despliegue en produccion.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSQLite-GGUF
- Adaptador PEFT LoRA: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSQLite
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQLite-Hard-Corpus
- Otros enlaces (papers, blogs, demos): no disponibles en la informacion proporcionada.
