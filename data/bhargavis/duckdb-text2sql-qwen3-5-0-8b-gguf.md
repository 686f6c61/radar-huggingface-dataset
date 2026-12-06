# bhargavis/duckdb-text2sql-qwen3.5-0.8b-gguf

## Resumen

DuckDB text-to-SQL Qwen3.5-0.8B GGUF es un modelo especializado en la traduccion de preguntas en lenguaje natural a consultas SQL para el motor analitico DuckDB. Lo desarrolla el usuario independiente bhargavis y parte del modelo base Qwen/Qwen3.5-0.8B, al que se le ha fusionado el adaptador LoRA `run2` del propio autor y posteriormente se ha convertido a formato GGUF para su uso con llama.cpp. Su proposito es resolver una tarea muy concreta: dado un esquema de base de datos y una pregunta en ingles, devolver una unica consulta DuckDB valida.

El modelo tiene 752.393.024 parametros reales (aproximadamente 0,75 mil millones) y un tamano de repositorio de 0,8 GB. Se distribuye unicamente en cuantizacion Q8_0, con un fichero de 812 MB, y esta pensado para ejecutarse en CPU, lo que lo hace accesible en entornos sin GPU. La licencia es Apache 2.0, heredada del modelo base.

Su relevancia radica en que demuestra que un modelo de menos de mil millones de parametros, afinado de forma especifica, puede duplicar la precision de ejecucion de su base en una tarea de text-to-SQL sobre DuckDB (del 30,0 % al 60,0 % en la evaluacion del autor), manteniendo la capacidad de correr en hardware modesto. Es una pieza util para pipelines de analitica conversacional donde el coste de inferencia y la latencia importan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B; detalles no disponibles) |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | Q8_0 (unico publicado); Q4_K_M evaluado pero no publicado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una adaptacion del modelo base Qwen/Qwen3.5-0.8B, un transformer de aproximadamente 0,75 mil millones de parametros. Sobre el se aplico un ajuste fino mediante LoRA (adaptador `run2`, publicado en `bhargavis/duckdb-text2sql-qwen3.5-0.8b-lora`), que posteriormente se fusiono en el modelo base en precision fp32, se convirtio a f16 con `convert_hf_to_gguf.py` de llama.cpp y se cuantizo a Q8_0.

Los datos de entrenamiento provienen de dos conjuntos: `bhargavis/spider-duckdb` (derivado de Spider, con licencia CC BY-SA 4.0) y `bhargavis/duckdb-text2sql-synth` (conjunto sintetico especifico de DuckDB, con licencia MIT). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo incorpora un modo de razonamiento (thinking) que, segun las instrucciones del autor, debe desactivarse para esta tarea.

## Capacidades

- Generacion de consultas SQL para DuckDB a partir de una pregunta en ingles y un esquema de base de datos.
- Salida estructurada: devuelve una unica consulta dentro de un bloque de codigo `sql`.
- Comprension de esquemas con tipos propios de DuckDB, incluidos arrays (`VARCHAR[]`).
- Ejecucion en CPU mediante llama.cpp, sin necesidad de GPU.
- Modo de razonamiento (thinking) disponible pero recomendado desactivado para text-to-SQL.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingues mas alla del ingles.

## Casos de uso

- Analitica conversacional sobre DuckDB: el modelo traduce preguntas de negocio en ingles a consultas ejecutables sobre un esquema dado, permitiendo a usuarios no tecnicos consultar datos sin escribir SQL.
- Asistente integrado en herramientas de BI: se puede desplegar en un servidor llama.cpp y conectar a un editor o chat interno para generar consultas de forma interactiva sobre esquemas conocidos.
- Generacion de consultas en pipelines ETL: dado un esquema de staging, el modelo produce consultas de transformacion que se validan y ejecutan en modo de solo lectura.
- Prototipado rapido en entornos sin GPU: al ejecutarse en CPU con un fichero de 812 MB, encaja en contenedores ligeros o portatiles para pruebas de concepto de text-to-SQL.
- Educacion y formacion en SQL: sirve para mostrar como se traduce una pregunta a SQL sobre DuckDB, con la ventaja de que las consultas generadas pueden ejecutarse y compararse con la referencia.
- Automatizacion de informes ad hoc: integrado en un bot que recibe preguntas y devuelve resultados de agregacion sobre bases DuckDB de tamano pequeno o medio, con la consulta ejecutada en sandbox de solo lectura.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son de exactitud de ejecucion sobre 50 preguntas escritas a mano en cuatro bases de datos DuckDB (una prediccion cuenta solo si se ejecuta y devuelve las filas de referencia), con llama.cpp en CPU, thinking desactivado y temperatura 0:

