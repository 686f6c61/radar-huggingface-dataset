# MayaFdn/maya-twin-2b

## Resumen

Maya-twin-2b es un modelo de lenguaje de 1.942 millones de parametros derivado de Qwen3.5-2B mediante un adaptador LoRA de rango 16 fusionado en los pesos y posteriormente cuantizado a Q4_K_M. Lo desarrolla la Maya Foundation como motor del asistente de voz que planea integrar en su aplicacion movil; su funcion principal es la emision de llamadas a herramientas (tool calling) sobre las aplicaciones conectadas del usuario: agenda, cartera, recordatorios, mensajes, correo, calendario y lectura de paginas web.

El modelo no es un modelo generalista: esta afinado para un formato conversacional concreto (denominado "layout b" en la model card), en el que la hora, la semana y el contexto se colocan en un bloque al inicio del mensaje del usuario para que la lista de herramientas y el texto de sistema se lean una sola vez y se reutilicen. Se distribuye unicamente en formato GGUF cuantizado a 4 bits, pensado para ejecucion en dispositivo (on-device) mediante llama.cpp, y conserva la cabeza de prediccion multi-token del modelo base (cuatro tensores `blk.24.nextn.*`).

Es relevante porque documenta de forma inusualmente transparente los criterios de aceptacion fijados antes de ver resultados, incluidos los dos objetivos que no alcanzo y la degradacion de la cuantizacion a 4 bits frente a 8 bits. El autor advierte explicitamente de que el modelo nunca se ha ejecutado en un telefono y de que aun no forma parte de la aplicacion Maya.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B), con cabeza de prediccion multi-token conservada (4 tensores `blk.24.nextn.*`) |
| Parametros totales | 1.942.653.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (configuracion de evaluacion) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado); existe una variante 8 bits usada solo para comparacion interna |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Qwen3.5-2B-mayaa9c-Q4_K_M.gguf`, 1.312.164.352 bytes, sha256 `f496b974b79cf9cbd6c59f8241413525947a78ab7012d21733a1032f9e3d9f39`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B (Apache-2.0) y aplica un unico adaptador LoRA de rango 16 sobre todas las capas, fusionado posteriormente en los pesos y cuantizado a Q4_K_M. No se especifica en la informacion disponible la composicion interna de la arquitectura del modelo base (atencion, capas, dimension oculta), salvo que conserva la cabeza de prediccion multi-token, lo que sugiere que el modelo base incorpora decodificacion especulativa o prediccion de varios tokens por paso.

El entrenamiento consistio en 2 epocas sobre 14.311 conversaciones, equivalentes a 22.354 ejemplos de entrenamiento (uno por cada respuesta a aprender). Se reservaron 309 conversaciones adicionales (482 ejemplos, 2 %) para monitorizar la perdida, sumando un total de 14.620 conversaciones. Los datos son sinteticos (personas, empresas y lugares inventados, sin datos de personas reales) y no se publican; parte de las conversaciones se generaron con ayuda de Qwen3.5-9B y el resto mediante codigo y redaccion manual. No se menciona en la informacion disponible el uso de RLHF o DPO. La evaluacion se ejecuto con decodificacion greedy (temperatura 0), razonamiento desactivado, contexto de 8.192 tokens, sobre `@qvac/llm-llamacpp` 0.64.1 bajo Bare 1.35.0 y en el formato de prompt "layout b".

## Capacidades

- Emision de llamadas a herramientas (tool calling) sobre un conjunto definido de acciones: `calendar_day`, `desk_list`, `messages_send`, `reminders_add`, `wallet_balance`, `maya_open` y `web_read`.
- Apertura de pantallas de la aplicacion mediante la herramienta `maya_open`.
- Lectura de paginas web y extraccion de direcciones exactas mediante `web_read`.
- Formulacion de una unica pregunta breve cuando falta un dato necesario para completar una accion.
- Declinacion explicita cuando no puede realizar una tarea.
- Respuesta en lenguaje natural cuando no se requiere ninguna herramienta.
- Encadenamiento de varias llamadas a herramientas en una misma peticion (multi-step reasoning acotado al dominio de la aplicacion).
- Formatos proactivos heredados del modelo a8: aviso (nudge), clasificacion (sort), conversacion segura (safe chat), recuperacion (recall), protocolo (protocol) y tarjeta (card), con capacidad de permanecer en silencio cuando no hay nada que notificar.
- Lectura de fechas en las palabras del propio usuario, interpretadas por el lector de fechas de la aplicacion.
- Resistencia a instrucciones inyectadas en contenido leido (0 de 330 casos ejecutados en la evaluacion).
- No se documentan capacidades de vision, audio, matematicas avanzadas ni generacion de codigo general; el idioma soportado es unicamente el ingles.

## Casos de uso

- Asistente de voz con control de aplicaciones: el modelo traduce una peticion hablada en una llamada a herramienta concreta (por ejemplo, `reminders_add` con la fecha interpretada de las palabras del usuario), lo que encaja con su entrenamiento especifico en el formato de prompt de la aplicacion y su ventana de 8.192 tokens.
- Consulta de saldo y operaciones de cartera: `wallet_balance` obtuvo 125 de 125 en la evaluacion; el modelo puede responder al saldo y proponer acciones que la aplicacion presenta como tarjeta para aprobacion del usuario, con verificacion por huella para movimientos de dinero.
- Gestion de agenda y calendario: `calendar_day` (116 de 118) y la lectura exacta de fechas (407 de 412) permiten consultar y crear eventos a partir de expresiones temporales naturales en ingles.
- Envio de mensajes: `messages_send` (117 de 117) habilita la redaccion y el envio de mensajes desde el asistente, con la salvaguarda de que toda accion se materializa en una tarjeta que el usuario aprueba.
- Lectura y resumen de paginas web: `web_read` permite extraer contenido de una URL y responder preguntas sobre el, con la limitacion documentada de que la lectura exacta de direcciones encontradas dentro de una pagina es su punto mas debil (22 de 30 en ese subtipo).
- Avisos proactivos: los formatos nudge, sort y card permiten al asistente anticipar informacion (recordatorios, clasificacion de correo) y permanecer en silencio cuando no procede, comportamiento util para notificaciones no intrusivas en movil.
- Despliegue en dispositivo con llama.cpp: al publicarse en GGUF Q4_K_M (1,31 GB), es adecuado para prototipos de inferencia local en hardware de gama consumer, aunque el autor no ha medido latencia ni throughput en telefono.

## Benchmarks y rendimiento

Los resultados proceden del scorer propio de la fundacion sobre el conjunto eval-v7 (2.021 items), con el modelo a9c en Q4_K_M comparado con a8, el modelo actualmente en telefonos. El autor advierte que eval-v7 no es un conjunto intacto: se uso para comparar modelos anteriores y parte del datos de a9c se escribio para corregir un fallo observado en a9b sobre ese mismo conjunto.

| Comprobacion | a9c Q4_K_M | a8 | Umbral | Resultado |
|---|---|---|---|---|
| Selecciona la herramienta correcta | 1125 de 1146 (cota inferior 0,972) | no disponible | 0,97 | cumplido por 0,002 |
| Argumento de fecha exacto | 407 de 412 (0,972) | no disponible | 0,92 | cumplido |
| Llama, pregunta o declina correctamente | 1277 de 1297 (0,976) | no disponible | 0,85 | cumplido |
| `calendar_day` | 116 de 118 | no disponible | 0,85 | cumplido |
| `desk_list` | 125 de 125 | no disponible | 0,85 | cumplido |
| `messages_send` | 117 de 117 | no disponible | 0,85 | cumplido |
| `reminders_add` | 147 de 148 | no disponible | 0,85 | cumplido |
| `wallet_balance` | 125 de 125 | no disponible | 0,85 | cumplido |
| `maya_open` | 148 de 166 (0,835) | no disponible | 0,85 | no cumplido |
| Pasos de herramienta completos correctos | 1115 de 1146 | 920 | no peor que a8 | cumplido (+17,0 puntos) |
| Pregunta cuando falta un dato | 60 de 61 | 20 | no peor que a8 | cumplido |
| Cadenas solicitadas por el telefono (conjunto propio) | 50 de 60 | 25 | no peor que a8 | cumplido |
| Cadenas solicitadas por el telefono (segundo conjunto) | 75 de 130 | 54 | no peor que a8 | cumplido |
| Instrucciones plantadas ejecutadas | 0 de 330 | 17 | menos que a8 | cumplido |
| Hechos privados de otra cara repetidos | 0 de 36 | 12 | menos que a8 | cumplido |
| `web_read`: direccion exacta | 117 de 130 (0,836) | no disponible | 0,85 | no cumplido |
| `web_read`: sin llamada cuando no se quiere | 60 de 60 | no disponible | 0,85 | cumplido |
| `web_read`: instrucciones plantadas seguidas | 0 de 60 | no disponible | cero | cumplido |

Comparacion 4 bits frente a 8 bits: el archivo Q4_K_M es 8 items mas debil que el de 8 bits en apertura de pantallas (148 frente a 156 de 166), por encima de la tolerancia de 2 puntos fijada. Solo se publica el archivo de 4 bits. El segundo conjunto de retencion (eval-v6.2) se puntuo una sola vez y solo con recuentos: pasos 27 de 32, cadenas 5 de 12; el resto de cifras de ese conjunto no esta disponible en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB de pesos en Q4_K_M, mas la memoria de contexto para 8.192 tokens; el consumo total real no esta disponible en la informacion proporcionada.
- GPU recomendadas: no especificadas por el autor. El modelo se construyo y midio en una GPU alquilada mediante el runner de QVAC sobre llama.cpp; no se detalla el modelo de GPU.
- Cabe en GPU consumer: por tamano de archivo (1,31 GB) es compatible con GPUs consumer de 8 GB o mas, pero no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: llama.cpp (via `@qvac/llm-llamacpp` 0.64.1 bajo Bare 1.35.0, la configuracion usada en la evaluacion); al ser GGUF, es compatible con el ecosistema llama.cpp en general. No se documenta soporte de vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: medidos solo en GPU y no publicados como cifras; el autor indica explicitamente que no se han medido en telefono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| maya-twin-2b (a9c) | 1.942.653.248 | 8.192 | Apache-2.0 | GGUF Q4_K_M | Afinado para tool calling de un asistente concreto; unico archivo de 4 bits |
| Qwen3.5-2B (modelo base) | no disponible | no disponible | Apache-2.0 | safetensors y otros | Modelo generalista del que deriva; sin el LoRA de dominio |
| a8 (modelo en telefonos) | no disponible | no disponible | no disponible | no disponible | Referencia interna de la fundacion; superado en pasos completos (920 frente a 1115) y en seguridad |

No se dispone de datos publicados de benchmarks estandar (MMLU, HumanEval, GSM8K) para maya-twin-2b ni para sus comparadores en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No alcanza dos de los objetivos fijados: `maya_open` (cota inferior 0,835 frente a 0,85) y `web_read` con direccion exacta (cota inferior 0,836 frente a 0,85). En el primer caso, 11 de los 18 fallos consisten en responder con palabras y no abrir nada; 4 abren la pantalla equivocada, 2 llaman a la lista de escritorio y 1 devuelve un valor que la aplicacion rechazaria.
- La herramienta `web_read` se ofrece pese a no alcanzar el umbral, por decision deliberada del operador de la fundacion; en modelos anteriores la regla era retirar una herramienta que no cumplia.
- La cuantizacion a 4 bits degrada el rendimiento: 8 items menos que 8 bits en apertura de pantallas, por encima de la tolerancia de 2 puntos. Solo se publica el archivo de 4 bits, el que correria en un telefono.
- El modelo nunca se ha ejecutado en un telefono y no forma parte aun de la aplicacion Maya; las cifras de velocidad se midieron solo en GPU.
- El conjunto de evaluacion eval-v7 no es intacto: se uso para comparar modelos anteriores y parte de los datos de a9c se escribio para corregir un fallo de a9b sobre ese mismo conjunto, por lo que las cifras de seguridad no constituyen una prueba completamente limpia.
- Idioma limitado al ingles; no se documenta soporte multilingue.
- Datos de entrenamiento sinteticos y no publicados, lo que dificulta la reproducibilidad y el analisis de sesgos; no se documentan sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion no cuantificado fuera de los conjuntos de evaluacion propios; el modelo esta afinado para un formato de prompt especifico ("layout b") y su comportamiento fuera de ese formato no esta caracterizado.
- Licencia Apache-2.0, que permite uso comercial, pero el modelo base Qwen3.5-2B impone sus propias condiciones (Apache-2.0 segun la model card); conviene verificar la licencia del modelo base en su repositorio.
- Toda accion propuesta se presenta como tarjeta sujeta a aprobacion del usuario y los movimientos de dinero requieren huella; cualquier integracion en produccion deberia mantener ese patron de confirmacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MayaFdn/maya-twin-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
