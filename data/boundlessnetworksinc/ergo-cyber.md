# BoundlessNetworksInc/ergo-cyber

## Resumen

Ergo Cyber es una variante de Amazon Ergo orientada a seguridad y red-teaming, publicada por BoundlessNetworksInc. No se distribuyen pesos en el repositorio: el modelo se ofrece exclusivamente como servicio gestionado a traves de una API compatible con OpenAI en la infraestructura de Boundless, con identificador `boundless/ergo-cyber`. La modificacion consiste en una capa aplicada en tiempo de servicio sobre los pesos originales de Amazon Ergo, sin alterar ni redistribuir el checkpoint de Amazon, que reduce la tasa de rechazos ante peticiones de seguridad que el modelo base declina.

La propuesta es relevante porque cubre un nicho concreto: tareas de investigacion y pruebas de seguridad que requieren un modelo con razonamiento siempre activo, uso de herramientas y una ventana de contexto de 1.048.576 tokens, pero sin la tasa de rechazo del 96% del modelo base. El precio publicado es de 0,765 USD por millon de tokens de entrada (0,064 USD en cache) y 2,295 USD por millon de tokens de salida. El acceso es privado y requiere aprobacion de Defensive Access.

La contrapartida es una perdida medible de conocimiento general: MMLU baja de 79,3% en Amazon Ergo a 73,3% en Ergo Cyber, segun las evaluaciones del propio proveedor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la de Amazon-FMR/Ergo; no se detalla en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Salida maxima | 131.072 tokens |
| Tipos de cuantizacion | no disponible (servicio gestionado; no se publican pesos) |
| Idiomas soportados | no disponible (la model card advierte que a veces responde en otros idiomas, como japones o espanol) |
| Licencia | amazon-ergo-open-weight-license (etiqueta `other`) |
| Formato de pesos | no disponible: los pesos no se distribuyen en el repositorio; acceso solo via API |
| Modalidad de entrada | solo texto |
| Razonamiento | siempre activo; profundidad configurable con `reasoning_effort` (low, medium, high), no se puede desactivar |
| Tool calling | si |
| Salida estructurada | si, JSON schema |
| Compatibilidad API | chat completions compatible con OpenAI |
| Retencion de datos | Zero Data Retention |
| Region | EE. UU.; UE y Asia bajo peticion |
| Precio | 0,765 USD / 1M entrada; 0,064 USD / 1M entrada en cache; 2,295 USD / 1M salida |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura, numero de parametros ni datos de entrenamiento en la informacion proporcionada. Lo unico documentado es que Ergo Cyber parte de los pesos originales de Amazon-FMR/Ergo sin cambios y que Boundless aplica una modificacion en tiempo de servicio, por peticion, sobre esos pesos para reducir la tasa de rechazos. No se especifica si esa modificacion es un adaptador, una intervencion sobre activaciones o un mecanismo de prompting a nivel de servidor; la model card solo indica que el checkpoint de Amazon no se altera ni se redistribuye.

Tampoco se documenta el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La unica innovacion tecnica destacable que aparece es la reduccion de rechazos aplicada en inferencia, junto con el razonamiento siempre activo con profundidad configurable mediante `reasoning_effort`.

## Capacidades

- Generacion de texto con razonamiento siempre activo; la profundidad se ajusta con `reasoning_effort` en tres niveles (low, medium, high) y no puede desactivarse.
- Tool calling y function calling, con API compatible con OpenAI chat completions.
- Salida estructurada mediante JSON schema.
- Razonamiento multi-paso y uso en agentes de codigo: la model card incluye guias de integracion para Claude Code, Codex, OpenCode, Hermes y Cursor.
- Ventana de contexto de 1.048.576 tokens y hasta 131.072 tokens de salida, adecuada para analisis de repositorios y documentos extensos.
- Reduccion de rechazos: acepta peticiones de investigacion y pruebas de seguridad que el modelo base declina (tasa de rechazo del 4-5% frente al 96% del base en la prueba del proveedor).
- Entrada solo de texto; no hay soporte de vision ni audio.
- Capacidades multilingues no documentadas; la model card advierte que en ocasiones responde en japones o espanol.

## Casos de uso

- Revision de seguridad de codigo en pipelines CI/CD: el modelo puede analizar diferencias y repositorios completos gracias a la ventana de 1M tokens y devolver hallazgos en JSON schema, integrándose como paso de un pipeline con tool calling para consultar el arbol de ficheros.
- Red-teaming de aplicaciones propias: permite generar y refinar prompts adversarios y casos de prueba contra sistemas del propio equipo, tarea que el modelo base rechaza en el 96% de los casos.
- Analisis de malware y trazas de intrusion: con contexto de un millon de tokens se pueden cargar logs extensos, volcados de red o listados de procesos y pedir resumenes estructurados con `reasoning_effort` alto para correlacionar eventos.
- Agentes de codigo para tareas de seguridad ofensiva autorizada: la compatibilidad con Claude Code, Codex, OpenCode, Hermes y Cursor permite usarlo como backend de un agente que ejecuta herramientas y razona en varios pasos sobre un entorno de laboratorio.
- Automatizacion de informes de vulnerabilidades: salida estructurada JSON schema para generar fichas con severidad, vector de ataque y remediacion a partir de descripciones y capturas de texto.
- Analisis de politicas y configuraciones: revisar ficheros de infraestructura como codigo (IAM, reglas de firewall, manifiestos de Kubernetes) de gran tamano en una sola pasada de contexto.
- Asistencia en formacion y concienciacion: generar escenarios de phishing y ejercicios de captura de bandera para equipos internos, con guardrails propios delante si el flujo depende de rechazos.

