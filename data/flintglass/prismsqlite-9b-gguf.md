# flintglass/PrismSQLite-9B-GGUF

## Resumen

PrismSQLite-9B-GGUF es la distribucion en formato GGUF (cuantizacion Q4_K_M) del modelo PrismSQLite-9B, un ajuste fino de Qwen/Qwen3.5-9B desarrollado por flintglass y especializado en SQLite 3.40+. El modelo resuelve tareas de generacion y correccion de SQL, DDL, DML y triggers sobre SQLite, con enfasis en construcciones avanzadas como FTS5, JSON1, funciones de ventana, CTEs recursivas, tablas STRICT y UPSERT con RETURNING.

Su relevancia radica en que todas las consultas del corpus de entrenamiento se ejecutaron en vivo contra una base de datos visible y otra oculta adversarial en SQLite 3.40+ aislado, lo que produce un modelo orientado a ejecucion verificada y no solo a coincidencia textual. Con 8.953.803.264 parametros (arquitectura densa de 9B) y licencia Apache-2.0, se distribuye como un unico archivo GGUF de 5.29 GB pensado para llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama-server usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado en este repo) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`PrismSQLite-9B-Q4_K_M.gguf`, 5.29 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 9B parametros, y se ajusta mediante un adaptador PEFT LoRA (publicado por separado como flintglass/PrismSQLite-9B) sobre el dataset flintglass/PrismSQLite-Hard-Corpus. Segun la model card, el corpus se sintetizo con google/gemma-4-26b-a4b-it (Apache-2.0) y cada consulta o script DDL/DML/trigger se ejecuto en vivo contra dos bases de datos SQLite 3.40+ aisladas: una visible y otra oculta adversarial, con `PRAGMA foreign_keys = ON`, FTS5, JSON1, funciones de ventana, CTEs recursivas, tablas STRICT, UPSERT ... RETURNING y triggers.

La seleccion de checkpoint se realizo estrictamente sobre el conjunto de validacion (best_epoch=1). No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO. La model card indica que los benchmarks son tareas SQLite 3.40+ autocontenidas en memoria, sin adjuntos en disco ni extensiones cargables.

## Capacidades

- Generacion de SQL para SQLite 3.40+: consultas, DDL, DML, triggers y scripts completos.
- Uso de caracteristicas avanzadas de SQLite: FTS5, JSON1, funciones de ventana, CTEs recursivas, tablas STRICT y UPSERT con RETURNING.
- Razonamiento orientado a ejecucion verificada: el entrenamiento penaliza soluciones que fallan contra bases de datos ocultas adversariales.
- Generacion de codigo SQL concisa: reduccion media de tokens de salida del 35,9% frente al modelo base en el conjunto hard_test.
- Conversacional (tag `conversational` en el Hub).
- Compatibilidad con endpoints (`endpoints_compatible`) y despliegue en llama.cpp y Ollama.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de migraciones de esquema: el modelo genera scripts DDL con tablas STRICT, claves foraneas y triggers, y su entrenamiento con `PRAGMA foreign_keys = ON` reduce errores de integridad referencial en migraciones incrementales.
- Generacion de consultas analiticas sobre SQLite: funciones de ventana, CTEs recursivas y agregaciones JSON1 se cubren de forma nativa, adecuado para informes embebidos en aplicaciones de escritorio o moviles que usan SQLite como motor local.
- Busqueda de texto completo con FTS5: el modelo produce definiciones de tablas virtuales FTS5, triggers de sincronizacion y consultas MATCH, un caso frecuente en aplicaciones offline con busqueda local.
- Correccion y depuracion de SQL: dada una consulta fallida y el esquema, el modelo propone una version corregida; la verificacion contra base oculta en entrenamiento favorece soluciones que funcionan con datos distintos de los de ejemplo.
- Integracion en pipelines de CI/CD para validacion de SQL: el GGUF puede servirse con llama-server y usarse como paso de generacion o revision de scripts SQL antes de ejecutarlos contra una base de pruebas.
- Agentes de automatizacion de bases de datos locales: con contexto de 8192 tokens (segun el ejemplo de despliegue) puede gestionar conversaciones multi-turno para inspeccionar esquemas, crear indices y optimizar consultas en herramientas de desarrollo.
- Soporte en IDE o editor de SQL: autocompletado y generacion de consultas con un modelo de 5.29 GB cuantizado que cabe en GPU de consumo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `hard_test` (n=500, misma evaluacion para base y ajustado):

