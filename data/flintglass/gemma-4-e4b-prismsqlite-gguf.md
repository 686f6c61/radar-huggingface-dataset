# flintglass/Gemma-4-E4B-PrismSQLite-GGUF

## Resumen

Gemma-4-E4B-PrismSQLite es un ajuste fino (LoRA PEFT) de `google/gemma-4-e4b-it` especializado en SQL para SQLite 3.40+, desarrollado por el usuario flintglass y distribuido en formato GGUF para su uso con llama.cpp y Ollama. El modelo resuelve la generacion y depuracion de consultas SQL, DDL, DML y triggers sobre SQLite, incluyendo caracteristicas avanzadas como FTS5, JSON1, funciones de ventana, CTEs recursivas, tablas `STRICT`, `UPSERT ... RETURNING` y triggers.

El entrenamiento se realizo exclusivamente sobre el corpus sintetico `flintglass/PrismSQLite-Hard-Corpus`, con verificacion de ejecucion en vivo contra dos bases de datos por tarea: una visible y otra adversaria oculta, en instancias aisladas de SQLite 3.40+ con `PRAGMA foreign_keys = ON`. Segun la model card, este ajuste eleva el Pass@1 de `44,60%` a `67,80%` (+23,20 puntos) sobre un conjunto de prueba de 500 tareas, reduciendo ademas la longitud media de salida de 861,1 a 450,8 tokens.

La relevancia practica radica en que un modelo de tamano pequeno (4B parametros efectivos segun la propia nomenclatura del autor; 7.463.013.674 parametros en los pesos completos registrados en el Hub) iguala o supera en esta tarea concreta a modelos mucho mayores como Qwen3.8-27B (67,00%), Gemma-4-31B-IT (57,80%) o GPT-OSS-120B (52,20%), y se ejecuta en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de google/gemma-4-e4b-it mediante LoRA PEFT) |
| Parametros totales | 7.463.013.674 (metadatos del Hub); 4B efectivos segun la model card ("Gemma 4 E4B") |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de arranque usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado: 4,94 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama); adaptador LoRA PEFT original en `flintglass/Gemma-4-E4B-PrismSQLite` |

## Arquitectura y entrenamiento

La arquitectura interna no se detalla en la model card: se indica unicamente que el modelo base es `google/gemma-4-e4b-it` y que el ajuste se realizo como adaptador LoRA PEFT (repositorio `flintglass/Gemma-4-E4B-PrismSQLite`, etiquetado como "Wave 61"). No se especifican datos sobre capas, atencion, dimension de embeddings ni mecanismos de MoE o estado recurrente.

El conjunto de entrenamiento es `flintglass/PrismSQLite-Hard-Corpus`, un corpus sintetico generado con `google/gemma-4-26b-a4b-it` (Apache-2.0) y verificado en vivo con SQLite 3.40+ sobre bases de datos visibles y ocultas. Cada script DDL/DML/trigger y cada consulta se ejecuta contra ambas bases en instancias aisladas con `PRAGMA foreign_keys = ON`, FTS5, JSON1, funciones de ventana, CTEs recursivas, tablas `STRICT`, `UPSERT ... RETURNING` y triggers. La seleccion de checkpoint se hizo solo con validacion estricta (`best_epoch=2`). No se menciona RLHF, DPO ni técnicas de decodificacion especulativa.

## Capacidades

