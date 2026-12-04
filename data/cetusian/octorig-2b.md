# cetusian/octorig-2b

## Resumen

octorig-2b es un adaptador LoRA entrenado mediante GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario cetusian. El modelo resuelve un problema muy concreto: enseñar a un modelo pequeno de 2B parametros a responder preguntas sobre una base de datos SQLite (la base de datos de tienda de musica Chinook) utilizando las herramientas de un servidor MCP (Model Context Protocol) como llamadas nativas de herramienta. El modelo no ve el esquema de la base de datos ni el SQL subyacente; debe descubrir las tablas, leer sus columnas, escribir la consulta y dar la respuesta en un maximo de 8 turnos.

La relevancia de este adaptador reside en su enfoque de entrenamiento: 30 pasos de GRPO en una sola GPU L40S (55 minutos) elevan la precision del 48,4% al 81,5% en un conjunto de 184 preguntas reservadas. El adaptador demuestra que el aprendizaje por refuerzo con recompensa binaria puede corregir dos fallos tipicos de los modelos pequenos en tareas agente: la exploracion excesiva hasta agotar los turnos y los errores aritmeticos o de SQL en preguntas de multiples pasos.

El modelo se distribuye como adaptador PEFT (LoRA rango 16) con licencia Apache 2.0, lo que permite su uso comercial. No es un modelo autonomo: requiere cargar el modelo base Qwen3.5-2B y aplicar el adaptador, ademas de un entorno con el servidor MCP de SQLite para reproducir la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16) sobre transformer Qwen3.5-2B; entrenado con GRPO |
| Parametros totales | No disponible (el adaptador LoRA no declara numero de parametros; el modelo base Qwen3.5-2B tiene 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento usa hasta 8 turnos de 512 tokens cada uno) |
| Tipos de cuantizacion | No disponible (formato de adaptador PEFT; la cuantizacion dependera del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3.5-2B, un transformer de 2B parametros, mediante LoRA de rango 16 y GRPO (optimizacion de politica con recompensa binaria). La configuracion de entrenamiento usa 16 preguntas por paso con 8 rollouts por pregunta, hasta 8 turnos de 512 tokens cada uno, con el modo de razonamiento (thinking) desactivado. La tasa de aprendizaje es 5e-5 con decaimiento coseno hasta una decima parte en el paso 40. El entrenamiento completo hasta el paso 30 tarda aproximadamente 55 minutos en una unica GPU L40S (71 minutos hasta el paso 40).

La innovacion tecnica clave esta en el diseno de la recompensa y del entorno. La recompensa es 1 si la respuesta es correcta y 0 en caso contrario, con comparacion numerica al centimo y de nombres ignorando mayusculas y espaciados. El entorno expone solo tres herramientas de lectura del servidor MCP de SQLite (`list_tables`, `describe_table`, `read_query`) sobre la base de datos Chinook, y todos los rollouts comparten el mismo proceso de servidor, que es de solo lectura. El conjunto de entrenamiento consta de 925 preguntas generadas a partir de 15 plantillas, y el conjunto reservado de 184 preguntas incluye un 20% de albumes, artistas y clientes que nunca aparecen en entrenamiento, ademas de 3 tipos de pregunta que solo existen en el conjunto reservado, lo que verifica que el modelo consulta los datos en lugar de memorizarlos.

## Capacidades

- Llamada nativa a herramientas (tool calling) a traves de un servidor MCP: el modelo invoca `list_tables`, `describe_table` y `read_query` como llamadas de herramienta estructuradas.
- Razonamiento agente multi-paso: encadena hasta 8 turnos de herramienta para resolver preguntas que requieren varias consultas (por ejemplo, identificar un cliente y luego sumar sus facturas).
- Generacion de consultas SQL a partir de lenguaje natural, sin acceso previo al esquema de la base de datos.
- Aritmetica basica sobre los resultados de las consultas (sumas, divisiones, redondeos) con correccion de errores tipicos del modelo base.
- Capacidad de detener la exploracion cuando ya tiene la respuesta, reduciendo el numero de llamadas a herramientas (4,7 por pregunta frente a 5,8 del modelo base).
- Generacion de texto en formato de respuesta con etiquetas answer (etiquetas answer) para delimitar la respuesta final.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de consulta sobre bases de datos SQLite: el modelo puede conectarse a un servidor MCP de SQLite y responder preguntas de negocio en lenguaje natural sobre inventarios, ventas o clientes, descubriendo el esquema por si mismo mediante las herramientas de lectura. Es adecuado porque fue entrenado especificamente para esta tarea con recompensa por respuesta correcta.
- Automatizacion de informes analiticos: integrado en un pipeline que expone una base de datos de solo lectura, el modelo traduce preguntas como "que cliente de Portugal ha gastado mas" en consultas SQL y devuelve la cifra calculada, reduciendo el trabajo manual de analistas.
- Asistente de atencion al cliente con acceso a datos transaccionales: el modelo puede consultar el historial de facturas o pedidos de un cliente a traves de herramientas MCP y responder con datos exactos, gracias a su capacidad de encadenar varias consultas en un mismo turno de conversacion.
- Prototipado rapido de agentes MCP: al ser un adaptador LoRA pequeno sobre un modelo de 2B, sirve como base para experimentar con el protocolo MCP y el entrenamiento por refuerzo en una sola GPU consumer o de gama profesional (L40S), sin necesidad de infraestructura de gran escala.
- Evaluacion de tecnicas de RL para agentes: el adaptador y su configuracion de entrenamiento (GRPO con recompensa binaria, 30 pasos, LoRA rango 16) constituyen una referencia reproducible para investigadores que quieran medir el efecto del RL en tareas de tool use con modelos pequenos.
- Generacion de consultas SQL asistida en entornos de solo lectura: el modelo puede desplegarse como servicio de traduccion de preguntas a SQL sobre bases de datos de demostracion o entornos de staging, donde el riesgo de escritura esta controlado por el propio servidor MCP de solo lectura.
- Educacion y demos de agentes: por su tamano reducido y su licencia Apache 2.0, es adecuado para talleres y demostraciones de agentes que usan herramientas externas sin requerir GPUs de datacenter.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del autor y miden la precision en el conjunto reservado de 184 preguntas (respuesta correcta, decodificacion greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecucion):

| Modelo / paso | Respuesta correcta (184 preguntas) | Sin respuesta |
|---|---|---|
| Qwen3.5-2B base | 48,4% | 0,0% |
| Adaptador tras 10 pasos | 69,0% | 0,0% |
| Adaptador tras 20 pasos | 78,8% | 1,1% |
| Adaptador tras 30 pasos | 81,5% | 0,5% |
| Adaptador tras 40 pasos | 77,7% | 4,9% |

Evaluacion externa al bucle de entrenamiento (modelo servido por separado, mismas 184 preguntas a traves del entorno):

| Modelo | Respuesta correcta | Llamadas a herramientas por pregunta | Preguntas sin turnos |
|---|---|---|---|
| Qwen3.5-2B base | 53,3% | 5,8 | 68 |
| Adaptador paso 30 | 89,1% | 4,7 | 14 |

El adaptador corrigio 66 respuestas y no rompio ninguna respecto al modelo base. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo de 2B parametros, la VRAM dependera de la cuantizacion del modelo base (orientativamente, un modelo de 2B en FP16 requiere unos 4-5 GB, y en cuantizacion de 4 bits alrededor de 2 GB, aunque estos valores no los proporciona la model card).
- GPU recomendadas: el entrenamiento se realizo en una unica NVIDIA L40S. Para inferencia, el modelo base de 2B cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, asi como en A100 o H100 si se requiere mayor throughput.
- Cabe en GPU consumer: si, al ser un modelo base de 2B parametros con adaptador LoRA.
- Opciones de despliegue: el adaptador es un PEFT LoRA, por lo que se puede cargar con la libreria `peft` sobre el modelo base en PyTorch. Para servir el agente se necesita ademas el servidor MCP de SQLite (`uvx`, con la version fijada a la fecha de lanzamiento del servidor) y la herramienta `surogate` para el entrenamiento (`surogate grpo-colocate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El entrenamiento tarda unos 55 minutos hasta el paso 30 en una L40S, pero no se proporcionan metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| octorig-2b (este adaptador) | 2B (base) + LoRA rango 16 | No disponible | 81,5% en entrenamiento; 89,1% en evaluacion externa (184 preguntas) | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen3.5-2B base | 2B | No disponible | 48,4% en entrenamiento; 53,3% en evaluacion externa | No disponible en la informacion | Hugging Face |
| Otros adaptadores GRPO para tool use sobre modelos de 2B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria (adaptadores LoRA para agentes MCP sobre modelos de 2B) en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente para la base de datos Chinook y el servidor MCP de SQLite; su rendimiento en otros dominios o esquemas de base de datos no esta evaluado y probablemente sea limitado.
- El conjunto de evaluacion es pequeno (184 preguntas) y generado a partir de 15 plantillas, por lo que puede no reflejar la variabilidad de preguntas reales.
- El modelo base tiene 2B parametros, lo que limita su capacidad de razonamiento general y de manejo de SQL complejo fuera de la distribucion de entrenamiento.
- Riesgo de alucinacion: aunque la recompensa penaliza respuestas especulativas, el modelo puede producir respuestas incorrectas o sin respuesta (0,5% sin respuesta en el paso 30, 4,9% en el paso 40).
- El entrenamiento requiere un servidor MCP de solo lectura o seguro para compartir entre rollouts; en produccion, cualquier escritura accidental en la base de datos podria corromper los datos.
- La dependencia de `uvx` y de una version fijada del servidor MCP de SQLite implica que el entorno puede dejar de funcionar con versiones mas recientes del SDK de MCP.
- No se dispone de informacion sobre sesgos, idiomas soportados ni comportamiento multilingue.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- El adaptador no es un modelo autonomo: requiere el modelo base y el entorno MCP para funcionar; su despliegue en produccion exige integrar ambos componentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cetusian/octorig-2b
- Adaptador de referencia (Qwen3.5-2B MCP SQLite GRPO): https://huggingface.co/cetusian/qwen3.5-2b-mcp-sqlite-grpo
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Protocolo MCP: https://modelcontextprotocol.io
- Servidor MCP de SQLite: https://pypi.org/project/mcp-server-sqlite/
- Base de datos Chinook: https://github.com/lerocha/chinook-database
- Herramienta uv: https://docs.astral.sh/uv/
