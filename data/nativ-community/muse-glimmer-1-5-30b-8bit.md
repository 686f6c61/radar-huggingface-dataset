# nativ-community/Muse-Glimmer-1.5-30B-8bit

## Resumen

Muse-Glimmer-1.5-30B-8bit es una cuantizacion en 8 bits (afín, grupos de 64) del modelo multimodal Muse Glimmer 1.5 30B de Meta, publicada por la comunidad nativ-community en formato MLX para ejecucion en Apple Silicon. El modelo original acepta texto, imagenes y video como entrada y genera texto, por lo que cubre tareas de vision-lenguaje y video-lenguaje. Esta version cuantizada reduce el peso de los pesos del modelo de lenguaje a 8 bits mientras mantiene el codificador visual, el adaptador, la proyeccion y las normalizaciones en BF16.

La relevancia practica de esta ficha es que ofrece una via para ejecutar un modelo de 30B parametros con capacidad multimodal en equipos Apple (Mac con chip de la serie M) mediante MLX-VLM, sin necesidad de GPU NVIDIA. El repositorio ocupa 33,5 GB repartidos en 7 shards de pesos, y soporta decodificacion especulativa opcional con un modelo asistente BF16 de 5,54 GB adicionales. La licencia es Apache 2.0, con una politica de uso adicional del modelo original.