- Generacion de consultas SQL para SQLite 3.40+ con soporte de FTS5, JSON1, funciones de ventana, CTEs recursivas, tablas `STRICT`, `UPSERT ... RETURNING` y triggers.
- Generacion de scripts DDL y DML (creacion de esquemas, indices, vistas, modificaciones de datos).
- Verificacion de ejecucion: el entrenamiento y las metricas miden la ejecucion real de cada script en bases visibles y ocultas, lo que se traduce en salidas validadas funcionalmente y no solo sintacticamente.
- Reduccion de la longitud de salida: 450,8 tokens medios frente a 861,1 del modelo base, con la misma tasa de limpieza ("Hygiene" 100,0%).
- Formato conversacional (`conversational` en los tags del Hub).
- Despliegue compatible con llama.cpp y Ollama; etiqueta `endpoints_compatible`.
- No se documentan capacidades de tool calling, uso de agentes, vision, audio, razonamiento multi-paso fuera del dominio SQL, ni modo de pensamiento con etiquetas think.
- Idiomas: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de escritura de consultas sobre bases SQLite embebidas: el modelo genera SQL con FTS5, JSON1 y funciones de ventana a partir de un esquema dado, util para aplicaciones moviles o de escritorio que usan SQLite como almacen local y necesitan consultas generadas en tiempo de ejecucion.
- Migraciones y cambios de esquema: generar scripts DDL con tablas `STRICT`, restricciones de clave foranea e indices, aprovechando que el ajuste se entreno con `PRAGMA foreign_keys = ON` para producir DDL que respete integridad referencial.
- Automatizacion de tareas con triggers y `UPSERT ... RETURNING`: dado que el corpus cubre triggers y sintaxis de actualizacion-por-insercion, el modelo es adecuado para redactar logica de sincronizacion en SQLite sin salir del motor.
- Depuracion y correccion de consultas fallidas: se le puede pasar el esquema, la consulta y el error de ejecucion para que proponga una version corregida; las tasas de ejecucion en base visible (68,4%) y oculta (67,8%) indican que una mayoria de sus propuestas son ejecutables y semanticamente correctas sobre datos no vistos.
- Validacion de esquemas en pipelines de CI: con salidas mas cortas (450,8 tokens frente a 861,1) y limpieza del 100%, el modelo puede integrarse como paso automatico de generacion/revision de SQL sobre ficheros `.sql` versionados.
- Despliegue en local o en el borde con Ollama: al estar publicado en GGUF Q4_K_M (4,94 GB) y arrancarse con `ollama run hf.co/flintglass/Gemma-4-E4B-PrismSQLite-GGUF:Q4_K_M`, encaja en estaciones de trabajo sin GPU de datacenter para tareas de asistencia SQL offline.
- Generacion de conjuntos de datos de prueba SQL: puede producir consultas y scripts de ejemplo sobre un esquema SQLite para poblar tests o documentacion técnica.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `hard_test`, `n=500`, mismo conjunto para todas las filas:

| Modelo | All-SQLite Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/Gemma-4-E4B-PrismSQLite (4B Effective) | 67,80% | 100,0% | 68,4% | 67,8% | 450,8 |
| Qwen3.8-27B | 67,00% | 100,0% | 67,6% | 67,0% | 452,4 |
| Gemma-4-31B-IT | 57,80% | 100,0% | 58,6% | 57,8% | 568,1 |
| GPT-OSS-120B | 52,20% | 100,0% | 52,4% | 52,2% | 699,3 |
| Qwen3.6-35B-A3B | 51,20% | 100,0% | 51,6% | 51,2% | 612,0 |
| DeepSeek-V3.2 | 48,40% | 100,0% | 49,2% | 48,4% | 642,9 |
| Identical Base (google/gemma-4-e4b-it) | 44,60% | 100,0% | 44,8% | 44,6% | 861,1 |

No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. Los datos anteriores son autoinformados por el autor y se refieren exclusivamente a tareas SQLite autoverificadas generadas de forma sintetica; la propia model card aclara que los benchmarks se ejecutan en SQLite 3.40+ en memoria, sin ficheros adjuntos ni extensiones cargables.

## Requisitos de hardware

