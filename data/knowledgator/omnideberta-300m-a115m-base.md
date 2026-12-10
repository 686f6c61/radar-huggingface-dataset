# knowledgator/OmniDeBERTa-300M-A115M-Base

## Resumen

OmniDeBERTa-300M-A115M-Base es un codificador multimodal desarrollado por Knowledgator Engineering que unifica texto, imagen y audio en una sola arquitectura DeBERTa-v2. A diferencia de los enfoques habituales que combinan torres independientes por modalidad (una para texto, otra para vision, otra para audio), este modelo comparte cada capa de atencion entre las tres modalidades y utiliza un experto feed-forward distinto por modalidad, con enrutamiento fijo. El resultado es un modelo de 300M de parametros totales del que solo 115M se activan por token procesado.

El modelo resuelve tres tareas con los mismos pesos: genera embeddings en el espacio vectorial de EmbeddingGemma-2, describe imagenes, transcribe voz y segmenta regiones de imagen a partir de una frase. Todo ello sin decodificador autorregresivo: la generacion se realiza por relleno iterativo de mascaras sobre el propio encoder, lo que reduce coste computacional frente a arquitecturas encoder-decoder.

Es relevante ahora porque demuestra que un unico encoder eficiente puede sustituir a las torres especializadas por modalidad manteniendo calidad competitiva: alcanza 3,6% y 7,3% WER en LibriSpeech test-clean y test-other (cerca de Whisper small.en) y 79,0 CIDEr zero-shot en NoCaps, con licencia Apache 2.0 y un peso de repositorio de 1,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 con un experto feed-forward por modalidad (texto, imagen, audio), enrutamiento fijo |
| Parametros totales | 301.441.064 (300M redondeado) |
| Parametros activos | 115M por token (excluye la tabla de embeddings de palabras de 32,8M) |
| Longitud de contexto | Hasta 8192 tokens de texto; imagenes 256x256 (256 parches de 16x16); audio hasta 60 s |
| Tipos de cuantizacion | No especificados en la model card; pesos en safetensors (float32 recomendado en los ejemplos) |
| Idiomas soportados | Ingles (texto y voz) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere trust_remote_code) |

Detalles adicionales de arquitectura: 16 capas, hidden de 768, FFN de 3072 por experto, 12 cabezas de atencion. Embedding de 768 dimensiones, normalizado L2, leido en el token `[EMBED]`. Tokenizador DeBERTa-v3 con 128.100 tokens. Audio a 16 kHz mono, log-mel de 128 bins, un token cada 40 ms. Cabezas: word head (MLM y generacion), segmentation y box heads (1,0M). Tokens de tarea: `[EMBED]`, `[DESCRIBE]`, `[TRANSCRIBE]`, `[SEGMENT]`.

## Arquitectura y entrenamiento

El modelo parte del tronco DeBERTa-v2 con atencion desenredada y posiciones relativas, y lo extiende con un esquema de mezcla de expertos de grano grueso: cada capa contiene un unico modulo de atencion compartido por todas las modalidades y un experto feed-forward independiente para texto, imagen y audio. El enrutamiento es fijo, determinado por la modalidad del token, no aprendido. Los tokens de texto, los parches de imagen (con posiciones relativas 2-D) y las tramas de audio comparten las mismas capas de atencion, de modo que un mismo conjunto de pesos puede embeber, decidir y escribir.

La generacion no usa decodificador: `generate` escribe mediante relleno iterativo de mascaras. El prompt va seguido de huecos enmascarados y cada pasada del encoder rellena el hueco mas confiable entre los abiertos mas a la izquierda (16 para una transcripcion, 4 para un caption, 48 huecos para captions por defecto). La decodificacion es voraz y el texto termina en el primer `[SEP]`. El modelo se distribuye como Base preentrenado; los Embedders de la familia (300M, 170M y 100M) se obtienen por fine-tuning y destilacion a partir de el. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque menciona destilacion hacia el espacio de embeddings de EmbeddingGemma-2. El proyecto incluye kernels GPU fusionados en el repositorio FlashDeBERTa.

## Capacidades

- Generacion de embeddings multimodales de 768 dimensiones, normalizados L2, en el espacio vectorial de EmbeddingGemma-2.
- Descripcion de imagenes (image captioning) mediante el token de tarea `[DESCRIBE]`.
- Transcripcion de voz en ingles mediante `[TRANSCRIBE]`, con clips de hasta 60 s.
- Segmentacion de imagen guiada por texto: dada una frase, produce mascara y cajas de las regiones nombradas.
- Entrada mixta: texto, imagenes y clips de audio en una misma secuencia.
- Recuperacion imagen-texto y audio-texto (image-text-retrieval, audio-text-retrieval) a partir de los embeddings.
- Extraccion de caracteristicas de texto, imagen y audio (feature-extraction).
- Similitud semantica de frases (sentence-similarity).
- No soporta tool calling ni function calling; no es un modelo conversacional ni de razonamiento multi-paso.
- No dispone de modo thinking ni de capacidades de audio generativo mas alla de la transcripcion.

