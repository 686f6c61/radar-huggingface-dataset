# flintglass/PrismDB-9B

## Resumen

PrismDB-9B es un adaptador LoRA (PEFT) publicado por flintglass sobre el modelo base Qwen/Qwen3.5-9B, especializado en generacion y verificacion de SQL y ORM en tres motores: DuckDB (OLAP), PostgreSQL 16/17 con Row Level Security estricta y SQLAlchemy 2.0. El autor lo presenta como un "super-especialista" local bajo licencia Apache-2.0, orientado a tareas de bases de datos donde el modelo base falla de forma sistematica, especialmente en ORM y en consultas analiticas.

La propuesta diferencial no es solo el fine-tuning, sino el protocolo de evaluacion: las tareas se verifican mediante ejecucion real (DuckDB sobre dos snapshots, SQLAlchemy sobre SQLite dual) y compilacion con el parser C oficial de PostgreSQL (`libpg_query` via `pglast`). El autor reporta una mejora de macro Pass@1 de 36,44% a 73,11% sobre 900 tareas held-out, con reduccion del 18,6% en longitud media de salida.

El repositorio pesa 0,5 GB y contiene unicamente los pesos del adaptador, no el modelo completo; para desplegarlo en Ollama, llama.cpp o LM Studio existe una variante GGUF publicada aparte. El modelo esta entrenado y evaluado exclusivamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-9B) con adaptador LoRA (PEFT) |
| Parametros totales | 9B en el modelo base; tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio PEFT; existe variante GGUF publicada aparte (`flintglass/PrismDB-9B-GGUF`) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF en el repositorio derivado |

## Arquitectura y entrenamiento

PrismDB-9B es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-9B, por lo que hereda la arquitectura transformer del modelo base y anade pesos de bajo rango. El repositorio usa la libreria `peft` y almacena los pesos en `safetensors`. No se detalla en la informacion disponible el rango del adaptador, los modulos objetivo ni los hiperparametros de entrenamiento.

El entrenamiento se realizo sobre tres corpus propietarios del autor, todos bajo licencia Apache-2.0: `flintglass/PrismSQL-DuckDB-Hard-Corpus`, `flintglass/PrismPostgres-Hard-Corpus` y `flintglass/PrismSQLAlchemy-Hard-Corpus`. La seleccion de checkpoint se hizo solo con validacion. La evaluacion emplea un protocolo identico de 1-shot con `temperature=0.0` para base y modelo entrenado, y verifica las salidas con ejecucion real: DuckDB sobre dos snapshots (muestra y base oculta de casos limite), compilacion de DDL/RLS/consultas PostgreSQL mediante `libpg_query` (`pglast`) y ejecucion de codigo SQLAlchemy 2.0 sobre dos bases SQLite con comprobacion estricta de sintaxis 2.0. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de SQL analitico para DuckDB (OLAP), con verificacion por ejecucion sobre dos bases de datos.
- Generacion de DDL, politicas RLS y consultas para PostgreSQL 16/17, verificadas con el parser C oficial `libpg_query`.
- Generacion de codigo ORM moderno con SQLAlchemy 2.0, verificado por ejecucion sobre SQLite dual.
- Especializacion en esquemas y dialectos "hard": el autor reporta mejoras especialmente altas en SQLAlchemy (+62 puntos) y PostgreSQL (+31,67 puntos).
- Reduccion de longitud de salida (de 515,7 a 419,9 tokens de media), lo que sugiere respuestas mas concisas en tareas de SQL.
- Capacidades generales heredadas de Qwen/Qwen3.5-9B (razonamiento, codigo, tool calling, agentes, multilingue) no estan verificadas ni documentadas en la informacion disponible para este adaptador.
- No se documenta soporte de vision, audio ni modo thinking especifico en la model card.

## Casos de uso

