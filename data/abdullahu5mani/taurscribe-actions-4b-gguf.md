# Abdullahu5mani/Taurscribe-Actions-4B-GGUF

## Resumen

Taurscribe Actions 4B (GGUF) es un ajuste fino del modelo Qwen/Qwen3.5-4B orientado a una tarea muy concreta: extraer los elementos de accion (action items) pendientes de una transcripcion de reunion. Para cada elemento devuelve la tarea, el responsable, la fecha limite, el grado de compromiso (committed, requested o tentative), los turnos de los que proviene y una cita textual como evidencia. Lo desarrolla el autor Abdullahu5mani como componente del proyecto Taurscribe, una aplicacion local de transcripcion.

El modelo se distribuye unicamente en formato GGUF para llama.cpp y se ejecuta de forma completamente offline, con salida forzada a JSON valido mediante una gramatica GBNF. Con 4.205.751.296 parametros (~4,2 B) y un contexto disenado para fragmentos de hasta unos 5.800 tokens de prompt (la aplicacion divide las reuniones largas), esta pensado para integrarse en un flujo de trabajo local sin dependencia de APIs externas.

Su relevancia radica en que demuestra que un modelo de 4B cuantizado a 4 bits puede resolver una tarea estructurada de extraccion de informacion con precision razonable (F1 de 0,61 en Q4_0 sobre 45 fragmentos reales) en hardware de consumo, a unos 9,7 s por fragmento en un Apple M4 con Metal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-4B, solo texto) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Disenado para fragmentos de hasta ~5.800 tokens de prompt; la app divide reuniones mas largas |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, Q4_0 (publicada), Q3_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de solo texto, y se ajusta mediante LoRA con rango 32 y alpha 64 aplicado a todas las capas lineales, durante 2 epocas, fusionando el mejor checkpoint (paso 800 de 1.576). El archivo publicado es `taurscribe-actions-4b-Q4_0.gguf` (2,5 GB).

Los datos de entrenamiento consisten en unos 12.600 fragmentos de transcripciones de reunion, la mayoria escritos por un LLM. Todas las etiquetas fueron generadas por un LLM siguiendo las instrucciones del prompt fijo y posteriormente verificadas con reglas automaticas. Ninguna reunion del conjunto de test se utilizo en el entrenamiento. El modelo se entreno con un prompt fijo y una plantilla JSON concreta, y se recomienda su uso tal cual, con decodificacion greedy (temperatura 0) y gramatica GBNF (`actions.gbnf`) para garantizar JSON valido. El prompt incluye etiquetas think.

Una particularidad tecnica del export: Qwen3.5 declara una capa de prediccion multi-token cuyos pesos no estan en el archivo. La cabecera del GGUF se ha corregido para declarar 32 capas y ninguna capa MTP, de modo que los pesos son identicos pero el archivo carga tanto en versiones antiguas de llama.cpp (probado con `llama-cpp-2` 0.1.157) como en las actuales.

## Capacidades

- Extraccion de action items a partir de transcripciones de reunion con formato `[T{id} {start}ms] {speaker}: {text}`.
- Salida estructurada en JSON con los campos `task`, `owner`, `deadline`, `kind` (committed, requested, tentative), `source_ids` y `evidence_quote`.
- Clasificacion del grado de compromiso de cada tarea (comprometida, solicitada o tentativa).
- Omision deliberada del trabajo ya finalizado ("I already finished the slides" no se incluye como accion).
- Deteccion de fragmentos sin action items: los 11 fragmentos vacios del test se mantuvieron vacios (11/11).
- Comportamiento configurable mediante una linea opcional de settings en el prompt: sugerencias al grupo sin responsable, eventos propios del usuario y planes tentativos ("maybe").
- Generacion de texto conversacional (pipeline text-generation, tag conversational), pero optimizado para la tarea de extraccion.
- No dispone de capacidades de vision, audio ni tool calling documentadas.

## Casos de uso

- Actas automaticas de reunion: el modelo recibe la transcripcion (o un fragmento de hasta ~5.800 tokens) y devuelve directamente la lista de tareas pendientes con responsable y fecha limite, lista para volcar en un gestor de tareas o en un correo de seguimiento.
- Integracion en aplicaciones locales de transcripcion como Taurscribe: al ejecutarse en llama.cpp con gramatica JSON, la salida siempre es JSON valido y no requiere post-procesado ni conexion a internet, lo que permite procesar reuniones confidenciales en el propio equipo.
- Seguimiento de proyectos en equipos pequenos: el campo `kind` (committed/requested/tentative) permite separar compromisos firmes de peticiones o planes sin confirmar, util para priorizar el seguimiento semanal.
- Generacion de borradores de correo de seguimiento: cada `evidence_quote` y `source_ids` sirve para citar la conversacion original y justificar la tarea ante el equipo.
- Automatizacion de pipelines de reuniones grabadas: el modelo procesa fragmentos de forma secuencial y la aplicacion anfitriona concatena los resultados, habilitando el analisis de reuniones largas por trozos.
- Auditoria de compromisos en entornos regulados: al ser offline, con licencia Apache 2.0 y sin llamadas a API, encaja en organizaciones que no pueden enviar transcripciones a servicios en la nube.
- Prototipado rapido de extraccion de informacion: el prompt fijo y la gramatica GBNF sirven como plantilla para adaptar el enfoque a otros dominios de extraccion estructurada con modelos de ~4B.

