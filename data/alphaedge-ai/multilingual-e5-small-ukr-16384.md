# alphaedge-ai/multilingual-e5-small-ukr-16384

## Resumen

multilingual-e5-small-ukr-16384 es un modelo de embeddings de frases derivado de intfloat/multilingual-e5-small mediante la técnica de *trimming* de vocabulario, desarrollado por alphaedge-ai y publicado bajo licencia MIT. El modelo conserva la arquitectura BERT original del E5 small, pero reduce el vocabulario de 250.037 a 16.384 tokens, lo que se traduce en una reducción del 93,44 % en el tamaño del vocabulario y del 76,26 % en el número total de parámetros: de 117.653.760 a 27.931.008.

El objetivo es ofrecer un encoder de frases especializado en ucraniano (código de idioma `uk`) con una huella de memoria mucho menor que el modelo original, manteniendo un rendimiento similar en esa lengua. Está pensado para tareas de similitud semántica, búsqueda y recuperación de información (retrieval) en corpus ucranianos, donde el vocabulario multilingüe completo resulta innecesario y costoso en memoria.

El modelo se distribuye en formato safetensors y es compatible con la librería sentence-transformers y con text-embeddings-inference, además de estar marcado como compatible con endpoints. Con 30 descargas y 0 likes en el momento de la consulta, es un modelo de nicho, orientado a despliegues con restricciones de memoria que operen exclusivamente en ucraniano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), derivado de intfloat/multilingual-e5-small |
| Parametros totales | 27.931.008 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin variantes GGUF publicadas) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del encoder BERT de intfloat/multilingual-e5-small, un modelo de embeddings de frases entrenado originalmente con objetivos de similitud y recuperación multilingüe (descrito en el informe técnico Multilingual E5, arXiv:2402.05672). Sobre esa base, alphaedge-ai aplica la técnica de *trimming*: se seleccionan los 16.384 tokens del vocabulario más relevantes para el ucraniano y se recortan las filas correspondientes de la matriz de embeddings y de la capa de salida, reduciendo el número de parámetros de 117,65 M a 27,93 M.

La selección de tokens se realizó mediante minería sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming. El modelo no se reentrena desde cero ni se somete a un nuevo ciclo de RLHF o DPO según la información disponible; es una versión recortada del modelo base, por lo que hereda sus características de entrenamiento originales. La innovación principal es la reducción drástica del vocabulario y del tamaño del modelo manteniendo el rendimiento esperado en la lengua objetivo, a costa de perder capacidad en otras lenguas.

## Capacidades

- Generación de embeddings de frases para similitud semántica y búsqueda (pipeline sentence-similarity).
- Codificación separada de consultas y documentos mediante `encode_query` y `encode_document`, siguiendo la convención del modelo E5.
- Recuperación de información (retrieval) y ranking de documentos en ucraniano.
- Clustering y deduplicación de textos ucranianos.
- Búsqueda semántica en bases vectoriales con vectores de baja dimensión implícita (encoder BERT small).
- Compatibilidad con text-embeddings-inference y con endpoints de Hugging Face.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es un encoder de embeddings, no un modelo generativo.

## Casos de uso

- Búsqueda semántica en corpus ucranianos: indexar documentos con `encode_document` y consultar con `encode_query` para recuperar los fragmentos más relevantes; el tamaño reducido del modelo permite indexar y servir con poca memoria.
- Sistemas de preguntas y respuestas sobre documentación: embeber pasajes y preguntas para seleccionar el contexto que se pasa a un LLM generativo, reduciendo el coste del componente de recuperación.
- Deduplicación de contenidos: calcular similitudes entre textos ucranianos para eliminar duplicados en pipelines de limpieza de datos.
- Clasificación y clustering de noticias o reseñas en ucraniano: agrupar textos por similitud semántica sin necesidad de etiquetas.
- Recomendación de contenidos: embeber artículos o productos y calcular similitud con el historial del usuario para generar recomendaciones.
- Filtrado de moderación o spam: comparar mensajes entrantes con patrones conocidos mediante similitud de embeddings en un servicio de bajo coste.
- Despliegue en entornos con memoria limitada: al tener solo 27,9 M de parámetros, cabe en CPU y en GPUs de gama baja para servicios de embeddings a gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo "debería rendir de forma similar al original" en ucraniano, pero no aporta métricas numéricas (MTEB, MIRACL u otras) que lo confirmen.

## Requisitos de hardware

- VRAM estimada: muy baja; con 27,9 M de parámetros en fp32 el modelo ocupa aproximadamente 112 MB, y en fp16 alrededor de 56 MB.
- GPU recomendadas: cualquier GPU moderna es suficiente; funciona bien en CPU. Para alto throughput se puede usar T4, L4, A10 o superiores.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference, endpoints de Hugging Face y servidores de embeddings compatibles con la API de TEI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamaño del modelo se espera un throughput alto en CPU y GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/multilingual-e5-small-ukr-16384 | 27,9 M | 16.384 | uk | MIT | no disponible |
| intfloat/multilingual-e5-small | 117,7 M | 250.037 | multilingüe | MIT | no disponible |
| intfloat/multilingual-e5-base | no disponible | no disponible | multilingüe | MIT | no disponible |

Frente al modelo base, la versión recortada reduce parámetros un 76,26 % y vocabulario un 93,44 %, a cambio de perder cobertura en lenguas distintas del ucraniano. Para despliegues exclusivamente en ucraniano con restricciones de memoria, es una alternativa más ligera; para uso multilingüe, el modelo original sigue siendo la opción adecuada.

## Limitaciones y advertencias

- El vocabulario recortado elimina tokens no frecuentes en ucraniano, por lo que el rendimiento en otras lenguas puede degradarse notablemente.
- No se han publicado métricas de evaluación que cuantifiquen la pérdida de rendimiento respecto al modelo original.
- Al ser un encoder de embeddings, no genera texto ni razona; no debe usarse como modelo generativo.
- Riesgo de sesgos heredados del corpus de entrenamiento original (fineweb-2 y datos multilingües de E5), no evaluados en esta versión.
- La longitud máxima de contexto no está documentada en la información disponible; conviene verificar la configuración del tokenizador antes de usarlo con textos largos.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las condiciones del modelo base y del dataset de minería.
- Modelo de nicho con muy pocas descargas; no hay evidencia de uso en producción ni comunidad que lo valide.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/multilingual-e5-small-ukr-16384
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper Multilingual E5: https://arxiv.org/abs/2402.05672
