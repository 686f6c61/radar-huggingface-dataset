# moonbox-dev/gemma-4-E4B-it-GGUF

## Resumen

Gemma 4 E4B es un modelo multimodal any-to-any desarrollado por Google que acepta y produce texto, imagenes y audio. Esta ficha cubre la cuantizacion GGUF publicada por moonbox-dev, pensada para inferencia local con llama.cpp en Metal, CUDA, Vulkan y CPU. El modelo base cuenta con 7.518.069.290 parametros (7,5B) e incorpora una tabla de embeddings por capa que, segun la model card, concentra 2,8B valores y, en las cuantizaciones Q5_K_M y Q4_K_M, se mantiene a 6 bits.

La relevancia de esta publicacion es practica: ofrece un conjunto de ficheros GGUF con benchmarks de fidelidad frente al BF16 original (divergencia KL y coincidencia del token mas probable), algo poco habitual en cuantizaciones de terceros. El repositorio incluye un fichero `mmproj` separado de 990,4 MB que contiene los encoders de vision y audio, compartido por todas las precisiones.

La licencia declarada es Apache 2.0, con enlace a la licencia oficial de Gemma 4 de Google. El modelo esta etiquetado como conversacional y compatible con endpoints, y se distribuye unicamente en formato GGUF para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (decoder con tabla de embeddings por capa, encoders de vision y audio en fichero `mmproj` separado); detalles internos no disponibles |
| Parametros totales | 7.518.069.290 (7,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (esta ultima marcada como experimental) |
| Idiomas soportados | no disponible (los prompts de benchmark son 8 en ingles y 4 en chino) |
| Licencia | Apache 2.0 (licencia Gemma 4 de Google) |
| Formato de pesos | GGUF (llama.cpp), con fichero `mmproj-gemma-4-e4b-it-F16.gguf` para vision y audio |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no describe la arquitectura interna del modelo base: solo indica que el fichero principal contiene el decoder de Gemma 4 E4B, incluida su tabla de embeddings por capa, y que el fichero `mmproj` aloja los encoders de vision y audio junto con sus proyecciones. El pipeline declarado es any-to-any, con soporte de imagen y audio como entradas. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

El proceso de cuantizacion si esta documentado con detalle. Se partio de la revision `4ecc2ba63b` del modelo original y de llama.cpp `b12621`: `convert_hf_to_gguf.py` genero el BF16 y el `mmproj`, y `llama-quantize` produjo el resto de precisiones. Q6_K, Q5_K_M y Q4_K_M se cuantizaron con importance matrix calculada con `llama-imatrix` sobre 200 x 512 tokens de WikiText-2 train, usando el fichero Q8_0. Antes de la subida se verifico tensor a tensor: 2117 de 2130 tensores coinciden byte a byte con el checkpoint original; los 13 restantes los reescribe el conversor de llama.cpp de forma intencionada (12 escalas por dimension del encoder de audio almacenadas como softplus(x) y la proyeccion de parches de imagen reordenada al orden de pixeles de llama.cpp), y cada uno coincide con esa formula. La tabla de embeddings por capa (2,8B valores) se convirtio por trozos de filas con un script propio (`lab/recipes/gguf/convert_gemma4_lowmem.py`).

## Capacidades

- Generacion de texto conversacional multi-turno en el formato de chat del modelo.
- Entrada de imagenes: descripcion y comprension visual mediante el encoder del fichero `mmproj`.
- Entrada de audio: transcripcion y comprension de audio (la model card cita la transcripcion palabra por palabra de un clip de LibriSpeech en la prueba de humo).
- Salida multimodal any-to-any segun el pipeline declarado; el alcance exacto de las salidas generadas no se detalla en la informacion disponible.
- Modo de razonamiento: el modelo puede pensar antes de responder y llama-server devuelve ese contenido como `reasoning_content` (etiquetas think).
- Integracion con la API `/v1/chat/completions` de llama-server, con partes `image_url` e `input_audio`.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible; los unicos indicios son prompts de evaluacion en ingles y chino.

## Casos de uso

- Asistente conversacional local en escritorio: con Q5_K_M (5,76 GB) o Q6_K (6,22 GB) el modelo cabe en GPUs de consumo y se sirve con `llama-server`, lo que permite un chatbot privado sin conexion externa.
- Descripcion y analisis de imagenes en local: cargando el `mmproj` junto al modelo se pueden enviar fotos por `image_url`; la prueba de humo del autor describe correctamente una foto de escritorio con teclado, raton Dell y auriculares Sony.
- Transcripcion de audio: el encoder de audio del `mmproj` permite transcribir clips (validado con LibriSpeech) y procesar notas de voz dentro de un pipeline propio.
- Procesamiento de documentos escaneados: combinacion de vision y texto para extraer y resumir contenido de capturas o fotografias, con la ventaja de que todo el procesamiento ocurre en la maquina local.
- Prototipado e investigacion en entornos con poca VRAM: Q4_K_M (5,34 GB) permite experimentar con un modelo multimodal de 7,5B en una RTX 3080 Laptop, el mismo hardware usado por el autor para los benchmarks.
- Despliegue en CPU o aceleradores no NVIDIA: los ficheros funcionan con los backends Metal, Vulkan y CPU de llama.cpp, utiles para equipos Apple Silicon o servidores sin GPU.
- Evaluacion de fidelidad de cuantizaciones: los datos de KL y coincidencia de token publicados sirven como referencia para decidir que precision usar en produccion segun el presupuesto de memoria.

## Benchmarks y rendimiento

Los datos publicados no son benchmarks de tareas estandar, sino metricas de fidelidad de la cuantizacion frente al BF16 sobre 12 prompts propios (8 en ingles, 4 en chino), con generacion greedy de hasta 64 tokens (725 en total) y evaluacion teacher-forced en `llama-server` sobre CUDA (RTX 3080 Laptop). El criterio de aprobacion del autor es KL <= 0,01 nats y coincidencia del token mas probable >= 90 %.

| Precision | Tamano | Diferencia de pesos vs BF16 | KL de chat | Mismo top token | Veredicto |
|---|---|---|---|---|---|
| F16 | 15,05 GB | identicos a BF16 | 0,00001 | 100,0 % | pasa |
| BF16 | 15,05 GB | referencia | - | - | referencia |
| Q8_0 | 8,03 GB | 0,56 % | 0,0006 | 99,6 % | pasa |
| Q6_K | 6,22 GB | 1,86 % | 0,0020 | 99,4 % | pasa |
| Q5_K_M | 5,76 GB | 2,71 % | 0,0054 | 97,9 % | pasa |
| Q4_K_M | 5,34 GB | 4,43 % | 0,0181 | 97,5 % | experimental (supera el umbral de KL 0,01) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero mas el `mmproj` (990,4 MB) y el contexto. Q8_0 ronda los 9 GB; Q6_K, unos 7,2 GB; Q5_K_M, unos 6,8 GB; Q4_K_M, unos 6,3 GB; F16/BF16, unos 16 GB. Son estimaciones a partir de los tamanos publicados, no cifras oficiales.
- GPU recomendadas: RTX 3080 Laptop es el hardware validado por el autor para los benchmarks; cualquier GPU con al menos 8 GB de VRAM puede ejecutar Q5_K_M o Q6_K. Para F16 se necesita una GPU de 16 GB o mas (por ejemplo, A100, H100 o RTX 4090).
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con las cuantizaciones Q5_K_M, Q6_K o Q4_K_M; Q8_0 requiere unos 10 GB.
- Opciones de despliegue: llama.cpp `b12621` o superior (`llama-server`), con backends Metal, CUDA, Vulkan y CPU. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponible. El autor solo indica que los benchmarks se ejecutaron en una RTX 3080 Laptop.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni de sus parametros, contexto o rendimiento). Como referencia interna, la unica comparacion posible es entre las propias precisiones de esta publicacion, recogida en la tabla de benchmarks: Q6_K y Q5_K_M superan el criterio de fidelidad del autor con un ahorro de mas del 60 % de espacio frente a F16, mientras que Q4_K_M queda marcada como experimental por su KL de 0,0181.

