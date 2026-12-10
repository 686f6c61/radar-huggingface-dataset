# keras/paraphrase_mpnet_base_v2

## Resumen

`paraphrase_mpnet_base_v2` es un preset de KerasHub que empaqueta los pesos del modelo de embeddings de frases `paraphrase-mpnet-base-v2` de sentence-transformers, originalmente construido sobre la arquitectura MPNet publicada por Microsoft. MPNet es un encoder transformer que combina el enmascarado de tokens de BERT con el modelado de lenguaje permutado de XLNet en un unico objetivo de preentrenamiento, lo que le permite capturar dependencias bidireccionales manteniendo coherencia en la prediccion.

Este preset concreto es un fine-tune sobre datos de parafrasis: transforma frases y parrafos cortos en vectores densos de 768 dimensiones pensados para mineria de parafrasis, clustering y busqueda semantica. A diferencia de `all_mpnet_base_v2`, los vectores que devuelve no estan normalizados L2, un detalle relevante a la hora de calcular similitudes.

Su interes practico esta en que permite usar el modelo dentro del ecosistema Keras 3 (JAX, PyTorch o TensorFlow como backend) sin depender de PyTorch ni de la libreria sentence-transformers, lo que simplifica el despliegue en pipelines ya construidos sobre Keras. El checkpoint tiene 108,89 M de parametros y el repositorio ocupa unos 0,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MPNet (transformer encoder, 12 capas, 768 dimensiones) |
| Parametros totales | 108,89 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; en el preset NLI los inputs se truncan a 75 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base de sentence-transformers esta orientado principalmente a ingles) |
| Licencia | Apache 2.0 (pesos); Apache 2.0 (codigo Keras) |
| Formato de pesos | no disponible (pesos cargables via KerasHub; tamano de repo 0,4 GB) |

## Arquitectura y entrenamiento

MPNet es un encoder transformer de 12 capas y 768 dimensiones ocultas que unifica los objetivos de BERT (masked language modeling) y XLNet (permuted language modeling): en lugar de enmascarar tokens de forma independiente, predice tokens enmascarados condicionados a una permutacion del resto, lo que aporta tanto contexto bidireccional como dependencia entre las predicciones. Sobre esa base, sentence-transformers aplica mean pooling para obtener un unico vector por frase.

Este preset concreto (`paraphrase_mpnet_base_v2`) es un fine-tune sobre datos de parafrasis. La model card indica que devuelve vectores de 768 dimensiones sin normalizar, a diferencia de `all_mpnet_base_v2`, que se entrena con mas de mil millones de pares de frases y si normaliza L2. No se detalla en la informacion disponible el numero exacto de pares de entrenamiento ni la composicion del dataset de parafrasis, ni si hubo etapas de RLHF o DPO (no aplicables en un encoder de embeddings).

## Capacidades

- Generacion de embeddings de frases y parrafos cortos en vectores densos de 768 dimensiones.
- Similitud semantica entre frases mediante producto escalar o coseno sobre los embeddings.
- Mineria de parafrasis: identificar pares de frases con significado equivalente.
- Clustering de textos por similitud semantica.
- Busqueda semantica: indexar pasajes y recuperar los mas relevantes para una consulta.
- Recuperacion de documentos (retrieval) para pipelines RAG, siempre que se gestione la ausencia de normalizacion L2.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Busqueda semantica en documentacion interna: indexar los fragmentos de la base de conocimiento con `encode_documents` y codificar la consulta del usuario con `encode_text`; ordenar por similitud para devolver los pasajes mas relevantes.
- Mineria de parafrasis en catalogos de preguntas frecuentes: agrupar preguntas equivalentes formuladas de forma distinta para deduplicar el corpus antes de alimentar un chatbot.
- Deduplicacion de articulos o tickets de soporte: calcular la matriz de similitud entre embeddings y fusionar los elementos por encima de un umbral, reduciendo ruido en la base de datos.
- Clustering de resenas o feedback de usuarios: agrupar opiniones semanticamente cercanas para detectar temas recurrentes sin etiquetado previo.
- Recuperacion para RAG en ingles: usar el preset como retriever en un pipeline de preguntas y respuestas, teniendo en cuenta que los vectores no estan normalizados y conviene normalizarlos antes de comparar.
- Filtrado de near-duplicates en pipelines de datos de entrenamiento: comparar pares de frases y descartar los que superen un umbral de similitud para evitar contaminacion del dataset.
- Integracion en aplicaciones Keras 3 multi-backend: desplegar el embedder en el mismo stack (JAX, PyTorch o TensorFlow) que el resto del modelo, sin anadir dependencias de PyTorch ni de sentence-transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 0,5 GB solo para los pesos (108,89 M de parametros); con activaciones y batch pequeno, menos de 1 GB en la mayoria de configuraciones.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en CPU para cargas moderadas.
- GPU recomendadas para alto throughput: A100, H100 o L4 para procesar lotes grandes de frases en produccion.
- Opciones de despliegue: KerasHub con backend JAX, PyTorch o TensorFlow; exportacion a otros runtimes no documentada en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension del embedding | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `keras/paraphrase_mpnet_base_v2` | 108,89 M | 768 | no disponible | Apache 2.0 | KerasHub / Hugging Face |
| `sentence-transformers/paraphrase-mpnet-base-v2` | ~109 M | 768 | no disponible | Apache 2.0 | sentence-transformers / Hugging Face |
| `sentence-transformers/all-mpnet-base-v2` | ~109 M | 768 | no disponible | Apache 2.0 | sentence-transformers / Hugging Face |
| `keras/all_mpnet_base_v2` (mismo repo Keras) | 108,89 M | 768 (normalizado L2) | no disponible | Apache 2.0 | KerasHub |

La diferencia principal frente a `all-mpnet-base-v2` es el dataset de fine-tune (pares de frases frente a parafrasis) y la normalizacion de salida. Frente a alternativas mas ligeras como MiniLM no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un encoder de embeddings: no genera texto, no razona y no soporta tool calling ni agentes.
- Los vectores de este preset no estan normalizados L2; si se usa similitud coseno conviene normalizarlos antes para evitar sesgos por magnitud.
- El modelo esta orientado principalmente a ingles; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La longitud de contexto no se especifica; en el preset NLI hermano los inputs se truncan a 75 tokens, lo que sugiere truncamientos agresivos en frases largas.
- Riesgo de falsos positivos en mineria de parafrasis con umbrales bajos; calibrar el umbral sobre datos propios.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base original de Microsoft MPNet y de sentence-transformers.
- No se han publicado benchmarks especificos para este preset en la informacion disponible; las cifras del modelo original de sentence-transformers pueden no trasladarse exactamente.

## Enlaces

- Hugging Face: https://huggingface.co/keras/paraphrase_mpnet_base_v2
- Documentacion de la API MPNet en KerasHub: https://keras.io/keras_hub/api/models/mpnet/
- Model card de referencia (sentence-transformers): https://huggingface.co/sentence-transformers/all-mpnet-base-v2
- Guia de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos en KerasHub: https://keras.io/keras_hub/upload/
- Repositorio MPNet de Microsoft: https://github.com/microsoft/MPNet
- Documentacion de sentence-transformers: https://www.sbert.net/
- Keras: https://keras.io/
- Keras 3: https://keras.io/keras_3/
