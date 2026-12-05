# multi-vector-encoder/ModernBERT-base-en-v1

## Resumen

ModernBERT-base-en-v1 es un codificador multi-vector (multi-vector encoder) para recuperación de información basada en late interaction, publicado por el usuario multi-vector-encoder bajo licencia Apache-2.0. El modelo se construye como un merge lineal 50/50 de dos codificadores previos, chungimungi/GLInt y lightonai/LateOn-regularized, mediante el método `MultiVectorEncoder.merge` de la librería sentence-transformers. No es un modelo generativo: su función es transformar consultas y documentos en secuencias de vectores a nivel de token y puntuarlas con MaxSim, el esquema de scoring característico de ColBERT.

La arquitectura subyacente es ModernBERT (ModernBertModel) con 149.015.808 parámetros totales y una dimensión de salida de 128 por token. Soporta consultas de hasta 32 tokens y documentos de hasta 8192 tokens, una ventana documental considerablemente mayor que la de sus modelos padre (300 tokens en la configuración original). El modelo está entrenado y orientado exclusivamente al inglés.

Su relevancia radica en que demuestra una técnica de bajo coste para mejorar codificadores de recuperación: el merge se realizó con seis líneas de código y unos 12 segundos de ejecución, sin ajuste fino ni evaluación previa de los hiperparámetros. El resultado supera la media de sus dos progenitores en 9 de los 13 conjuntos de NanoBEIR y alcanza un nDCG@10 medio de 0,7061 frente a 0,6996 de GLInt y 0,6979 de LateOn-regularized.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ModernBERT (ModernBertModel) con cabezas densas y scoring MaxSim (multi-vector, late interaction) |
| Parametros totales | 149.015.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens de documento; 32 tokens de consulta |
| Tipos de cuantizacion | no disponible (pesos safetensors; compatible con text-embeddings-inference) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un `MultiVectorEncoder` compuesto por seis módulos en serie: (0) un transformer ModernBERT en modo feature-extraction que devuelve el `last_hidden_state`; (1) una capa densa 768→1536 con residual; (2) una capa densa 1536→768 con residual; (3) una capa densa 768→128 sin bias que proyecta a la dimensión final por token; (4) una `MultiVectorMask` que descarta signos de puntuación en la lista de skiplist para documentos; (5) una normalización de los embeddings de token. La similitud se calcula con MaxSim entre las secuencias de vectores de consulta y documento.

No hay entrenamiento desde cero ni ajuste fino específico en esta versión: los pesos provienen de un merge lineal 50/50 de GLInt y LateOn-regularized, ambos ya entrenados como codificadores multi-vector. La model card no documenta el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, algo esperable en un modelo de recuperación. La innovación técnica destacable es precisamente el procedimiento de merge: fusionar dos codificadores con la misma arquitectura y proyectar la longitud documental de 300 a 8192 tokens sin reentrenamiento, manteniendo o mejorando el nDCG@10 en la mayoría de los conjuntos evaluados.

## Capacidades

- Generación de embeddings multi-vector a nivel de token (128 dimensiones por token) para consultas y documentos.
- Recuperación semántica mediante late interaction y scoring MaxSim, el esquema de ColBERT.
- Codificación de documentos largos: hasta 8192 tokens por documento, frente a los 300 tokens de los modelos padre.
- Codificación de consultas cortas: hasta 32 tokens.
- Extracción de características (pipeline `feature-extraction`) compatible con text-embeddings-inference y endpoints compatibles.
- Filtrado de puntuación en documentos mediante skiplist de signos de puntuación.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio: es un codificador de recuperación, no un modelo generativo.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Búsqueda semántica en corpus documentales largos: el modelo puede indexar pasajes de hasta 8192 tokens sin truncar, lo que permite recuperar sobre documentos completos o secciones extensas en lugar de fragmentos de 300 tokens.
- Motor de recuperación en pipelines RAG: genera embeddings de consulta y documento que se puntúan con MaxSim, adecuado para alimentar un sistema de generación aumentada con recuperación en inglés.
- Búsqueda de preguntas y respuestas sobre bases de conocimiento: el evaluador NanoBEIR incluye conjuntos como nq y msmarco, donde el modelo obtiene nDCG@10 de 0,8188 y 0,7362 respectivamente, lo que respalda su uso en QA extractiva.
- Recuperación en dominios especializados: los resultados en fiqa2018 (0,6403) y scidocs (0,4353) indican utilidad en finanzas y literatura científica en inglés.
- Reordenación (reranking) de resultados: al puntuar pares consulta-documento con MaxSim, puede emplearse como segunda etapa tras un recuperador léxico o denso de primera etapa.
- Indexación con sentence-transformers y despliegue en text-embeddings-inference: la librería y el tag de compatibilidad permiten integrarlo en servicios de embeddings existentes sin cambiar la infraestructura.
- Experimentación con técnicas de model merging: sirve como caso reproducible de fusión de codificadores multi-vector con seis líneas de código, útil para equipos que quieran replicar el procedimiento con sus propios modelos.

