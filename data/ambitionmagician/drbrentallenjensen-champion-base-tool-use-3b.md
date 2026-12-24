# ambitionmagician/drbrentallenjensen-champion-base-tool-use-3b

## Resumen

Champion Tool Use 3B es un modelo de generacion de texto de 3.075.098.624 parametros (aproximadamente 3B) afinado para invocacion de herramientas (tool calling) por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) y publicado bajo el identificador `ambitionmagician/drbrentallenjensen-champion-base-tool-use-3b`. Deriva del modelo base `HuggingFaceTB/SmolLM3-3B-Base` y se distribuye unicamente como archivo GGUF cuantizado en Q4_K_M de 1,92 GB, pensado para ejecutarse completamente offline en Ollama o en cualquier runtime compatible con llama.cpp.

El problema que resuelve es el de dotar a un modelo pequeno de un protocolo fiable de emision de llamadas a herramientas en JSON dentro de etiquetas `tool_call`, de modo que el codigo anfitrion decida que se ejecuta y el modelo responda despues a partir del resultado devuelto por la herramienta, sin inventar dichos resultados. Es relevante ahora porque permite montar agentes ligeros y desplegables en hardware de consumo, con un formato de prompt fijo y una tasa de JSON valido reportada del 98,125 % en el examen de retencion del autor.

El modelo esta etiquetado solo para ingles (`en`), se publica con licencia Apache-2.0 y con el pipeline `text-generation`. La informacion disponible no detalla la longitud de contexto, los datos exactos de entrenamiento ni resultados de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de SmolLM3-3B-Base); detalles internos no disponibles |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en el repositorio) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`llama.cpp`, compatible con Ollama) |

## Arquitectura y entrenamiento

La arquitectura no se documenta en la informacion proporcionada mas alla de indicar que el modelo parte de `HuggingFaceTB/SmolLM3-3B-Base` y que el artefacto publicado es una cuantizacion GGUF Q4_K_M. No se especifican el numero de capas, dimensiones de atencion, tipo de atencion ni si se aplicaron tecnicas de decodificacion especulativa.

Sobre el entrenamiento solo se dispone del ajuste realizado por el autor para tool calling. El autor reporta un examen de retencion (*held-out exam*) con `n=160`, donde la base obtiene 0,13125 y el modelo afinado 0,5, con un delta de +0,36875 y una tasa de JSON valido de 0,98125, veredicto PASS. No se informa del numero de tokens de entrenamiento, composicion del dataset, ni del uso de RLHF o DPO. Tampoco se indican mejoras en la arquitectura base.

El contrato de prompt esta fijado en tres turnos con marcadores `<|system|>`, `<|user|>` y `<|assistant|>`, con instrucciones de emitir llamadas como JSON exacto dentro de etiquetas `tool_call`, nunca inventar resultados de herramientas, nunca ejecutar acciones destructivas y fundamentar la respuesta final en los datos devueltos. La etiqueta de sistema la preconfigura el Modelfile de Ollama.

## Capacidades

- Generacion de texto en ingles con formato de chat de tres rol activado por los marcadores `<|system|>`, `<|user|>` y `<|assistant|>`.
- Tool calling y function calling: emision de llamadas como JSON dentro de etiquetas `tool_call`, con campos `name` y `arguments`.
- Encadenamiento de multiples pasos simple: emitir llamada, recibir resultado de herramienta y redactar una respuesta final fundamentada en ese resultado.
- Razonamiento agentico limitado a un ciclo de llamada y respuesta, segun la forma de ejemplo de la model card.
- Ejecucion totalmente offline mediante GGUF Q4_K_M en Ollama o llama.cpp.
- Retencion de instrucciones de seguridad explicitas en el prompt de sistema (no inventar resultados, no ejecutar acciones destructivas).

## Casos de uso

