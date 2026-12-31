# flintglass/PrismSQLite-27B-GGUF

## Resumen

PrismSQLite-27B es un ajuste fino del modelo Qwen/Qwen3.8-27B (27B parametros densos) desarrollado por flintglass, especializado exclusivamente en generacion y depuracion de SQL para SQLite 3.40+. El modelo se entrena sobre un corpus sintetico propio, PrismSQLite-Hard-Corpus, en el que cada consulta y cada script DDL/DML o de triggers se ejecuta en vivo contra dos bases de datos: una visible y otra oculta y adversaria, en un entorno SQLite aislado con claves foraneas activadas, FTS5, JSON1, funciones de ventana, CTE recursivas, tablas STRICT, UPSERT con RETURNING y triggers.

El ajuste consigue subir el Pass@1 en tareas de SQLite de 67,20% a 80,20% (evaluacion hard_test con n=500, identica para el modelo base y el ajustado) y reducir la longitud media de salida un 25,8%, pasando de 452,8 a 335,8 tokens. El modelo base es de arquitectura densa y el autor distribuye los resultados en formato GGUF Q4_K_M (15,59 GB), compatible con llama.cpp y Ollama, con un tamano de repositorio de 16,7 GB.

Es relevante para desarrolladores que necesitan un asistente de SQL/SQLite fiable y autohospedado con licencia Apache-2.0, y para investigadores interesados en metodos de entrenamiento verificado por ejecucion (execution-verified) y en la evaluacion sobre bases de datos ocultas adversarias. El ajuste existe en dos formatos: un adaptador LoRA PEFT (flintglass/PrismSQLite-27B) y la cuantizacion GGUF que describe esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.8-27B); no se especifica el detalle interno |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible (modelo denso, sin MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso emplea `-c 8192` |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo publicado); el adaptador PEFT LoRA se distribuye aparte |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (PrismSQLite-27B-Q4_K_M.gguf); adaptador PEFT LoRA en el repo flintglass/PrismSQLite-27B |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, de 26,90 mil millones de parametros con arquitectura densa. Sobre el se aplica un ajuste fino LoRA (PEFT) entrenado exclusivamente con el dataset flintglass/PrismSQLite-Hard-Corpus, un corpus sintetico generado con google/gemma-4-26b-a4b-it (licencia Apache-2.0). El corpus se verifico ejecutando cada tarea contra SQLite 3.40+ en dos bases de datos, una visible y otra oculta y adversaria, lo que actua como mecanismo de filtrado por ejecucion ("execution-verified"). La seleccion de checkpoint se hizo estrictamente sobre el conjunto de validacion (best_epoch=1), excluyendo cualquier tipo de seleccion basada en el test.

Los benchmarks del modelo son tareas SQL dentro de SQLite 3.40+ en memoria, sin adjuntos externos ni extensiones C cargables. No se documentan en la model card el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se empleo RLHF, DPO u otra preferencia. Tampoco se describe ninguna innovacion arquitectonica sobre el modelo base; el trabajo se centra en el ajuste, la verificacion por ejecucion y la reduccion de longitud de salida.

## Capacidades

- Generacion de consultas SQL y SQL dialecto SQLite 3.40+ (SELECT, joins, subconsultas, CTE, ventana).
- Generacion de DDL y DML: CREATE TABLE (incluidas tablas STRICT), ALTER TABLE, UPSERT con RETURNING.
- Generacion de triggers, restricciones e integridad referencial (PRAGMA foreign_keys = ON).
- Conocimiento de funcionalidades avanzadas de SQLite: FTS5 (busqueda de texto completo), JSON1, funciones de ventana y CTE recursivas.
- Redaccion y depuracion de scripts SQL que deben ejecutarse contra bases de datos concretas.
- Comportamiento contrastado en bases de datos adversarias ocultas (Pass@1 sobre base oculta 80,2%), lo que reduce la probabilidad de soluciones sobreajustadas al esquema visible.
- Salidas mas concisas que el modelo base (335,8 frente a 452,8 tokens de media).
- No hay evidencia en la model card de soporte explicito de tool calling, agentes, capacidades multimodales, audio o modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Generacion de consultas de analisis sobre una base SQLite local: el modelo redacta SELECT con funciones de ventana y CTE recursivas que se ejecutan directamente sobre el esquema de la aplicacion, con resultados verificados contra una base de datos oculta.
- Creacion de esquemas y migraciones: genera sentencias CREATE TABLE STRICT, restricciones, indices y migraciones DDL respetando PRAGMA foreign_keys = ON.
- Implementacion de busqueda de texto completo (FTS5) y almacenamiento de documentos JSON: el modelo produce el DDL de tablas virtuales FTS5 y las consultas de reordenacion y filtrado sobre JSON1.
- Triggers y logica de integridad: genera triggers de auditoria o de mantenimiento de columnas calculadas y UPSERT con RETURNING para operaciones idempotentes.
- Asistente de depuracion de SQL en pipelines de ingenieria: recibe un error de SQLite y una consulta fallida y produce una version corregida que se somete a pruebas automaticas antes de desplegarse.
- Generacion SQL para herramientas locales: al ejecutarse con llama.cpp o Ollama en maquinas sin GPU o con GPU de consumo, el modelo puede incrustarse en clientes de escritorio que operan bases SQLite locales sin enviar el esquema a la nube.
- Evaluacion y entrenamiento de investigacion: sirve como referencia de ejecucion-verificada y base para experimentos de LoRA sobre tareas SQLite con base de datos oculta adversaria.

