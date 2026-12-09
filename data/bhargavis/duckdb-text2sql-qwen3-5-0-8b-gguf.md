# bhargavis/duckdb-text2sql-qwen3.5-0.8b-gguf

## Resumen

DuckDB text-to-SQL Qwen3.5-0.8B GGUF es un modelo de generacion de SQL especializado en el dialecto de DuckDB, obtenido al fusionar el adaptador LoRA `run2` del autor (bhargavis) sobre el modelo base Qwen/Qwen3.5-0.8B y convertirlo a formato GGUF para su uso con llama.cpp. Su proposito concreto es transformar una pregunta en ingles junto con un esquema de base de datos en una unica consulta DuckDB valida, y hacerlo en CPU sin necesidad de GPU.

El modelo tiene 752.393.024 parametros (aproximadamente 0,8 mil millones) y se distribuye unicamente en cuantizacion Q8_0, con un fichero de 812 MB. Segun la model card, la version Q8_0 iguala la precision completa del modelo fusionado en la evaluacion interna, mientras que una Q4_K_M no publicada perdia 7 de las preguntas que la fine-tuning habia ganado, motivo por el cual solo se publica la cuantizacion de 8 bits.

Es relevante porque demuestra que un modelo sub-1000M puede resolver text-to-SQL sobre DuckDB con una exactitud de ejecucion del 60 % en un conjunto de 50 preguntas, partiendo de un 30 % del modelo base, y porque incluye una demo ejecutable en el navegador mediante wllama y DuckDB-Wasm. Esta pensado para entornos donde el coste, la privacidad o la ausencia de GPU son restrictivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B), ajustada con LoRA y fusionada |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `-c 8192` |
| Tipos de cuantizacion | Q8_0 (unica publicada); Q4_K_M evaluada pero no publicada |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (fichero `duckdb-text2sql-qwen3.5-0.8b-run2-Q8_0.gguf`, 812 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de 752 millones de parametros, sobre el que se aplico un adaptador LoRA (identificado como `run2`) entrenado especificamente para text-to-SQL en DuckDB. El adaptador se fusiona en el modelo base en fp32, se convierte a f16 con `convert_hf_to_gguf.py` de llama.cpp y se cuantiza a Q8_0 mediante el script `export_gguf.sh` del autor.

Los datos de entrenamiento provienen de dos conjuntos: `bhargavis/spider-duckdb` (derivado de Spider, con licencia CC BY-SA 4.0) y `bhargavis/duckdb-text2sql-synth` (conjunto sintetico especifico de DuckDB, licencia MIT). No se detalla en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo conserva el modo de razonamiento (thinking) del base, pero la model card recomienda desactivarlo en inferencia (`--reasoning off`) para esta tarea.

## Capacidades

- Generacion de consultas SQL en dialecto DuckDB a partir de una pregunta en ingles y un esquema `CREATE TABLE`.
- Soporte de tipos DuckDB especificos, como `VARCHAR[]` (listas) en el esquema de ejemplo.
- Salida estructurada: devuelve una unica consulta dentro de un bloque de codigo `sql`, segun el system prompt de entrenamiento.
- Ejecucion en CPU mediante llama.cpp, sin requerir GPU.
- Integracion con la demo web basada en wllama y DuckDB-Wasm, que ejecuta la consulta generada sobre cuatro bases de ejemplo o sobre ficheros CSV, Parquet o JSON cargados por el usuario.
- Capacidad conversacional declarada en los tags del repositorio, aunque el uso previsto es de un solo turno (esquema + pregunta -> consulta).
- No se documentan capacidades de tool calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Consultas ad hoc sobre ficheros locales: un analista carga un CSV o Parquet en la demo y formula preguntas en lenguaje natural; el modelo genera la consulta DuckDB que DuckDB-Wasm ejecuta en el navegador, sin enviar datos a un servidor.
- Asistente SQL embebido en herramientas de BI: integrado via llama.cpp en una aplicacion de escritorio o plugin, permite a usuarios no tecnicos obtener consultas sobre esquemas conocidos, con validacion previa de la columna generada.
- Generacion de SQL en pipelines de datos: dado un catalogo de tablas DuckDB, el modelo produce consultas para tareas de transformacion o exploracion, ejecutables en modo read-only con timeout.
- Educacion y formacion en SQL: al devolver una unica consulta y ejecutarse en sandbox, sirve para mostrar como se traduce una pregunta a SQL sobre esquemas de ejemplo.
- Prototipado de interfaces text-to-SQL: al ser un modelo de 0,8B en Q8_0 (812 MB), permite iterar rapidamente en el diseno de prompts y esquemas sin coste de GPU.
- Despliegue en entornos con recursos limitados o air-gapped: al correr en CPU y no requerir red, encaja en maquinas modestas o en escenarios donde los datos no pueden salir del perimetro.
- Preprocesado de preguntas sobre datos tabulares en aplicaciones de analitica: como primer paso para generar una consulta candidata que luego se valida y ejecuta de forma controlada.

## Benchmarks y rendimiento

Exactitud de ejecucion sobre 50 preguntas escritas a mano sobre cuatro bases de datos DuckDB (una prediccion solo cuenta si se ejecuta y devuelve las filas de referencia), llama.cpp en CPU, thinking desactivado, temperatura 0:

| Modelo | Global | Dificiles (13) |
|---|---|---|
| Qwen3.5-0.8B base, Q4_K_M | 30,0 % | 0 |
| Este modelo, precision completa en GPU | 60,0 % | 6 |
| Este modelo, Q8_0 (fichero publicado) | 60,0 % | 6 |
| Este modelo, Q4_K_M (no publicado) | 46,0 % | 3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, Spider oficial) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para el fichero Q8_0, que esta pensado para CPU; el fichero ocupa 812 MB en disco y requiere del orden de 1 GB de RAM para cargarse en llama.cpp.
- GPU recomendadas: no se especifican; la model card evalua la precision completa en GPU pero no detalla el hardware. Para Q8_0 basta CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en CPU convencional; el modelo base tiene 752M de parametros.
- Opciones de despliegue: llama.cpp (`llama-server` con `-c 8192 --jinja --reasoning off`), wllama en navegador con DuckDB-Wasm. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud text-to-SQL (conjunto del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3.5-0.8B + LoRA DuckDB, Q8_0) | 752M | no disponible | 60,0 % global / 6 de 13 dificiles | apache-2.0 | GGUF en HF |
| Qwen3.5-0.8B base (Q4_K_M) | 752M | no disponible | 30,0 % global / 0 de 13 dificiles | no disponible en la informacion | HF |
| Otros modelos text-to-SQL de 0,8B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con otros modelos especializados en text-to-SQL en la informacion proporcionada.

