# ako-oak/mindsdb-sql-1.5b

## Resumen

MindsDB SQL 1.5B es un adaptador LoRA publicado por el usuario ako-oak sobre Qwen/Qwen2.5-Coder-1.5B-Instruct, orientado a la generacion de sentencias SQL de administracion para MindsDB: `CREATE DATABASE`, `CREATE ML_ENGINE` y `CREATE MODEL`. Su funcion es convertir una peticion en lenguaje natural en una instruccion valida para MindsDB, reduciendo el error sintactico que produce el modelo base sin ajuste.

El autor lo presenta explicitamente como un proyecto de aprendizaje y no como un producto. El entrenamiento se realizo con 848 ejemplos extraidos de la documentacion de MindsDB v25.3.1.0, con preguntas generadas a partir de plantillas, mediante LoRA sobre una GPU T4 de Google Colab. El repositorio ocupa 0,1 GB e incluye unicamente los pesos del adaptador, por lo que requiere cargar el modelo base de 1,5B parametros.

Su relevancia es acotada pero util: demuestra que un ajuste LoRA de bajo coste sobre un modelo de codigo pequeno (1,5B) puede llevar la generacion de SQL especifico de un dominio del 15% de validez (modelo base) al 100% en el conjunto de evaluacion del autor, con el 91% de respuestas completamente correctas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-Coder-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | 1,5B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; cuantizacion del modelo base no documentada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria peft) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) montado sobre Qwen/Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1,5B parametros especializado en codigo. No se modifica la arquitectura del base: el adaptador anade matrices de bajo rango entrenables y se carga junto al modelo original mediante `peft`.

El entrenamiento uso 848 ejemplos tomados de la documentacion de MindsDB v25.3.1.0, con las preguntas generadas mediante plantillas. Se ejecuto con LoRA en una unica GPU T4 de Google Colab. No se documentan hiperparametros, numero de tokens de entrenamiento, composicion detallada del dataset ni si hubo fases de RLHF o DPO. El modelo espera un formato de prompt concreto, el empleado durante el entrenamiento, y el autor recomienda usar el script de evaluacion de su repositorio para construir las entradas.

## Capacidades

- Generacion de texto conversacional y de codigo en ingles, heredada del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Text-to-SQL especifico de MindsDB: traduce peticiones en lenguaje natural a sentencias `CREATE DATABASE`, `CREATE ML_ENGINE` y `CREATE MODEL`, con nombre, motor y configuracion.
- Robustez ante reformulaciones: segun el autor, con las mismas respuestas pedidas con otras palabras obtiene 99% de SQL valido y 91% de respuestas completamente correctas.
- Cumplimiento de formato de prompt: requiere la plantilla usada en el entrenamiento.
- No cubre otros tipos de sentencia SQL (solo las tres indicadas).
- No hay evidencia de soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de configuracion de MindsDB: el modelo recibe una peticion como "crea un modelo de prediccion de ventas con el motor OpenAI" y devuelve la sentencia `CREATE MODEL` lista para ejecutar, con nombre y motor correctos.
- Generacion de `CREATE ML_ENGINE`: permite automatizar el alta de motores de machine learning (por ejemplo, con credenciales y parametros) a partir de una descripcion textual, algo util en scripts de aprovisionamiento.
- Generacion de `CREATE DATABASE`: facilita declarar conexiones a fuentes de datos (el nombre y los ajustes se derivan de la peticion) en entornos de demo o de pruebas.
- Herramientas de onboarding de desarrolladores: un asistente en el IDE o en una CLI que traduce la descripcion de un recurso en la sentencia correspondiente, con un modelo de 1,5B que cabe en portatil.
- Prototipos de interfaces en lenguaje natural sobre MindsDB: una capa conversacional que convierte peticiones de usuario en SQL de administracion antes de pasarlas al parser propio de MindsDB, reduciendo errores de sintaxis frente al base sin ajustar.
- Evaluacion y docencia de tecnicas LoRA para dominio especifico: el repositorio incluye el pipeline de entrenamiento y evaluacion, util como ejemplo reproducible en una T4 de Colab.