| Modelo | All-SQLite Pass@1 | Higiene | Pass visible | Pass oculta | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Qwen3.8-27B | 67,00% | 100,0% | 67,6% | 67,0% | 452,4 |
| PrismSQLite-9B (9B denso) | 63,60% | 100,0% | 64,2% | 63,6% | 383,6 |
| Gemma-4-31B-IT | 57,80% | 100,0% | 58,6% | 57,8% | 568,1 |
| GPT-OSS-120B | 52,20% | 100,0% | 52,4% | 52,2% | 699,3 |
| Qwen3.6-35B-A3B | 51,20% | 100,0% | 51,6% | 51,2% | 612,0 |
| DeepSeek-V3.2 | 48,40% | 100,0% | 49,2% | 48,4% | 642,9 |
| Base identica (Qwen/Qwen3.5-9B) | 39,40% | 100,0% | 39,6% | 39,4% | 598,1 |

Mejora del ajuste frente a su base: +24,20 puntos en Pass@1 global, +24,6 puntos en visible y +24,2 puntos en oculta, con una reduccion del 35,9% en tokens de salida medios (598,1 a 383,6). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 5.29 GB; con overhead de contexto de 8192 tokens se situa aproximadamente entre 6 y 7 GB de VRAM.
- GPU recomendadas: cabe en GPU de consumo con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090); en datacenter, A100, H100 o L40S con amplio margen.
- Cabe en consumer GPU: si, en cualquier GPU con 8 GB o mas, y en CPU via llama.cpp con cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-server -hf flintglass/PrismSQLite-9B-GGUF:Q4_K_M --port 8080 -c 8192`), Ollama (`ollama run hf.co/flintglass/PrismSQLite-9B-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF (llama-cpp-python, LM Studio).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 SQLite (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSQLite-9B-GGUF | ~9B denso | no disponible | 63,60% | Apache-2.0 | GGUF en HF; adaptador LoRA en repo aparte |
| Qwen/Qwen3.5-9B (base) | ~9B denso | no disponible | 39,40% | Apache-2.0 | HF |
| Gemma-4-31B-IT | ~31B | no disponible | 57,80% | no disponible | HF |
| Qwen3.6-35B-A3B | ~35B (MoE) | no disponible | 51,20% | no disponible | HF |

PrismSQLite-9B logra el mejor Pass@1 por parametro de la tabla publicada, superando a modelos de 31B y 35B y quedando solo por detras de Qwen3.8-27B (67,00%), con menor numero de tokens de salida que todos los comparados.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste se centra en SQLite 3.40+; su rendimiento en otros dialectos SQL (PostgreSQL, MySQL, T-SQL) no esta evaluado y no debe asumirse.
- Los benchmarks son sinteticos y autocontenidos en memoria: no cubren adjuntos en disco ni extensiones cargables, por lo que el rendimiento en escenarios reales con extensiones puede diferir.
- Sesgo de dominio: al entrenarse solo con PrismSQLite-Hard-Corpus, el modelo puede degradar capacidades generales de conversacion o codigo no SQL respecto al base Qwen3.5-9B.
- Riesgo de alucinacion: como cualquier modelo generativo, puede producir SQL sintacticamente valido pero semanticamente incorrecto; se recomienda validar contra una base de datos real antes de ejecutar en produccion.
- Idioma: no se especifican idiomas soportados; la model card esta en ingles y no hay evaluacion multilingue.
- Licencia Apache-2.0: permite uso comercial, pero el autor declara que el corpus se sintetizo con google/gemma-4-26b-a4b-it; conviene revisar las condiciones de la licencia de Gemma si se redistribuye el modelo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion externa de la comunidad sobre los resultados publicados.
- No se documenta la longitud de contexto nativa del modelo ni si el ajuste LoRA la preserva.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismSQLite-9B-GGUF
- Adaptador PEFT LoRA: https://huggingface.co/flintglass/PrismSQLite-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQLite-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
