# blackboxai-org/BLACKBOX-Tool-4B

## Resumen

BLACKBOX Tool 4B es un ajuste fino del modelo Qwen3-4B desarrollado por blackboxai-org, orientado especificamente a la deteccion de irrelevancia en entornos de function calling. El problema que aborda es concreto: los asistentes con acceso a herramientas tienden a proponer llamadas a funciones incluso cuando ninguna de las disponibles puede satisfacer la peticion del usuario, lo que genera efectos secundarios no deseados (por ejemplo, enviar un correo cuando solo se pedia un borrador). El modelo aprende a decidir cuando debe abstenerse de invocar una herramienta.

Con 4.022.468.096 parametros (aproximadamente 4B), hereda la arquitectura transformer densa de Qwen3-4B y su ventana de contexto, y se distribuye como pesos fusionados en safetensors dentro de un repositorio de 8,1 GB. Segun la model card, alcanza un 87,63% de precision en la tarea BFCL V4 Live Irrelevance Detection, lo que lo situa como referencia estatal en la categoria de modelos de 4B o menos segun sus propios datos.

Su relevancia actual radica en que el entrenamiento se realizo mediante un pipeline automatizado denominado BLACKBOX AutoRL, con LoRA de rango 16 y inicializacion CorDA, y en que forma parte de una familia de modelos de 4B y 8B orientados a tareas de control y moderacion en agentes. La licencia del repositorio es Apache 2.0 segun la model card, aunque el campo de licencia de Hugging Face aparece como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos publicados en bf16 safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 segun la model card; el campo de licencia del repositorio figura como no disponible |
| Formato de pesos | safetensors (pesos fusionados) |
| Modelo base | Qwen/Qwen3-4B |
| Tamano del repositorio | 8,1 GB |
| Pipeline | text-generation |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de aproximadamente 4B parametros. Sobre esa base se aplico un ajuste fino supervisado con LoRA de rango 16 e inicializacion CorDA, y posteriormente se fusionaron los pesos en el repositorio. El entrenamiento se genero mediante un proceso AutoRL en el que dos agentes probaron cinco configuraciones en seis ensayos a lo largo de tres rondas; para la receta ganadora, el modelo muestreo ocho respuestas por prompt de entrenamiento y un programa valido cada llamada propuesta, seleccionando 1550 ejemplos a partir de 1783 prompts. Se elimino la pista de muestreo y se entreno sobre los prompts originales durante tres epocas.

Los datos de entrenamiento combinaron tareas construidas de BFCL no Live con ejemplos adaptados de MadeAgents/xlam-irrelevance-7.5k (licencia CC BY 4.0), con conversion de esquemas de herramientas y filtrado de ejemplos. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni si hubo fases de RLHF o DPO. La innovacion principal es el enfoque de seleccion automatica de datos centrado en la deteccion de irrelevancia, mas que cambios arquitectonicos.

## Capacidades

- Generacion de texto conversacional en ingles.
- Function calling y tool use: propone llamadas a herramientas con esquemas JSON.
- Deteccion de irrelevancia: decide abstenerse de invocar una herramienta cuando ninguna disponible satisface la peticion.
- Razonamiento multi-paso en el contexto de seleccion de herramientas, con modo thinking (etiquetas think) segun la model card.
- Reduccion de llamadas innecesarias: la model card reporta un 47,7% menos de propuestas de llamada inutiles frente a Qwen3-4B.
- Capacidades multilingues: limitadas al ingles segun el campo language del repositorio.
- No se documentan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Asistentes de correo electronico: el modelo redacta borradores y evita invocar la herramienta de envio cuando el usuario solo pide un texto, reduciendo acciones irreversibles.
- Agentes de atencion al cliente con catalogo de herramientas: filtra peticiones que no encajan con ninguna API disponible y responde en lenguaje natural en lugar de forzar una llamada.
- Orquestacion de agentes en produccion: actua como capa de decision previa a la ejecucion de herramientas, verificando que la funcion propuesta coincide con la intencion del usuario.
- Automatizacion de flujos con APIs de terceros: evita llamadas costosas o con efectos secundarios cuando la peticion es ambigua o esta fuera de alcance.
- Evaluacion y test de sistemas de function calling: sirve como referencia para medir la tasa de llamadas innecesarias en pipelines propios.
- Moderacion de acciones en asistentes de voz o chat: bloquea la ejecucion de herramientas cuando la confianza en la pertinencia es baja.
- Prototipado rapido en entornos con GPU de consumo: al ser un modelo de 4B, permite iterar localmente antes de desplegar en produccion.

