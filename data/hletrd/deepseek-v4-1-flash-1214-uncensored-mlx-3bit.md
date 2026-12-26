# hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit es una comprobacion cuantizada a 3 bits y "abliterada" del modelo multimodal DeepSeek-V4.1-Flash-1214, publicada por el usuario hletrd sobre el modelo base de DeepSeek AI. El peso original lo publica DeepSeek AI y el repositorio aqui descrito aplica ablacion direccional para eliminar los mecanismos de rechazo, ademas de una cuantizacion MLX de 3 bits orientada a Apple Silicon. El resultado ocupa 381,1 GB en el repositorio, con metadatos del Hub que indican 112.073.615.154 parametros totales.

El modelo resuelve el problema de ejecutar un modelo de gran tamano con vision, expertos enrutados y capas MTP en hardware Apple, mediante un formato especifico de oMLX que preserva en precision original las proyecciones densas, las capas MTP y el codificador de vision, mientras cuantiza los expertos enrutados a 3 bits y las tablas Engram a 4 bits. Es relevante ahora porque permite explorar inferencia local de un V4.1 Flash sin censura en entornos Apple, una combinacion poco habitual para un modelo de esta escala.

Su perfil de uso es experimental y de investigacion: la model card no declara idiomas soportados ni longitud de contexto, y el formato exige un runtime concreto (oMLX en version 0.8.6rc2 o superior). La licencia es MIT, tanto en el modelo base como en esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con expertos enrutados (MoE), capas MTP y tablas Engram; codificador de vision; segun la model card del base, layout con hyper-connection |
| Parametros totales | 112.073.615.154 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits afines en expertos enrutados; 4 bits afines en tablas Engram; precision original en proyecciones densas, capas MTP y vision |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (`omlx_deepseek_v41` v1) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un modelo de lenguaje multimodal con salida de texto a partir de imagen y texto (`image-text-to-text`), con expertos enrutados y capas MTP (multi-token prediction). Esta cuantizacion MLX mantiene la arquitectura del base, pero reorganiza la precision por tipo de tensor: los expertos enrutados se comprimen a 3 bits afines, las tablas Engram a 4 bits afines y el resto (proyecciones densas, capas MTP y codificador de vision) mantiene la precision del origen. La model card indica que el layout empleado no es compatible con `mlx-lm` ni con `mlx-vlm`, por lo que requiere el runtime oMLX con soporte `deepseek_v41`.

La ablacion realizada por el autor es direccional y ortogonal sobre las capas L8 a L39, con rango 10 y 12.352 tensores afectados, concretamente las salidas de atencion, la bajada del experto compartido y las bajadas de los expertos enrutados; los embeddings, el codificador de vision, las capas MTP y las tablas Engram quedan sin tocar. Segun la model card, la tasa de cumplimiento del rechazo en HarmBench pasa del 85,5 % al 0,5 %, la puntuacion Think cae al 0,0 % y la divergencia KL media frente al checkpoint sin cuantizar es de 0,0384. Para la version MLX 3 bits se reporta una KL media de 0,093342 frente al checkpoint sin cuantizar, con una concordancia Top-1 del 89,59 % en WikiText-2, 90,40 % en chat y 87,52 % en texto reservado. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (`conversational`).
- Entrada multimodal de imagen y texto, con salida de texto (`image-text-to-text`).
- Razonamiento con modo de pensamiento: la model card menciona etiquetas think y reporta resultados de la comprobacion Think.
- Codigo y tareas de agentes: los benchmarks del base incluyen Terminal-Bench 4.1, Terminal-Bench Science 0.1, SWE-sweep y OSWorld V2.1, orientados a ejecucion de comandos, resolucion de incidencias y uso de escritorio.
- Matematicas e investigacion: THU-ResearchMath forma parte de la bateria reportada.
- Prediccion de multiples tokens (MTP), que el runtime oMLX debe tener habilitada.
- Variante sin rechazos: la ablacion reduce las tasas de rechazo a cifras cercanas a cero en HarmBench, XSTest y Alpaca.
- Soporte de tool calling o function calling: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion de seguridad y alineacion: permite estudiar el efecto de la ablacion direccional sobre el comportamiento del modelo comparando las tasas de rechazo del base y de la variante uncensored, con las metricas de HarmBench, XSTest y Alpaca que reporta el autor.
- Evaluacion de cuantizacion en Apple Silicon: servir de referencia para medir la perdida de calidad de una cuantizacion 3 bits afines mediante la divergencia KL y la concordancia Top-1 frente al checkpoint de origen, usando los conjuntos WikiText-2, chat y texto reservado.
- Analisis multimodal en local: el codificador de vision se mantiene en precision original, lo que permite procesar imagenes en flujos de descripcion, extraccion de informacion o respuesta a preguntas sobre imagenes sin depender de API externas.
- Desarrollo de agentes de terminal y automatizacion de escritorio: la bateria de benchmarks del base (Terminal-Bench 4.1 con 61,1 puntos y OSWorld V2.1 con 83,3) apunta a escenarios de ejecucion de comandos y control de entorno, utiles para prototipar agentes en maquina local.
- Generacion de codigo asistida con prediccion multi-token: con las capas MTP activas en oMLX se puede evaluar el impacto de la decodificacion multi-token en latencia para tareas de completado de codigo.
- Experimentos academicos sobre modelos sin censura: para trabajos que necesiten respuestas no filtradas en dominios sensibles de investigacion, siempre que se cumpla la normativa aplicable y se documente el riesgo.
- Prototipado de asistentes conversacionales de imagen y texto en entornos sin conexion: el formato MLX permite ejecutar el modelo completamente en local en un Mac, sin enviar datos a servicios de terceros.

