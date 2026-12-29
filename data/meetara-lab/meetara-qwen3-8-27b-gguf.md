# meetara-lab/meetara-qwen3.8-27b-gguf

## Resumen

meeTARA Qwen3.8-27B (GGUF, Q4_K_M) es una cuantizacion en formato GGUF del modelo base Qwen/Qwen3.8-27B, publicada por meetara-lab. El paquete esta disenado para ejecutarse en local con llama.cpp, Ollama y llama-cpp-python, y se presenta como el motor de un asistente conversacional con enfasis en inteligencia emocional y respuestas estructuradas.

El modelo conserva los 27.320.697.856 parametros del checkpoint original de Qwen y se distribuye en un unico archivo GGUF de 15,66 GiB cuantizado en Q4_K_M, una cuantizacion de 4 bits que busca un equilibrio entre calidad y consumo de memoria. La licencia declarada es Apache 2.0, heredada del modelo base.

Su rasgo diferencial es una plantilla de chat embebida en el propio GGUF que incorpora lo que el autor denomina un sistema de deteccion en 20 capas (deteccion de dominio, emocion, intencion, tono, idioma, seguridad y calibracion de persona), de modo que el comportamiento conversacional se aplica sin codigo backend adicional. El repositorio registra 226 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.8 (checkpoint upstream post-entrenado); detalles internos no disponibles |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama-cpp-python usa n_ctx=4096) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en el repositorio) |
| Idiomas soportados | no disponible (la plantilla incluye deteccion de idioma no ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (meetara-qwen3.8-27b-Q4_K_M.gguf, 15,66 GiB) |
| Modelo base | Qwen/Qwen3.8-27B |
| Libreria | llama.cpp |
| Tamano del repositorio | 16,8 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada del checkpoint Qwen/Qwen3.8-27B, identificado en los metadatos como checkpoint post-entrenado de la familia Qwen3.8 con 27,3B parametros. No se documenta en la informacion disponible la arquitectura interna (atencion, capas, cabezas, uso de MoE o atencion lineal), ni el numero de tokens de entrenamiento, la composicion del dataset o si hubo fases de RLHF o DPO. Tampoco se documentan la revision exacta del modelo fuente, los comandos de conversion ni las sumas de verificacion.

La innovacion declarada por el autor no reside en el entrenamiento, sino en la plantilla de chat embebida en el GGUF. Esa plantilla implementa un sistema de 20 capas que analiza la entrada del usuario antes de generar la respuesta: patrones de rechazo para peticiones daninas, desambiguacion de frases multi-palabra, n-gramas (bigramas y trigramas), clusters semanticos, patrones de entidad, senales de intencion, mezcla de emociones, deteccion de tono, tipo de pregunta, control de longitud de respuesta, puntuacion de dominio ponderada con penalizaciones por palabras clave negativas, seleccion por puntuacion, memoria de conversacion multi-turno, avisos de seguridad automaticos para ambitos sanitario, legal y de crisis, saludos y cierres contextuales, estructura de respuesta adaptativa, calibracion de persona (principiante, intermedio, experto), deteccion de idioma y puntuacion de confianza multi-senal.

## Capacidades

- Generacion de texto conversacional multi-turno, con seguimiento de profundidad de conversacion y cambios de dominio entre turnos.
- Clasificacion implicita de dominio e intencion del usuario (aprender, arreglar, decidir, crear, validar) mediante la plantilla embebida.
- Adaptacion de tono y estilo al usuario (casual, formal, tecnico) y calibracion del nivel de expertise de la respuesta.
- Deteccion de emociones coexistentes y ajuste del registro de la respuesta.
- Control de formato segun el tipo de pregunta (si/no, como hacer, comparacion) y ajuste de longitud (concisa, estandar, detallada).
- Deteccion de idioma no ingles y respuesta en el idioma del usuario segun la plantilla.
- Avisos de seguridad automaticos en consultas de salud, legales y situaciones de crisis.
- Patrones de rechazo para peticiones daninas.
- Generacion de codigo: la plantilla incluye desambiguacion de contexto para distinguir codigo Python de otros usos de la palabra "python", aunque no se publican benchmarks de codigo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local offline: el GGUF se ejecuta con Ollama o llama-server sin conexion a servicios externos, y la plantilla embebida gestiona saludos, cierres, tono y estructura de respuesta, lo que reduce el codigo de orquestacion necesario.
- Atencion al cliente con matiz emocional: la deteccion de emociones y la calibracion de tono permiten respuestas adaptadas a usuarios frustrados o con dudas, con avisos automaticos cuando el tema toca salud o legal.
- Chatbot de acompanamiento en salud y bienestar con salvaguardas: la capa 14 anade avisos en consultas sanitarias y la capa 1 filtra peticiones daninas, util para prototipos que no pueden depender de filtros de servidor.
- Despliegue en estaciones de trabajo sin GPU dedicada: con 15,66 GiB en Q4_K_M, el modelo cabe en equipos con 32 GB de RAM y puede ejecutarse total o parcialmente en CPU mediante llama.cpp.
- Prototipado rapido de asistentes con respuestas estructuradas: la plantilla genera entre 2 y 5 secciones cuando la pregunta lo justifica y respuestas directas en preguntas simples, lo que sirve para demos sin capa de post-procesado.
- Integracion en aplicaciones Python mediante llama-cpp-python: el snippet del autor muestra create_chat_completion con la plantilla embebida, adecuado para pipelines de generacion de texto en local.
- Evaluacion de cuantizacion Q4_K_M: util como referencia para medir la perdida de calidad de una cuantizacion de 4 bits frente al checkpoint Qwen3.8-27B original en tareas conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo Q4_K_M ocupa 15,66 GiB; el autor indica explicitamente que el tamano del archivo no equivale al requisito de memoria y que este no ha sido medido. Como referencia practica, el peso del modelo mas la cache KV y el contexto anaden varios GiB adicionales.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del archivo, encajan GPUs de 24 GB o mas (por ejemplo, RTX 3090/4090 o A5000) para descarga completa de capas; con menos VRAM hay que hacer offload parcial a CPU.
- GPU de consumo: no cabe completo en GPUs de 8-12 GB; es viable con offload parcial y contextos reducidos, a costa de latencia.
- Opciones de despliegue: Ollama (`ollama run hf.co/meetara-lab/meetara-qwen3.8-27b-gguf:Q4_K_M`), llama.cpp (`llama-server -hf ... --jinja --port 8080`), llama-cpp-python y cualquier runtime compatible con GGUF. El autor recomienda versiones recientes que soporten la arquitectura y la plantilla de chat embebida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas verificables.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| meetara-qwen3.8-27b-gguf (Q4_K_M) | 27,3B | no disponible | GGUF | Apache 2.0 | Cuantizacion Q4_K_M con plantilla de chat de 20 capas embebida |
| Qwen/Qwen3.8-27B (upstream) | 27,3B | no disponible | no disponible | Apache 2.0 | Checkpoint original sin cuantizar; sin la plantilla de meeTARA |
| Otras cuantizaciones GGUF de Qwen3.8-27B | 27,3B | no disponible | GGUF | Apache 2.0 | No se documentan en la informacion disponible |

## Limitaciones y advertencias

- No se documenta la revision exacta del modelo fuente, los comandos de conversion ni las sumas de verificacion; el propio autor recomienda verificarlos antes de reproducir el build.
- La arquitectura interna, el contexto maximo, los idiomas soportados y los datos de entrenamiento no estan documentados en el repositorio.
- La cuantizacion Q4_K_M introduce perdida de calidad frente al checkpoint original; no se publican mediciones de esa perdida.
- La plantilla de chat embebida depende de que el runtime soporte plantillas Jinja y la arquitectura del modelo; versiones antiguas de Ollama o llama.cpp pueden no procesarla correctamente.
- El comportamiento "de 20 capas" se implementa en la plantilla, no en pesos entrenados; su eficacia depende del prompt resultante y no esta evaluada con benchmarks.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 27B; los avisos automaticos de salud y legal no sustituyen la supervision humana.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El repositorio tiene 226 descargas y 0 likes; no hay evidencia publica de validacion por terceros.
- Licencia Apache 2.0 heredada del modelo base; conviene revisar los terminos del modelo Qwen original antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/meetara-lab/meetara-qwen3.8-27b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
