# keras/all_mpnet_base_v2

## Resumen

`keras/all_mpnet_base_v2` es la implementación en KerasHub del modelo de embeddings de frases `sentence-transformers/all-mpnet-base-v2`, un encoder transformer MPNet publicado originalmente por Microsoft. Lo relevante de esta ficha no es el modelo en sí, sino el hecho de que el equipo de Keras lo distribuye como preset nativo dentro del ecosistema KerasHub, lo que permite cargarlo con una sola línea de código y ejecutarlo indistintamente sobre backends JAX, TensorFlow o PyTorch.

MPNet combina el enmascaramiento de tokens de BERT con la modelización de lenguaje permutada de XLNet en un único objetivo de preentrenamiento. La variante `all_mpnet_base_v2` es un fine-tune de sentence-transformers sobre más de mil millones de pares de frases, con pooling de media y salida de vectores L2-normalizados de 768 dimensiones.

Es relevante para desarrolladores que ya trabajan con KerasHub y quieren incorporar búsqueda semántica o similitud de frases sin salir del ecosistema Keras, o que necesitan portar el modelo a entornos donde solo hay TensorFlow o JAX disponibles. No es un modelo generativo: es exclusivamente un encoder de embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder MPNet (12 capas, 768 dimensiones, pooling de media) |
| Parametros totales | 108,89 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite del encoder MPNet); en el preset NLI los inputs se truncan a 75 tokens |
| Tipos de cuantizacion | no disponible (el repo no publica variantes cuantizadas) |
| Idiomas soportados | no disponible en la model card (el modelo original está entrenado mayoritariamente en inglés) |
| Licencia | Apache 2.0 (pesos y código Keras) |
| Formato de pesos | no disponible explícitamente; el repo ocupa 0,4 GB y se carga vía KerasHub (`from_preset` o `hf://`) |

## Arquitectura y entrenamiento

MPNet es un encoder transformer de 12 capas y 768 dimensiones ocultas que unifica dos objetivos de preentrenamiento: el masked language modeling de BERT y el permuted language modeling de XLNet. La innovación clave es que predice tokens enmascarados condicionados a una permutación de la secuencia, lo que aporta información posicional más rica que BERT puro sin el coste de un decoder autoregresivo.

La variante `all_mpnet_base_v2` parte de los pesos preentrenados de MPNet y se afina con sentence-transformers sobre más de mil millones de pares de frases (fuentes tipo NLI, pares de paráfrasis y datasets de QA). El pooling es de media sobre los tokens y la salida se normaliza L2, de modo que la similitud coseno es directamente el producto escalar. Los presets hermanos `nli_mpnet_base_v2` y `paraphrase_mpnet_base_v2` usan los mismos 108,89 M de parámetros pero se afinan sobre NLI y paráfrasis respectivamente, y devuelven vectores sin normalizar.

## Capacidades

- Generación de embeddings densos de 768 dimensiones para frases y párrafos cortos.
- Búsqueda semántica: ranking de pasajes por similitud coseno frente a una consulta.
- Similitud de frases por pares dentro de un lote.
- Clustering de textos y minería de paráfrasis.
- Detección de duplicados y near-duplicates semánticos.
- Normalización L2 de las salidas (en el preset `all_mpnet_base_v2`), lo que simplifica el cálculo de similitud.
- Carga del backbone y del tokenizador por separado para tareas de fine-tuning posteriores.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo causal.
- Capacidades multilingües: no declaradas en la model card.

## Casos de uso

