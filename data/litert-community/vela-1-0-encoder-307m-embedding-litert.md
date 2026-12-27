# litert-community/Vela-1.0-Encoder-307M-Embedding-LiteRT

## Resumen
Vela-1.0-Encoder-307M-Embedding-LiteRT es la conversion a LiteRT (`.tflite`) y LiteRT-LM (`.litertlm`) del modelo de embeddings multilingue vllm-sr/Vela-1.0-Encoder-307M-Embedding, un encoder ModernBERT de 22 capas con dimension de embedding de 768, publicado por la comunidad litert-community. El modelo original, y por tanto esta conversion, convierte texto en vectores normalizados de 768 dimensiones (con soporte Matryoshka de 64 a 768) para tareas de similitud semantica y recuperacion (sentence-similarity), con el tokenizador de Gemma de 256 000 entradas. Esta variante LiteRT esta pensada para ejecucion en dispositivo (Android, iOS/macOS via GPU/NPU): se distribuye como ficheros `.tflite` con ventanas estaticas de 64, 128, 256 y 512 tokens, ademas de un paquete `.litertlm` para `EmbeddingEngine`. Su relevancia es practica: permite hacer generacion de embeddings localmente en telefonos con la misma salida que sentence-transformers, con un coste medido de 6,8 ms para 64 tokens en la NPU de un Galaxy S26 y con una fidelidad numerica frente a la referencia en float32 documentada (coseno >= 0,99977 en todo el conjunto de comprobacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (22 capas, atencion alterna global / ventana deslizante +-64, RoPE con tablas YaRN) + mean pooling + L2 normalization |
| Parametros totales | 307M (segun nombre del modelo base); pesos cuantizados a float16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas estaticas de 64, 128, 256 y 512 tokens (four `.tflite` / `encoder_64/128/256/512`) |
| Tipos de cuantizacion | float16 (weights-only en los `.tflite`, activaciones float32); no se usa int8 (rechazado por perdida de precision) |
| Idiomas soportados | multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | `.tflite` (LiteRT), `.litertlm` (LiteRT-LM), tabla de embeddings en `tok_embeddings_fp16.bin` (float16, [256000,768]) |

## Arquitectura y entrenamiento
El modelo base es un encoder ModernBERT de 22 capas con dimension de embedding de 768, entrenado (por el autor original, vllm-sr) como sentence embedder multilenguaje con tokenizador Gemma de 256 000 tokens. La atencion alterna capas globales con capas de ventana deslizante de +-64 tokens y usa tabs RoPE de tipo YaRN incluidas como constantes en el grafo. La salida se construye con mean pooling y normalizacion L2 dentro del grafo, de modo que el vector resultante coincide con el que produce sentence-transformers para el mismo texto. La revision del modelo base convertida es `290318fd`. No se dispone de datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) en la informacion proporcionada.

La conversion se hizo con litert-torch 0.10.0 y litert-converter 0.5.0.dev20260912 para LiteRT 2.2.0 y LiteRT-LM 0.18.0. Los pesos de las capas fully connected y la tabla de tokens pasan a float16 (decuantizados al cargar) mientras las activaciones permanecen en float32. Para evitar desbordes en float16, los LayerNorms de las capas 12-21 y el norm final se calculan sobre `x·2^-6` (epsilon·2^-12) y las capas 9-11 sobre `x·2^-2`; esta reescritura es exacta en float32 y mantiene finitos los caminos GPU con almacenamiento float16. Existen dos formas de grafo: una forma de un solo fichero para CPU (toma `input_ids` + `attention_mask`) y una forma `_embeds_` para GPU y NPU que recibe `inputs_embeds` tras consultar la tabla en el host, porque el delegado GPU no acepta una tabla de tokens float16 dentro del grafo. El pooling se escribe como multiply/sum/rsqrt en lugar de un select enmascarado (`SELECT_V2` con condicion broadcast), que el delegado tambien rechaza. Se probo int8 y se descarto: la cuantizacion de la tabla a int8 mueve frases cortas hasta un 0,7 % en coseno (suelo 0,9929) y los pesos int8 de las FC degradan el coseno hasta 0,964.

