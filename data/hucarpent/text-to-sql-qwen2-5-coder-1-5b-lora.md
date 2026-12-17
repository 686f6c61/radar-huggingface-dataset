# hucarpent/text-to-sql-qwen2.5-coder-1.5b-lora

## Resumen

`hucarpent/text-to-sql-qwen2.5-coder-1.5b-lora` es un adaptador LoRA en formato MLX que convierte preguntas en lenguaje natural en consultas SQLite. Lo publica el usuario hucarpent como adaptador sobre el modelo base cuantizado a 4 bits `mlx-community/Qwen2.5-Coder-1.5B-Instruct-4bit`, un modelo de 1.500 millones de parametros de la familia Qwen2.5-Coder. El adaptador se entrena con un rango de 16 sobre las ultimas 16 capas de las 28 totales, en una sola pasada sobre 9.857 ejemplos, y esta pensado para ejecutarse en un MacBook de 8 GB con Apple silicon (M1 o superior).

Su relevancia radica en que demuestra que un ajuste fino ligero y de bajo coste puede mejorar de forma medible una tarea concreta de generacion de SQL: en el split de desarrollo de Spider pasa del 64,3 % al 74,3 % de acierto por coincidencia de filas devueltas, y en el split de test de Gretel del 53,5 % al 68,5 %. Es un modelo de nicho, orientado a borradores de consultas SQLite SELECT, con soporte unicamente en ingles, licencia Apache-2.0 y un repositorio de tamano practicamente nulo (0,0 GB), lo que refleja que solo contiene los pesos del adaptador y no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder) con adaptador LoRA de rango 16 sobre las ultimas 16 de 28 capas |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-Coder-1.5B); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Base en 4 bits (MLX); el adaptador se distribuye en formato MLX |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (adaptador LoRA); modelo base en MLX 4-bit |
| Libreria | mlx |
| Pipeline | text-generation |
| Modelo base | mlx-community/Qwen2.5-Coder-1.5B-Instruct-4bit |
| Relacion con el base | adapter |
| Datasets de entrenamiento | gretelai/synthetic_text_to_sql y xlangai/spider |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros. El ajuste es un LoRA de rango 16 limitado a las ultimas 16 de las 28 capas del modelo base, con una sola pasada sobre 9.857 ejemplos: 4.657 procedentes de Spider (licencia CC BY-SA 4.0) y 5.200 de Gretel `synthetic_text_to_sql` (Apache-2.0). El entrenamiento se realizo en un MacBook de 8 GB, lo que confirma que el coste computacional del ajuste es muy bajo.

La innovacion practica no esta en la arquitectura, sino en el flujo de uso: el modelo espera el esquema de la base de datos escrito de una forma concreta, y el repositorio del autor (`github.com/hucarpent/text-to-sql`) se encarga de formatear el esquema, descargar el adaptador y ejecutar las consultas generadas contra una base SQLite. Solo se entrenaron consultas SQLite de tipo SELECT, por lo que el modelo no esta preparado para DDL, DML ni dialectos distintos de SQLite.

## Capacidades

- Generacion de consultas SQLite SELECT a partir de preguntas en lenguaje natural y un esquema de base de datos.
- Uso de esquema en contexto: el modelo depende de que el esquema se le presente con el formato que espera el codigo del repositorio.
- Generacion de texto en ingles; no se declara soporte multilingue.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think), vision, audio ni otras modalidades.
- Ejecucion local en Apple silicon mediante MLX, sin necesidad de GPU dedicada.

## Casos de uso

