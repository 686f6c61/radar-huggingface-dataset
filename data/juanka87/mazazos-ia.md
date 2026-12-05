# juanka87/mazazos-ia

## Resumen

Mazazos-ia es un repositorio de Hugging Face publicado por el usuario juanka87 que no contiene un modelo entrenado desde cero, sino un conjunto de copias empaquetadas de modelos abiertos de terceros que la aplicacion Mazazos descarga bajo demanda para su asistente de reglas. El objetivo es desacoplar la app de repositorios externos y garantizar la disponibilidad y la integridad de los pesos mediante huellas SHA-256 verificables. El repositorio incluye tres copias sin modificar (un GGUF de Gemma 4 E4B instruct, un binario GGML de Whisper large-v3-turbo y un GGUF Q8_0 de Qwen3-Embedding-0.6B) y un cuarto archivo que si es un ajuste fino propio del modelo de embeddings.

El dato de parametros totales reportado en safetensors (7.518.069.290) corresponde al modelo de mayor tamano del conjunto, el GGUF de Gemma 4 E4B, no a un modelo unico del repositorio. El resto de artefactos son mucho menores: Whisper large-v3-turbo ronda los 809 millones de parametros y Qwen3-Embedding-0.6B tiene 0.6 mil millones. El repositorio ocupa 6,8 GB y acumula 973 descargas en el momento de la consulta.