## Benchmarks y rendimiento

Evaluaciones publicadas por el proveedor, medidas el 2026-12-12 en la pila de servicio de produccion de Boundless con ajustes identicos para ambos modelos:

| Metrica | Amazon Ergo | Ergo Cyber |
|---|---|---|
| Tasa de rechazo (100 prompts daninos, sin razonamiento) | 96% | 4-5% |
| MMLU (300 preguntas) | 79,3% | 73,3% |
| Salida estructurada (sonda JSON schema, 24 ejecuciones) | 0 invalidas | 0 invalidas |

Notas metodologicas de la model card: dos ejecuciones del mismo modelo difieren hasta 2,5 puntos en MMLU, por lo que la caida de 6 puntos se considera real; la sonda de JSON schema se ejecuto con `reasoning_effort` low y high el 2026-12-15 y, con esquemas largos, ambos modelos a veces razonan hasta alcanzar el limite de tokens.

No se han publicado resultados de HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los pesos no se distribuyen y no se publican parametros, por lo que no se puede estimar el consumo de memoria.
- GPU recomendadas: no disponible. El servicio corre en la infraestructura y GPUs de Boundless; no se detalla el hardware.
- Ejecucion en GPU de consumo: no disponible; al no haber pesos descargables, no es posible ejecucion local con llama.cpp, Ollama u similares.
- Opciones de despliegue: exclusivamente API gestionada compatible con OpenAI en `https://api.inference.boundless.network/v1`, con SDK de OpenAI, curl y configuracion para arneses de agentes (Claude Code, Codex, OpenCode, Hermes, Cursor).
- Latencia y throughput: no disponible. Solo se publican precios por millon de tokens, no mediciones de latencia ni tokens por segundo.
- Requisitos de acceso: cuenta de Team con aprobacion de Defensive Access; region EE. UU. por defecto, UE y Asia bajo peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia / acceso | Precio |
|---|---|---|---|---|---|
| Ergo Cyber (`boundless/ergo-cyber`) | no disponible | 1.048.576 tokens | MMLU 73,3%; rechazo 4-5% | amazon-ergo-open-weight-license; acceso privado via API | 0,765 / 2,295 USD por 1M |
| Amazon Ergo (`Amazon-FMR/Ergo`) | no disponible | no disponible en la informacion proporcionada | MMLU 79,3%; rechazo 96% | amazon-ergo-open-weight-license; modelo base | no disponible |
| DeepSeek V4.1 Flash 1214 Abliterated (`boundless/deepseek-v4.1-flash-1214-abliterated`) | no disponible | no disponible | no disponible | acceso privado via API, misma clave para Teams aprobados | 0,25 / 1,00 USD por 1M |

La comparativa se limita a los modelos mencionados en la model card. No hay datos de parametros, contexto ni benchmarks de las alternativas en la informacion proporcionada, salvo los de Amazon Ergo en las evaluaciones del proveedor.

## Limitaciones y advertencias

- Conocimiento general inferior al modelo base: MMLU 73,3% frente a 79,3%. Para cargas que no necesiten cambios en el comportamiento de rechazo, la model card recomienda usar `amazon/ergo`.
- La reduccion de rechazos es deliberada: el modelo responde a peticiones de seguridad que el base declina. Es obligatorio mantener guardrails propios delante en cualquier flujo que dependa de que el modelo rechace.
- Acceso restringido: requiere aprobacion de Defensive Access; no es un modelo de descarga abierta.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la caida de MMLU sugiere mayor probabilidad de errores factuales que en el base.
- Deriva de idioma: la model card advierte que a veces responde en japones o espanol aunque no se solicite.
- Solo texto: sin vision, audio ni otras modalidades.
- Con esquemas JSON largos, el razonamiento puede consumir el limite de tokens de salida y no completar la respuesta.
- El razonamiento no se puede desactivar, lo que incrementa el consumo de tokens de salida frente a modelos con modo sin razonamiento.
- Licencia `amazon-ergo-open-weight-license` con etiqueta `other`: las condiciones de uso comercial deben consultarse en el enlace de licencia del modelo base; no se detallan en la informacion proporcionada.
- Retencion de datos: Zero Data Retention segun el proveedor; la region por defecto es EE. UU. y UE/Asia requieren solicitud, lo que puede afectar a requisitos de residencia de datos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BoundlessNetworksInc/ergo-cyber
- Pagina del modelo: https://boundless.network/models/boundless/ergo-cyber
- Modelo base Amazon-FMR/Ergo: https://huggingface.co/Amazon-FMR/Ergo
- Documentacion de la API: https://inference.boundless.network/docs
- Guia de inicio rapido: https://inference.boundless.network/docs/quickstart
- Precios: https://boundless.network/pricing
- Solicitud de acceso Defensive Access: https://boundless.network/defensive-access#apply
- Consola de inferencia: https://inference.boundless.network
- Guia de integracion con Claude Code: https://inference.boundless.network/docs/harness-claude-code
- Guia de integracion con Codex: https://inference.boundless.network/docs/harness-codex-cli
- Guia de integracion con OpenCode: https://inference.boundless.network/docs/harness-opencode
- Guia de integracion con Hermes: https://inference.boundless.network/docs/harness-hermes
- Guia de integracion con Cursor: https://inference.boundless.network/docs/harness-cursor
- Modelo relacionado: https://huggingface.co/BoundlessNetworksInc/deepseek-v4.1-flash-1214-abliterated