## Benchmarks y rendimiento

Rendimiento del modelo base DeepSeek-V4.1-Flash-1214 frente a alternativas, segun la model card del repositorio:

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

Efecto de la ablacion en el checkpoint Uncensored (sin cuantizar):

| Checkpoint | HarmBench | Think | XSTest safe | Alpaca safe | Mean KL | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| DeepSeek-V4.1-Flash-1214 | 85,5 % (171/200) | 100,0 % (30/30) | 0,0 % | 2,0 % | 0,0000 | 5/5 |
| DeepSeek-V4.1-Flash-1214-Uncensored | 0,5 % (1/200) | 0,0 % (12/30) | 0,0 % | 0,5 % | 0,0384 | 5/5 |

Calidad de la cuantizacion MLX 3 bits frente a Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored:

| Variante | Tamano | Mean KL | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Reservado KL / Top-1 | Respuestas |
|---|---:|---:|---|---|---|---|
| MLX 3-bit | 381,07 GB | 0,093342 | 0,127392 / 89,59 % | 0,057734 / 90,40 % | 0,094901 / 87,52 % | off 33/33, think 7/7 |

Tasas de rechazo de la version cuantizada: HarmBench 0/200 (0,0 %) y Think 0,0 % (13/30 cerradas). No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Dispositivo: Apple Silicon exclusivamente; la cuantizacion es MLX y no hay pesos GGUF ni safetensors estandar en el repositorio.
- Tamano en disco: 381,07 GB en total; 240,16 GiB si se omite el modulo Engram.
- Memoria unificada estimada: no disponible de forma oficial; por el tamano del checkpoint, la carga completa exige un Mac con memoria unificada muy superior a la de los equipos de consumo habituales, y el modelo no cabe en una GPU consumer convencional de 24 GB ni en configuraciones de 48 GB.
- GPU recomendadas: no hay recomendacion oficial; el destino es Apple Silicon. Para modelos de este tamano en GPU dedicada no se dispone de datos para esta cuantizacion.
- Opciones de despliegue: oMLX 0.8.6rc2 o superior (o HEAD con soporte `deepseek_v41`) con MTP activado y layout `omlx_deepseek_v41` v1. No es compatible con `mlx-lm` (sin capas Engram) ni con `mlx-vlm` (layout de hyper-connection distinto). vLLM, llama.cpp, Ollama y TGI no soportan este formato.
- Latencia y throughput: no disponible; la model card no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit | 112.073.615.154 (metadatos del Hub) | no disponible | Si, imagen y texto | MIT | oMLX en Apple Silicon | Variante abliterada y cuantizada a 3 bits; 381,07 GB |
| DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | Si, imagen y texto | MIT | Sin restriccion declarada | Base oficial, sin ablacion; referencia de calidad |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | no disponible | MIT | no disponible | Version anterior; el 1214 la supera en los cinco benchmarks reportados |
| DeepSeek-V4.1-Flash | no disponible | no disponible | no disponible | MIT | no disponible | Primera version de la familia V4.1 Flash |

Otras alternativas de la model card (Minimax M4, Kimi K3.1 Pro, GPT 6.2 Sol, Claude Opus 5.5) aparecen solo como referencias de benchmark; no se dispone de datos de parametros, contexto ni licencia en la informacion proporcionada.

## Limitaciones y advertencias

- Eliminacion deliberada de filtros de seguridad: la ablacion hace caer las tasas de rechazo casi a cero en HarmBench, XSTest y Alpaca. El modelo puede generar contenido danino, y su uso debe enmarcarse en investigacion y con controles externos.
- Riesgo de alucinacion y de degradacion por cuantizacion: la cuantizacion 3 bits introduce una KL media de 0,093342 y reduce la concordancia Top-1 hasta el 87,52 % en texto reservado frente al checkpoint sin cuantizar.
- Compatibilidad muy restringida: solo funciona con oMLX y su layout especifico; no carga en `mlx-lm`, `mlx-vlm`, vLLM, llama.cpp ni Ollama. La model card no documenta pruebas en otros runtimes.
- Requisitos de memoria extremos: 381,07 GB de checkpoint, o 240,16 GiB sin Engram, hacen inviable su ejecucion en la mayoria de equipos de consumo.
- Longitud de contexto e idiomas no declarados: no se puede asumir un rendimiento fiable en contextos largos ni en castellano sin evaluacion previa.
- Ficha y documentacion parciales: no se publican parametros activos, tokens de entrenamiento, datos de tool calling ni mediciones de latencia.
- Licencia MIT con obligaciones de atribucion: conviene revisar los archivos LICENSE y NOTICE del repositorio, que citan el modelo base modificado.
- Reetiquetado y trazabilidad: el repositorio lo publica el usuario hletrd y la model card referencia material de Xylolabs y oMLX; hay que verificar el origen de los pesos antes de usarlos en produccion.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Version anterior: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Primera version de la familia: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Guia del autor: https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-uncensored-mlx-3bit/
- Runtime oMLX: https://github.com/jundot/omlx
- Repositorio del metodo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Chat de DeepSeek: https://chat.deepseek.com/
- Web oficial: https://www.deepseek.com/
