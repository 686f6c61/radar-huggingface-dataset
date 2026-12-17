# fytyttrty443w/jarvis-1.5b-q4_k_m

## Resumen

Jarvis 1.5B es un modelo de lenguaje cuantizado en formato GGUF, derivado de Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el usuario fytyttrty443w (Hammad, un desarrollador de 19 anos de Mumbai). El modelo no es un asistente conversacional generico: esta especializado en actuar como "cerebro de comandos" para un agente de IA local con un catalogo de hasta 1.000 herramientas, devolviendo llamadas a funciones en JSON limpio a partir de comandos en ingles, Hinglish o transcripciones de voz imperfectas.

La propuesta es relevante porque apunta a un nicho concreto: ejecucion completamente offline en hardware de gama baja (el autor menciona un portatil con Intel i7 de cuarta generacion y una GPU Nvidia 720M de 2 GB), donde los modelos grandes no caben ni funcionan. La cuantizacion Q4_K_M reduce el peso a aproximadamente 1 GB de repositorio, lo que permite inferencia local en CPU o GPU muy limitada.

El modelo se apoya en la arquitectura Qwen2 (transformer denso de 1.543.714.304 parametros) y hereda las capacidades base del instruct de Qwen2.5, pero el entrenamiento adicional se orienta a la seleccion de herramientas, el rellenado de argumentos estructurados y la deteccion de ambiguedad en comandos de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponibles (la model card menciona ingles y Hinglish en script romano) |
| Licencia | No disponible |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Tamano del repositorio | 1.0 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen2.5-1.5B-Instruct, un transformer denso de 1,5 mil millones de parametros, cuantizado posteriormente a Q4_K_M en formato GGUF. No se dispone de informacion detallada sobre la arquitectura interna modificada, la longitud de contexto nativa ni los hiperparametros de cuantizacion mas alla del tipo declarado.

Segun la model card, el conjunto de entrenamiento ampliado "Jarvis v2" contiene 27.388 filas: 24.157 filas planas de llamadas a herramienta sobre un catalogo de 1.000 herramientas (700 acciones y 300 plugins, repartidas en 14 familias), 1.128 filas de enrutamiento para seleccion de familia y subfamilia, y 2.103 filas adicionales cuyo detalle queda truncado en la informacion disponible. El entrenamiento cubre comandos en ingles, Hinglish en script romano, comandos cortos e informales, recuperacion de intencion tras errores de transcripcion tipo Whisper, rellenado de argumentos estructurados (accion, fecha, importe, cliente, plataforma, archivo, contacto, tema), dos intenciones en un mismo comando (un objeto JSON por linea), peticiones de aclaracion ante ambiguedad y respuestas conversacionales breves cuando no procede invocar herramienta. No se especifica si se emplearon tecnicas de RLHF, DPO u otras.

## Capacidades