## Casos de uso

- Busqueda multimodal en un catalogo: indexar imagenes y descripciones con los embeddings del modelo y recuperar por similitud coseno en un unico espacio vectorial compartido con texto.
- Generacion automatica de pies de foto: procesar lotes de imagenes con la tarea `describe` para poblar metadatos de una biblioteca de medios sin depender de un modelo generativo grande.
- Transcripcion de audio a texto en ingles: usar la tarea `transcribe` sobre clips de hasta 60 s para notas de voz o fragmentos de reunion, con calidad cercana a Whisper small.en.
- Segmentacion guiada por lenguaje: dado un prompt textual ("cat"), obtener mascaras y cajas para tareas de anotacion asistida o recorte automatico en edicion de imagen.
- Recuperacion audio-texto: embeber clips de voz y consultas escritas para localizar fragmentos concretos dentro de un archivo de audio indexado.
- Preentrenamiento base para ajuste fino: partir de este checkpoint para entrenar clasificadores o Embedders especializados, como hace la propia familia con los modelos Embedder y Discriminator.
- Deteccion de tokens sustituidos: usando el checkpoint Discriminator de la familia (derivado de este Base) para tareas de deteccion de anomalias textuales o aumentacion de datos.

## Benchmarks y rendimiento

| Tarea / benchmark | Resultado | Referencia |
|---|---|---|
| LibriSpeech test-clean (WER) | 3,6% | Cercano a Whisper small.en |
| LibriSpeech test-other (WER) | 7,3% | Cercano a Whisper small.en |
| NoCaps (CIDEr, zero-shot) | 79,0 | Seleccion entre seis candidatos |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de benchmarks de embeddings tipo MTEB para este checkpoint Base.

## Requisitos de hardware

- VRAM estimada: los ejemplos de la model card usan float32; con 300M de parametros el peso en fp32 ronda 1,2 GB, mas activaciones. En fp16/bf16 baja a unos 0,6 GB de pesos. La VRAM total depende de la longitud de secuencia y del tamano de lote.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en fp16 con lotes pequenos; A100 o H100 para lotes grandes o secuencias de hasta 8192 tokens.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070 o superiores; incluso en GPUs de 8 GB con lotes moderados.
- Opciones de despliegue: transformers con `trust_remote_code=True` (unica via documentada); los kernels fusionados estan en FlashDeBERTa. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniDeBERTa-300M-A115M-Base | 300M totales / 115M activos | 8192 tokens texto; imagen 256x256; audio 60 s | Texto, imagen, audio | Apache 2.0 | Hugging Face |
| Whisper small.en | 244M | 30 s de audio | Audio | MIT | Hugging Face / OpenAI |
| EmbeddingGemma-2 | No disponible en la informacion | No disponible | Texto (referencia de espacio vectorial) | No disponible en la informacion | No disponible en la informacion |

La comparacion directa con EmbeddingGemma-2 solo es posible en calidad de embeddings: la model card indica que el Embedder-300M derivado es mas fuerte que este Base para embeddings puros, y que los Embedders destilados se miden contra EmbeddingGemma-2 en el grafico de compromiso calidad/parametros activos. No hay datos de benchmarks comparativos adicionales en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles, tanto en texto como en voz; no hay capacidades multilingues.
- La generacion es por relleno de mascaras con decodificacion voraz; no es un modelo conversacional ni adecuado para generacion abierta de texto largo.
- Riesgo de alucinacion en captions y transcripciones: al no haber decodificador autorregresivo con verificacion, los huecos se rellenan por confianza local, lo que puede producir descripciones plausibles pero incorrectas.
- La segmentacion depende de la calidad del prompt textual y de la resolucion fija de 256x256; objetos pequenos pueden perderse.
- El audio esta limitado a clips de 60 s y a 16 kHz mono; no se documenta manejo de audio estereo ni de otras frecuencias.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; conviene auditar antes de desplegar en produccion.
- No se documentan sesgos especificos ni composicion del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye como Base preentrenado; para produccion se recomienda evaluar los Embedders afinados de la familia.
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, lo que limita las opciones de despliegue estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/knowledgator/OmniDeBERTa-300M-A115M-Base
- Paper: https://arxiv.org/abs/2612.11176
- Coleccion OmniDeBERTa: https://huggingface.co/collections/knowledgator/omnideberta-6b16979f305fbb0d598921eb
- Embedder-300M: https://huggingface.co/knowledgator/OmniDeBERTa-300M-A115M-Embedder
- Embedder-170M: https://huggingface.co/knowledgator/OmniDeBERTa-170M-A60M-Embedder
- Embedder-100M: https://huggingface.co/knowledgator/OmniDeBERTa-100M-A30M-Embedder
- Discriminator-300M: https://huggingface.co/knowledgator/OmniDeBERTa-300M-A115M-Discriminator
- Kernels GPU fusionados (FlashDeBERTa): https://github.com/Knowledgator/FlashDeBERTa
- Web del desarrollador: https://knowledgator.com
