# flintglass/GPT-OSS-20B-PrismSQL-GGUF

## Resumen

GPT-OSS-20B-PrismSQL es un ajuste fino del modelo `openai/gpt-oss-20b` especializado en text-to-SQL, publicado por el usuario flintglass. El modelo base es una arquitectura MoE (mixture of experts) con 20.914.757.184 parametros totales, de los cuales 3.600 millones estan activos por token, segun indica la model card. PrismSQL se presenta como un modelo verificado mediante ejecucion on-policy sobre SQLite en vivo, es decir, las consultas generadas se validan ejecutandolas contra una base de datos real durante el entrenamiento.

La relevancia de este lanzamiento esta en su enfoque de evaluacion: la model card reporta mejoras medibles frente al modelo base en tareas de SQL complejo, con un 82,20% global (+1,90 puntos), un 73,64% en SQL complejo (+3,49 puntos), +11,76 puntos en multi-joins y +6,12 puntos en subconsultas, ademas de una reduccion del 36% en tokens generados. Esta version GGUF esta pensada para despliegue local con llama.cpp y Ollama.

La ficha se centra en la variante GGUF, que ofrece dos cuantizaciones (Q4_K_M y Q5_K_M) con licencia Apache 2.0 y soporte exclusivo del idioma ingles. El repositorio ocupa 32,7 GB y acumula 1.225 descargas desde su publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) basada en openai/gpt-oss-20b |
| Parametros totales | 20.914.757.184 (21B) |
| Parametros activos | 3.600 millones (3.6B) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa --ctx-size 16384) |
| Tipos de cuantizacion | Q4_K_M (~15 GB), Q5_K_M (~16 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del modelo base `openai/gpt-oss-20b`, con 21B parametros totales y 3.6B activos por token. El ajuste fino se realiza con un enfoque que la model card describe como "Pure On-Policy Live-SQLite Execution-Verified": las consultas SQL generadas por el modelo se ejecutan contra bases de datos SQLite reales y el resultado de la ejecucion se usa como senal de verificacion durante el entrenamiento, en lugar de depender unicamente de coincidencia textual con la consulta de referencia.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que el modelo base es `flintglass/GPT-OSS-20B-PrismSQL`, del mismo autor, sobre el que se generan las cuantizaciones GGUF verificadas.

## Capacidades

- Generacion de SQL a partir de lenguaje natural (text-to-SQL) sobre esquemas de bases de datos SQLite.
- Razonamiento sobre consultas complejas: multi-joins, subconsultas y SQL de alta complejidad, segun las metricas reportadas.
- Generacion de codigo SQL con reduccion del 36% en tokens de salida respecto al modelo base.
- Conversacion multi-turno (tag `conversational` en Hugging Face).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de despliegue local via llama.cpp y Ollama.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Tool calling, function calling y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de consultas para analistas de datos: el modelo traduce preguntas en lenguaje natural a SQL sobre una base SQLite, reduciendo la dependencia de conocimiento profundo de SQL y permitiendo iterar en conversacion multi-turno.
- Integracion en herramientas de BI y notebooks: un analista escribe la pregunta y el modelo genera la consulta, que se ejecuta contra el data warehouse o una replica SQLite; la reduccion del 36% en tokens abarata la latencia y el coste por consulta.
- Generacion de SQL en pipelines de datos: el modelo puede generar transformaciones y consultas de agregacion en procesos ETL, validables por ejecucion antes de desplegarse, gracias al enfoque de verificacion por ejecucion del entrenamiento.
- Prototipado de interfaces de consulta en lenguaje natural: equipos de producto pueden montar un chatbot interno sobre una base de datos con llama-server u Ollama en una maquina de 16-24 GB de RAM, sin depender de APIs externas.
- Educacion y formacion en SQL: el modelo puede explicar y generar consultas complejas (joins multiples, subconsultas) como apoyo a estudiantes, con la ventaja de que sus salidas estan alineadas con consultas ejecutables.
- Automatizacion de informes ad hoc: un agente recibe una pregunta de negocio, genera la consulta SQL, la ejecuta contra SQLite y devuelve el resultado; el modelo es adecuado por su tamano contenido (3.6B activos) y su despliegue local.
- Migracion y refactorizacion de consultas: el modelo puede reescribir consultas existentes en variantes mas eficientes o adaptarlas a un esquema distinto, con validacion por ejecucion.

## Benchmarks y rendimiento

La model card reporta los siguientes resultados frente al modelo base:

| Metrica | Resultado | Diferencia vs. base |
|---|---|---|
| Overall | 82,20% | +1,90 pts |
| Complex SQL | 73,64% | +3,49 pts |
| Multi-joins | no disponible (valor absoluto) | +11,76 pts |
| Subqueries | no disponible (valor absoluto) | +6,12 pts |
| Tokens generados | no disponible (valor absoluto) | -36% |

No se detallan en la informacion disponible los conjuntos de evaluacion empleados ni los valores absolutos de multi-joins y subconsultas. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M ocupa ~15 GB y Q5_K_M ~16 GB en disco; para inferencia se recomienda disponer de 16-24 GB de RAM en el caso de Q4_K_M (indicado por el autor para RAM de 16-24 GB o Apple Silicon) y 24-32 GB de VRAM para Q5_K_M.
- GPU recomendadas: no especificadas por el autor; por tamano, una RTX 4090 (24 GB) puede alojar Q4_K_M y Q5_K_M; GPUs de 16 GB requeririan offloading parcial de capas a CPU.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas para Q4_K_M; en GPUs de 16 GB solo con descarga parcial a RAM.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/...`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-OSS-20B-PrismSQL (este) | 21B totales / 3.6B activos | no disponible | Text-to-SQL verificado por ejecucion | Apache 2.0 | GGUF en Hugging Face |
| openai/gpt-oss-20b (base) | 21B totales / 3.6B activos | no disponible | Modelo generalista | Apache 2.0 | Pesos originales |
| GPT-OSS-20B-PrismSQL (safetensors) | 21B totales / 3.6B activos | no disponible | Text-to-SQL | Apache 2.0 | Safetensors en Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos especializados en text-to-SQL en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Es un ajuste fino especializado en text-to-SQL sobre SQLite; su rendimiento en otros dialectos SQL (PostgreSQL, MySQL, T-SQL) no esta documentado.
- Riesgo de alucinacion en esquemas desconocidos: el modelo puede inventar tablas o columnas si el esquema no se proporciona de forma explicita; se recomienda validar por ejecucion.
- No se han publicado detalles sobre sesgos del dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus pesos originales deben cumplir tambien sus propias condiciones.
- Las metricas reportadas provienen del autor del modelo y no de una evaluacion independiente.
- El contexto maximo no esta documentado; el ejemplo oficial usa 16.384 tokens, por lo que esquemas muy grandes pueden no caber.
- La fecha de creacion del repositorio (2026-12-01) aparece en los metadatos de Hugging Face; conviene verificar la vigencia de la informacion.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/GPT-OSS-20B-PrismSQL-GGUF
- Modelo base (safetensors): https://huggingface.co/flintglass/GPT-OSS-20B-PrismSQL
- Modelo original de OpenAI: https://huggingface.co/openai/gpt-oss-20b
