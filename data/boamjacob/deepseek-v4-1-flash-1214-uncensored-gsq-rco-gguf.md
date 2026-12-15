# boamjacob/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF es una cuantización en formato GGUF del modelo DeepSeek-V4.1-Flash-1214 (checkpoint 1214 de la familia Flash de DeepSeek), publicada por el usuario boamjacob y atribuida en la model card a AtomicChat como cuantizador. El paquete aplica una combinación de cuantización mixta GSQ (mixed-precision) y RCO (layouts de precisión reducida) sobre los pesos originales, y se distribuye en tres builds de 7 shards cada uno (IQ1_M, IQ2_XXS y Q2_K-Fast) con tamaños de entre 231,47 GB y 303,70 GB. El modelo base es un MoE multimodal (pipeline image-text-to-text) con licencia MIT.

La relevancia de esta publicación es práctica: permite ejecutar localmente un modelo de escala muy grande en llama.cpp mediante cuantizaciones agresivas de 1-2 bits, con métricas de fidelidad publicadas frente al modelo de referencia (acuerdo top-1 y KL medio). La variante "Uncensored" indica que se ha eliminado o reducido el filtrado de contenido del modelo original. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño total del repo es de 1.160,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts); detalles de capas y atención no disponibles |
| Parametros totales | no disponible (el recuento del repo no está verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecución usa `-c 8192` |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, Q2_K-Fast (GSQ-RCO, precisión mixta); proyector de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (7 shards por build), más `mmproj` BF16 para visión y un GGUF opcional de decodificación especulativa DSpark |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un modelo de arquitectura MoE con capacidad multimodal (entrada de imagen y texto), según los tags del repositorio (`moe`, `multimodal`, `image-text-to-text`). No se dispone de información sobre número de capas, dimensión de atención, número de expertos, tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO; la model card de esta cuantización no incluye esos datos y no se han publicado en la información disponible.

La innovación técnica de esta publicación es la cuantización GSQ-RCO con precisión mixta, que permite reducir un modelo de cientos de gigabytes a builds de 231-304 GB manteniendo una fidelidad medida frente al modelo de referencia: el acuerdo top-1 es del 81,957 % para IQ1_M, 85,202 % para IQ2_XXS y 89,611 % para Q2_K-Fast, con KL medio de 0,308283, 0,213498 y 0,101363 respectivamente. Estas métricas se calcularon sobre 12 ventanas de 4.096 tokens de texto multilingüe y cubren solo los builds originales. Se ofrece además un GGUF opcional de decodificación especulativa (DSpark) y un proyector de visión BF16 de 972 MB.

## Capacidades

- Generación de texto en modo solo texto con los 7 shards del build elegido.
- Entrada multimodal imagen-texto mediante el proyector de visión BF16 (`mmproj-DeepSeek-V4.1-Flash-1214-BF16.gguf`), que se carga con `--mmproj` en `llama-server`.
- Decodificación especulativa opcional mediante el GGUF DSpark, para reducir latencia.
- Ejecución en llama.cpp con soporte de plantilla Jinja (`--jinja`) y atención flash (`-fa on`).
- Variante "Uncensored": el filtrado de contenido del modelo base está reducido o eliminado, lo que amplía el rango de respuestas generadas.
- Capacidades de razonamiento, código, matemáticas, tool calling o agentes: no disponibles en la información proporcionada; no se documentan en la model card.

## Casos de uso

- Inferencia local de un modelo de gran escala en hardware de centro de datos: el build IQ2_XXS (248,99 GB) se ejecuta en ocho A100 de 80 GB con llama.cpp, lo que permite desplegar el modelo en infraestructura propia sin depender de una API externa.
- Procesamiento de documentos con imágenes: cargando el proyector BF16 se pueden enviar capturas, diagramas o páginas escaneadas junto con texto para tareas de extracción y descripción, aprovechando el pipeline image-text-to-text.
- Generación de texto multilingüe de alta fidelidad: las métricas de acuerdo top-1 y KL se midieron sobre texto multilingüe, por lo que el modelo es adecuado para tareas de generación y continuación de texto en varios idiomas, aunque la lista exacta de idiomas no está publicada.
- Investigación sobre cuantización extrema: los tres builds con sus métricas de fidelidad permiten estudiar el compromiso entre tamaño en disco (231-304 GB) y calidad de predicción, comparando IQ1_M, IQ2_XXS y Q2_K-Fast sobre el mismo modelo de referencia.
- Despliegue con baja latencia mediante decodificación especulativa: el GGUF DSpark opcional se usa junto al modelo principal para acelerar la generación en entornos donde la latencia es crítica.
- Experimentación con modelos sin filtrado de contenido: la variante Uncensored sirve para investigar comportamientos del modelo en dominios donde el modelo base rechaza peticiones, con la advertencia de los riesgos asociados.
- Servidor local compatible con API OpenAI: `llama-server` expone el modelo en `127.0.0.1:8956` con plantilla Jinja, lo que facilita integrarlo en herramientas que hablan el protocolo de OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas publicadas son las de fidelidad de la cuantización frente al modelo de referencia:

| Build | Tamano (7 shards) | Acuerdo top-1 | KL medio |
|---|---:|---:|---:|
| IQ1_M | 231,47 GB | 81,957 % | 0,308283 |
| IQ2_XXS | 248,99 GB | 85,202 % | 0,213498 |
| Q2_K-Fast | 303,70 GB | 89,611 % | 0,101363 |

Mediciones sobre 12 ventanas de 4.096 tokens de texto multilingüe; cubren solo los builds originales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Los tamaños en disco de los builds (231,47 GB, 248,99 GB y 303,70 GB) dan una referencia del orden de magnitud de memoria necesaria, pero no se publica una estimación de VRAM.
- GPU recomendadas: el build IQ2_XXS fue probado en ocho A100 de 80 GB. No se documentan otras configuraciones.
- GPU de consumo: no disponible; los tamaños de los builds hacen inviable su ejecución en GPU de consumo con memoria estándar.
- Opciones de despliegue: llama.cpp (`llama-server`), con `-ngl 99 -fa on -c 8192 -np 1 --jinja`; también se menciona Atomic Chat como aplicación de escritorio. No se documenta soporte de vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. La decodificación especulativa DSpark es una opción para reducir latencia, pero no se publican cifras.
- Almacenamiento: el repo completo ocupa 1.160,1 GB; cada build requiere descargar sus 7 shards y verificar los checksums SHA-256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF (este) | no disponible (MoE) | no disponible | Fidelidad de cuantización: 81,957-89,611 % top-1 | MIT | GGUF en Hugging Face; 0 descargas |
| DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF (AtomicChat) | no disponible | no disponible | no disponible | MIT | GGUF en Hugging Face |
| DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF (AtomicChat) | no disponible | no disponible | no disponible | MIT | GGUF en Hugging Face |
| DeepSeek-V4.1-Flash-1214 (modelo base, deepseek-ai) | no disponible | no disponible | no disponible | MIT | Checkpoint en Hugging Face |

No se dispone de datos de parámetros, contexto ni benchmarks del modelo base ni de los builds alternativos en la información proporcionada.

## Limitaciones y advertencias

- La variante "Uncensored" elimina o reduce el filtrado de contenido: puede generar respuestas inapropiadas o dañinas y no es adecuada para aplicaciones orientadas al público sin moderación adicional.
- Los builds de 1-2 bits tienen pérdida de fidelidad medible: IQ1_M solo reproduce el 81,957 % de las predicciones top-1 del modelo de referencia, con KL medio de 0,308283; Q2_K-Fast llega al 89,611 %.
- Las métricas de fidelidad se midieron solo sobre texto multilingüe y solo para los builds originales; el comportamiento multimodal no está cubierto por esas mediciones (las pruebas de imagen se hicieron en AD-MXFP4, no en GSQ-RCO).
- Los idiomas soportados no están documentados.
- El tamaño de los builds (231-304 GB) exige hardware de centro de datos; el ejemplo probado usa ocho A100 de 80 GB.
- El repositorio tiene 0 descargas y 0 likes, y el autor de la publicación (boamjacob) difiere del cuantizador atribuido en la model card (AtomicChat): conviene verificar la procedencia de los pesos y los checksums SHA-256 antes de usarlo en producción.
- La licencia MIT se aplica al paquete de cuantización; el modelo base también figura como MIT en la información disponible, pero conviene revisar los términos del checkpoint original de DeepSeek para uso comercial.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/boamjacob/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Checkpoint base (revisión): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Build GSQ-RCO de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Build Uncensored 1017 de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Layouts RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Métricas de fidelidad: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/blob/ba936ab8c9ed1702ff31a9425c25d002c1fb5de1/metrics.json
- Checksums SHA-256: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/blob/main/SHA256SUMS
- Licencia MIT: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/blob/main/LICENSE
- Proyector de visión BF16: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/resolve/main/mmproj-DeepSeek-V4.1-Flash-1214-BF16.gguf
- Decodificación especulativa DSpark: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/resolve/main/DeepSeek-V4.1-Flash-1214-DSpark.gguf
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Repositorio Atomic-Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- llama.cpp (revisión usada): https://github.com/ggml-org/llama.cpp/tree/a10292098171621ff1daae85e880f6db0c0aeea4
- API de AIML: https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
- Discord de AtomicChat: https://discord.gg/8wGSsvmg4V
- X (Twitter) de AtomicChat: https://x.com/atomic_chat_hq
