# kiel2/Kiel-2-Poly

## Resumen

Kiel-2-Poly es un modelo de embeddings de texto multilingue publicado por el usuario kiel2 en Hugging Face, construido como un ajuste fino de `sentence-transformers/paraphrase-multilingual-mpnet-base-v2`. Su funcion es proyectar frases y parrafos en un espacio vectorial denso de 768 dimensiones optimizado para similitud semantica entre idiomas, recuperacion de informacion y agrupamiento (clustering). Se distribuye bajo la libreria `sentence-transformers` con pesos en safetensors y licencia Apache 2.0.

El modelo se apoya en una arquitectura XLM-RoBERTa (transformer encoder) con pooling por media sobre la ultima capa oculta, y una longitud maxima de secuencia de 128 tokens. Con 278 millones de parametros y un repositorio de 1,1 GB, esta pensado para tareas de busqueda semantica y comparacion de textos en entornos multilingues, no para generacion.

Su relevancia actual es limitada pero concreta: es un modelo derivado de un backbone ampliamente usado, con etiqueta "kiel-branded", 45 descargas y 0 likes en el momento de la consulta, lo que indica un uso experimental o interno mas que una adopcion comunitaria amplia. Aun asi, resulta util como referencia para quien necesite un encoder multilingue ligero con salida de 768 dimensiones y despliegue sencillo via Sentence Transformers o Text Embeddings Inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) con pooling por media |
| Parametros totales | 278.043.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | multilingue (idiomas concretos no disponibles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `SentenceTransformer` con dos modulos: un `XLMRobertaModel` para extraccion de caracteristicas (salida `last_hidden_state`) y una capa de `Pooling` con `pooling_mode: mean`, `embedding_dimension: 768` e `include_prompt: True`. La similitud entre embeddings se calcula mediante similitud coseno. La longitud maxima de secuencia es de 128 tokens, lo que limita el tratamiento de documentos largos sin troceado previo.

No se dispone de informacion sobre el proceso de entrenamiento especifico de este ajuste: no se documentan el numero de tokens, la composicion del dataset, ni si hubo tecnicas de contraste, RLHF o DPO. El modelo base, `paraphrase-multilingual-mpnet-base-v2`, procede del trabajo Sentence-BERT (Reimers y Gurevych, 2019), citado en la model card mediante el articulo arXiv 1908.10084. Tampoco se detallan innovaciones tecnicas adicionales mas alla del ajuste sobre el backbone multilingue.

## Capacidades

- Generacion de embeddings densos de 768 dimensiones para frases y parrafos.
- Similitud semantica multilingue mediante similitud coseno.
- Recuperacion de informacion (retrieval) y busqueda semantica.
- Agrupamiento (clustering) de textos por proximidad vectorial.
- Extraccion de caracteristicas (`feature-extraction`) a partir de la ultima capa oculta.
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Busqueda semantica multilingue: indexar articulos o documentos en varios idiomas y recuperar los mas cercanos a una consulta gracias a los embeddings de 768 dimensiones y la similitud coseno.
- Deteccion de duplicados y parafrasis: comparar pares de frases para identificar textos equivalentes, como en los ejemplos de la model card sobre noticias reescritas.
- Clustering de feedback de usuarios: agrupar comentarios o tickets por tematica usando la distancia entre embeddings, util para priorizar incidencias.
- Deduplicacion de datasets: filtrar registros repetidos o casi identicos en corpus multilingues antes de entrenar otros modelos.
- Sistemas de recomendacion de contenido: calcular la similitud entre la consulta del usuario y el catalogo de articulos o productos descritos en texto.
- RAG ligero con troceado: usar el modelo como retriever en pipelines de recuperacion aumentada, siempre que los fragmentos se mantengan por debajo de 128 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,1 GB para los 278 millones de parametros, mas overhead de activaciones.
- En fp16/bf16: alrededor de 0,6 GB de pesos, adecuado para GPUs consumer modestas.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia por lotes pequenos; RTX 3060, RTX 4090, A100 o H100 son validas, aunque el modelo no requiere hardware de gama alta.
- Cabe en GPU consumer: si, incluidas GTX 1660, RTX 2060 y superiores.
- Opciones de despliegue: Sentence Transformers, Text Embeddings Inference (TEI), endpoints compatibles de Hugging Face; no se documentan variantes GGUF para llama.cpp ni soporte explicito en Ollama o vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kiel-2-Poly | 278 M | 128 tokens | 768 | Apache 2.0 | Hugging Face (kiel2/Kiel-2-Poly) |
| paraphrase-multilingual-mpnet-base-v2 | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Hugging Face (modelo base) |
| Otros encoders multilingues | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es con su modelo base, `sentence-transformers/paraphrase-multilingual-mpnet-base-v2`, del que hereda arquitectura y dimension de salida. No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana de contexto muy corta (128 tokens): textos mas largos deben trocearse, lo que puede degradar la calidad de la representacion.
- Riesgo de alucinacion no aplica directamente al no ser un modelo generativo, pero si puede producir similitudes erroneas en dominios muy especializados.
- Sesgos conocidos: no disponibles; al derivar de un backbone multilingue entrenado con datos web, es previsible que herede sesgos del modelo base, aunque no se documentan.
- Idiomas soportados: se indica "multilingue" pero no se enumeran los idiomas concretos ni su cobertura.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; conviene revisar las condiciones del modelo base.
- Caveat para produccion: el modelo tiene muy poca traccion (45 descargas, 0 likes) y no se han publicado benchmarks; se recomienda validarlo en el dominio objetivo antes de desplegarlo.
- La model card enlaza a un repositorio distinto (`kieltech-models/Kiel-2-Poly`) del ID publicado (`kiel2/Kiel-2-Poly`), lo que puede indicar una publicacion duplicada o en migracion.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/Kiel-2-Poly
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-mpnet-base-v2
- Documentacion de Sentence Transformers: https://sbert.net
- Repositorio en GitHub: https://github.com/huggingface/sentence-transformers
- Paper Sentence-BERT: https://arxiv.org/abs/1908.10084
- Repositorio alternativo citado en la model card: https://huggingface.co/kieltech-models/Kiel-2-Poly
