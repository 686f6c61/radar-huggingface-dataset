# konic-labs/cero-1-ttsql

## Resumen

Cero-1-ttSQL es un modelo de generacion de texto especializado en text-to-SQL desarrollado por konic-labs. Con 4.205.751.296 parametros (aproximadamente 4,2 mil millones), traduce preguntas en lenguaje natural a consultas SQL ejecutables para tres dialectos: SQLite, PostgreSQL y Spark SQL. Esta construido sobre la arquitectura Qwen3.5 (etiqueta `qwen3_5_text` en Hugging Face) y se distribuye bajo licencia Apache 2.0.

El modelo aborda un problema recurrente en sistemas de analitica conversacional: la traduccion fiable de intenciones de usuario a SQL correcto sobre esquemas desconocidos. Su diferenciador principal es la capacidad de reconocer cuando un esquema no puede responder a una pregunta, emitiendo una negativa explicita que identifica la informacion faltante. Segun la model card, acierta el 97% de esas negativas en su conjunto de test retenido, frente al 70% de su modelo profesor.

Es relevante ahora porque demuestra que un modelo de 4B puede superar a un modelo MoE de 35B (Qwen4-35B-A3B) en su tarea especifica: 74,5% frente a 69,8% en 887 preguntas retenidas sobre bases de datos no vistas. Con una ventana de contexto de 262.144 tokens, 8,4 GB de pesos y latencia de 0,08 s al primer token en una GPU Blackwell, se posiciona como una opcion practica para despliegues de produccion con esquemas largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (repo en safetensors; el profesor se ejecuto en FP8) |
| Idiomas soportados | ingles (en), turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5, con 4,2 mil millones de parametros y una ventana de contexto de 262.144 tokens. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se emplearon tecnicas de RLHF o DPO. Si se indica que el modelo parte de una base de 4B y que fue destilado a partir de un modelo profesor, Qwen4-35B-A3B, que es un MoE de 35B con 3B de parametros activos. La mejora sobre la base es de +21,5 puntos en el test retenido.

La innovacion tecnica mas destacable es el entrenamiento para abstenerse: el modelo aprende a reconocer cuando el esquema proporcionado no contiene la informacion necesaria para responder y a nombrar explicitamente lo que falta. La model card reporta 97% de acierto en negativas sobre 169 preguntas del test retenido que el esquema no puede responder. Tambien se menciona un modo de "thinking off" en la evaluacion, lo que sugiere que el modelo soporta modo de razonamiento configurable, aunque los detalles de implementacion no estan disponibles.

## Capacidades

- Generacion de consultas SQL para SQLite, PostgreSQL y Spark SQL a partir de lenguaje natural.
- Deteccion de preguntas no respondibles por el esquema, con negativa explicita que identifica la informacion faltante.
- Procesamiento de esquemas largos: mantiene precision con esquemas de 17K a 58K tokens (68,1% en el test retenido).
- Soporte bilingue: ingles y turco, con rendimiento reportado de 78,2 y 70,0 respectivamente en el test retenido.
- Conversacion multi-turno: la etiqueta `conversational` sugiere soporte de dialogos con contexto acumulado.
- Compatibilidad con endpoints: etiqueta `endpoints_compatible`.
- Modo de razonamiento configurable (la evaluacion se realizo con "thinking off").
- Servicio mediante API compatible con OpenAI a traves del runtime y CLI propios del proyecto.

## Casos de uso

- Analitica conversacional sobre bases de datos: un usuario pregunta en lenguaje natural y el modelo genera la consulta SQL ejecutable contra SQLite o PostgreSQL, con capacidad de mantener el contexto del esquema en ventanas de hasta 262K tokens.
- Asistentes de BI integrados en herramientas de dashboards: el modelo traduce preguntas de negocio a SQL para su ejecucion directa, y cuando la pregunta requiere columnas inexistentes, responde indicando que falta, evitando consultas erroneas.
- Generacion de SQL en pipelines de datos con Spark: equipos de ingenieria pueden automatizar la creacion de consultas sobre tablas de Spark SQL a partir de especificaciones en lenguaje natural.
- Atencion al cliente con acceso a datos: integrado en un chatbot, el modelo puede responder preguntas sobre pedidos, inventario o cuentas traduciendo la consulta a SQL sobre el esquema del CRM, con contexto multi-turno.
- Herramienta de autoservicio para analistas no tecnicos: interfaz donde el analista describe lo que necesita y el modelo produce la consulta, reduciendo la dependencia del equipo de datos.
- Validacion de esquemas en desarrollo: el modelo puede usarse para detectar preguntas que un esquema no soporta, ayudando a disenar esquemas mas completos antes de desplegar un asistente SQL.
- Soporte multiidioma en turco e ingles: empresas con operaciones en Turquia y mercados angloparlantes pueden usar el mismo modelo para ambos idiomas sin cambios de infraestructura.

