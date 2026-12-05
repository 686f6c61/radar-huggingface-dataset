# CheezOne/paraphrase-multilingual-MiniLM-L12-v2-zh-ja-ko-en

## Resumen

`CheezOne/paraphrase-multilingual-MiniLM-L12-v2-zh-ja-ko-en` es una version podada del modelo de embeddings de frases `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, publicado por el usuario CheezOne. No es un modelo nuevo: es el mismo encoder BERT con la tabla de vocabulario recortada de 250.002 a 64.411 piezas, conservando unicamente las necesarias para ingles, chino, japones y coreano. Como la matriz de embeddings del vocabulario concentra la mayor parte del peso del modelo original, la poda reduce los parametros de 118M a 46M y el tamano fp32 de 471 MB a 186 MB.

El objetivo es claro: hacer viable la similitud semantica multilingue en entornos con recursos limitados, especialmente en el navegador mediante transformers.js y ONNX int8 (47 MB frente a los 118 MB de la version cuantizada de Xenova). Para estos cuatro idiomas, el autor afirma que la tokenizacion y las embeddings son identicas a las del modelo original (coseno 1.00000 en fp32), por lo que se puede sustituir directamente en pipelines existentes de busqueda semantica, deduplicacion o RAG que operen solo en en/zh/ja/ko.

Es relevante por su enfoque de ingenieria: demuestra que la poda de vocabulario es una tecnica de compresion barata y sin perdida para modelos de embeddings, con licencia Apache-2.0 que permite uso comercial, redistribucion y fine-tuning. La contrapartida es que cualquier texto fuera de los cuatro idiomas (cirilico, arabe, tailandes, devanagari, etc.) se mapea a `<unk>`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MiniLM-L12), 12 capas |
| Parametros totales | 46.373.376 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (heredada del modelo base MiniLM) |
| Tipos de cuantizacion | fp32, ONNX int8 (cuantizacion dinamica con onnxruntime) |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del MiniLM-L12 de sentence-transformers: un encoder BERT de 12 capas y dimension oculta 384, entrenado originalmente con objetivos de similitud de frases (pares parafraseados y NLI) sobre datos multilingues. Este repositorio no reentrena ni ajusta pesos: el autor aplica un script (`scripts/trim_encoder.py`) que selecciona las piezas de vocabulario a conservar, remapea los ids en `tokenizer.json`, recorta la matriz de embeddings y exporta a ONNX para cuantizarlo a int8.

Los criterios de seleccion del vocabulario fueron: mantener todas las piezas chinas, japonesas (kana) y coreanas; todas las piezas inglesas presentes en WikiText-103 (palabras vistas 3 o mas veces) o en 1,4 millones de pies de foto cortos; y todas las piezas ASCII de 3 caracteres o menos. El fichero `kept_ids.json` documenta los ids originales conservados. El autor valida que la tokenizacion es identica al original en el 100% de 360 cadenas de prueba y que las embeddings fp32 alcanzan coseno 1.00000 frente al modelo base en un conjunto mixto en/zh/ja/ko.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y busqueda vectorial.
- Extraccion de features (`feature-extraction`) con pooling de media y normalizacion L2 opcional.
- Similitud cross-lingue entre los cuatro idiomas soportados (por ejemplo, la misma pregunta en chino, japones, coreano e ingles produce vectores practicamente identicos).
- Ejecucion en navegador y Node.js mediante transformers.js con dtype `q8`.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- Integracion directa con sentence-transformers en Python.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un encoder de embeddings.

## Casos de uso

- Busqueda semantica en navegador: con el ONNX int8 de 47 MB, la aplicacion puede indexar y consultar documentos en en/zh/ja/ko sin backend, usando transformers.js y similitud coseno en el cliente.
- Deduplicacion de contenidos multilingues: agrupar articulos, resenas o fichas de producto casi identicas en los cuatro idiomas comparando embeddings normalizados.
- RAG ligero en produccion: usar el modelo como retriever en pipelines de recuperacion sobre corpus en/zh/ja/ko, con menor huella de memoria que el original (186 MB fp32 frente a 471 MB).
- Clasificacion zero-shot por similitud: asignar etiquetas comparando la embedding del texto con embeddings de descripciones de categoria, util para moderacion o triaje de tickets.
- Agrupacion de clientes por similitud de consultas: en sistemas de atencion al cliente con usuarios de Asia Oriental, agrupar preguntas equivalentes entre idiomas para enrutarlas al mismo agente.
- Deteccion de parafrasis y plagio: comparar pares de frases para detectar reformulaciones en chino, japones, coreano o ingles.
- Recomendacion de contenido: calcular similitud entre titulos o descripciones de items para sistemas de recomendacion con catalogo multilingue.
- Generacion de sprites pixel art en navegador: el autor lo usa como encoder en su demo `pixel-art-sprite-generator-demo` para mapear texto a estilos visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible, ya que no aplican a un modelo de embeddings. Las unicas metricas publicadas por el autor son de fidelidad frente al modelo original:

| Metrica | Resultado |
|---|---|
| Coseno fp32 vs original (conjunto mixto en/zh/ja/ko) | 1.00000 |
| Tokenizacion identica vs original | 100% de 360 cadenas |
| Coseno int8 ONNX vs original fp32 | 0.991–0.992 |
| Similitudes cross-lingue vs original | identicas a 3 decimales |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (186 MB de pesos mas activaciones); aproximadamente 100-150 MB en ONNX int8.
- GPU recomendadas: cualquier GPU con 2 GB o mas; funciona en CPU sin problema por el tamano reducido.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU moderna; tambien en moviles y navegadores.
- Opciones de despliegue: sentence-transformers, transformers.js (navegador/Node), ONNX Runtime, text-embeddings-inference, vLLM (compatible con modelos de embeddings), Ollama mediante conversion a GGUF (no incluida en el repo).
- Latencia y throughput: no se publican cifras; por el tamano (46M parametros, 12 capas, contexto 128) se espera latencia de milisegundos por lote pequeno en CPU y sub-milisegundo en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| CheezOne/paraphrase-multilingual-MiniLM-L12-v2-zh-ja-ko-en | 46M | 128 | en, zh, ja, ko | Apache-2.0 | safetensors, ONNX |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | 118M | 128 | 50+ idiomas | Apache-2.0 | safetensors, ONNX |
| Xenova/paraphrase-multilingual-MiniLM-L12-v2 (q8) | 118M | 128 | 50+ idiomas | Apache-2.0 | ONNX int8 (118 MB) |

La ventaja de este modelo es el menor tamano y la mayor idoneidad para navegador en los cuatro idiomas cubiertos; la desventaja es la perdida total de cobertura fuera de en/zh/ja/ko. Para corpus multilingues amplios, el modelo original sigue siendo la opcion correcta.

## Limitaciones y advertencias

- Solo cubre ingles, chino, japones y coreano; cualquier otro alfabeto (cirilico, arabe, tailandes, devanagari, etc.) se mapea a `<unk>` y produce embeddings sin sentido.
- El contexto maximo es de 128 tokens, insuficiente para documentos largos sin trocear.
- No es un modelo generativo: no responde preguntas ni razona; solo produce vectores.
- La fidelidad al original se valido en 360 cadenas de prueba; textos con vocabulario ingles poco frecuente fuera de WikiText-103 o de los pies de foto usados podrian tokenizarse de forma distinta.
- Riesgo de sesgos heredados del modelo base (asociaciones de genero, nacionalidad, etc.) en las embeddings.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda mantener la atribucion indicada por el autor.
- No se han publicado evaluaciones en tareas downstream (MTEB, retrieval, clustering) para esta version podada.
- El repositorio tiene muy pocas descargas (162) y 0 likes; no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/CheezOne/paraphrase-multilingual-MiniLM-L12-v2-zh-ja-ko-en
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Demo del autor (pixel art sprite generator): https://huggingface.co/spaces/CheezOne/pixel-art-sprite-generator-demo
- Otro modelo del autor (reranker CJK): https://huggingface.co/CheezOne/reranker-chinese-japanese-korean-small
- Otro modelo del autor (detector de PII): https://huggingface.co/CheezOne/pii-detector-chinese-japanese-korean-english-small
- Otro modelo del autor (guardrail de prompt injection): https://huggingface.co/CheezOne/prompt-injection-guard-chinese-japanese-korean-english-small
- Otro modelo del autor (sprite generator): https://huggingface.co/CheezOne/pixel-art-sprite-generator-16x16