## Benchmarks y rendimiento

Datos publicados por el autor sobre 88 preguntas reservadas, verificadas con el parser SQL de MindsDB. "Completamente correcto" significa nombre, motor y ajustes correctos.

| Modelo | SQL valido | Completamente correcto |
|---|---|---|
| Modelo base (Qwen2.5-Coder-1.5B-Instruct) | 15% | 0% |
| Base con ejemplos de sintaxis en el prompt | 53% | 12% |
| Este adaptador (ako-oak/mindsdb-sql-1.5b) | 100% | 91% |
| Este adaptador, mismas respuestas con otras palabras | 99% | 91% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 0,1 GB; el modelo base de 1,5B parametros en precision bf16 requiere aproximadamente 3 GB de VRAM para pesos, mas memoria para el contexto y la cache KV.
- Cabe en GPUs de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, y tambien en T4 de Colab (el propio entrenamiento se hizo en una T4).
- En cuantizacion de 4 bits del base, el consumo de pesos baja a alrededor de 1 GB, apto para portatil con GPU de 4-8 GB o inferencia en CPU via llama.cpp/Ollama (no documentado por el autor).
- Opciones de despliegue: carga del adaptador con `peft` sobre `transformers` (camino recomendado por el autor); conversion a GGUF para llama.cpp u Ollama no documentada; despliegue con vLLM o TGI no verificado.
- Latencia y throughput: no disponibles. El autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Rendimiento en text-to-SQL MindsDB |
|---|---|---|---|---|
| ako-oak/mindsdb-sql-1.5b | 1,5B + LoRA | Ajuste especifico para MindsDB | Apache 2.0 | 100% SQL valido, 91% correcto (88 preguntas) |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | Modelo general de codigo e instrucciones | Apache 2.0 | 15% SQL valido, 0% correcto (mismo conjunto) |
| Qwen2.5-Coder-1.5B-Instruct + ejemplos en el prompt | 1,5B | Few-shot sin ajuste | Apache 2.0 | 53% SQL valido, 12% correcto (mismo conjunto) |
| Otros modelos text-to-SQL de 1-7B | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al mismo conjunto de evaluacion del autor; no hay comparaciones con otros modelos text-to-SQL publicadas en la informacion disponible.

## Limitaciones y advertencias

- El autor lo describe como un proyecto de aprendizaje, no como un producto listo para produccion.
- Solo cubre tres tipos de sentencia (`CREATE DATABASE`, `CREATE ML_ENGINE`, `CREATE MODEL`); no genera consultas `SELECT`, `INSERT` ni otras operaciones.
- Las preguntas reales son mas ruidosas que las plantillas del entrenamiento; el rendimiento fuera de ese dominio no esta medido.
- Puede cometer errores al copiar texto largo (nombres, credenciales, cadenas de configuracion); el autor recomienda revisar el SQL antes de ejecutarlo.
- Riesgo de alucinacion en nombres de motor o parametros no presentes en la documentacion de MindsDB v25.3.1.0 usada como fuente.
- Solo ingles; no hay datos de rendimiento en castellano.
- Requiere respetar el formato de prompt del entrenamiento; un prompt distinto puede degradar drasticamente los resultados.
- Licencia Apache 2.0, permisiva para uso comercial, pero el base Qwen2.5-Coder-1.5B-Instruct y el adaptador no incluyen garantias ni soporte del autor.
- El autor no publica hiperparametros, detalles del dataset ni mediciones de latencia.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/ako-oak/mindsdb-sql-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio con codigo, datos y entrenamiento: https://github.com/ako1983/mindsdb-sql-finetune
- Documentacion de MindsDB (fuente de los 848 ejemplos, version v25.3.1.0): https://docs.mindsdb.com
