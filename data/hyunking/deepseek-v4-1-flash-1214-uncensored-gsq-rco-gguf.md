# HyunKing/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF es una cuantizacion en formato GGUF del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario HyunKing y atribuida en la model card a AtomicChat como entidad cuantizadora. El modelo base es un MoE multimodal (pipeline image-text-to-text) de DeepSeek, y esta variante aplica cuantizacion mixta GSQ-RCO (mixed-precision) y una modificacion "uncensored" sobre los pesos originales de la version 1214.

Su relevancia practica radica en que permite ejecutar localmente un modelo MoE multimodal de gran tamano mediante llama.cpp, con builds de tres niveles de compresion (IQ1_M, IQ2_XXS y Q2_K-Fast) que reducen el peso a entre 231 GB y 304 GB, repartidos en siete shards. El repo completo ocupa 1160,1 GB e incluye ademas un proyector de vision BF16 (972 MB) y un modulo de decodificacion especulativa DSpark como descargas opcionales.

La ficha se limita a los datos disponibles en la informacion proporcionada; el autor no publica parametros totales, longitud de contexto ni idiomas soportados, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), multimodal image-text-to-text; detalles de capas no disponibles |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa -c 8192, pero no se especifica el maximo del modelo) |
| Tipos de cuantizacion | GGUF mixed-precision GSQ-RCO: IQ1_M, IQ2_XXS y Q2_K-Fast; proyector de vision en BF16; modulo DSpark para decodificacion especulativa |
| Idiomas soportados | no disponible (las mediciones de calidad se hicieron sobre texto multilingue, sin listar idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (7 shards por build; proyector mmproj y DSpark en GGUF separados) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de DeepSeek orientado a tareas image-text-to-text. La informacion disponible no detalla el numero de expertos, la profundidad de la red, el numero de tokens de entrenamiento ni si hubo etapas de RLHF o DPO. Tampoco se documenta la composicion del dataset.

La innovacion tecnica de esta publicacion es la cuantizacion GSQ-RCO con precision mixta, aplicada sobre los pesos originales de la version 1214 y con una modificacion "uncensored" que elimina o relaja los filtros de rechazo del modelo base. La model card reporta metricas de fidelidad frente al modelo de referencia medidas sobre 12 ventanas de 4096 tokens de texto multilingue: acuerdo top-1 del 81,957 % para IQ1_M, 85,202 % para IQ2_XXS y 89,611 % para Q2_K-Fast, con KL media de 0,308283, 0,213498 y 0,101363 respectivamente. Se incluye soporte de decodificacion especulativa mediante un modulo DSpark separado.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de gran escala, con calidad degradada de forma controlada segun el nivel de cuantizacion elegido.
- Procesamiento multimodal image-text-to-text mediante el proyector de vision BF16 opcional (972 MB); los prompts solo de texto funcionan sin el.
- Ejecucion local con llama.cpp y llama-server, con soporte de plantillas Jinja (--jinja).
- Decodificacion especulativa opcional con el modulo DSpark para reducir la latencia de generacion.
- Comportamiento "uncensored": el autor indica que se ha eliminado la censura del modelo base, lo que permite respuestas sin rechazos por contenido.
- Capacidades de tool calling, agentes, modo de razonamiento o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE multimodal en infraestructura propia: con llama-server y los siete shards de IQ2_XXS (248,99 GB) se puede servir el modelo en un nodo de ocho A100 de 80 GB, escenario en el que el autor verifico el build original.
- Analisis de imagenes y texto combinados: descargando el proyector BF16 (972 MB) y anadiendo --mmproj, el modelo procesa prompts con imagen y texto para tareas de descripcion o extraccion de informacion.
- Aplicaciones que requieren respuestas sin filtros de rechazo: la variante uncensored esta pensada para entornos de investigacion o generacion creativa donde el modelo base rechazaria peticiones legitimas.
- Despliegue con restricciones de memoria: IQ1_M (231,47 GB) es el build de menor huella en disco, adecuado cuando el espacio es el factor limitante, aceptando un acuerdo top-1 del 81,957 %.
- Generacion de texto multilingue de alta fidelidad: Q2_K-Fast (303,70 GB) ofrece el mayor acuerdo top-1 (89,611 %) y la menor KL media (0,101363) frente a la referencia, para casos donde prima la calidad sobre el espacio.
- Servicio con baja latencia mediante decodificacion especulativa: el modulo DSpark permite acelerar la generacion en despliegues llama.cpp donde el throughput es critico.
- Integracion en pipelines de chat con plantillas: el flag --jinja de llama-server habilita el uso de la plantilla de conversacion del modelo para aplicaciones de chat multi-turno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas reportadas son de fidelidad de la cuantizacion frente al modelo de referencia:

| Build | Tamano GGUF (7 shards) | Acuerdo top-1 | KL media |
|---|---:|---:|---:|
| IQ1_M | 231,47 GB | 81,957 % | 0,308283 |
| IQ2_XXS | 248,99 GB | 85,202 % | 0,213498 |
| Q2_K-Fast | 303,70 GB | 89,611 % | 0,101363 |

Mediciones de AtomicChat sobre 12 ventanas de 4096 tokens de texto multilingue, comparando cada build con la referencia Flash 1214. El acuerdo top-1 mide la coincidencia del siguiente token predicho; una KL media menor indica distribuciones de tokens mas cercanas. Estas mediciones cubren solo los builds originales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; los builds ocupan entre 231,47 GB y 303,70 GB en disco (IQ1_M a Q2_K-Fast), y hay que anadir la memoria del contexto y, si se usa vision, el proyector BF16 de 972 MB.
- GPU recomendadas: el autor indica que el build original se probo en ocho A100 de 80 GB (640 GB de VRAM agregada).
- GPU de consumo: no cabe en GPUs consumer (el build mas pequeno supera los 231 GB); no disponible para RTX 4090 u otras consumer.
- Opciones de despliegue: llama.cpp (llama-server con -ngl 99 -fa on -c 8192 -np 1 --jinja), y Atomic Chat como aplicacion de escritorio recomendada por el autor. vLLM, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles; se ofrece decodificacion especulativa opcional con DSpark para reducir latencia.
- Nota de ejecucion: hay que mantener los siete shards juntos y apuntar llama.cpp al primer shard; se incluyen checksums SHA-256 para verificar la descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF (este) | no disponible | no disponible | Fidelidad top-1 81,957-89,611 % frente a la referencia | MIT | GGUF en Hugging Face, 7 shards, 231-304 GB |
| DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF (AtomicChat) | no disponible | no disponible | No disponible | no disponible | GGUF en Hugging Face, version sin censura |
| DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF (AtomicChat) | no disponible | no disponible | No disponible | no disponible | GGUF en Hugging Face, version uncensored anterior |
| DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF (ISTA-DASLab) | no disponible | no disponible | No disponible | no disponible | GGUF en Hugging Face, layouts RCO |

## Limitaciones y advertencias

- El recuento de parametros del repo no esta verificado y la model card advierte de que no se infiera tamano de pesos ni VRAM a partir de el.
- La variante "uncensored" elimina los filtros de rechazo del modelo base; en produccion implica riesgo de generar contenido inapropiado y exige politicas de moderacion propias.
- Riesgo de alucinacion: no documentado en la informacion disponible; como en cualquier modelo de lenguaje, debe asumirse y mitigarse con verificacion.
- La cuantizacion introduce degradacion medible: IQ1_M solo conserva el 81,957 % de acuerdo top-1 con la referencia, por lo que no es adecuado para tareas sensibles a la precision.
- Las mediciones de fidelidad se hicieron solo sobre texto multilingue y solo para los builds originales; las pruebas de vision se realizaron en AD-MXFP4 y no en GSQ-RCO.
- El modelo no cabe en hardware de consumo; requiere infraestructura de varios nodos o GPUs de datacenter de 80 GB.
- Idiomas soportados y longitud de contexto maxima no estan documentados, lo que limita la planificacion de despliegues multilingues o de contexto largo.
- Aunque la licencia es MIT, conviene revisar las condiciones del modelo base de DeepSeek antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HyunKing/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Checkpoint del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Version GSQ-RCO sin censura de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Version Flash 1017 Uncensored: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Layouts RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- API: https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X: https://x.com/atomic_chat_hq
