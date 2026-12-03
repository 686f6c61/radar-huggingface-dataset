# cetusian/qwen3.5-2b-mcp-sqlite-grpo

## Resumen

`cetusian/qwen3.5-2b-mcp-sqlite-grpo` es un adaptador LoRA entrenado con GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-2B. Lo desarrolla el usuario cetusian y su proposito es ensenar al modelo a resolver preguntas en lenguaje natural sobre una base de datos SQLite (la base de datos de tienda de musica Chinook) exclusivamente mediante llamadas a las herramientas de un servidor MCP (Model Context Protocol): `list_tables`, `describe_table` y `read_query`.

El interes del modelo reside en el enfoque: en lugar de ajustar el modelo para que memorice esquema o SQL, se le entrena con refuerzo para que use herramientas de forma eficiente y se detenga cuando ya tiene la respuesta. Con solo 30 pasos de GRPO en una unica GPU L40S (55 minutos) el adaptador pasa del 48,4% al 81,5% de acierto en un conjunto de validacion de 184 preguntas, y en una evaluacion externa independiente alcanza el 89,1% frente al 53,3% del modelo base.

El modelo es pequeno (2B parametros), con licencia Apache 2.0 y pensado para experimentacion con agentes y tool calling. No es un modelo de proposito general: su rendimiento destacado esta acotado al dominio de la base de datos Chinook y al protocolo MCP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-2B) con adaptador LoRA (rank 16) |
| Parametros totales | 2B (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (presupuesto de entrenamiento: hasta 8 turnos de 512 tokens cada uno) |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; el base admite cuantizaciones estandar de la familia Qwen) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-2B, un transformer decoder-only de 2.000 millones de parametros. El entrenamiento usa GRPO (una variante de RL sin modelo critico basada en grupos de rollouts) con LoRA de rango 16. La configuracion concreta: 16 preguntas por paso con 8 rollouts cada una, hasta 8 turnos de 512 tokens por rollout, modo thinking desactivado, learning rate 5e-5 con decaimiento coseno hasta una decima parte en el paso 40. Se evalua antes del paso 0 y cada 10 pasos, con checkpoint cada 10 pasos. El tiempo reportado es de unos 55 minutos hasta la evaluacion del paso 30 en una L40S, y 71 minutos hasta el paso 40.

El entorno de entrenamiento es un servidor MCP SQLite de referencia (`mcp-server-sqlite`) sobre la base de datos Chinook (MIT). El modelo solo ve las tres herramientas de lectura como llamadas nativas y nunca ve el esquema ni el SQL de la pregunta. Los datos: 925 preguntas de entrenamiento y 184 de validacion, generadas a partir de 15 plantillas; cada respuesta se calcula con una consulta gold y se descartan preguntas sin respuesta unica. El conjunto de validacion incluye un 20% de albumes, artistas y clientes que no aparecen en entrenamiento, y 3 tipos de pregunta exclusivos de validacion. La recompensa es binaria (1 si la respuesta es correcta, 0 si no), comparando numeros al centimo y nombres ignorando mayusculas y espaciado; si la respuesta final contiene la etiqueta answer, solo cuenta su texto; una respuesta sin etiqueta cuenta solo si no es evasiva (un nombre debe aparecer en una respuesta de como maximo 300 caracteres; un numero debe ser el unico numero de la respuesta aparte de los de la pregunta).

## Capacidades

- Llamada a herramientas MCP nativas: `list_tables`, `describe_table` y `read_query` sobre un servidor SQLite.
- Razonamiento multi-paso con herramientas: encadena varias consultas para responder preguntas que requieren mas de una busqueda.
- Traduccion de preguntas en lenguaje natural a consultas SQL de lectura.
- Aritmetica basica sobre resultados de consultas (duraciones, conteos, sumas, redondeos).
- Detencion temprana: aprende a dejar de explorar cuando ya tiene la informacion, reduciendo llamadas por pregunta (4,7 frente a 5,8 del base).
- Generacion de texto en formato de respuesta con etiqueta answer (opcional; la recompensa no la exige).
- Capacidades multilingues: no disponible.
- Vision, audio o thinking mode: no disponibles en esta ficha (el entrenamiento usa thinking desactivado).

## Casos de uso