- VRAM estimada para inferencia: con el fichero Q4_K_M de 4,94 GB, el peso de los pesos ocupa alrededor de 5 GB; con overhead de contexto y KV cache en `-c 8192`, se puede estimar aproximadamente entre 6 y 8 GB de VRAM segun backend y batch, aunque el dato exacto no esta publicado.
- GPU recomendadas: no hay datos de rendimiento por GPU en la informacion disponible. Por tamano de pesos, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) ejecutan el modelo con comodidad incluso con contexto largo; GPU de datacenter (A100, H100) sobran y no son necesarias para este tamaño.
- GPU de consumo: el modelo cabe en GPU de consumo modernas de 8 GB o mas con Q4_K_M y contexto moderado; el dato de modelo minimo no esta verificado por el autor.
- Opciones de despliegue documentadas: llama.cpp (`llama-server -hf flintglass/Gemma-4-E4B-PrismSQLite-GGUF:Q4_K_M --port 8080 -c 8192`) y Ollama (`ollama run hf.co/flintglass/Gemma-4-E4B-PrismSQLite-GGUF:Q4_K_M`). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el unico dato indirecto es la reduccion de tokens de salida medios (450,8 frente a 861,1 del base), que implica del orden de un 47,6% menos de tokens generados por tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea y contexto | Pass@1 SQLite (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismSQLite | 7,46B en pesos (4B efectivos segun el autor) | SQLite 3.40+; contexto no disponible | 67,80% | Apache-2.0 | GGUF Q4_K_M y adaptador LoRA |
| google/gemma-4-e4b-it (base) | mismo base | Generico; contexto no disponible | 44,60% | no disponible en la ficha | Hugging Face |
| Qwen3.8-27B | 27B | Generico; contexto no disponible | 67,00% | no disponible en la ficha | Hugging Face |
| Gemma-4-31B-IT | 31B | Generico; contexto no disponible | 57,80% | no disponible en la ficha | Hugging Face |
| GPT-OSS-120B | 120B | Generico; contexto no disponible | 52,20% | no disponible en la ficha | no disponible en la ficha |

El modelo se distingue por ofrecer el mismo nivel de acierto que un modelo de 27B con un peso en pesos de 7,46B y un fichero cuantizado de 4,94 GB, a costa de estar especializado exclusivamente en SQLite y entrenado sobre datos sinteticos. No hay alternativas especificas de SQLite comparadas en la informacion disponible.

## Limitaciones y advertencias

- Dominio muy estrecho: el modelo esta especializado en SQLite 3.40+; su comportamiento en otros motores SQL (PostgreSQL, MySQL, SQL Server) o en tareas generales no esta documentado y es probable que degradarse respecto al base.
- Datos de entrenamiento y evaluacion sinteticos: el corpus se genero con `google/gemma-4-26b-a4b-it` y los benchmarks se ejecutan en SQLite 3.40+ en memoria, sin ficheros adjuntos ni extensiones cargables. La generalizacion a esquemas reales complejos puede ser inferior a la reportada.
- Metricas autoinformadas: las cifras de `hard_test` (n=500) las publica el propio autor y no hay evaluacion independiente.
- Riesgo de alucinacion en esquemas no vistos: aunque el 67,8% de las tareas en base oculta pasan, casi un tercio de las propuestas pueden ser incorrectas o no ejecutables; en produccion se recomienda validar siempre contra el motor antes de aplicar DDL/DML.
- Idiomas: no disponibles; el autor no declara cobertura multilingue, por lo que no se debe asumir soporte de castellano en las respuestas.
- Contexto: no se publica la longitud de contexto nativa ni el comportamiento mas alla de los 8192 tokens del ejemplo de arranque.
- Modelo publicado hace muy poco: cero descargas y cero likes en el Hub en el momento de la consulta, sin historial de mantenimiento ni versionado posterior.
- Licencia: Apache-2.0 declarada tanto para el modelo como para el corpus de entrenamiento, lo que permite uso comercial; conviene revisar aun asi los terminos del modelo base `google/gemma-4-e4b-it` en su ficha original, ya que la ficha no aclara la licencia del base.
- Unica cuantizacion disponible: solo Q4_K_M; no hay variantes de mayor precision para evaluar la perdida por cuantizacion.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSQLite-GGUF
- Adaptador LoRA PEFT: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSQLite
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQLite-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