- Generacion de consultas OLAP en DuckDB: el modelo produce SQL analitico verificado por ejecucion sobre snapshots de base de datos, adecuado para pipelines de analitica local donde se necesita SQL correcto sin iteracion manual.
- Migraciones y politicas de seguridad en PostgreSQL: genera DDL y politicas RLS que se compilan con `libpg_query`, util para revisiones automatizadas de cambios de esquema en CI antes de aplicar migraciones.
- Generacion de codigo SQLAlchemy 2.0: el adaptador esta entrenado y verificado con ejecucion real sobre SQLite, por lo que encaja en tareas de scaffolding de modelos ORM y consultas tipadas en proyectos Python.
- Asistente de bases de datos en IDE o CLI: al ser un adaptador local Apache-2.0 sobre un 9B, puede desplegarse en estaciones de trabajo para autocompletar y corregir SQL sin enviar esquemas a servicios externos.
- Evaluacion y benchmarking interno de motores SQL: el protocolo de verificacion por ejecucion y parser C permite reutilizar el modelo como generador de casos de prueba para validar dialectos y reglas RLS.
- Integracion en pipelines de CI/CD de bases de datos: el modelo puede generar y validar consultas o migraciones contra bases de prueba, reduciendo el coste de revision manual en repositorios con muchos cambios de esquema.
- Agente de base de datos en entornos con requisitos de privacidad: al ejecutarse en local y bajo Apache-2.0, es apto para entornos donde no se permite enviar esquemas a APIs externas, siempre que se valide contra los esquemas propios.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 900 tareas held-out `hard_test` (300 por motor), protocolo 1-shot con `temperature=0.0`:

| Motor y verificador | Base Qwen/Qwen3.5-9B | PrismDB-9B | Ganancia | Mejor modelo frontier zero-shot (n=500) |
|---|---:|---:|---:|---|
| PrismSQL-DuckDB (DuckDB OLAP SQL, doble BD) | 27,33% | 43,67% | +16,34 pts | no disponible |
| PrismPostgres (libpg_query PG16/17 + RLS estricta) | 67,33% | 99,00% | +31,67 pts | Gemma-4-31B-IT (99,80%) |
| PrismSQLAlchemy (SQLAlchemy 2.0 ORM, doble BD) | 14,67% | 76,67% | +62,00 pts | no disponible |
| Macro 3 motores (n=900) | 36,44% | 73,11% | +36,67 pts | no disponible |

Metrica complementaria: longitud media de salida de 515,7 a 419,9 tokens (-18,6%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo de 9B en FP16 se situa en torno a 18-20 GB, y en cuantizaciones de 4 bits en torno a 6-7 GB, pero estos valores no estan confirmados por el autor.
- GPU recomendadas: no disponible. El modelo base es de 9B, por lo que cabe en GPUs consumer de gama alta (por ejemplo RTX 4090) en cuantizacion, y en A100/H100 sin cuantizar, pero el autor no publica requisitos.
- Cabe en GPU consumer: previsiblemente si en cuantizacion 4-8 bits, aunque no se documenta en la informacion disponible.
- Opciones de despliegue: el repositorio PEFT requiere cargar Qwen/Qwen3.5-9B y aplicar el adaptador; el autor publica una variante GGUF (`flintglass/PrismDB-9B-GGUF`) para Ollama, llama.cpp y LM Studio. No se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas SQL/ORM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismDB-9B | 9B (base) + adaptador LoRA | no disponible | Macro 73,11% (n=900); Postgres 99,00% | apache-2.0 | Hugging Face (PEFT y GGUF) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Macro 36,44% (n=900); Postgres 67,33% | no disponible en esta ficha | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | Postgres 99,80% (zero-shot, n=500); resto no disponible | no disponible en esta ficha | no disponible en esta ficha |

No se dispone de datos comparativos de otros especialistas SQL de 9B en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado solo en ingles; el rendimiento en otros idiomas no esta documentado.
- El autor advierte explicitamente de una distribucion sintetica en los corpora de entrenamiento y recomienda evaluar contra esquemas y dialectos de produccion propios antes del despliegue.
- Los resultados de benchmarks son autoinformados por el autor y no han sido replicados de forma independiente en la informacion disponible.
- El repositorio contiene solo el adaptador LoRA (0,5 GB); es necesario descargar el modelo base Qwen/Qwen3.5-9B para su uso.
- El rendimiento en DuckDB OLAP es el mas bajo de los tres motores (43,67%), por lo que no debe asumirse calidad equivalente entre motores.
- No se documentan sesgos conocidos, riesgo de alucinacion especifico ni limitaciones de contexto.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y de los corpus de entrenamiento antes de un despliegue comercial.
- No se documenta soporte de tool calling, agentes ni otras capacidades generales del modelo base para este adaptador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/flintglass/PrismDB-9B
- Variante GGUF: https://huggingface.co/flintglass/PrismDB-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Corpus DuckDB: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
- Corpus PostgreSQL: https://huggingface.co/datasets/flintglass/PrismPostgres-Hard-Corpus
- Corpus SQLAlchemy: https://huggingface.co/datasets/flintglass/PrismSQLAlchemy-Hard-Corpus