- Borrador de consultas SQLite para analistas: el modelo traduce una pregunta en ingles y un esquema SQLite en una consulta SELECT que el analista revisa antes de ejecutarla, aprovechando la mejora de 10 puntos porcentuales en Spider dev frente al modelo base.
- Asistente integrado en una herramienta CLI de consulta a bases de datos: el repositorio del autor expone el comando `text2sql --db your.sqlite --run`, que descarga el adaptador, formatea el esquema y ejecuta la consulta generada, por lo que encaja en flujos de trabajo de linea de comandos.
- Prototipado rapido de interfaces de preguntas y respuestas sobre datos: al ejecutarse en un MacBook de 8 GB, permite validar ideas de text-to-SQL sin infraestructura de GPU.
- Generacion de consultas de apoyo para documentacion o tests: el modelo puede producir consultas SELECT de referencia que luego se revisan manualmente para construir casos de prueba.
- Filtrado y extraccion de datos en cuadernos de analisis: util para obtener borradores de consultas sobre bases SQLite pequenas o medianas antes de refinarlas a mano.
- Educacion y formacion en SQL: sirve para mostrar como se traduce una pregunta en una consulta, siempre que el resultado se verifique contra la base de datos.

## Benchmarks y rendimiento

Resultados publicados en la model card: proporcion de preguntas en las que el SQL generado devuelve las mismas filas que la consulta de referencia, sin reintentos.

| Conjunto | Preguntas | Modelo base | Este adaptador |
|---|---|---|---|
| Spider dev (bases no vistas en entrenamiento) | 1034 | 64,3 % | 74,3 % |
| Gretel test split (misma fuente que la mitad de los datos de entrenamiento) | 747 | 53,5 % | 68,5 % |
| BIRD mini-dev, 8 de 11 bases (nunca entrenadas) | 348 | 14,1 % | 20,7 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base esta cuantizado a 4 bits y el autor indica que el entrenamiento se hizo en un MacBook de 8 GB.
- GPU recomendadas: Apple silicon M1 o superior (requisito explicito del autor por el formato MLX).
- Cabe en GPU de consumo: si, en equipos Apple silicon con 8 GB o mas de memoria unificada; no se documenta soporte en GPU NVIDIA.
- Opciones de despliegue: MLX (libreria declarada) y el CLI `text2sql` del repositorio del autor; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento text-to-SQL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-Coder-1.5B + LoRA) | 1.500 M (base) | No disponible | Spider dev 74,3 %; Gretel test 68,5 %; BIRD mini-dev 20,7 % | Apache-2.0 | Hugging Face, formato MLX |
| Qwen2.5-Coder-1.5B-Instruct-4bit (base sin adaptador) | 1.500 M | No disponible | Spider dev 64,3 %; Gretel test 53,5 %; BIRD mini-dev 14,1 % | Apache-2.0 | Hugging Face, formato MLX |
| Otros modelos text-to-SQL de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo se entrenaron consultas SQLite de tipo SELECT; no cubre DDL, DML ni otros dialectos SQL.
- El autor advierte de que es una herramienta para redactar SQL, no para respuestas sin verificar: una consulta incorrecta puede devolver filas plausibles.
- Es mas debil en bases de datos grandes con nombres de columna cripticos.
- El rendimiento en BIRD mini-dev es bajo (20,7 %), lo que indica poca generalizacion a esquemas complejos y no vistos.
- El modelo espera el esquema formateado de una manera concreta; usarlo fuera del codigo del autor puede degradar los resultados.
- Requiere un Mac con Apple silicon (M1 o superior) por el formato MLX; no hay pesos GGUF ni safetensors del adaptador.
- Soporte unicamente en ingles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo es de 0,0 GB; conviene verificar la integridad de los pesos antes de usarlo en produccion.
- Licencia Apache-2.0 en el adaptador, pero los datos de Spider tienen licencia CC BY-SA 4.0, lo que puede afectar a la redistribucion de derivados entrenados con ellos.

## Enlaces

- Hugging Face: https://huggingface.co/hucarpent/text-to-sql-qwen2.5-coder-1.5b-lora
- Repositorio del autor: https://github.com/hucarpent/text-to-sql
- Modelo base: https://huggingface.co/mlx-community/Qwen2.5-Coder-1.5B-Instruct-4bit
- Dataset Gretel: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Pagina oficial de Spider: https://yale-lily.github.io/spider
