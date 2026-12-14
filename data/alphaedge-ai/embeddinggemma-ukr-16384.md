# alphaedge-ai/embeddinggemma-ukr-16384

## Resumen

embeddinggemma-ukr-16384 es un modelo de embeddings de frases derivado de google/embeddinggemma-300m, publicado por alphaedge-ai y especializado en ucraniano. Se ha obtenido mediante la tecnica de trimming (recorte de vocabulario), reduciendo el vocabulario original de 262.144 tokens a 16.384 tokens, lo que supone una reduccion del 93,75% en el vocabulario y del 61,36% en el numero total de parametros (de 307.581.696 a 118.838.016).

El modelo conserva la arquitectura gemma3_text del original y se distribuye en formato sentence-transformers con pesos safetensors, con un tamano de repositorio de 0,5 GB. Su proposito es generar representaciones vectoriales de textos en ucraniano para tareas de similitud semantica y recuperacion de informacion, con un coste computacional y de almacenamiento mucho menor que el modelo base.

Es relevante porque demuestra que el recorte de vocabulario permite adaptar modelos multilingues grandes a un idioma concreto manteniendo la arquitectura, lo que facilita el despliegue en entornos con recursos limitados y reduce el tamano de los indices vectoriales en sistemas de busqueda semantica en ucraniano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer, derivada de google/embeddinggemma-300m) |
| Parametros totales | 118.838.016 (metadatos del Hub: 114.119.424) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; el modelo base aparece como quantized en los tags) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Gemma Terms of Use (license: gemma) |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-300m, un modelo de embeddings basado en la arquitectura gemma3_text. La modificacion principal es el recorte del vocabulario: se pasa de 262.144 tokens a 16.384 tokens, seleccionados mediante mineria sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming, orientada al ucraniano. Este proceso reduce el numero de parametros de 307.581.696 a 118.838.016 (61,36% menos) y el tamano del repositorio a 0,5 GB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento original ni sobre si hubo etapas de ajuste fino, RLHF o DPO especificas para esta version recortada. La model card no detalla innovaciones adicionales como decodificacion especulativa o atencion lineal; la unica tecnica destacable documentada es el trimming del vocabulario.

## Capacidades

- Generacion de embeddings de frases y documentos en ucraniano para tareas de similitud semantica.
- Soporte de codificacion diferenciada de consultas y documentos (encode_query y encode_document) mediante la libreria sentence-transformers.
- Calculo de similitudes y ranking entre consultas y documentos (model.similarity).
- Uso en pipelines de recuperacion de informacion y busqueda semantica.
- Compatible con text-embeddings-inference y endpoints compatibles segun los tags del Hub.
- Capacidades multilingues: limitadas al ucraniano segun el campo language de la model card.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni modo thinking, al tratarse de un modelo de embeddings.

## Casos de uso

- Busqueda semantica en ucraniano: el modelo genera embeddings de consultas y documentos para recuperar pasajes relevantes en un corpus ucraniano, con un coste de almacenamiento reducido gracias a los 118,8 millones de parametros.
- Sistemas de preguntas y respuestas sobre documentacion: se indexan fragmentos de documentacion en ucraniano y se recuperan los mas similares a la pregunta del usuario antes de pasarlos a un modelo generativo.
- Deduplicacion de contenidos: se calculan embeddings de articulos o registros en ucraniano y se detectan duplicados o near-duplicates mediante similitud coseno.
- Clasificacion y agrupacion de textos: los embeddings sirven como entrada para clasificadores o algoritmos de clustering (por ejemplo, k-means) sobre noticias, tickets o resenas en ucraniano.
- Recomendacion de contenido: se representan items y preferencias del usuario como vectores para sugerir articulos o productos similares en un catalogo ucraniano.
- Filtrado de spam o moderacion: se comparan mensajes entrantes con embeddings de referencia de contenido no deseado para detectar similitud semantica.
- Despliegue en entornos con recursos limitados: al ocupar 0,5 GB en el repositorio y tener 118,8 millones de parametros, puede ejecutarse en CPU o en GPU de gama media para servicios de embeddings en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 118,8 millones de parametros en safetensors, la huella en memoria es del orden de cientos de MB en funcion de la precision y del tamano de lote.
- GPU recomendadas: no disponible; por tamano, el modelo es apto para GPU de gama media y para CPU.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna, dado el tamano reducido (0,5 GB de repositorio); no se especifican modelos concretos.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference y endpoints compatibles (segun los tags del Hub).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| embeddinggemma-ukr-16384 | 118.838.016 | 16.384 tokens | ucraniano | Gemma Terms of Use | Hugging Face (alphaedge-ai) |
| google/embeddinggemma-300m | 307.581.696 | 262.144 tokens | multilingue | Gemma Terms of Use | Hugging Face (google) |

No se dispone de informacion sobre otros modelos comparables de embeddings especializados en ucraniano en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario a 16.384 tokens puede degradar la cobertura de caracteres, morfologia y vocabulario poco frecuente del ucraniano en comparacion con el modelo base; no se han publicado evaluaciones que cuantifiquen esta perdida.
- El modelo esta orientado exclusivamente al ucraniano; su rendimiento en otros idiomas no esta documentado y previsiblemente sera deficiente.
- No se han publicado benchmarks, por lo que no hay evidencia publica del rendimiento en tareas de recuperacion o similitud.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si existe riesgo de recuperaciones erroneas por sesgos del corpus de mineria (200.000 textos de fineweb-2-trimming).
- La licencia Gemma Terms of Use impone restricciones y obligaciones para uso comercial; es necesario revisar sus terminos antes de desplegar el modelo en produccion.
- El modelo no esta afiliado ni respaldado por Google, segun indica la propia model card.
- La longitud de contexto no esta documentada, lo que dificulta planificar el troceado de documentos largos.
- El numero de descargas (26) y de likes (0) es muy bajo, lo que sugiere poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-ukr-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma (arXiv): https://arxiv.org/abs/2509.20354
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