## Benchmarks y rendimiento

Datos de la model card (precision de ejecucion en %):

| Benchmark | Cero-1-ttSQL 4B | Qwen4-35B-A3B (profesor) | Base 4B |
|---|---|---|---|
| Test retenido: 887 preguntas, ingles y turco, 3 dialectos | 74,52 | 69,79 | 52,99 |
| Test retenido, esquemas largos (17K-58K tokens) | 68,09 | 66,29 | no disponible |
| Preguntas no respondibles (169 de 887) | 97,0 | 69,8 | 55,0 |
| BIRD Mini-Dev 2025 | 59,1 | 55,9 | no disponible |
| Test retenido, ingles | 78,2 | no disponible | no disponible |
| Test retenido, turco | 70,0 | no disponible | no disponible |

Rendimiento de inferencia reportado: primer token en 0,08 s con prompt de 1K tokens en una GPU Blackwell; generacion a 139 tokens por segundo. Con esquema en cache, una nueva pregunta empieza a responder en menos de medio segundo incluso con 250K tokens de contexto.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan 8,4 GB; en FP16 se necesitan aproximadamente 8,4 GB solo para pesos, mas overhead de activaciones y cache KV. En cuantizacion de 8 bits, alrededor de 4,2 GB; en 4 bits, alrededor de 2,1 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: el autor reporta pruebas en una GPU Blackwell (serie B200 o similar). Para produccion con contexto completo de 262K tokens se requiere VRAM adicional significativa para la cache KV.
- Cabe en GPU de consumo: con cuantizacion de 4 u 8 bits, es probable que quepa en GPUs de 8-16 GB como RTX 4060 Ti, RTX 4070 o RTX 4080, aunque el contexto maximo se vera limitado por la VRAM disponible.
- Opciones de despliegue: runtime y CLI propios del proyecto (https://github.com/konic-labs/cero-1-ttsql) con API compatible con OpenAI. Compatible con transformers. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 0,08 s al primer token (prompt 1K, GPU Blackwell); 139 tokens/s de generacion; menos de 0,5 s al primer token con esquema en cache incluso a 250K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Test retenido (887 preguntas) | BIRD Mini-Dev 2025 | Licencia |
|---|---|---|---|---|---|
| Cero-1-ttSQL | 4,2B | 262.144 | 74,52 | 59,1 | Apache 2.0 |
| Qwen4-35B-A3B (profesor) | 35B (3B activos, MoE) | no disponible | 69,79 | 55,9 | no disponible |
| Base 4B de Cero-1-ttSQL | 4,2B | no disponible | 52,99 | no disponible | no disponible |

No se dispone de datos de otros modelos text-to-SQL comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y turco; no se ha validado su rendimiento en castellano ni en otros idiomas.
- El modelo esta especializado exclusivamente en text-to-SQL; no es un modelo de proposito general y su rendimiento en otras tareas no esta documentado.
- Los benchmarks reportados son internos del autor (test retenido propio de 887 preguntas) y BIRD Mini-Dev 2025; no se han publicado resultados en otros benchmarks estandar como Spider o WikiSQL en la informacion disponible.
- El 3% de las preguntas no respondibles recibe una respuesta incorrecta (falsos positivos de respuesta), lo que en produccion puede traducirse en consultas SQL erroneas.
- Riesgo de alucinacion en la generacion de SQL: columnas o tablas inventadas cuando el esquema es ambiguo o incompleto, aunque el entrenamiento para abstenerse mitiga este riesgo.
- No se detalla la composicion del dataset de entrenamiento ni los sesgos conocidos; no hay informacion sobre evaluaciones de sesgo.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.
- El soporte de herramientas de despliegue (vLLM, llama.cpp, Ollama, TGI) no esta confirmado; el autor proporciona su propio runtime.
- La fecha de creacion del repositorio (2026-12-09) y el bajo numero de descargas (96) sugieren un modelo reciente con poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/konic-labs/cero-1-ttsql
- Repositorio GitHub (runtime y CLI): https://github.com/konic-labs/cero-1-ttsql
- Documentacion: https://github.com/konic-labs/cero-1-ttsql/tree/main/docs
- Banner del modelo: https://huggingface.co/konic-labs/cero-1-ttsql/resolve/main/assets/cero-1-banner.png
- Grafico de precision: https://huggingface.co/konic-labs/cero-1-ttsql/resolve/main/assets/cero-1-ttsql-accuracy.png