- Búsqueda semántica en documentación interna: indexar los fragmentos de una base de conocimiento como vectores de 768 dimensiones y recuperar los más próximos a la consulta del usuario mediante similitud coseno. Adecuado por su ventana de 512 tokens y su entrenamiento sobre mil millones de pares.
- Deduplicación de tickets de soporte: agrupar incidencias por similitud de embeddings para detectar problemas repetidos antes de asignarlos a un agente.
- Clustering de reseñas o feedback de producto: agrupar opiniones por temática sin etiquetas previas usando las representaciones del encoder.
- Minería de paráfrasis en corpus de entrenamiento: detectar pares de frases con el mismo significado para construir datasets de aumento de datos o de evaluación.
- Filtro de similitud en pipelines RAG ligeros: como primer recuperador barato antes de un reranker más costoso, aprovechando que el modelo cabe en CPU.
- Sistemas de recomendación de contenido textual: calcular la afinidad entre el perfil del usuario (texto) y los artículos candidatos mediante similitud de embeddings.
- Moderación de duplicados en foros: comparar mensajes nuevos contra un histórico de mensajes ya moderados para señalar repeticiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de KerasHub remite a la model card original de sentence-transformers para benchmarks, pero no incluye cifras propias.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en FP32 (108,89 M de parámetros), menos de 0,3 GB en FP16.
- GPU recomendadas: cualquier GPU moderna; el modelo es pequeño y no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1 GB de VRAM; también funciona en CPU con latencia aceptable para lotes pequeños.
- Opciones de despliegue: KerasHub (`MPNetTextEmbedder.from_preset`), con backend JAX, TensorFlow o PyTorch. Al ser un encoder estándar, también puede servirse con los pesos originales de sentence-transformers en entornos Python habituales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keras/all_mpnet_base_v2 | 108,89 M | 512 tokens | 768 (normalizado) | Apache 2.0 | KerasHub, preset nativo |
| sentence-transformers/all-mpnet-base-v2 | ~109 M | 512 tokens | 768 (normalizado) | Apache 2.0 | Hugging Face, sentence-transformers |
| sentence-transformers/all-MiniLM-L6-v2 | ~22 M | 256 tokens | 384 (normalizado) | Apache 2.0 | Hugging Face, sentence-transformers |

La diferencia principal frente a `all-mpnet-base-v2` original es el envoltorio: mismos pesos, distinto runtime (KerasHub vs sentence-transformers). Frente a `all-MiniLM-L6-v2`, el modelo MPNet es unas cinco veces más grande y ofrece mayor calidad de embedding a cambio de más cómputo y una ventana de contexto mayor (512 frente a 256 tokens). No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Es un encoder de embeddings, no un modelo generativo: no produce texto ni responde preguntas por sí mismo.
- Ventana de contexto limitada a 512 tokens; los textos más largos deben truncarse o dividirse en fragmentos.
- El preset `nli_mpnet_base_v2` trunca los inputs a 75 tokens, lo que puede degradar la calidad en frases largas.
- Idioma: la model card no declara idiomas soportados; el modelo original está entrenado principalmente en inglés, por lo que el rendimiento en castellano no está garantizado.
- Riesgo de sesgo: al entrenarse sobre pares de frases de la web, puede heredar sesgos presentes en esos datos; la model card no documenta mitigaciones.
- Riesgo de similitud espuria: frases con solapamiento léxico pero significado distinto pueden puntuar alto; se recomienda validar umbrales con datos propios.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar la model card original de sentence-transformers por si hubiera condiciones adicionales sobre los datos de entrenamiento.
- El repo tiene solo 31 descargas y 0 likes en el momento de la consulta: es un preset reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/keras/all_mpnet_base_v2
- Model card original de sentence-transformers: https://huggingface.co/sentence-transformers/all-mpnet-base-v2
- Repositorio MPNet de Microsoft: https://github.com/microsoft/MPNet
- Documentación de la API MPNet en Keras: https://keras.io/keras_hub/api/models/mpnet/
- Guía de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guía de publicación de modelos en KerasHub: https://keras.io/guides/keras_hub/upload/
- Licencia de KerasHub: https://github.com/keras-team/keras-hub/blob/master/LICENSE
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Documentación de sentence-transformers: https://www.sbert.net/