## Benchmarks y rendimiento

Evaluación sobre NanoBEIR-en con `MultiVectorNanoBEIREvaluator`, 13 conjuntos, nDCG@10, consulta de 32 tokens y documento de 8192 tokens. Los modelos padre se evaluaron con los mismos prompts y límites de longitud.

| Dataset | merged-GLInt-LateOn | GLInt | LateOn-regularized |
|---|---|---|---|
| msmarco | 0,736155 | 0,728477 | 0,707793 |
| nq | 0,818848 | 0,818032 | 0,782732 |
| fiqa2018 | 0,640317 | 0,625973 | 0,625546 |
| nfcorpus | 0,393756 | 0,399912 | 0,391630 |
| scidocs | 0,435285 | 0,435472 | 0,444901 |
| arguana | 0,588440 | 0,569680 | 0,561172 |
| dbpedia | 0,703868 | 0,709176 | 0,678083 |

Media no ponderada de nDCG@10: 0,7061 para el modelo fusionado, 0,6996 para GLInt y 0,6979 para LateOn-regularized. La model card indica que el modelo supera la media de sus padres en 9 de los 13 conjuntos y a ambos en 5. La tabla proporcionada solo incluye 7 de los 13 conjuntos; los 6 restantes no están disponibles en la información facilitada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 149 millones de parámetros en fp16, los pesos ocupan aproximadamente 0,3 GB; en fp32, unos 0,6 GB. El repositorio completo pesa 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre para los pesos; una RTX 4090, A100 o H100 ofrece margen sobrado y mayor throughput en indexación por lotes.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: sentence-transformers (librería nativa), text-embeddings-inference (tag de compatibilidad en el repo) y endpoints compatibles. No se documenta soporte GGUF ni llama.cpp en la información disponible.
- Latencia y throughput: no disponibles. El coste computacional es bajo por el tamaño del modelo, pero la codificación de documentos de 8192 tokens incrementa el número de tokens procesados por documento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto documento | nDCG@10 medio NanoBEIR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ModernBERT-base-en-v1 (merged-GLInt-LateOn) | 149 M | 8192 tokens | 0,7061 | Apache-2.0 | Hugging Face (129 descargas, 2 likes) |
| chungimungi/GLInt | no disponible | 300 tokens (configuración evaluada) | 0,6996 | no disponible | Hugging Face |
| lightonai/LateOn-regularized | no disponible | 300 tokens (configuración evaluada) | 0,6979 | no disponible | Hugging Face |

La comparativa se limita a los dos modelos padre porque la información disponible no incluye otros codificadores multi-vector comparables con datos de rendimiento en NanoBEIR. El modelo fusionado iguala o supera a ambos en la media, con la ventaja adicional de una ventana documental de 8192 tokens frente a los 300 tokens de la configuración evaluada de sus progenitores.

## Limitaciones y advertencias

- Solo inglés: no se ha entrenado ni evaluado para otros idiomas, por lo que su uso en castellano u otras lenguas no está respaldado.
- Modelo exclusivamente de recuperación: no genera texto, no razona de forma multi-paso y no soporta tool calling ni agentes.
- Riesgo de sesgos: al derivar de corpus de recuperación en inglés (msmarco, nq, fiqa, scidocs, etc.), puede heredar sesgos de dominio y de representación de esos datasets; la model card no documenta análisis de sesgo.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de recuperación irrelevante: los scores MaxSim pueden ordenar mal documentos en dominios alejados de los datos de evaluación, como muestra el nDCG@10 de 0,3938 en nfcorpus.
- Los hiperparámetros del merge no se eligieron a partir de evaluaciones, según reconoce el autor; el rendimiento puede no generalizar a otros corpus.
- La ventana de consulta es de solo 32 tokens, lo que limita consultas largas o instrucciones extensas.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las licencias de los modelos padre (GLInt y LateOn-regularized), no documentadas en la información disponible.
- Modelo con muy poca tracción (129 descargas, 2 likes) y creado recientemente; no hay validación externa independiente de los resultados reportados.
- La tabla de benchmarks disponible solo cubre 7 de los 13 conjuntos de NanoBEIR, por lo que la media de 0,7061 no puede verificarse por completo con los datos proporcionados.

## Enlaces

- Hugging Face: https://huggingface.co/multi-vector-encoder/ModernBERT-base-en-v1
- Modelo base GLInt: https://huggingface.co/chungimungi/GLInt
- Modelo base LateOn-regularized: https://huggingface.co/lightonai/LateOn-regularized
- Documentación de Sentence Transformers: https://sbert.net
- Documentación de Multi-Vector Encoder: https://www.sbert.net/docs/multi_vector_encoder/usage/usage.html
- Repositorio de Sentence Transformers en GitHub: https://github.com/huggingface/sentence-transformers
- Codificadores multi-vector en Hugging Face: https://huggingface.co/models?library=sentence-transformers&other=multi-vector
- Dataset NanoBEIR-en: https://huggingface.co/datasets/sentence-transformers/NanoBEIR-en
