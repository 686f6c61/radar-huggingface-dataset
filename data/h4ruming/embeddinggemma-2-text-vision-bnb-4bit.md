# H4RUming/embeddinggemma-2-text-vision-bnb-4bit

## Resumen

EmbeddingGemma 2 text-vision 4-bit es una derivacion no oficial del modelo de embeddings `google/embeddinggemma-2`, publicada por el usuario H4RUming. Se trata de una cuantizacion en 4 bits (bitsandbytes NF4 con doble cuantizacion y dtype de computo `bfloat16`) que conserva las capacidades de embedding de texto e imagen del modelo original, pero elimina el codificador de audio y reduce drasticamente el consumo de memoria GPU. El objetivo es claro: permitir inferencia de un modelo de embeddings multimodal en GPUs con poca VRAM, incluyendo dispositivos embebidos como la Jetson Orin Nano de 8 GB.

El modelo base es un encoder de embeddings con 438,76 millones de parametros totales, disenado para tareas de recuperacion y similitud semantica (feature-extraction). Esta version concreta ocupa 0,42 GiB de memoria GPU, frente a 1,39 GiB del original, y mantiene los embeddings de texto identicos al modelo de referencia sin cuantizar (diferencia maxima 0 en la comparacion tras eliminar el audio), mientras que los embeddings de imagen presentan una fidelidad media de 0,931 en similitud coseno.

Es relevante ahora porque demuestra que la cuantizacion agresiva de un encoder multimodal puede mantener calidad casi intacta en texto y degradacion controlada en imagen, abriendo la puerta a pipelines de RAG multimodal en hardware modesto. No es un lanzamiento de Google, sino una modificacion de pesos sin reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer multimodal (embedding_gemma2) con torre de vision; sin torre de audio |
| Parametros totales | 438.760.472 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card indica que el `max_seq_length` por defecto es efectivamente ilimitado y recomienda fijarlo manualmente, p. ej. 2048) |
| Tipos de cuantizacion | 4 bits NF4 (bitsandbytes) con doble cuantizacion; tabla de embeddings de tokens en `bfloat16`; capas lineales del LM y del encoder de vision en 4 bits |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas; las mediciones incluyen recuperacion en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder de embeddings multimodal construido sobre `google/embeddinggemma-2`. Incluye un modelo de lenguaje (encoder) y un encoder de vision; la version original incorporaba ademas un codificador de audio (`audio_tower`, `embed_audio`, 304,8 M de parametros) que esta derivacion elimina por completo, ya que las entradas de texto e imagen nunca lo atraviesan.

No hubo reentrenamiento de pesos: los cambios son puramente estructurales y de cuantizacion. Las capas lineales del LM y del encoder de vision se cuantizan a 4 bits NF4 con doble cuantizacion y dtype de computo `bfloat16`, mientras que la tabla de embeddings de tokens permanece en `bfloat16`. La cuantizacion no acelera la inferencia, ya que los pesos se expanden a `bfloat16` en tiempo de computo; lo que se reduce es el uso de memoria. Se mantiene el esquema de prefijos de consulta y documento (`prompt_name`, formato `title: {title} | text: {content}`) del modelo original.

## Capacidades

- Generacion de embeddings de texto para similitud semantica, recuperacion y clustering.
- Generacion de embeddings de imagen (vision), util para recuperacion multimodal texto-imagen.
- Recuperacion cross-modal: buscar una imagen a partir de un titulo o descripcion textual.
- Soporte de prefijos de consulta y documento para optimizar tareas de retrieval.
- Formato de documento estructurado con titulo y contenido.
- Multilingue segun el modelo base (mediciones realizadas en coreano; lista oficial de idiomas no disponible).
- No soporta audio: la entrada de audio lanza `ValueError`.
- Video no probado.
- No se documenta soporte de tool calling ni de razonamiento multi-paso (es un modelo de embeddings, no generativo conversacional).

## Casos de uso

- Recuperacion de documentos (RAG) en GPUs con poca VRAM: el modelo ocupa 0,42 GiB, lo que permite ejecutar el encoder de embeddings junto con el modelo generativo en la misma GPU sin agotar memoria.
- Busqueda semantica sobre grandes volumenes de texto: con un throughput medido de 29,3 documentos/s (batch 16) en Jetson Orin Nano, es viable indexar corpus de miles de documentos en hardware embebido.
- Recuperacion multimodal de imagenes: dado el titulo de un documento, recuperar su primera pagina escaneada; la model card reporta un acierto de 0,92 frente a 0,96 de la referencia.
- Deduplicacion y clustering de contenido: agrupacion de noticias, avisos o articulos por similitud de embeddings de texto.
- Sistemas de recomendacion basados en contenido: comparar embeddings de titulos y resumenes para sugerir elementos relacionados.
- Despliegue en dispositivos de borde (edge): la Jetson Orin Nano de 8 GB es el hardware de referencia de las mediciones, lo que valida su uso en entornos con restricciones energeticas y de memoria.
- Filtrado y clasificacion zero-shot por similitud: emparejar consultas en lenguaje natural con descripciones predefinidas usando similitud coseno.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de fidelidad y recuperacion realizadas por el autor, no benchmarks estandar de la comunidad.