| Modelo | Global | Dificiles (13) |
|---|---|---|
| Qwen3.5-0.8B base, Q4_K_M | 30,0 % | 0 |
| Este modelo, precision completa en GPU | 60,0 % | 6 |
| Este modelo, Q8_0 (fichero publicado) | 60,0 % | 6 |
| Este modelo, Q4_K_M (no publicado) | 46,0 % | 3 |

El autor indica que Q8_0 iguala el resultado en precision completa y que la cuantizacion de 4 bits pierde 7 de las preguntas que la afinacion habia ganado, motivo por el que solo se publica Q8_0. No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el fichero Q8_0 ocupa 812 MB; en CPU requiere aproximadamente 1 GB de RAM libre para cargar el modelo, mas la memoria del contexto.
- GPU: no es necesario; el autor lo ejecuta en CPU. Cabe en cualquier GPU consumer con mas de 1 GB de VRAM (por ejemplo, GTX 1650, RTX 3060, RTX 4090), aunque no se documentan ganancias de rendimiento en GPU.
- Despliegue: llama.cpp, en concreto `llama-server` con `--jinja --reasoning off`, y por extension cualquier frontend compatible con GGUF (Ollama, LM Studio, entre otros).
- Contexto de ejecucion: el ejemplo del autor usa `-c 8192`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento text-to-SQL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3.5-0.8B + LoRA DuckDB) | 752 M | No disponible (ejemplo con 8192) | 60,0 % (50 preguntas, DuckDB) | Apache 2.0 | GGUF Q8_0 |
| Qwen3.5-0.8B base | 752 M | No disponible | 30,0 % (misma evaluacion) | Apache 2.0 | Multiples formatos |
| Alternativas especializadas en text-to-SQL de mayor tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparables con otros modelos especializados de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo entiende ingles; las preguntas en otros idiomas no estan soportadas segun la model card.
- El autor reconoce debilidades conocidas, principalmente la invencion de nombres de columna en esquemas no familiares.
- La evaluacion se limita a 50 preguntas sobre cuatro bases de datos, por lo que la cifra de 60,0 % no debe extrapolarse sin validacion propia.
- La cuantizacion Q4_K_M degrada notablemente el rendimiento (46,0 % frente a 60,0 %), por lo que no se recomienda su uso.
- Las consultas generadas deben ejecutarse en modo de solo lectura y en sandbox; el modelo no garantiza consultas seguras.
- Riesgo de alucinacion en la sintaxis SQL y en la referencia a tablas o columnas inexistentes.
- No se documentan sesgos especificos, pero al derivar de un modelo base general puede heredar los del modelo original.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento tienen licencias CC BY-SA 4.0 (Spider-DuckDB) y MIT, lo que conviene revisar si se redistribuye el modelo o se derivan obras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhargavis/duckdb-text2sql-qwen3.5-0.8b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Adaptador LoRA: https://huggingface.co/bhargavis/duckdb-text2sql-qwen3.5-0.8b-lora
- Repositorio de codigo: https://github.com/bhargaviHQ/huggingface-projects/tree/main/duckdb-text2sql
- Dataset Spider-DuckDB: https://huggingface.co/datasets/bhargavis/spider-duckdb
- Dataset sintetico DuckDB text-to-SQL: https://huggingface.co/datasets/bhargavis/duckdb-text2sql-synth