## Benchmarks y rendimiento

Evaluacion sobre 45 fragmentos reales de reunion nunca usados en entrenamiento, 11 de ellos sin action items. Un elemento cuenta como encontrado si coincide con un elemento de referencia; las formulaciones nuevas se juzgaron a mano y las no juzgadas cuentan como fallos.

| Modelo | Precision | Recall | F1 | Owner correcto | Fragmentos vacios mantenidos vacios |
|---|---:|---:|---:|---:|---:|
| Este modelo, Q4_0 | 0,82 | 0,48 | 0,61 | 0,84 | 11/11 |
| Este modelo, Q4_K_M | 0,79 | 0,51 | 0,62 | 0,83 | 11/11 |
| Claude Sonnet 5.5 (API) | 0,89 | 0,56 | 0,69 | 0,81 | 9/11 |
| Claude Opus 5.5 (API) | 0,86 | 0,91 | 0,88 | 0,78 | 9/11 |

Las respuestas de referencia se redactaron con Claude y luego se corrigieron, por lo que las puntuaciones de Claude estan favorecidas. Las reuniones de test son privadas y no se publican.

Rendimiento por cuantizacion (mismos 45 fragmentos y mismo motor):

| Cuantizacion | Tamano | F1 | Tiempo medio por fragmento |
|---|---:|---:|---:|
| Q8_0 | 4,5 GB | 0,58 | 11,5 s |
| Q6_K | 3,5 GB | 0,62 | 12,0 s |
| Q4_K_M | 2,7 GB | 0,62 | 10,9 s |
| Q4_0 | 2,5 GB | 0,61 | 9,7 s |
| Q3_K_M | 2,3 GB | 0,51 | 9,4 s |

Q4_0 es la cuantizacion mas rapida sin perdida medible y la publicada; por debajo de 4 bits el modelo empieza a perder elementos. Tiempo tipico por fragmento: unos 7 s, con media de 9,7 s en un Apple M4 Mac mini con Metal.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_0 ocupa 2,5 GB en disco; con la cache KV para ~5.800 tokens de prompt y hasta 1.800 tokens de salida, la inferencia cabe comodamente en GPUs de 6-8 GB.
- GPU recomendadas: cualquier GPU con 6 GB o mas; en el fabricante se ha medido con Apple M4 (Metal) a ~9,7 s por fragmento. GPUs de datacenter (A100, H100) no son necesarias para esta carga.
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB (por ejemplo RTX 3060, RTX 4060, RTX 4070) y en Apple Silicon con Metal.
- Opciones de despliegue: llama.cpp (`llama-cli` con `--grammar-file actions.gbnf`), y por extension cualquier runtime compatible con GGUF; el autor cita `llama-cpp-2` 0.1.157 como version probada.
- Latencia y throughput: ~7 s tipico y 9,7 s de media por fragmento en Apple M4 Mac mini con Metal (Q4_0); Q8_0 sube a 11,5 s y Q4_K_M a 10,9 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (misma eval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Taurscribe Actions 4B Q4_0 | ~4,2 B | ~5.800 tokens de prompt | 0,61 | Apache 2.0 | GGUF en Hugging Face |
| Taurscribe Actions 4B Q4_K_M | ~4,2 B | ~5.800 tokens de prompt | 0,62 | Apache 2.0 | GGUF en Hugging Face |
| Claude Sonnet 5.5 (API) | no disponible | no disponible | 0,69 | propietaria | API |
| Claude Opus 5.5 (API) | no disponible | no disponible | 0,88 | propietaria | API |

No se dispone de comparativas con otros modelos open source de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Pierde aproximadamente la mitad de los action items (recall 0,48 en Q4_0). Esta ajustado para ser preciso: unos 4 de cada 5 elementos devueltos son reales, pero no encuentra todos. Debe tratarse su lista como punto de partida, no como resultado definitivo.
- Solo ingles y probado en reuniones de negocio y de proyecto.
- Procesa un fragmento cada vez: una tarea planteada al principio de una reunion larga y aceptada mucho despues puede perderse.
- Los responsables solo se rellenan cuando la transcripcion los deja claros; en caso contrario `owner` es `null`.
- Requiere el prompt fijo, la plantilla JSON y la gramatica GBNF del repositorio Taurscribe; usarlo con otro prompt degrada la calidad y puede romper el formato.
- Por debajo de 4 bits de cuantizacion (Q3_K_M) el F1 cae a 0,51.
- Los datos de entrenamiento son en su mayoria sinteticos (generados por LLM) y las etiquetas tambien, lo que puede introducir sesgos del modelo etiquetador.
- La evaluacion usa reuniones de test privadas no publicadas, por lo que los resultados no son reproducibles externamente.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, igual que el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abdullahu5mani/Taurscribe-Actions-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio Taurscribe: https://github.com/Abdullahu5mani/Taurscribe
- Prompt de extraccion: `src-tauri/prompts/meeting-actions.txt` (repositorio Taurscribe)
- Codigo de extraccion: `src-tauri/src/action_extraction.rs` (repositorio Taurscribe)
- Gramatica GBNF: `actions.gbnf` (incluida en el repositorio del modelo)
