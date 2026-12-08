# alivecat/gte-multilingual-reranker-base-mnn-w4e4

## Resumen

gte-multilingual-reranker-base-mnn-w4e4 es una conversion cuantizada a 4 bits del modelo Alibaba-NLP/gte-multilingual-reranker-base, un cross-encoder multilingue disenado para la reordenacion (reranking) de pasajes candidatos en tareas de recuperacion de informacion. La conversion la ha realizado el usuario alivecat y esta empaquetada para el runtime MNN (Mobile Neural Network) de Alibaba, con pesos de grafo y embeddings de tokens a 4 bits. El modelo original lo desarrollo el equipo Alibaba-NLP.

El modelo resuelve el segundo estadio del pipeline RAG clasico: dado un par consulta-pasaje, produce un logit de clasificacion que indica la relevancia del pasaje para la consulta. A diferencia de los bi-encoders, el cross-encoder procesa conjuntamente consulta y pasaje, lo que mejora la precision del ranking a costa de mayor coste computacional por par. Esta version cuantizada busca reducir el peso (el repositorio ocupa 0,2 GB) y el coste de inferencia para despliegues en entornos con recursos limitados.

La relevancia actual radica en que permite ejecutar un reranker multilingue de calidad en dispositivos o infraestructuras donde un modelo en fp32 resultaria inviable, manteniendo la licencia permisiva Apache 2.0 del modelo original. La arquitectura subyacente es un transformer encoder de tipo XLM-RoBERTa con cabeza de clasificacion, y el paquete fija por defecto 512 tokens por par, aunque la arquitectura original soporta hasta 8192 tokens segun memoria disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo XLM-RoBERTa con cabeza de clasificacion (cross-encoder), convertido a grafo MNN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens por par por defecto en el paquete; hasta 8192 tokens segun arquitectura original, sujeto a memoria |
| Tipos de cuantizacion | W4E4 (pesos de grafo a 4 bits y embeddings de tokens a 4 bits, `embeddings_int4.bin`) |
| Idiomas soportados | multilingue (vocabulario ordenado de XLM-RoBERTa); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MNN (`llm.mnn`, `llm.mnn.weight`, `embeddings_int4.bin`, `tokenizer.mtok`, `llm_config.json`, `manifest.json`) |

## Arquitectura y entrenamiento

El modelo base es un cross-encoder multilingue construido sobre la arquitectura XLM-RoBERTa, con una cabeza de clasificacion que emite un logit de relevancia por cada par consulta-pasaje. El paquete cuantizado conserva esa topologia: el grafo se distribuye como `llm.mnn` con pesos externos en `llm.mnn.weight`, la tabla de embeddings de tokens en `embeddings_int4.bin` y el tokenizador en `tokenizer.mtok`. La configuracion del modelo se define en `llm_config.json` y `manifest.json` registra la revision de origen, los ajustes de conversion y los digests SHA-256.

La conversion se realizo con MNN 3.6.0 aplicando cuantizacion a 4 bits tanto en los pesos del grafo como en los embeddings de tokens, con la fusion de transformers desactivada. El checkpoint se convirtio sin entrenamiento adicional, por lo que las capacidades de ranking son las del modelo original de Alibaba-NLP. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Reordenacion de pasajes: puntua pares consulta-pasaje y permite ordenar candidatos por logit de relevancia descendente.
- Cross-encoding: procesa conjuntamente consulta y pasaje, capturando interacciones finas que un bi-encoder no modela.
- Multilingue: hereda el vocabulario y la cobertura linguistica de XLM-RoBERTa del modelo base.
- Integracion en pipelines RAG: actua como segunda etapa tras un retriever (BM25, bi-encoder, busqueda vectorial).
- Contexto configurable: 512 tokens por par por defecto, ampliable hasta 8192 tokens en la arquitectura original segun memoria.
- Despliegue en runtime MNN: orientado a entornos con recursos limitados, incluidos dispositivos moviles o edge.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso: es un modelo discriminativo de ranking, no un LLM generativo.

## Casos de uso