## Benchmarks y rendimiento

Datos publicados en la model card (media de tres ejecuciones locales, thinking activado):

| Benchmark | BLACKBOX Tool 4B | Qwen3-4B | Nanbeige4-3B-Thinking-2511 (FC) |
|---|---:|---:|---:|
| BFCL V4 Live Irrelevance Detection (884 peticiones) | 87,63% | 76,36% | 82,01% |
| BFCL Live pooled accuracy (2251 tareas, 3 ejecuciones) | 83,49% | 79,96% | no disponible |
| Irrelevancia con limite de 4096 tokens contado como fallo | 85,78% | 73,34% | no disponible |
| Propuestas de llamada innecesarias (3 ejecuciones) | 328 | 627 | no disponible |

En dos reentrenamientos independientes el modelo obtuvo 88,01% y 87,56% en deteccion de irrelevancia, omitiendo correctamente la herramienta en 778 y 774 de 884 peticiones respectivamente.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 12-16 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4-5 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 2,5-3 GB de pesos.
- GPU profesionales: A100, H100, L40S y A10G son adecuadas para despliegue con throughput alto.
- GPU de consumo: cabe en RTX 4090, RTX 4080, RTX 3090 y, con cuantizacion agresiva, en GPUs de 8 GB como RTX 3070.
- Opciones de despliegue: transformers (referencia de la model card), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp y Ollama si se generan pesos GGUF a partir de los safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL V4 Live Irrelevance | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BLACKBOX Tool 4B | 4,02B | no disponible | 87,63% | Apache 2.0 (segun model card) | Hugging Face |
| Qwen3-4B | 4B | no disponible | 76,36% | Apache 2.0 | Hugging Face |
| Nanbeige4-3B-Thinking-2511 (FC) | 3B | no disponible | 82,01% | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado unicamente en ingles; su rendimiento en castellano u otros idiomas no esta documentado.
- La deteccion de irrelevancia se evalua con thinking activado; el comportamiento sin modo thinking no se reporta.
- Los benchmarks son autoinformados por el autor y con tres ejecuciones locales; no hay validacion independiente en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- Riesgo de alucinacion en la generacion de texto libre no cuantificado; el ajuste se centra en la decision de llamada, no en la calidad del contenido.
- Aunque la model card indica Apache 2.0, el campo de licencia del repositorio figura como no disponible; conviene verificar el archivo LICENSE antes de uso comercial.
- El modelo hereda los sesgos y limitaciones de Qwen3-4B, no documentados en esta ficha.
- No se especifican la longitud de contexto efectiva ni el soporte de esquemas de herramientas complejos mas alla de BFCL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blackboxai-org/BLACKBOX-Tool-4B
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset MadeAgents/xlam-irrelevance-7.5k: https://huggingface.co/datasets/MadeAgents/xlam-irrelevance-7.5k
- Berkeley Function Calling Leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html
- Resultados BFCL V4 Live: https://gorilla.cs.berkeley.edu/data_live.csv
- BLACKBOX Guard 4B: https://huggingface.co/blackboxai-org/BLACKBOX-Guard-4B
- BLACKBOX Guard 8B: https://huggingface.co/blackboxai-org/BLACKBOX-Guard-8B
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
