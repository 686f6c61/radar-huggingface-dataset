# nativ-community/Muse-Glimmer-1.5-30B-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-NVFP4 es una cuantizacion en NVFP4 (4 bits, grupos de 16) del checkpoint multimodal Muse-Glimmer-1.5-30B de Meta, publicada por la comunidad nativ-community. El modelo original acepta texto, imagenes y video como entrada y genera texto, por lo que cubre tareas de image-text-to-text y video-text-to-text. La version cuantizada esta pensada para ejecutarse en Apple silicon mediante MLX-VLM (libreria `mlx`, version minima 0.8.6).

La relevancia de esta ficha radica en que permite ejecutar un modelo de 30.000 millones de parametros en hardware de consumo Apple con un peso total de 19,41 GB repartido en cuatro shards, manteniendo el encoder de vision en BF16 y cuantizando proyecciones, embeddings, cabeza de salida y adaptador de vision a 4 bits. Incluye soporte opcional de decodificacion especulativa mediante un asistente externo BF16 (DFlash-2) que anade 5,54 GB de pesos.

La licencia es Apache 2.0, con una politica de uso adicional (Muse Glimmer Usage Policy) incluida en el repositorio. No se dispone de datos sobre idiomas soportados, numero de tokens de entrenamiento ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal texto/imagen/video a texto; el nombre de arquitectura en los tags es `muse_glimmer`) |
| Parametros totales | No disponible de forma verificada (el identificador indica 30B; el recuento de parametros no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, grupos de 16) en proyecciones del modelo de lenguaje, embeddings, cabeza de salida, adaptador y proyeccion de vision; BF16 en encoder de vision y pesos de normalizacion |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con Muse Glimmer Usage Policy adicional) |
| Formato de pesos | safetensors (formato MLX), 4 shards, 19,41 GB en total |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, capas, etc.) ni los datos de entrenamiento, el numero de tokens, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO. La model card remite a la model card original de Meta (meta-models/Muse-Glimmer-1.5-30B) para los detalles de entrenamiento y evaluaciones.

Lo que si se documenta es el proceso de cuantizacion: nativ-community convirtio el checkpoint BF16 de Meta con MLX-VLM aplicando cuantizacion round-to-nearest. Las proyecciones del modelo de lenguaje, los token embeddings y la cabeza de salida se cuantizaron a NVFP4 con grupos de 16; el adaptador y la proyeccion de vision tambien a NVFP4 con grupos de 16; el encoder de vision y los pesos de normalizacion se mantuvieron en BF16. El modelo admite decodificacion especulativa opcional con un asistente BF16 (DFlash-2) que propone tokens y el modelo de 30B los verifica.

## Capacidades

- Generacion de texto a partir de prompts de texto.
- Comprension de imagenes (image-text-to-text) mediante el encoder de vision en BF16.
- Comprension de video (video-text-to-text).
- Razonamiento configurable mediante el parametro `--reasoning-effort` (por ejemplo, `low`); la model card menciona etiquetas think en el flujo de generacion.
- Generacion de codigo (el ejemplo de la model card pide una funcion Python que encuentre el primer duplicado en una lista).
- Decodificacion especulativa opcional con modelo asistente BF16.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente local en Mac con vision: ejecutar el modelo con MLX-VLM en Apple silicon para responder preguntas sobre imagenes (por ejemplo, describir una foto o extraer informacion de un diagrama) usando `--image path/to/photo.jpg`, aprovechando que el encoder de vision se mantiene en BF16 para preservar calidad.
- Analisis de video en local: pasar un clip con `--video path/to/clip.mp4` y pedir resumenes o descripciones de eventos, util en revision de material grabado sin enviar datos a la nube.
- Generacion de codigo en el editor: usar el modelo como asistente de programacion con `--temperature 0` para obtener salidas deterministas, como en el ejemplo de la model card que devuelve solo el codigo de una funcion Python.
- Prototipado de pipelines multimodales: integrar MLX-VLM en scripts de investigacion para experimentar con entradas de texto, imagen y video antes de escalar a despliegues mayores.
- Aceleracion de inferencia interactiva: activar la decodificacion especulativa con el asistente DFlash-2 BF16 para solicitudes interactivas de un solo turno, comparando latencia frente a la ejecucion sin asistente.
- Evaluacion de cuantizacion NVFP4: comparar la calidad y el uso de memoria de esta version de 19,41 GB frente al checkpoint BF16 original en tareas de vision y lenguaje, para decidir el formato de despliegue en produccion.
- Procesamiento por lotes en equipos Apple: ejecutar el modelo sin asistente para lotes grandes o prompts largos, donde la model card advierte que el modelo objetivo solo puede ser mas rapido que con decodificacion especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Peso de los pesos: 19,41 GB en cuatro shards safetensors (formato MLX). La memoria en tiempo de ejecucion depende ademas de la longitud de contexto, el tamano de lote y las entradas visuales.
- Decodificacion especulativa: el asistente BF16 anade 5,54 GB de pesos adicionales.
- Hardware objetivo: Apple silicon con MLX-VLM (version 0.8.6 o superior). No se documentan GPU NVIDIA ni CUDA en la informacion disponible.
- Cabe en GPU de consumo: no disponible de forma explicita; el modelo esta orientado a Mac con memoria unificada, y el peso de 19,41 GB condiciona el modelo de Mac necesario.
- Opciones de despliegue: MLX-VLM (`python -m mlx_vlm generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card sugiere comparar con y sin asistente en la carga de trabajo concreta, ya que en lotes grandes o prompts largos el modelo objetivo solo puede ser mas rapido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4 (esta ficha) | 30B (no verificado) | No disponible | Texto, imagen y video a texto | Apache 2.0 | Hugging Face, MLX-VLM |
| Muse-Glimmer-1.5-30B (BF16, Meta) | 30B (no verificado) | No disponible | Texto, imagen y video a texto | No disponible en esta ficha | Hugging Face |
| Muse-Glimmer-1.5-30B-assistant-BF16 (DFlash-2) | No disponible | No disponible | Asistente de decodificacion especulativa | No disponible en esta ficha | Hugging Face, MLX-VLM |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La informacion sobre arquitectura, contexto, idiomas y entrenamiento no esta disponible en esta ficha; hay que consultar la model card original de Meta para evaluaciones y limitaciones.
- El recuento de parametros no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir del identificador 30B.
- La cuantizacion NVFP4 de 4 bits puede degradar la precision respecto al checkpoint BF16 original, especialmente en tareas sensibles; no hay datos de evaluacion que cuantifiquen esa perdida.
- El encoder de vision se mantiene en BF16, por lo que el ahorro de memoria se concentra en el modelo de lenguaje y el adaptador, no en la vision.
- La decodificacion especulativa anade 5,54 GB y no siempre es mas rapida; en lotes grandes o prompts largos el modelo objetivo solo puede rendir mejor.
- La licencia Apache 2.0 va acompanada de una Muse Glimmer Usage Policy adicional que debe revisarse antes de uso comercial.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- El modelo esta orientado a MLX-VLM en Apple silicon; no se documenta soporte para otros runtimes.

## Enlaces

- Hugging Face: https://huggingface.co/nativ-community/Muse-Glimmer-1.5-30B-NVFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint BF16 de referencia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Asistente DFlash-2 BF16: https://huggingface.co/nativ-community/Muse-Glimmer-1.5-30B-assistant-BF16
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/nativ-community/muse-glimmer-15-6b29afffafedf26f492ec2dc
- Sitio de Nativ: https://runnativ.ai/