- Asistente de consultas sobre APIs locales: el modelo recibe la peticion del usuario, emite un JSON con el nombre de la herramienta y sus argumentos, y tras la respuesta del servicio redacta una frase corta. Es adecuado por su bajo coste en CPU/GPU de consumo y su formato JSON fijo.
- Integracion en un agente de escritorio offline con Ollama: se usa el Modelfile ya preparado y un dispatcher en el host que valida el JSON antes de ejecutar la accion; la tasa de JSON valido reportada (0,98125) encaja con validacion estricta en produccion.
- Automatizacion de tareas de calendario o listas internas en entornos sin conexion: el modelo solo propone la llamada y el host decide si se aplica, reduciendo el riesgo de ejecucion involuntaria de acciones destructivas.
- Prototipado rapido de agentes en portatiles con 8-16 GB de RAM: al pesar 1,92 GB en Q4_K_M, permite iterar sobre prompts de sistema y esquemas de herramientas sin GPUs dedicadas.
- Clasificacion y extraccion estructurada de consultas a traves de herramientas: el modelo genera JSON con campos normalizados que el host mapea a un backend de datos, util para pruebas de regresion sobre el contrato de la herramienta.
- Educacion y experimentacion sobre tool calling: el examen de retencion del autor (n=160, base 0,13125 frente a afinado 0,5) sirve como ejemplo reproducible para estudiar como cambia la capacidad de llamar herramientas con un ajuste ligero sobre un modelo base de 3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion es el examen de retencion del autor:

| Evaluacion | Resultado |
|---|---|
| Examen de retencion, `n=160`, exactitud del modelo base | 0,13125 |
| Examen de retencion, `n=160`, exactitud del modelo afinado | 0,5 |
| Delta | +0,36875 |
| Tasa de JSON valido en el examen | 0,98125 |
| Veredicto del autor | PASS |

No se han proporcionado comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF Q4_K_M ocupa 1,92 GB en disco; la huella en memoria es ligeramente superior por los buffers de contexto y los tensores de atencion no cuantizados, que dependen de la longitud de contexto (no disponible).
- GPU recomendadas: no se recomienda una GPU concreta en la informacion disponible. El empaquetado en GGUF hace viable la ejecucion en CPU.
- Compatibilidad con GPU de consumo: cabe en GPUs consumer de 4-8 GB VRAM siempre que el contexto sea moderado; no hay datos oficiales de prueba por modelo.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-champion-base-tool-use-3b`), llama.cpp y cualquier runtime compatible con GGUF; el repositorio tiene la etiqueta `endpoints_compatible`, lo que sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible.

## Limitaciones y advertencias

- Modelo pequeno (3B) y el propio autor advierte de que puede equivocarse; conviene mantener prompts y salidas de herramientas compactos.
- Solo soporta ingles de forma declarada (`en`); el comportamiento en castellano u otros idiomas no esta documentado.
- La longitud de contexto no se publica, lo que impide planificar conversaciones largas o respuestas de herramientas extensas con garantias.
- El modelo solo emite llamadas; la ejecucion real es responsabilidad del codigo anfitrion. Cualquier accion destructiva debe quedar detras de una confirmacion humana o de una lista de permitidos estricta.
- Riesgo de alucinacion de argumentos o de resultados si el host no valida el JSON ni impide que el modelo conteste sin recibir el resultado de la herramienta; el prompt de sistema lo prohibe, pero no es una garantia tecnica.
- La evaluacion del autor usa una muestra de 160 casos y un criterio propio; no sustituye a benchmarks publicos ni a pruebas en el caso de uso final.
- La cuantizacion Q4_K_M degrada la precision frente a pesos en precision completa; no hay datos publicados comparando exactitud entre cuantizaciones.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero exige conservar avisos de licencia y no concede garantias.
- Repositorio con 0 descargas y 0 likes en el momento de redactar esta ficha, y actualizado segundos despues de su creacion; se recomienda verificar el contenido del archivo GGUF antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-champion-base-tool-use-3b
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-champion-base-tool-use-3b
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
