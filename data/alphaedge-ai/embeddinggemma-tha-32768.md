# alphaedge-ai/embeddinggemma-tha-32768

## Resumen

`embeddinggemma-tha-32768` es una version recortada (trimmed) de `google/embeddinggemma-300m`, un modelo de embeddings de texto orientado a similitud semantica y recuperacion de informacion. Lo publica el usuario `alphaedge-ai` y aplica la tecnica de trimming de vocabulario para especializarlo en tailandes (codigo de idioma `th`), reduciendo el vocabulario de 262.144 a 32.768 tokens.

El resultado es un modelo un 57,27 % mas pequeno en numero de parametros (de 307.581.696 a 131.420.928, segun la model card; los metadatos del Hub reportan 126.702.336 parametros de pesos completos) y con un repositorio de 0,5 GB. La reduccion de vocabulario elimina tokens poco relevantes para tailandes, lo que disminuye el coste de memoria y el tiempo de inferencia en tareas de embedding en ese idioma.

Es relevante porque demuestra una via practica de adaptacion de modelos de embedding multilingues a un idioma concreto sin reentrenar desde cero: se mina un corpus de 200.000 textos en tailandes del dataset `lbourdois/fineweb-2-trimming` para decidir que tokens conservar. El modelo se distribuye en formato `safetensors` y es compatible con `sentence-transformers` y `text-embeddings-inference`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (transformer encoder para embeddings, derivado de EmbeddingGemma) |
| Parametros totales | 131.420.928 segun la model card (126.702.336 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo base aparece como `base_model:quantized` en los tags) |
| Idiomas soportados | tailandes (`th`) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un modelo de representaciones de texto de Google basado en la familia Gemma 3 (`gemma3_text`) y disenado para generar embeddings de frases y documentos. Sobre esa base se aplica la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se reduce el vocabulario del tokenizador de 262.144 a 32.768 tokens (una reduccion del 87,50 %) conservando los tokens mas relevantes para tailandes.

Para decidir que tokens mantener se minaron 200.000 textos en tailandes del dataset `lbourdois/fineweb-2-trimming`. Al recortar la matriz de embeddings de entrada y la capa de salida asociada al vocabulario, el numero de parametros baja un 57,27 %. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset original ni si hubo etapas de RLHF o DPO; tampoco se detalla si tras el trimming se realizo un ajuste fino adicional.

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica (`pipeline: sentence-similarity`).
- Recuperacion de informacion y ranking de documentos mediante `encode_query`, `encode_document` y `model.similarity`.
- Soporte de busqueda semantica y clustering de textos en tailandes.
- Integracion con `sentence-transformers` y con `text-embeddings-inference` (tag `endpoints_compatible`).
- Capacidad multilingue limitada: el modelo esta especializado en tailandes; no se documenta soporte fiable para otros idiomas tras el trimming.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Busqueda semantica en tailandes: indexar un corpus de documentos en tailandes con `encode_document` y consultar con `encode_query` para recuperar los fragmentos mas relevantes por similitud coseno, aprovechando el vocabulario reducido para menor huella de memoria.
- Sistemas de preguntas y respuestas (RAG) sobre documentacion en tailandes: generar embeddings de chunks y de la pregunta del usuario para seleccionar el contexto que se pasa a un LLM generativo.
- Deduplicacion y clustering de contenidos en tailandes: agrupar noticias, resenas o tickets de soporte por similitud de embeddings para detectar duplicados o temas recurrentes.
- Clasificacion de textos por vecino mas cercano: usar los embeddings como caracteristicas para clasificadores ligeros (k-NN, regresion logistica) en tareas de moderacion o etiquetado en tailandes.
- Recomendacion de contenido: calcular similitud entre articulos o productos descritos en tailandes para construir un motor de recomendacion basado en contenido.
- Filtrado y enrutado de tickets de soporte: comparar la consulta entrante con un conjunto de plantillas o categorias precalculadas para asignar el ticket al equipo adecuado.
- Despliegue en entornos con recursos limitados: al ocupar 0,5 GB en el repositorio y tener la mitad de parametros que el modelo original, es apto para servir embeddings en CPU o en GPUs de gama media mediante `text-embeddings-inference`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 131,4 M de parametros, en `float32` serian aproximadamente 0,5 GB de pesos, y en `float16`/`bfloat16` alrededor de 0,26 GB, mas el overhead de activaciones y del tokenizador.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) deberia ser suficiente, aunque no hay datos oficiales.
- Cabe en GPU consumer: si, previsiblemente, dado el tamano reducido del modelo; no se especifican modelos concretos.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (tag `endpoints_compatible`); no se documentan otras opciones como llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| `alphaedge-ai/embeddinggemma-tha-32768` | 131.420.928 (model card) | 32.768 | tailandes | Gemma Terms of Use | no disponible |
| `google/embeddinggemma-300m` | 307.581.696 | 262.144 | multilingue | Gemma Terms of Use | no disponible |
| Otros modelos de embedding especializados en tailandes | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es frente al modelo base: el modelo recortado reduce parametros un 57,27 % y vocabulario un 87,50 %, a cambio de perder cobertura multilingue y quedar especializado en tailandes. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- El trimming reduce el vocabulario a 32.768 tokens, por lo que el rendimiento fuera del tailandes puede degradarse de forma significativa; no se documenta comportamiento multilingue.
- No hay benchmarks publicados que validen la calidad de los embeddings tras el recorte; el impacto en tareas de recuperacion es desconocido.
- Riesgo de sesgos heredados del modelo base `google/embeddinggemma-300m` y del corpus `fineweb-2` utilizado para el minado; no se detallan analisis de sesgo.
- La licencia es Gemma Terms of Use, con restricciones y obligaciones especificas para uso comercial; es necesario revisar los terminos antes de desplegar en produccion.
- El modelo no esta afiliado ni respaldado por Google, segun indica la propia model card.
- Al ser un modelo de embeddings, no genera texto ni soporta tool calling; su uso esta limitado a representaciones vectoriales.
- La longitud de contexto no esta documentada, lo que dificulta planificar el troceado de documentos largos.
- El modelo tiene muy pocas descargas (24) y ningun like en el momento de la consulta, lo que sugiere poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-tha-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma (arXiv): https://arxiv.org/abs/2509.20354
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