## Limitaciones y advertencias

- Q4_K_M no cumple el criterio de calidad del propio autor (KL 0,0181 frente al umbral de 0,01) y debe tratarse como experimental en produccion.
- En Q5_K_M y Q4_K_M, llama.cpp mantiene ambas tablas de embeddings a 6 bits (4,1B de los 7,5B parametros), de modo que solo 3,4B estan a 5 o 4 bits; por eso estos ficheros apenas son mas pequenos que Q6_K.
- No hay informacion sobre sesgos, idiomas soportados oficialmente ni riesgo de alucinacion mas alla de lo inherente a un modelo de lenguaje; la evaluacion multilingue del autor se limita a 4 prompts en chino.
- La longitud de contexto no esta documentada en esta ficha; conviene consultar la model card del modelo base antes de disenar aplicaciones con contextos largos.
- La licencia declarada es Apache 2.0 con enlace a la licencia de Gemma 4; es responsabilidad del usuario revisar los terminos de uso de Gemma 4 antes de un uso comercial, ya que la model card original no se reproduce integra aqui.
- Estos ficheros son una cuantizacion de terceros: para casos donde la fidelidad sea critica, la referencia es el BF16 original de Google.
- El fichero `mmproj` es imprescindible para imagen y audio; sin el, el modelo solo procesa texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/moonbox-dev/gemma-4-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper referenciado (arxiv:2607.02770): https://arxiv.org/abs/2607.02770
