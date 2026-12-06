# mahiyama/Sazanami-MetaEmbed-310m

## Resumen

Sazanami-MetaEmbed-310m es un modelo de recuperación de información (retrieval) en japonés desarrollado por el usuario mahiyama, construido a partir del modelo base `sbintuitions/modernbert-ja-310m`. Aplica la técnica MetaEmbed, que en lugar de agregar las representaciones de todos los tokens del texto, genera directamente un número fijo y reducido de vectores mediante tokens de resumen dedicados: hasta 16 vectores por consulta y hasta 64 por documento. Esto combina la granularidad de la interacción tardía (late interaction, estilo ColBERT) con un coste de almacenamiento y de cálculo de similitud mucho menor.

El modelo incorpora además Matryoshka Multi-Vector Retrieval: durante el entrenamiento se optimizan simultáneamente seis configuraciones de (vectores de consulta, vectores de documento): (1,1), (2,4), (4,8), (8,16), (8,32) y (16,64). Esto permite construir un índice con 16 vectores de consulta y 64 de documento y, en el momento de calcular la similitud, usar solo los primeros 8 o 4 vectores, ajustando el equilibrio entre precisión y coste computacional sin reentrenar.

Es relevante porque ofrece una alternativa a los modelos densos de un solo vector para búsqueda semántica en japonés, con una licencia MIT permisiva, un tamaño contenido de 315M de parámetros y un formato compatible con sentence-transformers 6.0.0 o superior mediante `MultiVectorEncoder`. Está orientado a sistemas de recuperación documental en producción donde el almacenamiento y la latencia importan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ModernBERT) con tokens de resumen, proyección lineal a nivel de token (768 → 128, sin sesgo) y normalización L2 |
| Parametros totales | 314.611.968 (aproximadamente 315M); 61.440 en tokens de resumen y 98.304 en la capa de proyección |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens + 16 tokens de resumen para consultas; 1.024 tokens + 64 tokens de resumen para documentos (longitud recomendada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de vectores | 128 |
| Vectores por consulta | 16 fijos (recortables a los primeros 1, 2, 4 u 8) |
| Vectores por documento | 64 fijos (recortables a los primeros 1, 4, 8, 16 o 32) |
| Funcion de scoring | MeanMaxSim (media sobre los vectores de consulta del máximo de similitud) |
| Prefijos | 16 tokens de resumen + `検索クエリ: ` para consultas; 64 tokens de resumen + `検索文書: ` para documentos |
| Framework | sentence-transformers 6.0.0 o superior (`MultiVectorEncoder`) |
| Precision mixta en entrenamiento | bf16 |

## Arquitectura y entrenamiento

El modelo parte de un transformer ModernBERT en japonés (310M de parámetros) y le añade tokens de resumen dedicados al inicio de la entrada: 16 para consultas y 64 para documentos, con parámetros separados que no expanden la tabla de vocabulario. De la última capa solo se extraen las representaciones en las posiciones de esos tokens de resumen, que después pasan por una proyección lineal de 768 a 128 dimensiones sin sesgo y una normalización L2. El resultado es un conjunto de vectores de dimensión 128 cuyo número no depende de la longitud del texto.

El entrenamiento sigue el enfoque MetaEmbed (arXiv:2509.18095), adaptado aquí solo a texto japonés, y combina Matryoshka Multi-Vector Retrieval: la pérdida se calcula para cada una de las seis combinaciones de número de vectores de consulta y documento y se promedia, de modo que una sola ejecución de entrenamiento produce múltiples configuraciones de precisión y coste. La función de puntuación es MeanMaxSim, que divide el MaxSim entre el número de vectores de consulta para mantener la escala consistente entre configuraciones. Los datos de entrenamiento provienen de los conjuntos `mahiyama/auto-wiki-qa`, `mahiyama/mqa-ja`, `mahiyama/mmarco-ja`, `mahiyama/miracl-retrieval`, `mahiyama/mrtydi`, `mahiyama/amagasaki-qna`, `mahiyama/quiz-works`, `mahiyama/quiz-no-mori`, `mahiyama/anlp-meeting-retrieval` y `mahiyama/kosodate-faq-pairs-ja`. No se detalla en la información disponible el número total de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de retrieval).

## Capacidades

- Extracción de representaciones multi-vector para recuperación de información en japonés.
- Interacción tardía (late interaction) con granularidad token a token frente a la similitud agregada de un único vector.
- Generación de un número fijo de vectores independiente de la longitud del texto: hasta 16 por consulta y hasta 64 por documento.
- Recorte (slicing) de vectores en tiempo de inferencia para ajustar precisión frente a coste sin reentrenar.
- Soporte de Matryoshka Multi-Vector Retrieval con seis combinaciones entrenadas de (consulta, documento).
- Puntuación MeanMaxSim para comparar consultas y documentos de forma consistente entre configuraciones.
- Compatibilidad con `MultiVectorEncoder` de sentence-transformers 6.0.0 o superior.
- No soporta generación de texto, tool calling, agentes ni capacidades multimodales: es un modelo de feature-extraction.

## Casos de uso

