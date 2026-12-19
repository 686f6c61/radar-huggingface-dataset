# ggufvault/Qwen3.5-9B-i1-GGUF

## Resumen

Qwen3.5-9B-i1-GGUF es una cuantizacion GGUF del modelo Qwen/Qwen3.5-9B, realizada por el usuario ggufvault mediante llama.cpp con cuantizacion ponderada por matriz de importancia (imatrix). El modelo base es un modelo multimodal de tipo image-text-to-text de 9.650 millones de parametros (9,65B), con arquitectura Qwen3_5ForConditionalGeneration, orientado a generacion de texto conversacional y con soporte de plantilla ChatML preparada para razonamiento y tool calling.

La relevancia de esta ficha radica en que ofrece versiones cuantizadas de baja precision (IQ4_NL e IQ4_XS) que reducen el peso del modelo a un rango manejable para GPU de consumo, manteniendo el formato GGUF que permite ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El repositorio ocupa 13,0 GB e incluye el fichero de calibracion imatrix.dat y la plantilla de chat incrustada en los metadatos del GGUF.

La licencia es Apache 2.0, lo que facilita el uso comercial y la redistribucion. No obstante, la informacion disponible sobre el modelo base es limitada: no se detallan longitudes de contexto, composicion del entrenamiento ni resultados numericos de benchmarks, por lo que varios campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, imagen-texto-a-texto) |
| Parametros totales | 9,65B (9.197.093.888 parametros segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (cuantizacion iMatrix ponderada); las variantes K-Quants Q8_0, Q6_K, Q5_K_M y Q4_K_M se distribuyen en otro repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); plantilla de chat ChatML incrustada en tokenizer.chat_template |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que acepta entradas de texto e imagen (y, segun la plantilla Jinja2 incrustada, tambien video mediante tokens de vision como `<|vision_start|>`, `<|image_pad|>` y `<|video_pad|>`). El pipeline declarado es text-generation, aunque los tags incluyen image-text-to-text, lo que confirma capacidad de procesamiento de imagenes junto con texto.

Esta ficha corresponde a una cuantizacion, no a un entrenamiento nuevo. La cuantizacion se realizo con llama.cpp usando una matriz de importancia (imatrix) calibrada con el corpus bartowski_v6, descrito como una mezcla hibrida de chat, tool calling, codigo y cadena de pensamiento (CoT). La composicion del dataset de calibracion incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (aproximadamente 20.480 tokens de calibracion). Se aplico una proteccion de tensores denominada sota_protect. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Procesamiento de imagenes (image-text-to-text) y, segun la plantilla incrustada, de video mediante tokens de vision.
- Soporte de tool calling / function calling con formato `<tool_call>` y seccion `# Tools` en el prompt de sistema.
- Modo de razonamiento (thinking-ready) segun la plantilla ChatML incrustada.
- Generacion de codigo y matematicas, inferido por la inclusion de gsm8k y python_code_instructions en el corpus de calibracion (no es una garantia de rendimiento).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatibilidad con endpoints (tag endpoints_compatible) y ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno con plantilla ChatML y modo de razonamiento, ejecutandose en equipos de consumo gracias a la cuantizacion IQ4. Es adecuado para prototipos de chatbot sin dependencia de la nube.
- Tool calling en agentes: la plantilla incrustada define el formato de herramientas y llamadas, lo que permite integrar el modelo en flujos de agentes que invocan funciones externas (APIs, busquedas, calculadoras) mediante llama.cpp u Ollama.
- Analisis de imagenes y documentos escaneados: al ser un modelo image-text-to-text, puede recibir imagenes junto con texto para tareas de descripcion, extraccion de informacion o respuesta a preguntas sobre contenido visual.
- Generacion de codigo asistida en local: el corpus de calibracion incluye instrucciones de codigo Python, por lo que el modelo es util como asistente de programacion en entornos sin conexion o con requisitos de privacidad.
- Razonamiento matematico de apoyo: la inclusion de gsm8k en la calibracion sugiere uso en problemas aritmeticos y de cadena de pensamiento, aunque no hay datos de rendimiento que lo confirmen.
- Despliegue en estaciones de trabajo con LM Studio o Jan: el formato GGUF y la plantilla incrustada permiten cargar el modelo directamente en interfaces de escritorio para pruebas y evaluacion rapida.
- Integracion en Open WebUI: el tag correspondiente indica compatibilidad con esta interfaz, permitiendo montar un asistente web local sobre el modelo cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card remite a una imagen externa de resultados del modelo base (qwen3.5_small_size_score.png) alojada en los servidores de Alibaba, pero no se incluyen cifras en el texto proporcionado. No se inventan valores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 13,0 GB, por lo que las variantes IQ4_NL e IQ4_XS deberian situarse en el rango de 5 a 6 GB de pesos, mas el espacio de contexto y la cache KV.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: probablemente si, en tarjetas con 8 GB o mas de VRAM para las cuantizaciones IQ4, aunque no se confirma en la model card.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun los tags y la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-9B-i1-GGUF | 9,65B | no disponible | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS) | Cuantizacion iMatrix de Qwen3.5-9B |
| ggufvault/Qwen3.5-9B-GGUF | 9,65B | no disponible | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Variantes K-Quants estandar del mismo autor |
| Qwen/Qwen3.5-9B | 9,65B | no disponible | Apache 2.0 | safetensors (original) | Modelo base sin cuantizar |

No se dispone de datos de rendimiento comparado ni de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de razonamiento o codigo.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no se indican en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial y redistribucion, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-9B.
- Caveats para produccion: la cuantizacion IQ4 introduce perdida de precision frente al modelo original; no hay benchmarks que cuantifiquen esa degradacion. La model card no detalla el proceso de verificacion de la plantilla de chat mas alla de indicar que fue copiada del modelo base. El repositorio tiene pocas descargas (711) y cero likes, lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-9B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Variantes K-Quants: https://huggingface.co/ggufvault/Qwen3.5-9B-GGUF
- Fichero de calibracion: https://huggingface.co/ggufvault/Qwen3.5-9B-i1-GGUF/resolve/main/imatrix.dat
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