## Benchmarks y rendimiento

Resultados del autor en `hard_test` (n=500, tareas SQLite 3.40+ en memoria, base visible + base oculta adversaria):

| Modelo | All-SQLite Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismSQLite-27B (27B denso) | 80,20% | 100,0% | 81,8% | 80,2% | 335,8 |
| Qwen/Qwen3.8-27B (base identico) | 67,20% | 100,0% | 68,0% | 67,2% | 452,8 |
| Qwen3.8-27B (qwen/qwen3.8-27b) | 67,00% | 100,0% | 67,6% | 67,0% | 452,4 |
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 57,80% | 100,0% | 58,6% | 57,8% | 568,1 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 52,20% | 100,0% | 52,4% | 52,2% | 699,3 |
| Qwen3.6-35B-A3B (qwen/qwen3.6-35b-a3b) | 51,20% | 100,0% | 51,6% | 51,2% | 612,0 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 48,40% | 100,0% | 49,2% | 48,4% | 642,9 |

No se proporcionan resultados de MMLU, HumanEval, GSM8K u otros benchmarks generales en la informacion disponible. Las metricas anteriores son autoinformadas por el autor y corresponden a un corpus sintetico sin adjuntos externos ni extensiones C cargables.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M pesa 15,59 GB; con metadatos y contexto de 8192 tokens, cabe en GPUs de 24 GB (RTX 4090), 40/48 GB (A100 40GB / L40S) y 80 GB (A100 80GB / H100).
- En GPUs de consumo: RTX 4090 (24 GB) con contexto 8192 es la opcion comoda; GPUs de 12-16 GB solo admitirian cuantizaciones menores, no publicadas por el autor.
- Para longitudes de contexto mayores el uso de memoria crece por la cache KV y puede superar los 24 GB.
- Despliegue: llama-server (llama.cpp) y Ollama con la referencia `hf.co/flintglass/PrismSQLite-27B-GGUF:Q4_K_M`. Compatibilidad con vLLM o TGI no esta documentada para pesos GGUF.
- Comando de ejemplo: `llama-server -hf flintglass/PrismSQLite-27B-GGUF:Q4_K_M --port 8080 -c 8192`.
- Latencia y throughput: no disponibles. La model card unicamente reporta la reduccion de 25,8% de tokens de salida, que incide directamente en el coste y latencia por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Pass@1 SQLite (hard_test) | Tokens medios | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| flintglass/PrismSQLite-27B-GGUF | 26,9B (denso) | 80,20% | 335,8 | Apache-2.0 | GGUF + adaptador LoRA |
| Qwen/Qwen3.8-27B (base) | 26,9B (denso) | 67,20% | 452,8 | Apache-2.0 | si |
| Gemma-4-31B-IT | 31B | 57,80% | 568,1 | no disponible | si |
| Qwen3.6-35B-A3B | 35B (MoE) | 51,20% | 612,0 | no disponible | si |
| GPT-OSS-120B | 120B | 52,20% | 699,3 | no disponible | si |
| DeepSeek-V3.2 | no disponible | 48,40% | 642,9 | no disponible | si |

La ventaja de PrismSQLite-27B se concentra en la tarea especifica de SQLite; no hay datos comparativos de proposito general.

## Limitaciones y advertencias

- Evaluacion autoinformada por el autor (n=500) y sobre un corpus sintetico: no se aportan resultados de evaluaciones independientes ni benchmarks estandar.
- Las tareas se ejecutan en SQLite en memoria, sin adjuntos en disco ni extensiones C cargables; el rendimiento sobre esquemas muy grandes o extensiones externas no esta medido.
- El modelo esta especializado en SQLite 3.40+; su comportamiento en otros dialectos (PostgreSQL, MySQL, T-SQL) no esta documentado y no debe asumirse.
- La model card no detalla sesgos, idiomas soportados ni composicion del dataset, por lo que no es posible caracterizar sus sesgos con datos.
- Riesgo de alucinacion en bases de esquema grande: el entrenamiento, aunque verificado por ejecucion sobre base visible y oculta, no garantiza cobertura de esquemas arbitrarios.
- Al ser un ajuste LoRA sobre un base de 27B y cuantizado a Q4_K_M, existe una perdida de precision adicional por cuantizacion no cuantificada en la model card.
- El repositorio GGUF tiene 0 descargas y 0 likes en la fecha de creacion, sin historial de uso en produccion.
- Licencia Apache-2.0: permite uso comercial, pero la model card no documenta las obligaciones de atribucion especificas del corpus sintetico generado con Gemma-4-26B-A4B-IT.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismSQLite-27B-GGUF
- Adaptador PEFT LoRA: https://huggingface.co/flintglass/PrismSQLite-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQLite-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Generador sintetico del corpus: https://huggingface.co/google/gemma-4-26b-a4b-it (referenciado en la model card)
