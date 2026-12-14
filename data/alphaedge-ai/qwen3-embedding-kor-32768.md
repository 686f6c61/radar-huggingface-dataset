# alphaedge-ai/Qwen3-Embedding-kor-32768

## Resumen

Qwen3-Embedding-kor-32768 es un modelo de embeddings de frases derivado de Qwen/Qwen3-Embedding-0.6B, publicado por alphaedge-ai. Se trata de una version "trimmed" (podada) del modelo original en la que se ha reducido el vocabulario de 151.669 a 32.768 tokens mediante la tecnica de trimming, especializandolo para el idioma coreano. El resultado es un modelo un 20,44 % mas pequeno en numero de parametros (474 millones frente a 595,8 millones) y con una huella de memoria notablemente menor.

El modelo resuelve el problema de desplegar embeddings multilingues de alta calidad en entornos con recursos limitados cuando solo se necesita un idioma concreto. Al eliminar del vocabulario los tokens poco frecuentes en coreano, se reduce el tamano del modelo y de la matriz de embeddings sin sacrificar (segun el autor) el rendimiento en ese idioma. Es relevante porque permite ejecutar recuperacion semantica y busqueda vectorial en coreano en hardware mas modesto, manteniendo la arquitectura y las capacidades del modelo base de Qwen3.

El pipeline declarado es `sentence-similarity`, la libreria es `sentence-transformers` y la licencia es Apache 2.0. El modelo esta pensado para generar embeddings de consultas y documentos y calcular similitudes para ranking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-Embedding-0.6B) |
| Parametros totales | 474.021.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-Embedding-0.6B, un modelo de embeddings basado en la familia Qwen3. La modificacion principal es la reduccion del vocabulario: de 151.669 tokens en el original a 32.768 tokens en esta version, lo que supone una reduccion del 78,40 % en el tamano del vocabulario y del 20,44 % en el numero total de parametros (de 595.776.512 a 474.021.888). Esta poda se realizo con el metodo de trimming descrito en el blog de Hugging Face.

Para determinar que tokens conservar se utilizaron 200.000 textos del dataset lbourdois/fineweb-2-trimming. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento original ni sobre si se aplicaron tecnicas de RLHF o DPO. La model card indica que el modelo deberia comportarse de forma similar al original en coreano, pero que puede rendir peor en otros idiomas porque se eliminaron tokens poco usados en el idioma seleccionado.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion.
- Codificacion diferenciada de consultas y documentos (`encode_query` y `encode_document`).
- Calculo de similitudes para ranking de documentos.
- Especializacion en coreano como idioma objetivo.
- Integracion con la libreria sentence-transformers.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- No se dispone de informacion sobre soporte de tool calling, agentes, vision, audio ni modo de razonamiento, ya que es un modelo de embeddings.

## Casos de uso

- Busqueda semantica en coreano: el modelo genera embeddings de consultas y documentos para construir un indice vectorial y recuperar los fragmentos mas relevantes por similitud, gracias a su especializacion en coreano y a su menor huella de memoria.
- Sistemas de preguntas y respuestas (RAG) sobre corpus en coreano: se usaria para indexar documentos y recuperar contexto relevante antes de pasarlo a un modelo generativo, aprovechando la reduccion de tamano para desplegar en servidores modestos.
- Clasificacion y agrupamiento de textos coreanos: los embeddings permiten agrupar documentos por tematica o alimentar clasificadores basados en similitud.
- Deduplicacion de contenido: comparar embeddings de documentos para detectar duplicados o casi duplicados en grandes colecciones en coreano.
- Recomendacion de contenido: calcular similitud entre el perfil o historial del usuario y articulos o productos descritos en coreano.
- Moderacion y deteccion de contenido similar: comparar textos nuevos contra una base de textos de referencia mediante similitud coseno.
- Despliegue en entornos con recursos limitados: al ser un 20,44 % mas pequeno que el original, es adecuado para servicios de embeddings en produccion con presupuesto de memoria reducido y trafico exclusivamente en coreano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 474 millones de parametros, en precision completa (fp32) rondaria los 1,9 GB solo en pesos, y en fp16/bf16 alrededor de 0,95 GB, mas el overhead de activaciones y del tokenizador.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabria en GPU consumer de gama media y alta, pero no se especifican modelos concretos.
- Cabe en GPU consumer: si, por el tamano de pesos (inferencia por debajo de 1 GB en fp16), aunque no se detallan modelos concretos.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference y endpoints compatibles (segun los tags del modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/Qwen3-Embedding-kor-32768 | 474.021.888 | 32.768 tokens | coreano | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-Embedding-0.6B (base) | 595.776.512 | 151.669 tokens | multilingue | Apache 2.0 | Hugging Face |

El modelo base Qwen3-Embedding-0.6B es la alternativa directa: mantiene un vocabulario mayor y soporte multilingue, pero ocupa mas memoria. La version trimmed sacrifica cobertura de otros idiomas a cambio de un 20,44 % menos de parametros. No se dispone de informacion sobre otros modelos comparables de embeddings especializados en coreano.

## Limitaciones y advertencias

- El modelo esta especializado en coreano; puede rendir peor en otros idiomas porque se eliminaron tokens poco frecuentes en el idioma seleccionado.
- La model card no proporciona resultados de benchmarks que confirmen el rendimiento frente al modelo original.
- Riesgo de alucinacion: no aplica directamente al ser un modelo de embeddings, pero la calidad de la recuperacion depende de la representacion vectorial.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos utilizados.
- Al ser un modelo podado, la tokenizacion de textos con caracteres o idiomas fuera del coreano puede degradarse.
- No se dispone de informacion sobre sesgos conocidos ni sobre la longitud de contexto efectiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/Qwen3-Embedding-kor-32768
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Qwen3 Embedding: https://arxiv.org/abs/2506.05176
