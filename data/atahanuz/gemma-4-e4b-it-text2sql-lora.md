# atahanuz/gemma-4-E4B-it-text2sql-lora

## Resumen

`atahanuz/gemma-4-E4B-it-text2sql-lora` es un adaptador LoRA de PEFT que especializa el modelo base `google/gemma-4-E4B-it` en la tarea de traduccion de lenguaje natural a SQL (text-to-SQL) sobre SQLite. Lo desarrolla el usuario de Hugging Face atahanuz y se publica bajo licencia Apache 2.0. El adaptador no es un modelo autonomo: requiere cargar primero el modelo base y superponer los pesos LoRA, o bien usar la version fusionada que el autor publica por separado.

El problema que resuelve es concreto: dado un esquema de base de datos expresado como sentencias `CREATE TABLE` y una pregunta en ingles, el modelo devuelve una unica consulta SQL sin explicaciones ni formato Markdown. Segun la model card, sobre 500 preguntas de test retenidas del dataset `gretelai/synthetic_text_to_sql`, la exactitud de ejecucion (execution accuracy) sube del 57,2 % del modelo base al 70,8 % con el adaptador, medido ejecutando ambas consultas contra una base SQLite en memoria.

Es relevante ahora porque demuestra un patron muy practico: un adaptador pequeno (el repositorio ocupa unos 0,1 GB) que mejora de forma medible una capacidad concreta de un modelo multimodal reciente, con un formato de prompt fijo y reproducible. El modelo base pertenece a la familia Gemma 4 de Google, de la que la informacion disponible no detalla arquitectura ni numero de parametros mas alla del identificador E4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | adaptador LoRA (PEFT) sobre el modelo base `google/gemma-4-E4B-it`; arquitectura del base no detallada en la informacion disponible |
| Parametros totales | no disponible (el adaptador LoRA no declara numero de parametros; el base es `gemma-4-E4B-it`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | no disponible (el ejemplo de uso emplea `bfloat16`) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (adaptador PEFT); existe una version fusionada para vLLM |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con la libreria PEFT sobre `google/gemma-4-E4B-it`. La model card no especifica el rango del adaptador, las capas objetivo, la tasa de aprendizaje ni el numero de pasos o epocas. El codigo de ejemplo carga el base con `AutoModelForImageTextToText` en `bfloat16` y `device_map="auto"`, lo que indica que el modelo base es multimodal (acepta entrada de imagen y texto), aunque el adaptador se ha entrenado exclusivamente para text-to-SQL.

El entrenamiento se realizo sobre el dataset `gretelai/synthetic_text_to_sql`. La evaluacion se hace sobre una particion de test retenida de 500 preguntas `SELECT` aleatorias cuya consulta de referencia se ejecuta en SQLite y devuelve filas, con decodificacion greedy mediante vLLM y el mismo prompt para base y adaptador. Cada consulta se ejecuta en una base SQLite en memoria construida a partir de las sentencias `CREATE`/`INSERT` del ejemplo; el orden de filas solo se compara cuando la referencia incluye `ORDER BY`. No se documentan tecnicas de RLHF/DPO ni innovaciones de decodificacion especulativa.

## Capacidades

- Generacion de consultas SQL para SQLite a partir de un esquema y una pregunta en ingles, devolviendo unicamente la consulta.
- Cobertura de SQL basico, agregaciones, joins simples, subconsultas, funciones de ventana y joins multiples (con distinto grado de acierto, ver benchmarks).
- Formato de salida estricto: sin Markdown ni explicaciones, lo que facilita el parseo automatico.
- Aprovechamiento de comentarios de columna en el esquema para alinear literales de cadena (por ejemplo, listar los valores categoricos de una columna `status`).
- Capacidades multimodales heredadas del modelo base (el base se carga con `AutoModelForImageTextToText`), aunque no se documenta su uso en esta tarea.
- Soporte de tool calling, agentes, modo thinking o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de analitica conversacional: el usuario pregunta en lenguaje natural sobre un esquema SQLite y el modelo devuelve la consulta lista para ejecutar; el formato de salida sin Markdown simplifica la integracion en un backend que ejecuta la consulta directamente.
- Generacion de SQL en herramientas internas de BI: con un prompt fijo (esquema + pregunta) y decodificacion greedy, el adaptador ofrece un comportamiento reproducible adecuado para pipelines automatizados.
- Aceleracion de tareas de analistas: traduccion rapida de preguntas ad hoc a SQL para explorar datos, reduciendo el tiempo de escritura manual de consultas con agregaciones y joins.
- Generacion de consultas con agregaciones y funciones de ventana: el adaptador mejora especialmente en estas categorias (de 46,9 % a 66,4 % en agregacion y de 20,0 % a 46,7 % en window functions), por lo que encaja en informes que requieren `SUM`, `AVG`, `GROUP BY` y rankings.
- Prototipado de interfaces text-to-SQL: al ser un adaptador de 0,1 GB sobre un base ya disponible, permite experimentar con bajo coste de almacenamiento y sustituir el adaptador sin recargar el base.
- Evaluacion comparativa de tecnicas de fine-tuning: sirve como referencia reproducible (prompt, dataset y metrica de execution accuracy documentados) para medir mejoras de LoRA frente al base en una tarea concreta.

## Benchmarks y rendimiento

Resultados sobre la particion de test retenida de `gretelai/synthetic_text_to_sql` (500 preguntas), decodificacion greedy con vLLM, mismo prompt para ambos modelos, ejecucion en SQLite en memoria:

| Categoria | n | Gemma-4-E4B-it | + este LoRA |
|---|---|---|---|
| Todas | 500 | 57,2 % | 70,8 % |
| SQL basico | 263 | 68,4 % | 78,3 % |
| Agregacion | 113 | 46,9 % | 66,4 % |
| Join simple | 74 | 51,3 % | 68,9 % |
| Subconsultas | 21 | 23,8 % | 38,1 % |
| Funciones de ventana | 15 | 20,0 % | 46,7 % |
| Joins multiples | 13 | 53,8 % | 53,8 % |
| Coincidencia exacta de cadena | 500 | 25,4 % | 41,2 % |
| Consultas que fallan al ejecutar | 500 | 13 | 2 |

Segun la model card, el modelo ajustado acierta en 88 preguntas en las que el base falla y falla en 20 en las que el base acierta. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base `gemma-4-E4B-it` cargado en `bfloat16`. El adaptador en si ocupa unos 0,1 GB.
- El ejemplo oficial usa `device_map="auto"` con `bfloat16`, lo que permite repartir el modelo entre varias GPU si no cabe en una.
- GPU recomendadas: no especificadas en la informacion disponible. El ejemplo no fija un hardware concreto.
- Viabilidad en GPU de consumo: no confirmada en la informacion disponible; depende del tamano real del modelo base.
- Opciones de despliegue: transformers + PEFT (adaptador) y vLLM mediante la version fusionada `atahanuz/gemma-4-E4B-it-text2sql`. Otras opciones (llama.cpp, Ollama, TGI) no estan documentadas.
- Latencia y throughput: no disponibles; la evaluacion uso decodificacion greedy con vLLM sin reportar cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento text-to-SQL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `atahanuz/gemma-4-E4B-it-text2sql-lora` | adaptador LoRA sobre `gemma-4-E4B-it` | no disponible | 70,8 % execution accuracy (500 preguntas) | Apache 2.0 | Hugging Face (adaptador + version fusionada) |
| `google/gemma-4-E4B-it` (base) | no disponible | no disponible | 57,2 % execution accuracy (mismas 500 preguntas) | licencia Gemma 4 | Hugging Face |
| Otros adaptadores text-to-SQL comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye otros modelos de referencia con los que comparar de forma cuantitativa; la unica comparacion documentada es contra el modelo base.

## Limitaciones y advertencias

- Solo soporta ingles: el campo `language` declara unicamente `en`, por lo que las preguntas en otros idiomas no estan cubiertas.
- Orientado a SQLite: el prompt y los ejemplos usan sintaxis SQLite; no se garantiza correccion en otros dialectos (PostgreSQL, MySQL, etc.).
- El adaptador no es autonomo: requiere el modelo base `google/gemma-4-E4B-it` y la libreria PEFT, o bien la version fusionada.
- Aun con el adaptador, la exactitud global es del 70,8 %: aproximadamente 3 de cada 10 consultas no devuelven el resultado esperado. Las subconsultas (38,1 %) y los joins multiples (53,8 %) siguen siendo puntos debiles.
- Riesgo de alucinacion de columnas o tablas: al generar SQL, el modelo puede referenciar identificadores inexistentes si el esquema es ambiguo o incompleto; conviene validar la consulta antes de ejecutarla.
- El conjunto de evaluacion es sintetico (`gretelai/synthetic_text_to_sql`), por lo que el rendimiento en esquemas reales puede diferir.
- La licencia Apache 2.0 del adaptador remite a la licencia de Gemma 4 de Google para el modelo base; es necesario revisar las condiciones de uso comercial del base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- No se documentan sesgos especificos; al ser un modelo entrenado solo en ingles, puede reflejar sesgos del dataset sintetico y del corpus del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atahanuz/gemma-4-E4B-it-text2sql-lora
- Version fusionada para vLLM: https://huggingface.co/atahanuz/gemma-4-E4B-it-text2sql
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