- RAG de documentacion tecnica: tras recuperar los N pasajes mas similares con un bi-encoder, el reranker reordena y selecciona los mas relevantes antes de pasarlos al LLM generador, mejorando la precision de las respuestas citadas.
- Busqueda empresarial multilingue: en un buscador interno con documentos en varios idiomas, el cross-encoder puntua pares consulta-documento y ordena resultados por relevancia real, no solo por similitud vectorial.
- Atencion al cliente con base de conocimiento: se reordena el catalogo de articulos de ayuda para que el agente o el chatbot reciba los fragmentos mas pertinentes a la consulta del usuario, reduciendo respuestas fuera de contexto.
- Filtrado de resultados en motores de busqueda vertical: en buscadores de productos, inmuebles o contenido editorial, el reranker refina el orden de los candidatos recuperados por la primera etapa.
- Moderacion y deduplicacion semantica: puntuar pares de textos para detectar duplicados o contenido muy similar en corpus multilingues, usando el logit como medida de afinidad.
- Evaluacion de calidad de retrieval en investigacion: como componente de referencia para medir mejoras de recall y precision en experimentos de recuperacion de informacion.
- Despliegue en edge o movil: gracias a la cuantizacion W4E4 y al runtime MNN, puede ejecutarse en dispositivos con memoria limitada donde un modelo fp32 no cabria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de tareas de ranking (NDCG, MRR) para esta conversion cuantizada, ni comparaciones con el modelo base en fp32.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,2 GB, por lo que la inferencia cuantizada a 4 bits requiere del orden de unos pocos cientos de MB de memoria, dependiendo de la longitud de secuencia y del lote.
- GPU recomendadas: al ser un modelo pequeno y cuantizado, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores; tambien puede ejecutarse en CPU y en dispositivos edge mediante MNN.
- Cabe en GPU de consumo: si, con amplio margen, dado el tamano del paquete.
- Opciones de despliegue: runtime MNN (obligatorio para este formato); para el modelo base en otros formatos, las alternativas habituales serian vLLM, TGI o llama.cpp, aunque no se documentan en esta ficha.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| gte-multilingual-reranker-base-mnn-w4e4 | no disponible | 512 por defecto (hasta 8192) | MNN W4E4 | Apache 2.0 | Conversion cuantizada para MNN |
| Alibaba-NLP/gte-multilingual-reranker-base | no disponible | hasta 8192 | safetensors (modelo base) | Apache 2.0 | Modelo original en precision completa |
| BAAI/bge-reranker-v2-m3 | no disponible | no disponible | safetensors, ONNX | Apache 2.0 | Reranker multilingue alternativo de BAAI |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | no disponible | 512 | safetensors | Apache 2.0 | Reranker en ingles, mas ligero |

Los datos de parametros y contexto de los modelos alternativos no se han verificado en la informacion proporcionada; se indican como no disponibles para no inventar cifras.

## Limitaciones y advertencias

- Es un modelo discriminativo de ranking: no genera texto ni mantiene conversaciones, por lo que no debe usarse como LLM.
- La cuantizacion a 4 bits puede degradar ligeramente la calidad del ranking frente al modelo base en fp32; no se han publicado metricas que cuantifiquen esa perdida.
- El limite por defecto de 512 tokens por par puede truncar pasajes largos; para documentos extensos hay que gestionar el troceado o aumentar el contexto si la memoria lo permite.
- La lista concreta de idiomas soportados no esta disponible; la cobertura multilingue se hereda del vocabulario XLM-RoBERTa, pero no se detalla.
- Riesgo de sesgos heredados del corpus de entrenamiento del modelo base, no documentados en la informacion disponible.
- El formato MNN es especifico del runtime de Alibaba; no es directamente compatible con vLLM, llama.cpp u Ollama sin conversion adicional.
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene revisar los avisos LICENSE, LICENSE-XLM-R.txt y NOTICE del repositorio por las obligaciones de atribucion de XLM-RoBERTa.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alivecat/gte-multilingual-reranker-base-mnn-w4e4
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-multilingual-reranker-base
- Revision de origen del modelo base: https://huggingface.co/Alibaba-NLP/gte-multilingual-reranker-base/tree/8215cf04918ba6f7b6a62bb44238ce2953d8831c
- Runtime MNN: https://github.com/alibaba/MNN