## Capacidades
- Generacion de embeddings de frase de 768 dimensiones, normalizados L2, para similitud semantica y recuperacion (pipeline `sentence-similarity`).
- Matryoshka: vectores truncables de 64 a 768 dimensiones.
- Multilingue (etiqueta `multilingual`; se comprueba con PAWS-X en en, es, ja y zh).
- Mean pooling y normalizacion integrados en el grafo, con salida identica a sentence-transformers.
- Salida determinista y finita en todas las comprobaciones; mascara de atencion operativa (truncar 5 tokens cambia el vector).
- Ejecucion en dispositivo: CPU (`.tflite` de un fichero), GPU/NPU (`_embeds_` + tabla de tokens) y encapsulado LiteRT-LM con `EmbeddingEngine` que inserta `bos`/`eos` y normaliza.
- No soporta generacion de texto, razonamiento, tool calling ni agentes: es un encoder de embeddings.

## Casos de uso
- Busqueda semantica local en movil: indexar y consultar embeddings de hasta 512 tokens enteramente en la NPU/GPU del telefono (6,8 ms para 64 tokens en la NPU del Galaxy S26), sin enviar texto a servidor.
- Clasificacion y clustering de textos por similitud: usar los embeddings como entrada a un clasificador ligero o a KMeans/UMAP en aplicaciones de Android/macOS con latencia de milisegundos.
- Deduplicacion de contenidos en apps offline: comparar cosenos de frases cortas con ventana de 64/128 tokens para detectar duplicados o casi-duplicados sin red.
- Deteccion de similitud en recuperacion aumentada (RAG) en dispositivo: generar representaciones de fragmentos y de consultas para re-ranking local antes de escalar a un modelo mayor en servidor.
- Soporte de busqueda multilingue en apps de notas o correo: el encoder procesa en, es, ja y zh (validado en PAWS-X) con el mismo espacio vectorial, adecuado para buscar notas mezclando idiomas.
- Verificacion de pares y matching de formularios duplicados: comparar dos frases y decidir equivalencia semantica con thresholds de coseno; util para validacion de datos en el borde.
- Filtrado previo de contenido en el dispositivo: embeddings para detectar textos repetitivos, spam o duplicados antes de subirlos a un backend, reduciendo trafico.

## Benchmarks y rendimiento
Datos de fidelidad frente a la referencia (sentence-transformers 5.1.2, transformers 4.57.6, CPU float32) recogidos en la model card:

| Prueba / entorno | Metrica | Resultado |
|---|---|---|
| Galaxy S26, NPU, ventana de 64 tokens | Latencia de embedding | 6,8 ms |
| Mac CPU, todos los ficheros (windows 64-512) | Coseno minimo frente a referencia | >= 0,99977 |
| Mac CPU, todos los ficheros | Top-1 agreement | 100 % (1 738-1 873 consultas por ventana) |
| Mac CPU | Spearman de pares vs referencia | 0,9999995 |
| Mac CPU, STS-B v2 | Spearman vs referencia | +0,000004 (0,811867 vs 0,811864 en 1 362 pares) |
| Galaxy S26 NPU (subconjuntos de 140-497 textos) | Coseno minimo | >= 0,9994 |
| Galaxy S26 y Pixel 8a GPU (FP32) | Coseno minimo | >= 0,99997 |
| Galaxy S26 y Pixel 8a CPU | Coseno minimo | >= 0,99997 |
| LiteRT-LM `EmbeddingEngine`, conjunto completo | Coseno minimo | >= 0,99977 |
| Busqueda SciFact en S26/Pixel 8a/Mac GPU | nDCG@10 (referencia float32 = 0,48581) | 0,48633-0,48813 |
| Control sin tokens especiales (engine) | Coseno | 0,31 (falla; confirma que la engine anade bos/eos) |

No se han publicado resultados de benchmarks comparativos con modelos de embedding de terceros en la informacion disponible. Conjunto de comprobacion: PAWS-X test (en 300 pares, es/ja/zh 100 cada uno), STS-B v2 test (1 362 pares) y concatenaciones para las ventanas 128/256/512, 4 184 textos en total.