- Agente de consulta sobre bases de datos SQLite: el modelo puede conectarse a un servidor MCP y responder preguntas de negocio en lenguaje natural sin que el usuario conozca SQL, usando las herramientas de listado y lectura de tablas.
- Prototipado de pipelines de agentes con MCP: sirve como referencia para validar integraciones de tool calling y entornos de evaluacion antes de escalar a modelos mayores.
- Automatizacion de informes sobre catalogos pequenos: preguntas como totales facturados por cliente o conteos por genero se resuelven con consultas encadenadas y aritmetica sobre los resultados.
- Base para fine-tuning con RL en dominios acotados: el adaptador y el flujo (GRPO + LoRA + servidor MCP) son un ejemplo reproducible para entrenar agentes de herramientas en una sola GPU.
- Asistente interno de soporte a analistas: dado un esquema de base de datos expuesto por MCP, el modelo puede responder consultas ad hoc de lectura sin acceso directo a la base por parte del usuario.
- Evaluacion de robustez de agentes: el conjunto de validacion con entidades no vistas y tipos de pregunta nuevos permite medir generalizacion de tool use en lugar de memorizacion.

## Benchmarks y rendimiento

Resultados reportados en la model card (decodificacion greedy, mismo prompt y presupuesto que en entrenamiento, una ejecucion):

| Modelo | Acierto en validacion (184 preguntas) | Sin respuesta |
|---|---|---|
| Qwen3.5-2B base | 48,4% | 0,0% |
| Adaptador tras 10 pasos | 69,0% | 0,0% |
| Adaptador tras 20 pasos | 78,8% | 1,1% |
| Adaptador tras 30 pasos | 81,5% | 0,5% |
| Adaptador tras 40 pasos | 77,7% | 4,9% |

Evaluacion externa (modelo servido por separado, mismas 184 preguntas a traves del entorno):

| Modelo | Acierto | Llamadas por pregunta | Preguntas sin turnos |
|---|---|---|---|
| Qwen3.5-2B base | 53,3% | 5,8 | 68 |
| Adaptador paso 30 | 89,1% | 4,7 | 14 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: un modelo de 2B en precision completa ocupa unos 4-5 GB; en cuantizacion de 8 bits alrededor de 2-3 GB y en 4 bits alrededor de 1,5-2 GB. El adaptador LoRA anade una fraccion minima. Cifras estimadas, no publicadas por el autor.
- GPU recomendadas: el entrenamiento reportado se ejecuta en una NVIDIA L40S. Para inferencia, cualquier GPU con 8 GB o mas es suficiente en cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, incluso en precision completa.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con la libreria `peft` sobre el base; para servirlo se puede usar vLLM con soporte LoRA, TGI o llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF.
- Requisito de entorno: el servidor MCP se arranca con `uvx` fijado a la fecha de release del servidor; la base de datos se descarga en el primer uso y se verifica con SHA-256.
- Latencia y throughput: no disponibles; el autor solo reporta tiempos de entrenamiento (55 minutos hasta el paso 30 en una L40S).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cetusian/qwen3.5-2b-mcp-sqlite-grpo | 2B + LoRA r16 | no disponible | Agente MCP sobre SQLite, GRPO | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Modelo general de texto | Apache 2.0 (segun base) | Hugging Face |
| Otros adaptadores de tool use sobre modelos pequenos | variable | variable | Fine-tuning supervisado o RL para function calling | variable | no disponible |

La comparacion cuantitativa directa con alternativas no esta disponible en la informacion proporcionada; el unico contraste documentado es contra el propio modelo base.

## Limitaciones y advertencias

- Dominio muy acotado: el rendimiento del 81,5%-89,1% se mide exclusivamente sobre la base de datos Chinook y 15 plantillas de pregunta; no hay evidencia de generalizacion a otros esquemas o dominios.
- Riesgo de alucinacion: aunque el entrenamiento penaliza respuestas evasivas y premia respuestas correctas, el modelo puede producir respuestas erroneas con formato correcto; el autor documenta errores de aritmetica y de SQL en el base que el adaptador reduce pero no elimina.
- El paso 40 degrada el resultado (77,7% y 4,9% sin respuesta): el autor recomienda el checkpoint del paso 30; usar otro checkpoint puede empeorar el rendimiento.
- Dependencia de infraestructura: requiere un servidor MCP arrancado con `uvx` fijado a una version concreta y una base de datos verificada por hash; cambios en el SDK de MCP pueden romper la integracion.
- El servidor debe ser de solo lectura o seguro para compartir entre rollouts, ya que todos los rollouts hablan con el mismo proceso.
- Idiomas soportados no declarados; el conjunto de evaluacion esta en ingles.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador hereda las limitaciones del modelo base Qwen3.5-2B, cuyos terminos conviene revisar por separado.
- Sin descargas ni likes en el momento de la consulta: no hay validacion independiente de la comunidad sobre los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cetusian/qwen3.5-2b-mcp-sqlite-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Protocolo MCP: https://modelcontextprotocol.io
- Servidor MCP SQLite: https://pypi.org/project/mcp-server-sqlite/
- Base de datos Chinook: https://github.com/lerocha/chinook-database
- Documentacion de uv: https://docs.astral.sh/uv/