## Limitaciones y advertencias

- Nombres de columna inventados: es el error mas frecuente en esquemas no vistos; el modelo propone un nombre plausible sugerido por la pregunta en lugar del real del esquema. Ejecutar la consulta, como hace la demo, detecta la mayoria de estos fallos.
- Preguntas sobre datos propios: el modelo solo ha visto Spider y las bases del proyecto, por lo que esquemas con nomenclatura inusual o muy anchos reducen la exactitud.
- Esquemas largos: el prompt incluye el texto completo de `CREATE TABLE`; con muchas tablas o columnas se consume el contexto y un modelo de 0,8B puede confundirse.
- El SQL generado es entrada no confiable: debe ejecutarse en modo read-only, como una unica sentencia `SELECT` y con timeout.
- Solo soporta ingles como idioma de entrada.
- La cuantizacion Q4_K_M pierde 14 puntos porcentuales frente a Q8_0 (46 % frente a 60 %), por lo que no se recomienda su uso.
- Riesgo de alucinacion en identificadores y en la semantica de la consulta; se recomienda validacion humana o ejecucion controlada antes de confiar en el resultado.
- Licencia apache-2.0 permite uso comercial, pero los datos de entrenamiento tienen licencias CC BY-SA 4.0 (Spider-DuckDB) y MIT, lo que conviene revisar si se redistribuye el modelo o derivados.
- No se documentan sesgos especificos ni evaluaciones de robustez mas alla del conjunto de 50 preguntas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhargavis/duckdb-text2sql-qwen3.5-0.8b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Adaptador LoRA: https://huggingface.co/bhargavis/duckdb-text2sql-qwen3.5-0.8b-lora
- Demo en el navegador: https://huggingface.co/spaces/bhargavis/duckdb-text2sql
- Repositorio de codigo: https://github.com/bhargaviHQ/huggingface-projects/tree/main/duckdb-text2sql
- wllama: https://github.com/ngxson/wllama
- Dataset Spider-DuckDB: https://huggingface.co/datasets/bhargavis/spider-duckdb
- Dataset sintetico DuckDB: https://huggingface.co/datasets/bhargavis/duckdb-text2sql-synth
