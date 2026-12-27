# ggufvault/NeoHorse-1-4B-i1-GGUF

## Resumen

NeoHorse-1-4B-i1-GGUF es la distribucion cuantizada en formato GGUF del modelo TokenRhythm/NeoHorse-1-4B, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje de 4,21 mil millones de parametros con arquitectura Qwen3_5ForCausalLM (familia qwen3_5_text), heredera de la linea Qwen/Qwen3.5-4B, orientada a generacion de texto, razonamiento, programacion, instrucciones y uso de herramientas (tool calling) en entornos agente.

El interes de esta publicacion reside en que ofrece pesos cuantizados con el metodo IQ4_NL e iMatrix (calibracion con matriz de importancia) para su ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, manteniendo una ventana de contexto declarada de 262.144 tokens y una licencia Apache 2.0. El modelo incorpora la plantilla de chat ChatML de Qwen embebida en el propio GGUF, con soporte de bloques de herramientas y de etiquetas think para modos de razonamiento.

La ficha se centra en los datos publicados por el autor de la cuantizacion y en los metadatos del Hub; el repositorio no incluye resultados de benchmarks propios ni informacion sobre datos de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (qwen3_5_text), transformer decoder-only |
| Parametros totales | 4.205.751.296 (4,21B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | IQ4_NL con proteccion de tensores de salida/embedding en Q8_0; calibracion iMatrix (edicion i1-GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 2,9 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3_5ForCausalLM, un transformer decoder-only de la familia qwen3_5_text con 4.205.751.296 parametros. La plantilla Jinja2 embebida en el GGUF incluye referencias a tokens de vision (vision_start, image_pad, video_pad), lo que sugiere que la plantilla procede de un tronco multimodal de la familia Qwen3.5; no obstante, esta distribucion GGUF se publica como modelo de generacion de texto y no se documenta soporte efectivo de imagen o video.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF, DPO u otras) empleadas en el modelo base TokenRhythm/NeoHorse-1-4B. La unica innovacion tecnica documentada en esta publicacion es la propia cuantizacion: cuantizacion no lineal compacta de tipo IQ* con iMatrix y proteccion en Q8_0 de los tensores de embedding y de salida, junto con la plantilla de chat ChatML con soporte de bloques `<tool_call>` y de etiquetas think.

## Capacidades

- Generacion de texto conversacional en formato ChatML (Qwen).
- Razonamiento e instruction-following, segun las etiquetas del autor (`reasoning`, `instruction-following`).
- Generacion de codigo, segun la etiqueta `coding`.
- Uso de herramientas y function calling: la plantilla de chat soporta la seccion `# Tools` con JSON y la emision de bloques `<tool_call>`.
- Flujos agente y razonamiento multi-paso, segun las etiquetas `agentic` y `tool-use`.
- Modo de razonamiento mediante etiquetas think, con plantilla "Thinking-Ready".
- Ventana de contexto de hasta 262.144 tokens para conversaciones y documentos largos.
- Capacidades multilingues: no disponibles en la informacion suministrada.
- Vision, audio u otras modalidades: no disponibles para esta distribucion GGUF (la plantilla menciona tokens de imagen y video, pero no se documenta su uso).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener historial extenso y documentacion de producto en la misma ventana sin truncar.
- Asistente de programacion local: con la etiqueta `coding` y el formato `<tool_call>`, puede integrarse en editores y asistentes tipo Open WebUI o Jan para generar, revisar y sugerir cambios de codigo sin salir de la maquina del desarrollador.
- Agentes con herramientas en entornos locales: la plantilla ChatML permite declarar funciones en JSON y recibir llamadas estructuradas, adecuado para prototipos de agentes que consultan APIs o ejecutan scripts en local.
- Procesamiento de documentos largos: la ventana de 256K tokens permite resumir, extraer entidades o responder preguntas sobre manuales, informes o codigos extensos en una sola pasada.
- Despliegue en estaciones de trabajo sin GPU dedicada: al estar cuantizado en IQ4_NL con iMatrix (repo de 2,9 GB aproximadamente), puede ejecutarse en CPU con llama.cpp u Ollama, util para entornos de desarrollo con hardware modesto.
- Automatizacion de tareas de razonamiento en pipelines: con soporte de etiquetas think y multi-paso, es aplicable a clasificacion, extraccion estructurada y generacion de informes dentro de flujos internos.
- Chatbot educativo o de prototipado rapido: la licencia Apache 2.0 facilita su incorporacion en demos y productos internos sin restricciones adicionales de uso comercial.

## Benchmarks y rendimiento

La model card remite a una figura de evaluacion del modelo base (4B_head_fig.jpg) alojada en la pagina de TokenRhythm/NeoHorse-1-4B, pero no se proporcionan valores numericos de MMLU, HumanEval, GSM8K ni de otros benchmarks en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio de pesos GGUF ocupa 2,9 GB, de modo que la inferencia con IQ4_NL requiere aproximadamente entre 3 y 4 GB de memoria (pesos mas cache KV).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para contexto moderado; para contexto de 256K completo, la cache KV puede requerir decenas de GB y no se documentan cifras concretas.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 6-8 GB o superiores (por ejemplo, RTX 3060, RTX 4070, RTX 4090), aunque el tamaño exacto de cache KV no esta disponible.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun el autor; el repo tambien indica `endpoints_compatible` y libreria `transformers`.
- Latencia y throughput: no disponibles.
- Entornos sin GPU: es posible la ejecucion en CPU mediante llama.cpp u Ollama gracias a la cuantizacion IQ4_NL; no se publican cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeoHorse-1-4B-i1-GGUF (esta ficha) | 4,21B | 262.144 tokens | Benchmarks no disponibles | Apache 2.0 | GGUF; llama.cpp, Ollama, LM Studio, Jan |
| TokenRhythm/NeoHorse-1-4B (base) | 4,21B | no disponible en esta ficha | Figura de evaluacion en su model card, sin cifras | Apache 2.0 | Pesos originales en el Hub |
| Qwen/Qwen3.5-4B (linea upstream) | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hub de Qwen |

No se documentan otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se publica informacion sobre sesgos del modelo base ni de la cuantizacion.
- Riesgo de alucinacion: no se cuantifica; como modelo de 4,21B orientado a razonamiento y uso de herramientas, debe validarse la salida en tareas criticas.
- Limitaciones de contexto o idioma: no se proporciona lista de idiomas soportados; el contexto maximo declarado es de 262.144 tokens, pero el rendimiento efectivo a esa longitud no esta documentado.
- La cuantizacion IQ4_NL introduce perdida de precision frente a los pesos originales; conviene evaluar la degradacion en tareas sensibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial; deben respetarse los terminos de la licencia del modelo base TokenRhythm/NeoHorse-1-4B y de su linea upstream Qwen/Qwen3.5-4B.
- La model card cita la linea Qwen/Qwen3.5-4B como origen upstream; conviene verificar la cadena de licencias antes de su redistribucion.
- El repo registra 0 descargas y 0 likes en el momento de la consulta: es una publicacion reciente sin validacion comunitaria documentada.
- La plantilla de chat menciona tokens de vision (imagen y video); si se utiliza en entornos con plantillas estandar, conviene comprobar que no se habilitan rutas multimodales no soportadas por esta distribucion de texto.

## Enlaces

- Repo Hugging Face: https://huggingface.co/ggufvault/NeoHorse-1-4B-i1-GGUF
- Modelo base: https://huggingface.co/TokenRhythm/NeoHorse-1-4B
- Linea upstream citada: https://huggingface.co/Qwen/Qwen3.5-4B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Figura de evaluacion del base: https://huggingface.co/TokenRhythm/NeoHorse-1-4B/resolve/main/4B_head_fig.jpg