No se dispone de informacion sobre la arquitectura interna, el numero exacto de parametros activos, la longitud de contexto ni los datos de entrenamiento en la informacion proporcionada; esos datos remiten a la model card del modelo base de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal texto/imagen/video a texto; detalles internos en la model card del base) |
| Parametros totales | no disponible (el nombre indica 30B, dato no verificado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine con grupos de 64 (pesos del LM); BF16 para vision encoder, adaptador, proyeccion y normalizacion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (mas politica de uso del modelo original) |
| Formato de pesos | safetensors en MLX (7 shards, 33,44 GB en total) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento. Se sabe que el modelo original es multimodal con entradas de texto, imagen y video y salida de texto, y que esta version es una conversion del checkpoint BF16 de Meta realizada con MLX-VLM mediante cuantizacion round-to-nearest. Los pesos del modelo de lenguaje (proyecciones, embeddings de tokens y cabeza de salida) se cuantizan a 8 bits afín con grupos de 64, mientras que el codificador visual, el adaptador, la proyeccion y las normalizaciones permanecen en BF16.

Como innovacion operativa, el repositorio soporta decodificacion especulativa opcional: un modelo asistente BF16 (Muse-Glimmer-1.5-30B-assistant-BF16, 5,54 GB) propone tokens y el modelo de 30B los verifica. La model card advierte que, para lotes grandes o prompts largos, el modelo objetivo en solitario puede ser mas rapido, por lo que conviene comparar ambos comandos en la carga de trabajo concreta. No hay datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto a partir de prompts de texto.
- Comprension de imagenes (image-text-to-text): responder preguntas visuales sobre una imagen.
- Comprension de video (video-text-to-text): responder preguntas sobre un clip de video.
- Razonamiento configurable mediante el parametro `--reasoning-effort` (por ejemplo, `low`), segun los comandos de ejemplo de la model card.
- Generacion de codigo, ilustrada en los ejemplos con una funcion Python para encontrar el primer duplicado en una lista.
- Decodificacion especulativa opcional con modelo asistente BF16 para reducir latencia en peticiones interactivas.
- Ejecucion local en Apple Silicon mediante MLX-VLM (libreria `mlx-vlm>=0.8.6`).
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede generar funciones y scripts a partir de una descripcion en lenguaje natural; los ejemplos de la model card muestran generacion de codigo Python con temperatura 0, adecuado para autocompletado y consultas puntuales sin salir del equipo.
- Analisis de imagenes en local: con `--image path/to/photo.jpg` se pueden formular preguntas sobre fotografias (descripcion, extraccion de informacion, interpretacion de graficos) sin enviar datos a la nube, gracias a que el codificador visual se mantiene en BF16.
- Analisis de clips de video: con `--video path/to/clip.mp4` se pueden resumir o interrogar videos cortos, util para revision de material grabado, extraccion de eventos o descripcion de escenas.
- Prototipado de aplicaciones multimodales en Apple Silicon: desarrolladores que quieran validar flujos image-text-to-text o video-text-to-text con MLX-VLM pueden usar este checkpoint como base antes de pasar a produccion.
- Evaluacion de cuantizacion 8-bit: investigadores pueden comparar la calidad de esta version 8-bit affine frente al checkpoint BF16 original de Meta en sus propias tareas, dado que la model card documenta exactamente que componentes se cuantizaron.
- Aceleracion con decodificacion especulativa: en peticiones interactivas de un solo turno, el modelo asistente BF16 puede proponer tokens y el 30B verificarlos, reduciendo la latencia percibida; la model card sugiere comparar ambos modos segun la carga.
- Despliegue con restricciones de privacidad: al ejecutarse en local con MLX, es apto para entornos donde los datos (imagenes, video, texto) no pueden salir del dispositivo, siempre que se respete la politica de uso del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card del modelo base de Meta para detalles de evaluacion. Tampoco se proporcionan datos de latencia o throughput medidos para esta version cuantizada.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio pesa 33,44 GB en 7 shards; la model card indica que la memoria en tiempo de ejecucion depende ademas de la longitud de contexto, el tamano de lote y las entradas visuales. No se da una cifra de memoria pico concreta.
- Plataforma objetivo: Apple Silicon (Mac con chip de la serie M) mediante MLX y MLX-VLM (`mlx-vlm>=0.8.6`); no se menciona soporte para GPU NVIDIA en esta version.
- GPU recomendadas: no disponible para esta version; al ser un checkpoint MLX, el entorno natural es un Mac con memoria unificada suficiente para alojar los 33,44 GB de pesos mas el contexto y las entradas visuales.
- Modelo asistente opcional: Muse-Glimmer-1.5-30B-assistant-BF16 anade 5,54 GB de pesos si se activa la decodificacion especulativa.
- Opciones de despliegue: MLX-VLM con `python -m mlx_vlm generate`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles; la model card solo advierte cualitativamente que el asistente puede ayudar en peticiones interactivas y que el modelo objetivo solo puede ser mas rapido en lotes grandes o prompts largos.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo base en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel de disponibilidad y formato se puede contrastar con el checkpoint original:

| Modelo | Precision | Formato / runtime | Tamano de pesos | Licencia | Notas |
|---|---|---|---|---|---|
| nativ-community/Muse-Glimmer-1.5-30B-8bit | 8-bit affine (grupos de 64) en LM; BF16 en vision | MLX / MLX-VLM | 33,44 GB (7 shards) | Apache 2.0 + politica de uso | Conversion comunitaria del checkpoint de Meta |
| meta-models/Muse-Glimmer-1.5-30B | BF16 | no disponible en la informacion | no disponible | no disponible en la informacion | Checkpoint original de Meta; referencia para entrenamiento, evaluaciones y limitaciones |
| nativ-community/Muse-Glimmer-1.5-30B-assistant-BF16 | BF16 | MLX / MLX-VLM | 5,54 GB | no disponible en la informacion | Modelo asistente para decodificacion especulativa, no un modelo autonomo equivalente |

## Limitaciones y advertencias

- La cuantizacion a 8 bits puede introducir degradacion de calidad frente al checkpoint BF16 original; la model card no cuantifica esa perdida y remite a la del modelo base para evaluaciones.
- El codificador visual, el adaptador, la proyeccion y las normalizaciones permanecen en BF16, por lo que el ahorro de memoria se concentra en el modelo de lenguaje y no es proporcional a un 8-bit uniforme.
- La memoria en tiempo de ejecucion depende de la longitud de contexto, el tamano de lote y las entradas visuales; los 33,44 GB de pesos no son la cifra de memoria pico.
- La decodificacion especulativa no siempre acelera: la model card advierte que en lotes grandes o prompts largos el modelo objetivo solo puede ser mas rapido.
- La licencia Apache 2.0 va acompanada de una politica de uso adicional (Muse Glimmer Usage Policy) que debe revisarse antes de uso comercial o en produccion.
- No hay informacion disponible sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto; deben consultarse en la model card del modelo base de Meta.
- El repositorio depende de MLX y MLX-VLM, por lo que no es directamente desplegable en entornos con GPU NVIDIA sin conversion adicional.
- El recuento de descargas (39) y likes (0) es bajo, lo que sugiere poca validacion comunitaria de esta conversion concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nativ-community/Muse-Glimmer-1.5-30B-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Revision concreta del checkpoint BF16 usado: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Modelo asistente BF16: https://huggingface.co/nativ-community/Muse-Glimmer-1.5-30B-assistant-BF16
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/nativ-community/muse-glimmer-15-6b29afffafedf26f492ec2dc
- Sitio de Nativ: https://runnativ.ai/
- Licencia Apache 2.0 y politica de uso: incluidas en el repositorio como `LICENSE` y `USAGE_POLICY.md`
