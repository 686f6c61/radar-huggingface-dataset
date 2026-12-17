# 41vi4p/karma-driver

## Resumen

Karma driver es un ajuste fino (fine-tune) de Google FunctionGemma 270M, un modelo pequeno de 270 millones de parametros disenado para function calling. Lo desarrolla el usuario 41vi4p como componente del asistente on-device Karma, y su unica tarea es decidir, a partir de una peticion del usuario, cual de las 42 herramientas del telefono debe invocarse (poner una alarma, buscar un archivo, llamar a alguien) o si no debe invocarse ninguna.

El modelo se ejecuta integramente en el dispositivo mediante LiteRT-LM, sin enviar datos a la nube, y solo propone la llamada: el codigo de la aplicacion Karma la valida y decide si se ejecuta. No genera el texto que lee el usuario final. Su relevancia radica en que un modelo de 270M cuantizado a 8 bits demuestra ser competitivo frente a alternativas mucho mayores (Gemma 4 E2B) en la tarea acotada de seleccion de herramientas, con una latencia de 1,2 a 1,8 segundos por paso en un movil de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de FunctionGemma 270M) |
| Parametros totales | 270 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1536 tokens (cache_length de exportacion); prefill en bloques de 32, 128 y 512 |
| Tipos de cuantizacion | 8-bit (pesos) en el artefacto LiteRT-LM publicado |
| Idiomas soportados | ingles y hinglish (hindi-ingles) |
| Licencia | Gemma Terms of Use (Model Derivative) |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

## Arquitectura y entrenamiento

El modelo parte de google/functiongemma-270m-it, un transformer decoder-only de 270M parametros especializado en function calling. Sobre esa base se realizo un ajuste fino supervisado con peticiones generadas en ingles y hinglish etiquetadas por construccion: 32.000 ejemplos en tres de las ejecuciones y 44.000 en dos de ellas, estas ultimas con mas variantes conversacionales y de hinglish. No se emplearon datos reales de usuarios. Los pesos publicados son la media simple de cinco ejecuciones de entrenamiento con semillas distintas.

El prompt sigue el formato de FunctionGemma: un turno de desarrollador con la frase "You are a model that can do function calling with the following functions" seguido de las 42 declaraciones de herramientas de Karma, y un turno de usuario con la peticion. La salida es una llamada de FunctionGemma, `ask_person`, `find_tools` o la palabra `no_call`. La conversion a LiteRT-LM se hizo con `litert-torch export_hf --litert_lm_model_type_override=function_gemma --cache_length=1536 --prefill_lengths=32,128,512`, y se recomienda decodificacion greedy (top-k 1).

## Capacidades

- Seleccion de herramientas: elige entre 42 declaraciones de herramientas del telefono o decide no llamar a ninguna.
- Function calling en formato FunctionGemma, con salida estructurada de la llamada propuesta.
- Senal explicita de no invocacion (`no_call`) para peticiones que no requieren herramienta.
- Capacidad de derivar a otra herramienta o a una persona (`find_tools`, `ask_person`).
- Soporte bilingue ingles y hinglish.
- Ejecucion on-device sin salida de datos del dispositivo.
- No genera texto de respuesta al usuario: solo propone la llamada, que el codigo de la aplicacion valida.
- No dispone de modo de razonamiento extendido, vision, audio ni agentes multi-paso autonomos.

## Casos de uso

- Asistente de voz on-device en Android: el modelo recibe la transcripcion de la peticion y devuelve la herramienta adecuada (alarma, llamada, busqueda de archivo) en 1,2 a 1,8 segundos, sin conexion a red, lo que permite asistencia funcional en modo avion o con datos sensibles.
- Enrutado de intenciones en aplicaciones moviles: integrado en el pipeline de la app, filtra peticiones que no requieren accion (`no_call`) antes de invocar cualquier API del sistema, reduciendo llamadas erroneas.
- Automatizacion de tareas del telefono con confirmacion: la app valida la llamada propuesta antes de ejecutarla, de modo que el modelo actua como primer filtro y el codigo de la aplicacion como control de seguridad.
- Desambiguacion entre herramientas cercanas: cuando una peticion puede corresponder a varias herramientas (por ejemplo, buscar un archivo frente a buscar una aplicacion), el modelo elige la declaracion mas probable segun el prompt de desarrollador.
- Asistentes para mercados hindi-ingles: el entrenamiento en hinglish permite atender peticiones mezclando ambos idiomas sin traduccion intermedia.
- Prototipado rapido de agentes moviles: al ser un modelo de 270M en 8 bits, cabe en moviles de gama media y permite iterar sobre el conjunto de herramientas sin coste de inferencia en la nube.
- Filtro previo en pipelines de function calling mas grandes: puede actuar como clasificador de primera etapa que decide si merece la pena invocar un modelo mayor o una herramienta concreta.

