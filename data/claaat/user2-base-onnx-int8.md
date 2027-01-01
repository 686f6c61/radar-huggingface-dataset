# claaat/USER2-base-onnx-int8

## Resumen

USER2-base-onnx-int8 es una version cuantizada a int8 en formato ONNX del modelo de embeddings de frases deepvk/USER2-base, publicada por el usuario claaat. Su proposito es ejecutar busqueda semantica y generacion aumentada por recuperacion (RAG) sobre textos en ruso sin necesidad de GPU, reduciendo el peso del modelo de 596 MB a 161 MB manteniendo, segun la model card, el 99,1 % y el 99,8 % de la calidad de busqueda en dos pruebas internas en ruso.

El modelo genera embeddings de 768 dimensiones mediante pooling por media y normalizacion L2, y emplea prefijos obligatorios `search_query:` y `search_document:` para distinguir consultas de documentos. Se distribuye con licencia Apache 2.0 y es compatible con Sentence Transformers, FastEmbed, LangChain, transformers.js y ONNX Runtime en Python puro, sin codigo remoto.

Es relevante porque permite desplegar pipelines de recuperacion en entornos con CPU, incluidos navegador y edge, con un modelo derivado de una familia ModernBERT bilingue y sin coste de licencia para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder), segun las etiquetas del repositorio; detalles completos no disponibles |
| Parametros totales | no disponible (peso ONNX int8 de 161 MB; el modelo base tiene ~596 MB en el formato original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado configurado en el ejemplo de tokenizers: `enable_truncation(512)`) |
| Tipos de cuantizacion | int8 (ONNX quantized); el pipeline de transformers.js usa `dtype: "q8"` |
| Idiomas soportados | ruso (`ru`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`), con `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base, deepvk/USER2-base, es un encoder de la familia ModernBERT orientado a generar embeddings de frases. La version publicada aqui no reentrena pesos: es una cuantizacion a int8 del checkpoint original exportada a ONNX, con un fichero `model_quantized.onnx` de 161 MB frente a los 596 MB del modelo sin cuantizar. La salida es un vector de 768 dimensiones obtenido por pooling de media sobre el `last_hidden_state` con mascara de atencion, seguido de normalizacion L2.

No se publica informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni el uso de tecnicas como RLHF, DPO o destilacion en la informacion disponible. La cuantizacion emplea el flujo estandar de ONNX Runtime para int8 y, segun la model card, consigue entre 1,3 y 1,4 veces mas velocidad que el fichero ONNX completo ejecutando en un CPU con 12 hilos. El modelo requiere prefijos de tarea `search_query:` y `search_document:` en la entrada, tal como se indica en la model card.

## Capacidades

- Generacion de embeddings de texto en ruso de 768 dimensiones para similitud semantica.
- Busqueda semantica por similitud coseno entre consultas y documentos.
- Recuperacion de documentos para pipelines RAG.
- Clasificacion y agrupamiento de textos mediante embeddings (feature-extraction).
- Ejecucion en CPU con ONNX Runtime, sin GPU y sin codigo remoto.
- Integracion con Sentence Transformers (backend ONNX), FastEmbed, LangChain (InMemoryVectorStore) y transformers.js en JavaScript.
- Compatible con servidores text-embeddings-inference y endpoints compatibles (segun etiquetas del repositorio).
- No soporta generacion de texto, tool calling, agentes ni vision: es un modelo exclusivamente de extraccion de caracteristicas.

## Casos de uso

- Busqueda semantica en una base de documentacion rusa: se indexan los documentos como `search_document: ...` y se consulta con `search_query: ...`; el modelo cabe en CPU y permite desplegar el buscador en un contenedor sin GPU.
- RAG para un chatbot interno sobre manuales en ruso: el pipeline de LangChain con `HuggingFaceEmbeddings` y `InMemoryVectorStore` recupera los fragmentos mas relevantes antes de pasarlos a un LLM generador.
- Moderacion y duplicidad de contenido: se comparan embeddings de publicaciones para detectar textos casi identicos o duplicados en un foro en ruso.
- Clasificacion zero-shot de tickets de soporte: se calculan los centros de clase para cada categoria y se asigna cada ticket a la categoria con mayor similitud coseno.
- Busqueda en navegador o aplicacion web con transformers.js: el modelo se ejecuta en el cliente con `dtype: "q8"`, sin enviar documentos a un servidor.
- Sistemas de recomendacion de articulos: se generan embeddings de titulos y resumenes y se ordenan candidatos por similitud con el historial del usuario.
- Deduplicacion de un corpus de entrenamiento en ruso: se calculan embeddings por lotes en CPU y se aplican umbrales de similitud coseno para eliminar documentos repetidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo aporta dos metricas comparativas internas frente al ONNX sin cuantizar:

| Metrica | Valor |
|---|---|
| Retencion de calidad en prueba 1 (ruso) | 99,1 % |
| Retencion de calidad en prueba 2 (ruso) | 99,8 % |
| Velocidad frente al ONNX completo (CPU, 12 hilos) | 1,3x a 1,4x |
| Tamano del fichero | 161 MB frente a 596 MB |

Los nombres y la naturaleza de las dos pruebas de calidad no se detallan en la informacion disponible. El ejemplo de la model card muestra puntuaciones coseno de 0,814, 0,608 y 0,553 para tres documentos de ejemplo frente a una consulta en ruso.

## Requisitos de hardware

- VRAM estimada: 0 (ejecucion en CPU con ONNX Runtime); no requiere GPU.
- GPU recomendadas: no aplica; si se usa, cualquier GPU compatible con ONNX Runtime es suficiente, pero no aporta ventaja frente a CPU para este tamano.
- Cabe en cualquier CPU de consumidor: el fichero pesa 161 MB y el ejemplo de la model card reporta 1,3-1,4x de mejora con 12 hilos.
- Opciones de despliegue: Sentence Transformers con backend ONNX (`sentence-transformers[onnx]>=5.7,<6` y `transformers<4.58`), FastEmbed con modelo personalizado, LangChain, ONNX Runtime en Python puro, transformers.js en JavaScript y servidores text-embeddings-inference.
- Latencia y throughput: no disponibles de forma absoluta; la model card solo indica la mejora relativa de 1,3 a 1,4 veces frente al ONNX completo en CPU con 12 hilos.
- Limitacion practica: la longitud de secuencia esta limitada a 512 tokens, lo que acota el coste por documento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento en ruso | Disponibilidad |
|---|---|---|---|---|---|---|
| claaat/USER2-base-onnx-int8 | no disponible (161 MB ONNX int8) | 512 tokens | ruso | Apache 2.0 | 99,1-99,8 % de la calidad del base | Hugging Face |
| deepvk/USER2-base (base) | no disponible (596 MB) | 512 tokens | ruso | Apache 2.0 | referencia completa | Hugging Face |
| Otras alternativas de embeddings en ruso | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye modelos comparables adicionales con datos verificables, por lo que no se pueden rellenar cifras de terceros.

## Limitaciones y advertencias

- Solo admite ruso; las entradas en otros idiomas no tienen garantia de calidad y los prefijos `search_query:` y `search_document:` son obligatorios para obtener resultados correctos.
- La longitud de contexto esta limitada a 512 tokens: los documentos largos deben fragmentarse antes de generar el embedding.
- Es un encoder de embeddings: no genera texto ni sigue instrucciones, por lo que no sirve como modelo generativo.
- Riesgo de alucinacion no aplica directamente al no generar texto, pero una recuperacion deficiente en RAG puede hacer que un LLM posterior responda con informacion irrelevante.
- Al ser una cuantizacion int8, puede existir una perdida menor de precision no medida en todos los dominios; la model card solo reporta dos pruebas internas.
- No se publica informacion sobre sesgos del modelo base ni sobre el dataset de entrenamiento, por lo que no se puede evaluar su comportamiento en dominios sensibles.
- La licencia Apache 2.0 permite uso comercial con atribucion; no obstante, la model card no incluye avisos adicionales sobre datos derivados ni sobre el uso de terceros.
- La instalacion con Sentence Transformers 6 no funciona junto a su parte ONNX en diciembre de 2026 segun la model card: se recomienda la version 5.x o usar FastEmbed u ONNX Runtime directamente.
- El tokenizer debe configurarse con truncado a 512 tokens y `pad_id=50283` en el ejemplo de uso en Python puro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/claaat/USER2-base-onnx-int8
- Modelo base: https://huggingface.co/deepvk/USER2-base
- Libreria Sentence Transformers: no disponible en la informacion proporcionada
- FastEmbed: no disponible en la informacion proporcionada
- transformers.js (`@huggingface/transformers`): no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