- Búsqueda semántica en corpus documentales japoneses: construir un índice con 16 vectores por consulta y 64 por documento, y recortar a 8/32 en consulta para reducir latencia en el primer filtrado y a 16/64 en una segunda fase de reordenación.
- Sistemas de preguntas y respuestas sobre bases de conocimiento internas: el modelo indexa fragmentos de 1.024 tokens y recupera los pasajes más relevantes para una pregunta en japonés antes de pasarlos a un modelo generativo.
- Atención al cliente con FAQ: usando los pares de preguntas y respuestas de `kosodate-faq-pairs-ja` como referencia, se puede recuperar la respuesta más cercana a la consulta del usuario con un coste de almacenamiento contenido.
- Recuperación en dominios especializados como actas de reuniones (`anlp-meeting-retrieval`): el modelo permite localizar fragmentos relevantes en transcripciones largas gracias a la ventana de 1.024 tokens por documento.
- Búsqueda multilingüe asistida en japonés: combinado con un traductor o un modelo de consulta en otro idioma, sirve como motor de recuperación sobre documentación japonesa.
- Filtrado previo en pipelines RAG: al poder usar solo 1 o 4 vectores por documento en la primera fase, se reduce el coste de similitud antes de aplicar una configuración más precisa sobre los candidatos.
- Evaluación comparativa de estrategias de recuperación: al disponer de cuatro variantes (ColBERT, AGC, MetaEmbed y Embed) entrenadas sobre los mismos datos, permite medir el compromiso entre almacenamiento, latencia y precisión en un mismo corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 315M de parámetros; en precisión completa (bf16/fp16) ocupa aproximadamente 0,6 GB de pesos, y en cuantización de 8 bits alrededor de 0,3 GB. La VRAM total necesaria depende del tamaño de lote y de la longitud de entrada (1.024 tokens por documento).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para lotes moderados; una RTX 4090, A100 o H100 permite procesar lotes grandes con holgura.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, dado el reducido tamaño del modelo.
- Opciones de despliegue: sentence-transformers 6.0.0 o superior con `MultiVectorEncoder`; también es compatible con Text Embeddings Inference (text-embeddings-inference) según las etiquetas del repositorio. No se indica soporte de llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

Los cuatro modelos de la familia Sazanami se entrenaron desde `sbintuitions/modernbert-ja-310m` sobre los mismos datos; la diferencia es el número de vectores por documento.

| Modelo | Vectores por documento | Parametros | Contexto recomendado | Licencia | Cuando elegirlo |
|---|---|---|---|---|---|
| Sazanami-ColBERT-310m | Igual al número de tokens no de padding | no disponible | no disponible | no disponible | Máxima precisión en documentos largos con muchos candidatos |
| Sazanami-AGC-310m | Hasta 32 | no disponible | no disponible | no disponible | Reducir el tamaño de almacenamiento |
| Sazanami-MetaEmbed-310m (este) | Hasta 64 (recortable) | 315M | 256 + 16 (consulta) / 1.024 + 64 (documento) | MIT | Similitud más rápida o elegir el número de vectores después |
| Sazanami-Embed-310m | 1 (768 dimensiones) | no disponible | no disponible | no disponible | Minimizar almacenamiento y coste computacional (un solo vector) |

## Limitaciones y advertencias

- Solo soporta japonés; no está entrenado para otros idiomas.
- Es un modelo de extracción de características, no generativo: no produce texto ni responde preguntas por sí mismo.
- Las configuraciones de recorte entrenadas son solo seis: (1,1), (2,4), (4,8), (8,16), (8,32) y (16,64). Otras combinaciones no fueron entrenadas y su rendimiento es incierto.
- La longitud de entrada recomendada es limitada (256 tokens para consultas y 1.024 para documentos); textos más largos pueden degradar la recuperación.
- Riesgo de sesgos y de alucinación en el sentido de recuperar documentos poco relevantes si el corpus de referencia difiere de los datos de entrenamiento; no se documentan análisis de sesgo en la información disponible.
- Licencia MIT, que permite uso comercial, pero conviene revisar las condiciones de los conjuntos de datos de entrenamiento empleados.
- El modelo es reciente y con pocas descargas (78 en el momento de la consulta), por lo que la validación comunitaria es limitada.
- Requiere sentence-transformers 6.0.0 o superior; versiones anteriores no soportan `MultiVectorEncoder`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahiyama/Sazanami-MetaEmbed-310m
- README en japonés: https://huggingface.co/mahiyama/Sazanami-MetaEmbed-310m/blob/main/README_ja.md
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-310m
- Sazanami-ColBERT-310m: https://huggingface.co/mahiyama/Sazanami-ColBERT-310m
- Sazanami-AGC-310m: https://huggingface.co/mahiyama/Sazanami-AGC-310m
- Sazanami-Embed-310m: https://huggingface.co/mahiyama/Sazanami-Embed-310m
- Paper ColBERT (Khattab y Zaharia, 2020): https://arxiv.org/abs/2004.12832
- Paper ColBERTv2 (Santhanam et al., 2022): https://arxiv.org/abs/2112.01488
- Paper MetaEmbed: https://arxiv.org/html/2509.18095
- Documentación de `MultiVectorEncoder` en sentence-transformers: https://sbert.net/docs/package_reference/multi_vector_encoder/model.html
