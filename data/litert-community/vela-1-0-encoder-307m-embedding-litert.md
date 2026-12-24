# litert-community/Vela-1.0-Encoder-307M-Embedding-LiteRT

## Resumen

Vela-1.0-Encoder-307M-Embedding-LiteRT es la conversion a LiteRT y LiteRT-LM del modelo de embeddings de frases Vela-1.0-Encoder-307M-Embedding, publicado por la comunidad litert-community a partir del original de vllm-sr. Se trata de un encoder ModernBERT de 22 capas y 307 millones de parametros que produce vectores de 768 dimensiones mediante mean pooling y normalizacion L2, con soporte de truncado Matryoshka entre 64 y 768 dimensiones.

El modelo resuelve la generacion de embeddings de frases y la recuperacion semantica directamente en dispositivos moviles y otros entornos de borde, gracias a su exportacion en formato `.tflite` para LiteRT y `.litertlm` para LiteRT-LM. Es relevante ahora porque permite ejecutar busqueda semantica y similitud de frases en moviles Android (Galaxy S26, Pixel 8a) aprovechando las unidades NPU y GPU, con latencias de 6,8 ms por texto de hasta 64 tokens en la NPU del Galaxy S26 segun la model card.

El repositorio incluye varias variantes por ventana estatica de contexto (64, 128, 256 y 512 tokens) y dos formas de grafo: una para CPU que acepta identificadores de token y otra para GPU/NPU que recibe embeddings de entrada y una tabla de tokens en float16. La conversion preserva la precision numerica del modelo original con una fidelidad de coseno superior a 0,999 en todos los textos evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder, 22 capas, atencion alterna global y sliding-window (±64), RoPE YaRN |
| Parametros totales | 307M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens maximos (ventanas estaticas de 64, 128, 256 y 512) |
| Tipos de cuantizacion | float16 unicamente en esta conversion (pesos float16, activaciones float32); se probo int8 y se descarto por perdida de precision |
| Idiomas soportados | multilingue (evaluado en ingles, espanol, japones y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tflite` (LiteRT), `.litertlm` (LiteRT-LM) y tabla `tok_embeddings_fp16.bin` |

## Arquitectura y entrenamiento

El modelo base es un encoder ModernBERT de 22 capas con dimension de embedding de 768, atencion alterna entre capas globales y capas de ventana deslizante de +-64, y RoPE con tablas YaRN proporcionadas por el editor original como constantes. La salida se obtiene mediante mean pooling seguido de normalizacion L2, ambos integrados en el propio grafo de LiteRT, de modo que el vector devuelto coincide con el que produce sentence-transformers para el mismo texto. Emplea el tokenizador de Gemma de 256 000 tokens y soporta truncado Matryoshka (prefijos de 64 a 768 dimensiones) sin reentrenar.

La conversion se realizo con litert-torch 0.10.0 y litert-converter 0.5.0.dev20260912, trazando directamente el encoder y cuantizando solo los pesos a float16 con ai-edge-quantizer. Se aplico una reescritura numerica en las LayerNorms de las capas 12 a 21 y la norm final (calculo sobre x·2^-6 y eps·2^-12) y en las capas 9 a 11 (x·2^-2) para evitar desbordamientos en float16, manteniendo la equivalencia exacta en float32. Ademas, el pooling se expresa como multiplicacion, suma y rsqrt en lugar de una seleccion condicional que el delegado GPU rechaza. Se descarto cuantizar a int8 tanto la tabla de tokens (error de coseno hasta 0,7 % en frases cortas) como los pesos FC (suelo de coseno 0,964). No consta informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de embeddings de frases normalizados L2 de 768 dimensiones con mean pooling integrado en el grafo.
- Similitud semantica y busqueda por recuperacion (pipeline sentence-similarity).
- Truncado Matryoshka entre 64 y 768 dimensiones para reducir costes de almacenamiento y calculo.
- Soporte multilingue (evaluado en ingles, espanol, japones y chino sobre PAWS-X y STS-B v2).
- Ejecucion en CPU, GPU y NPU en dispositivos Android mediante LiteRT y LiteRT-LM.
- Integracion con la API `EmbeddingEngine` de LiteRT-LM, que inserta automaticamente los tokens especiales y normaliza la salida.
- No dispone de generacion de texto, tool calling, modo de razonamiento ni capacidades de vision o audio, al ser un encoder de embeddings puro.

## Casos de uso

- Busqueda semantica en aplicaciones moviles Android: el modelo permite indexar y consultar documentos en el dispositivo usando la NPU (6,8 ms por texto de hasta 64 tokens en el Galaxy S26), sin enviar datos a la nube.
- Clasificacion de intenciones en asistentes de voz: con embeddings de 64 dimensiones (Matryoshka) se pueden comparar transcripciones frente a prototipos de intencion con baja latencia y consumo minimo de memoria.
- Deteccion de duplicados y deduplicacion de contenido en pipelines de ingestion: la similitud de coseno sobre vectores de 768 dimensiones permite agrupar articulos, comentarios o tickets repetidos antes de almacenarlos.
- Sistemas de recomendacion de contenido breve: los embeddings de titulos o descripciones se comparan en tiempo real frente a un catalogo de productos o noticias para ofrecer recomendaciones en el dispositivo.
- Moderation y filtrado de texto multilingue: la comparacion de frases de usuario contra listas de ejemplos etiquetados permite detectar contenido problematico en ingles, espanol, japones y chino.
- Recuperacion aumentada de contexto (RAG) en entornos de borde: integrado en LiteRT-LM, el modelo actua como retriever sobre bases documentales pequeñas en dispositivos sin conectividad o con restricciones de privacidad.
- Agrupamiento de resenas y comentarios de clientes: los embeddings permiten clustering semantico offline en un servidor o en movil para resumir temas recurrentes sin entrenamiento adicional.

## Benchmarks y rendimiento

Los datos disponibles no son benchmarks estandar contra otros modelos, sino metricas de fidelidad de la conversion frente al modelo de referencia en float32:

| Medida | Resultado |
|---|---|
| Coseno minimo vs referencia (Mac CPU, todas las ventanas) | >= 0,99977 (float32: >= 0,99999977) |
| Concordancia top-1 en recuperacion | 100 % en 1 738-1 873 consultas por ventana |
| Spearman de pares (pares de coseno) | 0,9999995 |
| Spearman STS-B v2 | +0,000004 respecto a la referencia |
| Coseno en NPU del Galaxy S26 | >= 0,9994 |
| Coseno en GPU de S26 y Pixel 8a (FP32) | >= 0,99997 |
| nDCG@10 en SciFact (busqueda, S26/Pixel 8a/Mac) | 0,48633-0,48813 frente a 0,48581 de float32 |
| Latencia de embedding en NPU del Galaxy S26 | 6,8 ms para hasta 64 tokens |
| Paquete LiteRT-LM (`EmbeddingEngine`) | coseno >= 0,99977 en el conjunto completo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, MTEB, etc.) comparando este modelo frente a alternativas en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los ficheros `.tflite` para CPU ocupan entre 614 y 616 MB; los ficheros para GPU/NPU ocupan 221-223 MB mas una tabla de tokens de 393 MB (total ~616 MB); el paquete `.litertlm` pesa 624 MB. La memoria en ejecucion ronda los 600-700 MB por copia cargada.
- GPU recomendadas: no se especifican; el modelo esta orientado a ejecucion en NPU y GPU de moviles (Galaxy S26, Pixel 8a) y a CPU en Mac/PC.
- Cabe en dispositivos moviles de gama alta con NPU (S26, Pixel 8a) y en tarjetas consumer con capacidades GPU estandar; no consta soporte en GPU de stack CUDA con LiteRT.
- Opciones de despliegue: LiteRT (`.tflite` con el runtime de LiteRT 2.2.0) y LiteRT-LM 0.18.0; para el modelo original en servidor se usaria sentence-transformers o transformers con el modelo base vllm-sr/Vela-1.0-Encoder-307M-Embedding.
- Latencia: 6,8 ms por texto de hasta 64 tokens en la NPU del Galaxy S26; en CPU Mac con todas las ventanas la fidelidad es >= 0,99977 pero no se reporta latencia exacta. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato de despliegue |
|---|---|---|---|---|---|
| Vela-1.0-Encoder-307M-Embedding-LiteRT | 307M | 512 tokens | multilingue | Apache 2.0 | LiteRT / LiteRT-LM |
| vllm-sr/Vela-1.0-Encoder-307M-Embedding (modelo base) | 307M | 512 tokens | multilingue | Apache 2.0 (segun repositorio base) | PyTorch / sentence-transformers |
| Alternativas de embeddings ModernBERT de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos frente a otros modelos de embeddings en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es exclusivamente un encoder de embeddings; no genera texto ni admite tool calling, agentes o razonamiento multi-paso.
- Contexto maximo de 512 tokens con ventanas estaticas: los textos mas largos se truncan, y elegir una ventana mayor que la necesaria incrementa el coste de computo.
- La tokenizacion debe realizarse con el `tokenizer.json` del repositorio (post-procesador que inserta `<bos>` = 2 y `<eos>` = 1) y el texto debe recortarse antes, ya que un espacio final se convierte en el token `▁`.
- Los pesos son float16; el uso de int8 en la tabla de tokens o en los pesos FC degrada la precision (coseno 0,9929 y 0,964 respectivamente) y no esta soportado en esta conversion.
- La precision en NPU de moviles puede ser ligeramente inferior (coseno >= 0,9994 en el Galaxy S26) que en CPU/GPU (>= 0,99997).
- Sesgos conocidos del modelo base: no se documentan en la informacion disponible; cualquier uso sensible deberia validarse con datos propios.
- Riesgo de alucinacion no aplicable al no generar texto, pero la busqueda semantica puede devolver resultados erroneos en queries ambiguas o fuera de dominio.
- Licencia Apache 2.0 permite uso comercial con atribucion; verificar las condiciones del modelo base vllm-sr/Vela-1.0-Encoder-307M-Embedding.
- Dependencia de LiteRT 2.2.0 y LiteRT-LM 0.18.0; versiones anteriores del runtime pueden no soportar los grafos o el paquete `.litertlm`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Vela-1.0-Encoder-307M-Embedding-LiteRT
- Modelo base: https://huggingface.co/vllm-sr/Vela-1.0-Encoder-307M-Embedding
- LiteRT (documentacion): no disponible
- LiteRT-LM: no disponible
- Paper o blog adicional: no disponible en la informacion proporcionada