## Benchmarks y rendimiento

Mediciones realizadas dentro de la aplicacion Karma en un Moto G86 Power, un paso por peticion, sobre 1.000 peticiones escritas a mano y excluidas del entrenamiento (con la reparacion de palabras mal copiadas que aplica la app):

| Conjunto de evaluacion | Karma driver | Gemma 4 E2B (sola) |
|---|---|---|
| 1.000 peticiones retenidas | 934 correctas, 16 llamadas cuando no se queria ninguna | no disponible |
| 720 peticiones antiguas | 683 correctas, 4 llamadas no deseadas | 558 correctas, 54 llamadas no deseadas |
| 140 peticiones conversacionales nuevas | 124 correctas, 8 llamadas no deseadas | 107 correctas, 15 llamadas no deseadas |

Latencia medida: 1,2 a 1,8 segundos por paso en el Moto G86 Power. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el artefacto LiteRT-LM ocupa 0,9 GB en el repositorio y se distribuye con pesos de 8 bits; la huella en memoria del dispositivo es del orden de cientos de megabytes, apta para moviles de gama media.
- GPU recomendadas: no aplica para servidor; el objetivo es ejecucion en CPU/NPU de moviles Android mediante LiteRT-LM. En escritorio puede ejecutarse en CPU sin GPU dedicada.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (RTX 3060 o superior) si se convierte a otro runtime, aunque el formato publicado es LiteRT-LM.
- Opciones de despliegue: LiteRT-LM (runtime oficial del artefacto), con integracion en Android; no se publican conversiones a GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput: 1,2 a 1,8 segundos por paso en un Moto G86 Power; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Karma driver | 270M (base) | 1536 tokens | Seleccion de herramientas de Karma | Gemma Terms of Use | LiteRT-LM, Hugging Face |
| google/functiongemma-270m-it | 270M | no disponible | Function calling generico | Gemma Terms of Use | Hugging Face |
| Gemma 4 E2B | no disponible | no disponible | Asistente generalista | Gemma Terms of Use | no disponible en la informacion |

Frente a Gemma 4 E2B, Karma driver obtiene 683 frente a 558 aciertos en las 720 peticiones antiguas y 124 frente a 107 en las 140 conversacionales, con menos llamadas no deseadas (4 frente a 54 y 8 frente a 15). La comparativa con FunctionGemma 270M original no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo conoce las 42 herramientas de Karma: ante otras listas de funciones rechaza o produce salidas corruptas.
- Copia de forma aproximada palabras desconocidas; la aplicacion Karma repara esos errores a partir de la frase original del usuario.
- Las peticiones de evaluacion fueron escritas por el mismo autor que las plantillas de entrenamiento, lo que puede inflar los resultados.
- En un conjunto de peticiones conversacionales realiza dos llamadas cuando no se queria ninguna, mientras que Gemma 4 E2B realiza una.
- Riesgo de alucinacion en la eleccion de herramienta: el modelo solo propone la llamada y el codigo de la aplicacion debe validarla antes de ejecutarla.
- Licencia Gemma Terms of Use con Prohibited Use Policy: el uso comercial esta sujeto a dichos terminos y el modelo es un Model Derivative.
- Ventana de contexto limitada a 1536 tokens, suficiente para 42 declaraciones de herramientas pero no para listas mucho mayores.
- Soporte limitado a ingles y hinglish; no se declaran otros idiomas.
- El artefacto publicado es exclusivamente LiteRT-LM; no hay pesos en safetensors ni GGUF para otros runtimes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/41vi4p/karma-driver
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Terminos de uso de Gemma: https://gemma.ai/resources/terms
