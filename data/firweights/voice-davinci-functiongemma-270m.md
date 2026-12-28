# FirWeights/voice-davinci-functiongemma-270m

## Resumen

Voice DaVinci FunctionGemma 270M es un ajuste fino (finetune) de FunctionGemma 270M, el modelo de Google especializado en llamadas a funciones, realizada por el usuario independiente FirWeights. Su objetivo concreto es convertir peticiones en lenguaje natural en comandos de edicion de video para DaVinci Resolve: cortes en la linea de tiempo y borrado de clips con o sin cierre de hueco.

El modelo tiene 268.098.176 parametros (unos 270M) y una arquitectura `gemma3_text` propia de la familia Gemma 3. Se ha entrenado sobre el modelo base de Google con un conjuro de pasos muy reducido (300 pasos de 16 ejemplos, unos 8 minutos en una RTX 4050 Laptop de 6 GB), lo que deja claro que es un ajuste ligero de comportamiento y no un reentrenamiento desde cero. Resulta relevante porque demuestra que un modelo de 270M puede ejecutarse localmente para orquestacion de herramientas de escritorio sin depender de la nube, integrándose con Whisper para la transcripcion y un servidor MCP para ejecutar las ediciones reales.

No es un modelo generalista: solo reconoce dos funciones (`cut_timeline` y `delete_clip`) y depende de un prompt exacto. La model card lo presenta explicitamente como una pieza dentro de una arquitectura mayor (captura de voz, transcripcion, este modelo como enrutador de funciones y un servidor MCP que aplica los cambios en DaVinci Resolve). El autor advierte de que el modelo no edita video por si mismo y que sus resultados son buenos solo con la formulacion de peticiones para la que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (transformer decoder-only, familia Gemma 3) |
| Parametros totales | 268.098.176 (unos 270M) |
| Parametros activos | No aplica, no es MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (disponible en el repo); cuantizaciones concretas no detalladas |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma Terms of Use (gemma), con Prohibited Use Policy de Google |
| Formato de pesos | safetensors y GGUF |
| Pipeline | text-generation |
| Libreria | transformers |
| Modelo base | google/functiongemma-270m-it |
| Tamano del repo | 0,9 GB |
| Descargas / likes | 0 descargas, 0 likes (a la fecha de los metadatos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de FunctionGemma 270M, es decir, un transformer decoder-only de la familia `gemma3_text` con 268 millones de parametros. El ajuste se hizo en un portatil con una RTX 4050 Laptop (6 GB de VRAM) durante aproximadamente 8 minutos, con 300 pasos de 16 ejemplos y con los embeddings de palabras congelados (no se modificaron). El dataset consistio en peticiones sinteticas generadas por script y no se emplearon grabaciones ni datos personales.

No se documenta el uso de RLHF, DPO ni un entrenamiento de instrucciones adicional; el autor describe el proceso simplemente como un entrenamiento supervisado adicional sobre el modelo base. Las funciones que aprende son `cut_timeline{seconds, video_track}` y `delete_clip{seconds, video_track, close_gap}`. El modelo no documenta innovaciones tecnicas propias (no se mencionan decodificacion especulativa, atencion lineal ni mechanisms equivalentes).

## Capacidades

- Generacion de texto orientada exclusivamente a llamadas a funciones (function calling) para edicion de video.
- Emision de las funciones `cut_timeline` y `delete_clip` con parametros de segundos, pista de video (`video_track`) y cierre de hueco (`close_gap`).
- Gestiona peticiones con varias ediciones en una sola frase ("cut at 5 and 12 seconds" genera dos llamadas a `cut_timeline`).
- Rechazo de peticiones sin edicion: ante "what's the weather" no emite edicion.
- Modo de razonamiento/etiquetas think: no documentado en la model card.
- Soporte de tool calling / function calling: si, es su proposito central, aunque limitado a las dos funciones entrenadas.
- Soporte de agentes y razonamiento multi-paso: limitado; la aplicacion del autor anade los controles externos.
- Multilingue: no, solo ingles.
- Vision, audio, codigo generalista o matematicas: no documentado; de hecho se indica que el modelo "no sabe hacer sumas".

## Casos de uso

- Edicion de video por voz en DaVinci Resolve: se combina Whisper para transcribir la voz, este modelo para traducir la peticion a llamadas de funcion y un servidor MCP que aplica las ediciones en la linea de tiempo. Es el uso para el que se diseno el modelo.
- Flujos de edicion repetitivos y presets: el modelo permite encadenar varios cortes en una sola instruccion ("cut at 5 and 12 seconds"), lo que agiliza montajes con patrones de corte frecuentes como podcasts o clips de demostracion.
- Operacion local sin nube: al ser un modelo de 270M que cabe en una GPU de 6 GB y dispone de GGUF para Ollama, se puede ejecutar en un equipo de escritorio o portatil, evitando enviar audio o guiones a servicios externos.
- Prototipado de asistentes de escritorio con MCP: sirve como ejemplo de arquitectura voz-transcripcion-funcion-MCP para validar un flujo de agente con funciones acotadas antes de escalar a un modelo mayor.
- Borrado de clips con control de hueco: la funcion `delete_clip` con `close_gap:false` permite instrucciones del tipo "delete the clip at 8 seconds but leave the gap", util en limpieza de timelines donde no se desea recalcular posiciones.
- Automatizacion de montajes por lotes: integrado en un script que lea una lista de instrucciones, este modelo puede generar las llamadas a funcion que luego aplica un servidor MCP, si se asume la necesidad de revisar manualmente los resultados por sus errores conocidos.
- Pruebas de evaluacion de function calling en modelos pequenos: sirve para estudiar el comportamiento de FunctionGemma 270M en tareas de enrutamiento de herramienta con pocos datos de entrenamiento.

## Benchmarks y rendimiento

La model card ofrece una evaluacion propia sobre 205 peticiones escritas (100 usadas durante el desarrollo y 105 redactadas antes del entrenamiento). "Right" significa que todas las ediciones coinciden; el script de entrenamiento produjo 7 de las 205 de forma literal.

| Configuracion | Aciertos | Ediciones erroneas | No hizo nada cuando debia |
|---|---|---|---|
| Modelo solo | 196 de 205 | 6 | 3 |
| Con los controles de seguridad de la app del autor | 196 de 205 | 4 | 5 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte de que tanto las peticiones de entrenamiento como las pruebas se crearon para este proyecto, por lo que cabe esperar puntuaciones menores con formulaciones de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 268M de parametros; el repo ocupa 0,9 GB en total, y una cuantizacion GGUF reducida deberia permitir ejecucion en pocos GB de memoria. El autor indica que el entrenamiento completo cupo en una GPU de 6 GB, por lo que la inferencia es viable en hardware modesta.
- GPU recomendadas: el propio autor uso una RTX 4050 Laptop con 6 GB para entrenar. En inferencia funciona en cualquier GPU consumer con 4-6 GB o mas (RTX 3060, 4060, 4090, etc.); tambien es apta A100 o H100 para despliegue en servidor, aunque estan sobredimensionadas para 270M.
- Cabe en GPU consumer: si, el propio entrenamiento se realizo en una portatil de 6 GB.
- Opciones de despliegue: Ollama (repositorio incluye `Modelfile`), transformers, llama.cpp через GGUF, text-generation-inference (el repo figura como endpoints compatibles). Tambien es compatible con APIs de inferencia tipo Hugging Face Endpoints.
- Latencia y throughput estimados: no disponibles; no se publican cifras. Por el tamano (270M) se espera una generacion muy rapida en GPU consumer, pero es una estimacion no confirmada por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FirWeights/voice-davinci-functiongemma-270m | 268.098.176 | No disponible | Function calling para edicion en DaVinci Resolve (2 funciones) | Gemma Terms of Use | Hugging Face, GGUF/Ollama, safetensors |
| google/functiongemma-270m-it (modelo base) | 268.098.176 (mismo base) | No disponible | Function calling generalista de Google | Gemma Terms of Use | Hugging Face |
| Gemma 3 270M (familia base) | ~268M | No disponible | Modelo de texto generalista de la familia Gemma 3 | Gemma Terms of Use | Hugging Face |

No se dispone de datos de contexto ni de benchmarks en la informacion proporcionada para comparar el rendimiento frente a esos modelos. La diferencia principal de voice-davinci-functiongemma-270m frente al base FunctionGemma es la especializacion en dos funciones concretas de DaVinci Resolve; frente a Gemma 3 270M, la especializacion en function calling para edicion de video.

## Limitaciones y advertencias

- Modelo muy especializado: solo conoce dos funciones (`cut_timeline` y `delete_clip`) y no sirve como modelo generalista de texto o razonamiento.
- Depende de un prompt exacto (`prompt.txt`); fuera de ese formato los resultados pueden degradarse de forma notable.
- Solo soporta ingles; el castellano no esta entre sus idiomas declarados.
- Riesgos de alucinacion ya observados: "should I cut at 6 seconds or 7" hace ambos cortes; "cut one second after 9 seconds" corta en 18 (no sabe sumar); "cut every 5 seconds up to 20 seconds" se detiene antes de tiempo; "delete the clip at 17 seconds, no ripple" puede cerrar el hueco; expresiones como "ripple delete", "lift the clip" o "get that clip off the timeline" pueden no producir accion.
- El autor recomienda revisar la salida antes de modificar cualquier material importante y que su aplicacion rechace ediciones repetidas, peticiones sin tiempo, "undo" y mas de 10 ediciones a la vez.
- Las pruebas se hicieron con peticiones generadas para el propio proyecto; no hay evaluacion independiente y el número de descargas y likes es 0 en los metadatos.
- Licencia Gemma: sujeta a Gemma Terms of Use y Prohibited Use Policy de Google; hay que revisar las restricciones de uso comercial y de redistribucion antes de integrarlo en producto.
- No esta respaldado ni fabricado por Google ni por Blackmagic Design.
- La model card no documenta la longitud de contexto, los tipos concretos de cuantizacion ni el uso de tecnicas como RLHF o DPO.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FirWeights/voice-davinci-functiongemma-270m
- Modelo base FunctionGemma 270M: https://huggingface.co/google/functiongemma-270m-it
- Terminos de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Otros enlaces (papers, blogs, repositorios, demos): no disponibles en la informacion proporcionada.