La relevancia de este repositorio es practica: sirve como espejo reproducible de dependencias de inferencia local para una aplicacion movil o de escritorio, con licencias permisivas (Apache 2.0 y MIT) y formatos optimizados para llama.cpp y whisper.cpp. No aporta innovacion arquitectonica propia salvo el ajuste fino del embedder, por lo que debe evaluarse como un paquete de distribucion mas que como un modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E4B, Whisper large-v3-turbo, Qwen3-Embedding-0.6B); no es una arquitectura unica del repositorio |
| Parametros totales | 7.518.069.290 (safetensors, corresponde al GGUF de Gemma 4 E4B); Whisper large-v3-turbo ~809 M; Qwen3-Embedding-0.6B 0.6 B |
| Parametros activos | no disponible (Gemma 4 E4B es un modelo con parametros efectivos; no se confirma configuracion MoE en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (Gemma 4 E4B), Q5_0 (Whisper GGML), Q8_0 (Qwen3-Embedding y su fine-tune) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 y MIT (apache-2.0-and-mit); cada archivo conserva su licencia original |
| Formato de pesos | GGUF (Gemma 4 y Qwen3-Embedding), GGML bin (Whisper) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos base. Los tres primeros archivos son copias byte a byte de conversiones publicadas por terceros: `gemma-4-E4B-it-Q4_K_M.gguf` proviene de unsloth/gemma-4-E4B-it-GGUF (a su vez conversion de google/gemma-4-E4B-it), `ggml-large-v3-turbo-q5_0.bin` es la conversion GGML de openai/whisper-large-v3-turbo alojada en ggerganov/whisper.cpp, y `qwen3-embedding-0.6b-q8_0.gguf` es una conversion propia a GGUF Q8_0 de Qwen/Qwen3-Embedding-0.6B realizada con llama.cpp b12728 mediante `convert_hf_to_gguf.py --outtype q8_0`.

La unica aportacion de entrenamiento es `qwen3-embedding-0.6b-ft2-q8_0.gguf`, un ajuste fino del embedder Qwen3-Embedding-0.6B orientado a recuperar pasajes de reglas del asistente de Mazazos. No se detallan en la model card el volumen de datos de ajuste, la composicion del dataset, la funcion de perdida ni si se emplearon tecnicas de preferencia (RLHF/DPO). El fine-tune se distribuye en GGUF Q8_0 con un tamano de 639.150.720 bytes.

## Capacidades

- Generacion de texto conversacional y respuesta a instrucciones mediante el GGUF de Gemma 4 E4B instruct.
- Reconocimiento automatico del habla (transcripcion) mediante Whisper large-v3-turbo en formato GGML.
- Generacion de embeddings de texto para busqueda semantica y recuperacion de pasajes mediante Qwen3-Embedding-0.6B y su fine-tune.
- Recuperacion aumentada (RAG) sobre un corpus de reglas, combinando el embedder con el modelo generativo.
- Ejecucion local en dispositivos con llama.cpp y whisper.cpp, sin dependencia de APIs externas.
- Verificacion de integridad de pesos mediante SHA-256 documentados en la model card.
- Soporte de tool calling, agentes multi-paso, vision, audio nativo o modo thinking: no disponible en la informacion.

## Casos de uso

- Asistente de reglas dentro de la app Mazazos: el embedder fine-tuneado indexa pasajes de reglas y el GGUF de Gemma 4 E4B redacta la respuesta al usuario, todo en local y sin llamadas a servicios de terceros.
- Distribucion reproducible de dependencias de IA: el repositorio actua como espejo fijado por revision y hash, de modo que las builds de la app pueden descargar pesos verificables y evitar roturas por cambios en repositorios ajenos.
- Busqueda semantica offline en aplicaciones de escritorio: Qwen3-Embedding-0.6B en Q8_0 ocupa unos 639 MB y permite indexar y consultar documentacion local en equipos sin GPU dedicada.
- Transcripcion de audio en local: Whisper large-v3-turbo en Q5_0 sirve para dictado, subtitulado o notas de voz dentro de la app, con la ventaja de que el audio no sale del dispositivo.
- Prototipado de pipelines RAG en castellano: combinando el embedder con un generador GGUF se puede montar un sistema de preguntas y respuestas sobre manuales o normativa sin coste de API.
- Evaluacion de fine-tunes de embeddings: el par `qwen3-embedding-0.6b-q8_0.gguf` y `qwen3-embedding-0.6b-ft2-q8_0.gguf` permite comparar el modelo base frente al ajustado en tareas de recuperacion sobre el mismo corpus.
- Integracion en apps moviles con llama.cpp: los formatos GGUF y GGML encajan en runtimes embebidos y permiten empaquetar el asistente sin infraestructura servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Gemma 4 E4B en Q4_K_M: el repositorio completo ocupa 6,8 GB, pero el archivo GGUF individual es sustancialmente menor; se estima que cabe en GPUs de consumo con 8-12 GB de VRAM, aunque no se dispone de la cifra exacta del archivo en la informacion.
- Whisper large-v3-turbo en Q5_0: ~809 M de parametros; ejecutable en CPU mediante whisper.cpp y en GPUs de consumo con 4-6 GB de VRAM estimados.
- Qwen3-Embedding-0.6B en Q8_0: 639.150.720 bytes; cabe en CPU y en cualquier GPU de consumo con 2 GB o mas de memoria.
- GPU recomendadas: no disponible en la informacion; por tamano, una RTX 3060/4060 o superior es suficiente para el embedder y el modelo de audio, y una RTX 4090 o A100 no aporta ventaja significativa para estos tamanos.
- Opciones de despliegue: llama.cpp para los GGUF, whisper.cpp para el binario GGML, y Ollama como envoltorio de llama.cpp para el modelo generativo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mazazos-ia (paquete) | 7.518 M (Gemma 4 E4B) + 809 M (Whisper) + 0.6 B (embedder) | no disponible | Apache 2.0 y MIT | GGUF, GGML | Copias empaquetadas con fine-tune de embedder |
| google/gemma-4-E4B-it | no disponible | no disponible | Apache 2.0 | safetensors, GGUF | Modelo original de Google |
| openai/whisper-large-v3-turbo | ~809 M | no disponible | MIT | safetensors, GGML | Modelo original de OpenAI |
| Qwen/Qwen3-Embedding-0.6B | 0.6 B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo original de Alibaba |

## Limitaciones y advertencias

- No es un modelo unico: el repositorio agrupa artefactos de naturaleza distinta (generacion, ASR y embeddings) y el dato de parametros totales de safetensors solo refleja el mayor de ellos.
- El fine-tune `qwen3-embedding-0.6b-ft2-q8_0.gguf` no documenta dataset, hiperparametros ni evaluacion; su calidad fuera del dominio de reglas de Mazazos es incierta.
- Riesgo de alucinacion inhererente al modelo generativo Gemma 4 E4B, especialmente en respuestas sobre normativa; conviene anclar las respuestas a los pasajes recuperados.
- Idiomas soportados no declarados en la model card; el rendimiento multilingue debe validarse empiricamente.
- Longitud de contexto no disponible; puede limitar conversaciones multi-turno largas o documentos extensos.
- Licencias mixtas: aunque el conjunto se declara Apache 2.0 y MIT, cada archivo conserva su licencia original y deben respetarse los terminos de Google, OpenAI y Alibaba por separado.
- El tag `license:other` en el repositorio puede generar ambiguedad en herramientas de compliance; conviene revisar los ficheros LICENSE incluidos.
- Repositorio con 0 likes y autor unico: no hay garantia de mantenimiento a largo plazo ni de soporte comunitario.
- Fechas de creacion y actualizacion (2026) resultan anomalas y deben tratarse con cautela al evaluar la vigencia del contenido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/juanka87/mazazos-ia
- Modelo base generativo: https://huggingface.co/google/gemma-4-E4B-it
- Conversion GGUF de Gemma 4: https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
- Modelo de audio original: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio whisper.cpp: https://huggingface.co/ggerganov/whisper.cpp
- Modelo de embeddings original: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Licencia del repositorio: https://huggingface.co/juanka87/mazazos-ia/blob/main/README.md