| Metrica | Referencia (sin audio, bf16) | Este modelo (4-bit) |
|---|---|---|
| Similitud coseno texto (minimo) | 1,000 | 0,975 |
| Similitud coseno imagenes, 24 PDF (media / minimo) | 1,000 | 0,931 / 0,875 |
| Recuperacion imagen por titulo (1 de 24) | 0,96 | 0,92 |
| Preguntas R@1 (coreano) | 0,690 | 0,667 |
| Preguntas R@10 (coreano) | 0,952 | 0,976 |
| Preguntas MRR (coreano) | 0,801 | 0,789 |
| AUC de sinonimos | 0,815 | 0,801 |
| Throughput (batch 16) | 29,7 docs/s | 29,3 docs/s |

El intervalo bootstrap del 95 % para la diferencia de MRR es [−0,062, +0,089], que incluye el cero; la muestra es pequena y los resultados deben tratarse como indicativos.

Memoria GPU por variante:

| Variante | Memoria GPU del modelo |
|---|---|
| Original | 1,39 GiB |
| Sin audio | 0,82 GiB |
| Mixta 8-bit / 4-bit | 0,49 GiB |
| Este modelo (4-bit) | 0,42 GiB |

## Requisitos de hardware

- VRAM estimada: 0,42 GiB para los pesos del modelo en 4 bits; requiere ademas memoria para activaciones y batch.
- GPU recomendadas: cualquier GPU CUDA con soporte de bitsandbytes; probado en Jetson Orin Nano 8 GB (JetPack 7.2.1, torch 2.15.0+cu132).
- Cabe en GPU de consumo: si, dado el bajo consumo de memoria; util en GPUs con 4-8 GB de VRAM.
- Requiere GPU CUDA y `bitsandbytes`; no se puede cargar en CPU.
- Opciones de despliegue: sentence-transformers (libreria declarada); no se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Throughput medido: 29,3 documentos/s con batch 16 en Jetson Orin Nano.
- Dependencias: `sentence-transformers>=6.1`, `transformers>=5.19`, torchvision, bitsandbytes, accelerate.

## Comparativa con modelos similares

| Modelo | Parametros | Memoria GPU | Calidad imagen | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (4-bit) | 438,76 M | 0,42 GiB | Similitud media 0,931 | Apache 2.0 | Menor VRAM; imagen mas degradada |
| H4RUming/embeddinggemma-2-text-vision-bnb-mixed-8bit-4bit | 438,76 M | 0,49 GiB | Similitud media 0,974 | Apache 2.0 | Mejor calidad de imagen; mismos embeddings de texto |
| google/embeddinggemma-2 (sin audio, bf16) | 438,76 M | 0,82 GiB | Referencia (1,000) | Apache 2.0 | Referencia de calidad |
| google/embeddinggemma-2 (original) | ~743,6 M (incluye audio) | 1,39 GiB | Referencia (1,000) | Apache 2.0 | Incluye codificador de audio |

## Limitaciones y advertencias

- Los embeddings de imagen son mas sensibles a la cuantizacion que los de texto; para recuperacion de imagenes se recomienda la variante mixta 8-bit / 4-bit.
- La calidad de recuperacion de imagenes se verifico solo con una muestra pequena (24 documentos PDF).
- No soporta entrada de audio (`ValueError`); la entrada de video no fue probada.
- Requiere GPU CUDA y bitsandbytes; no funciona en CPU.
- La cuantizacion no acelera la inferencia: los pesos se expanden a `bfloat16` en computo, por lo que solo se reduce la memoria.
- Es una derivacion no oficial, no un lanzamiento de Google; no ha pasado por el proceso de validacion del modelo original.
- El `max_seq_length` por defecto es efectivamente ilimitado; debe fijarse manualmente para evitar consumos de memoria inesperados.
- Las mediciones de recuperacion en coreano tienen muestras pequenas (42 preguntas, 33 pares de sinonimos) y los intervalos de confianza incluyen el cero.
- No se dispone de lista oficial de idiomas soportados; el rendimiento en idiomas distintos del coreano e ingles no esta documentado.
- Licencia Apache 2.0 permite uso comercial, pero al ser una modificacion no oficial conviene verificar la procedencia de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/H4RUming/embeddinggemma-2-text-vision-bnb-4bit
- Variante mixta 8-bit / 4-bit: https://huggingface.co/H4RUming/embeddinggemma-2-text-vision-bnb-mixed-8bit-4bit
- Modelo base: https://huggingface.co/google/embeddinggemma-2