- Generacion de llamadas a herramienta en JSON limpio, sin texto adicional, con campos `name` y `arguments`.
- Comprension de comandos en ingles estandar y en Hinglish en script romano (por ejemplo, "jarvis phone lock kar do").
- Interpretacion de comandos cortos, informales o mal formados.
- Recuperacion de intencion ante errores de transcripcion de voz, incluidos wake words deformados y homofonos incorrectos.
- Seleccion de herramienta dentro de un registro grande (hasta 1.000 herramientas en 14 familias).
- Rellenado de argumentos estructurados: accion, fecha, importe, cliente, plataforma, archivo, contacto y tema.
- Manejo de dos intenciones en un solo comando devolviendo un objeto JSON por linea.
- Solicitud de aclaracion cuando el comando es genuinamente ambiguo, especialmente en acciones de riesgo.
- Respuesta conversacional breve en texto plano cuando no debe ejecutarse ninguna herramienta.
- Actuacion como primer paso local de un agente, con un modelo en la nube como respaldo opcional.
- Soporte de tool calling y function calling (etiqueta declarada en el repositorio).
- Capacidades multilingues limitadas a lo declarado (ingles y Hinglish); no se documentan otros idiomas.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Automatizacion de escritorio por voz o texto: el modelo recibe "abre mi hoja de Excel y anade el gasto de hoy" y devuelve la llamada JSON correspondiente; el runtime del agente ejecuta la accion sobre el sistema de archivos o la aplicacion. Es adecuado por su entrenamiento especifico en rellenado de argumentos y su huella de 1 GB.
- Control remoto de telefono y notificaciones: comandos como "bloquea el movil" o "lee mis notificaciones" se traducen a llamadas de la familia "phone and remote", con argumentos estructurados de accion y dispositivo.
- Gestion de correo y bandeja de entrada: el modelo clasifica y enruta comandos de mensajes, colas de llamadas, resumenes y seguimientos hacia las herramientas de la familia "chat, calls and inbox", devolviendo la accion y los parametros necesarios.
- Gestion de archivos y documentos: busqueda, renombrado, fusion, conversion, OCR y copias de seguridad se invocan mediante comandos en lenguaje natural; el modelo elige la herramienta correcta dentro de la familia "files and documents" y rellena rutas y opciones.
- Planificacion de agenda y recordatorios: comandos como "recuerdame la reunion del jueves a las 10" se convierten en llamadas con fecha, hora y titulo estructurados, aprovechando el entrenamiento en argumentos de tipo fecha y tema.
- Gestion financiera personal y de negocio: registro de gastos, presupuestos, facturas, GST, nominas y seguimiento de clientes se traducen a llamadas de las familias "personal money" y "business core" con importes, clientes y fechas como argumentos.
- Asistente de estudio y contenido: creacion de tarjetas, cuestionarios, notas y guiones se enruta a las familias "study and skills" y "content and channels", con argumentos de asignatura, tema o plataforma.
- Agente multi-paso con respaldo en la nube: el modelo actua como primer nivel local para decidir si un comando requiere herramienta o escalar a un modelo mayor, reduciendo coste y dependencia de red en entornos con conectividad intermitente.
- Entornos sin conexion y hardware antiguo: despliegue en portatiles con CPU Intel de cuarta generacion y GPU de 2 GB, donde el modelo cabe en memoria y ejecuta inferencia local sin API externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en cuantizacion Q4_K_M (tamano del repositorio de 1.0 GB), con margen adicional para la cache KV segun la longitud de contexto, que no se especifica.
- GPU recomendadas: no se documentan GPU de gama alta; el autor declara como objetivo hardware de gama baja, en concreto un portatil con Intel i7 de cuarta generacion y Nvidia 720M de 2 GB.
- Cabe en GPU de consumo: si, en tarjetas con al menos 2 GB de VRAM en Q4_K_M; tambien es viable en CPU por su tamano reducido.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; el repositorio declara compatibilidad con endpoints. No se documenta soporte especifico de vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jarvis 1.5B Q4_K_M | 1,5B | No disponible | Tool calling para agente local, ingles y Hinglish | No disponible | GGUF en Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | No disponible en la informacion | Instruct generalista | No disponible en la informacion | Hugging Face |
| Otros modelos de 1-2B para tool calling | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base declarado (Qwen2.5-1.5B-Instruct), del que Jarvis hereda arquitectura y parametros, y a la categoria generica de modelos pequenos para llamadas a herramienta. No se dispone de datos de rendimiento comparado ni de otros modelos concretos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es solo un "cerebro": no ejecuta acciones por si mismo. Sin un runtime de agente que interprete el JSON y ejecute las herramientas, solo devuelve texto, mayoritariamente JSON.
- La licencia no esta declarada en el repositorio, por lo que el uso comercial queda sin cobertura explicita y requiere verificacion con el autor o con la licencia del modelo base.
- No se documenta la longitud de contexto soportada, lo que impide planificar conversaciones multi-turno largas con garantias.
- Los idiomas soportados no estan declarados formalmente; la model card solo menciona ingles y Hinglish, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- El modelo puede pedir aclaraciones ante comandos ambiguos, lo que introduce latencia adicional en flujos automatizados que esperan una llamada directa.
- Riesgo de alucinacion en la seleccion de herramienta o en el rellenado de argumentos cuando el comando no coincide con el catalogo entrenado; las acciones de riesgo dependen de la validacion del agente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni validacion comunitaria.
- El entrenamiento se basa en un catalogo de 1.000 herramientas propio del proyecto; el comportamiento fuera de ese catalogo no esta documentado.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo base, no cuantificada en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fytyttrty443w/jarvis-1.5b-q4_k_m
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
