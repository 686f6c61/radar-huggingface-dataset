# devshub-ai/knack

## Resumen

Knack es un modelo de clasificación de texto desarrollado por devshub-ai como componente local del producto CodeSync (devshub.ai). Su función no es generar texto libre, sino emitir juicios rápidos y acotados sobre fragmentos de texto: si un comando de shell es peligroso, si arranca un servidor, qué tipo de error ha devuelto una API o si una decisión implica coste económico o acceso a un sistema externo. Se distribuye principalmente en formato GGUF para Ollama, con ediciones especializadas y una variante general.

El modelo base cuenta con 757.616.544 parámetros (aproximadamente 0,75B) según los pesos en safetensors, y se ofrece también una edición de 4B para preguntas arbitrarias en lenguaje natural. La propuesta es deliberadamente estrecha: baja latencia, sin clave de API ni llamadas a la nube, pensada para integrarse en el bucle de un agente de desarrollo que necesita decisiones binarias o de elección múltiple en milisegundos.

Su relevancia actual radica en el patrón de "modelo de decisión" empaquetado junto a una herramienta de desarrollo: en lugar de invocar un LLM grande para cada microjuicio, se delega en un clasificador pequeño y especializado que corre en local. La información pública no detalla arquitectura interna, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de clasificación de texto; pesos en safetensors de 757.616.544 parámetros) |
| Parametros totales | 757.616.544 (edición especializada 0,75B); edición general de 4B |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (ediciones GGUF publicadas) |
| Idiomas soportados | no disponible (los ejemplos de la model card están en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors y GGUF (tags de Ollama) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo (tipo de transformer, número de capas, dimensiones ocultas o mecanismo de atención). Los pesos en safetensors suman 757.616.544 parámetros, lo que sitúa la edición especializada en torno a 0,75B, coherente con un clasificador compacto orientado a baja latencia. La edición general de 4B se distribuye únicamente como GGUF en Ollama.

Tampoco se detallan los datos de entrenamiento: no hay cifra de tokens, composición del corpus ni mención de RLHF, DPO u otras etapas de alineación. La model card describe el comportamiento en términos de "question ids" predefinidos (29 en v3, 14 en v5 Tier 1 y 10 en Tier 2 más preguntas libres), lo que sugiere un entrenamiento supervisado sobre tareas de clasificación acotadas con etiquetas fijas. La innovación destacable no es arquitectónica sino de producto: una API tipo `ollama.systemone` que recibe un estado textual y un conjunto de preguntas con instrucciones, y devuelve puntuaciones de probabilidad por respuesta (por ejemplo, 0,9701 para `serves` sobre `npm run dev`).

## Capacidades

- Clasificación binaria y de elección múltiple sobre texto corto: comandos de shell, mensajes de usuario, errores de herramientas y rutas de fichero.
- Juicios de seguridad operativa: `risk` (safe / needs care / destructive), `serves`, `long_running`, `mutates_repo`, `deploys`, `runtime_check`.
- Clasificación de intención de turno del usuario: `task.intent`, `turn.chat_or_task`, `turn.actionable`, `turn.change_intent`, `route.mode`, entre otros.
- Diagnóstico de errores: `error.kind` (api_rate_limit, api_overloaded, api_auth, tool_timeout, permission_denied, file_not_found, network_error, context_overflow, unknown) y `provider.failure_kind`.
- Evaluación de coste y alcance: `ask.cost`, `ask.destructive`, `ask.external`, `ask.out_of_scope`, `ask.security`.
- Detección de trabajo pendiente y bloqueos: `pending_work`, `stuck`, `verification`, `quality`.
- Preguntas arbitrarias en lenguaje natural solo en la edición 4B (`--ask "..."` con `--choice`), con salida de etiqueta y porcentaje de confianza.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio ni tool calling en el sentido habitual; la interacción es de clasificación, no de agencia.

## Casos de uso

- Guardarraíl de comandos en un agente de terminal: antes de ejecutar una cadena de shell, el agente consulta `risk` y `serves` para decidir si pide confirmación al usuario o bloquea la acción; los 816 MB en Q8_0 permiten mantenerlo residente en memoria.
- Enrutado de peticiones en un IDE asistido: `task.intent` y `route.mode` clasifican el mensaje del desarrollador en bug_fix, feature, refactor, test o documentación para despachar al flujo adecuado sin invocar un LLM grande.
- Gestión de errores en pipelines de CI/CD: `error.kind` distingue un 429 de rate limit de un fallo de autenticación o un timeout de herramienta, permitiendo reintentos selectivos en lugar de fallos genéricos.
- Control de coste en agentes que aprovisionan recursos: `ask.cost` sobre textos como "Rent a B300 GPU on Vast.ai for $8/hr" permite marcar operaciones con impacto económico antes de ejecutarlas.
- Protección de ficheros sensibles: `file.critical` evalúa rutas como `.env.production` para impedir escrituras accidentales sobre configuración de producción.
- Seguimiento de tareas multi-paso: `pending_work` y `stuck` analizan actualizaciones de estado ("Fixed the test and committed. Still need to update the migration script") para que el orquestador sepa si debe continuar o cerrar el ciclo.
- Triaje de tickets de soporte con la edición 4B: preguntas de elección múltiple en lenguaje natural (`--ask "What kind of ticket is this?"`) clasifican incidencias sin entrenamiento adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye ejemplos ilustrativos con sus puntuaciones de confianza (por ejemplo, `serves` sobre `npm run dev` con 97%, `risk` sobre `git push --force origin main` como destructive con 96%, `error.kind` sobre un 429 con 98%), que no constituyen una evaluación sistemática.

## Requisitos de hardware

- VRAM estimada: unos 816 MB para las ediciones especializadas en Q8_0, 515 MB en Q4_K_M, 2,7 GB para el 4B en Q4_K_M y 4,5 GB para el 4B en Q8_0.
- Cabe holgadamente en cualquier GPU de consumo moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) e incluso en equipos sin GPU dedicada mediante inferencia en CPU.
- Despliegue principal mediante Ollama (`ollama pull devshub/knack`, `devshub/knack:v5`, `devshub/knack:4b`); al ser GGUF, es compatible con llama.cpp y con servidores compatibles con la API de Ollama.
- No se documentan cifras de latencia ni throughput; la model card solo afirma "low latency" sin cuantificar.
- El tamaño del repositorio en Hugging Face es de 8,5 GB, superior a los artefactos individuales, probablemente por incluir varias cuantizaciones.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificadores de decisión locales empaquetados con herramientas de desarrollo), y no se dispone de datos de rendimiento para establecer una comparación rigurosa con alternativas.

## Limitaciones y advertencias

- Las ediciones especializadas (0,75B, tags `latest` y `v5`) solo aceptan sus question ids entrenados y rechazan preguntas desconocidas; para preguntas libres hay que usar la edición 4B.
- El modelo está diseñado para clasificar texto, no para ejecutarlo: los ejemplos advierten explícitamente de que el contenido entre comillas no se ejecuta, pero un uso incorrecto de la salida podría derivar en decisiones automatizadas erróneas.
- No hay información pública sobre sesgos, composición del dataset ni evaluación de robustez frente a entradas adversarias.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza: los porcentajes mostrados son probabilidades del modelo, no garantías.
- Licencia no disponible: no puede confirmarse el uso comercial sin consultar al autor.
- Idiomas soportados no documentados; los ejemplos y las etiquetas están en inglés, por lo que el rendimiento en castellano es desconocido.
- Longitud de contexto no disponible, lo que impide planificar entradas largas (logs extensos, ficheros completos).
- El proyecto está ligado al producto CodeSync; no se garantiza soporte o mantenimiento independiente del mismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devshub-ai/knack
- Producto CodeSync: https://devshub.ai
- Ediciones en Ollama: https://ollama.com/devshub/knack
- Descarga de Ollama: https://ollama.com/download