## Requisitos de hardware
- Inferencia en movil: ficheros `.tflite` de 614-616 MB (forma de un fichero para CPU) o `vela_L*_embeds_fp16.tflite` de 221-223 MB + tabla `tok_embeddings_fp16.bin` de 393 MB (forma para GPU/NPU). Paquete `.litertlm` de 624 MB.
- GPU/NPU recomendadas: NPU del Galaxy S26 (medido 6,8 ms por 64 tokens) y GPU del Galaxy S26, Pixel 8a y Metal en Mac (todos los operadores acelerados con la forma `_embeds_`). En Mac CPU funciona tambien con la forma de un fichero.
- No hay datos de VRAM estimada para GPU de escritorio tipo A100/H100 ni se evaluan en la model card; tampoco hay datos de rueda de cuantizacion GGUF/Ollama ni vLLM, TGI o llama.cpp (el formato es LiteRT).
- Despliegue: `litert` (Python/Android), LiteRT-LM 0.18.0 via `EmbeddingEngine` con los encoders 64/128/256/512 y tokenizer del repo, o `sentence-transformers` solo para la referencia float32 del modelo original.
- Latencia y throughput: 6,8 ms por texto de hasta 64 tokens en NPU del Galaxy S26; resto de tiempos de latencia no disponibles.

## Comparativa con modelos similares
No se han publicado comparativas con modelos de embedding equivalentes (por ejemplo, alternativas multilingues en formato Core ML / TFLite) en la informacion proporcionada. Se ofrece la comparacion interna de las formas de distribucion del propio modelo:

| Forma | Destino | Tamano | Entrada | Salida |
|---|---|---|---|---|
| `vela_L{64,128,256,512}_fp16.tflite` | CPU | 614-616 MB | `input_ids` int32 [1,L], `attention_mask` float32 [1,L] | `embedding` float32 [1,768] |
| `vela_L{64,128,256,512}_embeds_fp16.tflite` + `tok_embeddings_fp16.bin` | GPU / NPU | 221-223 MB + 393 MB | `inputs_embeds` float32 [1,L,768], `attention_mask` | `embedding` float32 [1,768] |
| `Vela-1.0-Encoder-307M-Embedding_fp16.litertlm` | LiteRT-LM `EmbeddingEngine` | 624 MB | texto | embedding normalizado, con bos/eos insertados |

## Limitaciones y advertencias
- La ventana maxima de tokens es 512; los textos mas largos deben truncarse o partirse (el propio modelo original no tiene contexto mayor disponible en la ficha).
- La tokenizacion debe hacerse con el `tokenizer.json` del repo (post-procesador que anade bos=2 y eos=1) y hay que recortar el texto antes: sentence-transformers trunca antes de tokenizar y un espacio final genera un token `▁` aislado.
- Solo float16 es valido para produccion: las pruebas con int8 fueron rechazadas por perdida de precision (coseno minimo 0,9929 en tabla de tokens; 0,964 en pesos FC).
- El delegado GPU no acepta la forma de un solo fichero; si se ejecuta en GPU/NPU hay que usar los ficheros `_embeds_` y hacer la consulta de tabla en el host.
- Es un encoder de embeddings, no un modelo generativo: no se espera el comportamiento de lenguajes ni de chat, y no hay datos de sesgos auditados.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la calidad de recuperacion depende mucho de los 768 dimensiones y de la ventana: en frases cortas con ventana 64 es donde el autor valida mejor el rendimiento.
- Licencia apache-2.0: uso comercial permitido; sin restricciones adicionales documentadas en la ficha. Conviene citar autor original vllm-sr y la conversion de litert-community.
- El modelo no incluye datos de entrenamiento, composicion del corpus ni auditorias de sesgo en la informacion proporcionada; no disponibles.

## Enlaces
- Hugging Face (conversion LiteRT): https://huggingface.co/litert-community/Vela-1.0-Encoder-307M-Embedding-LiteRT
- Modelo base original: https://huggingface.co/vllm-sr/Vela-1.0-Encoder-307M-Embedding
- LiteRT (documentacion y runtime): https://ai.google.dev/edge/litert
- LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Papers, repos y blogs adicionales: no disponibles en la informacion proporcionada.
