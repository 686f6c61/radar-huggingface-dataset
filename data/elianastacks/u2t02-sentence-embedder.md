# elianaStacks/u2t02-sentence-embedder

## Resumen

u2t02-sentence-embedder es un modelo de embeddings de frases obtenido mediante un ajuste fino ligero (fine-tuning) de sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2, desarrollado por el usuario elianaStacks. Su propósito es especializar el espacio vectorial en el dominio de economía digital, telecomunicaciones e inteligencia artificial, tanto en español como en inglés. Se emplea como uno de los tres embedders del sistema de búsqueda vectorial y agente RAG del proyecto U3T01 (PostgreSQL + pgvector).

Arquitectura BERT de tipo transformer encoder con 117.653.760 parámetros, dimensión de embedding de 384 y longitud máxima de secuencia de 256 tokens. El ajuste se realizó con solo 48 tríadas (ancla, positivo, negativo difícil) en CPU, en 99,6 segundos, lo que lo convierte en un ejemplo de especialización de bajo coste más que en un modelo de propósito general.

Su relevancia radica en demostrar un flujo completo de adaptación de dominio para recuperación semántica: desde la construcción de datos hasta la evaluación con tríadas no vistas, pasando por la integración en pgvector. No obstante, el volumen de datos de entrenamiento y evaluación es muy reducido, por lo que sus mejoras deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT), basado en sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 |
| Parametros totales | 117.653.760 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion via herramientas externas) |
| Idiomas soportados | es, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Dimension del embedding | 384 |
| Pooling | media de tokens |
| Normalizacion recomendada | L2 (similitud coseno) |
| Prefijos | no usa (modelo simetrico) |
| Tamano del repo | 0.5 GB |

## Arquitectura y entrenamiento

El modelo es un transformer encoder BERT de 12 capas y 384 dimensiones ocultas, heredado del modelo base paraphrase-multilingual-MiniLM-L12-v2. La representación de frase se obtiene mediante pooling de media sobre los tokens, sin prefijos de consulta o pasaje, lo que lo hace adecuado para similitud simétrica entre textos. La longitud máxima de secuencia es de 256 tokens, por lo que los fragmentos más largos se truncan.

El ajuste fino se realizó con 48 tríadas (ancla, positivo, negativo difícil) escritas específicamente para el dominio: conectividad (4G/5G, fibra, espectro), asequibilidad, comercio y servicios TIC, I+D y patentes, brecha digital, preparación para IA (marco 4C) y conceptos de recuperación de información (embeddings, pgvector, chunking, RAG, métricas). Los pares mezclan es-es, en-en y cruzados es-en, con negativos difíciles del mismo subtema pero distinto significado. Se usó la pérdida MultipleNegativesRankingLoss con negativos en batch más negativo difícil, 3 épocas, batch size 16 con muestreador NO_DUPLICATES, learning rate 3e-05 con warmup del 10 %, semilla 42 y entrenamiento en CPU de 99,6 segundos. El conjunto de evaluación consta de 12 tríadas con temas no vistos (IXP, neutralidad de red, satélites LEO, cables submarinos, datos abiertos, reranking, IVFFlat, entre otros).

## Capacidades

- Generación de embeddings de frases y fragmentos de texto de hasta 256 tokens, con dimensión de salida de 384.
- Similitud semántica y recuperación de pasajes (retrieval) mediante similitud coseno.
- Soporte bilingüe español-inglés, incluidos pares cruzados es-en.
- Extracción de características (feature extraction) para pipelines de búsqueda vectorial.
- Integración directa con pgvector mediante el operador `<=>` y con la librería sentence-transformers.
- Compatible con Text Embeddings Inference (text-embeddings-inference) y endpoints de Hugging Face.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no generativo.
- No dispone de modo de razonamiento ni capacidades de visión o audio.

## Casos de uso

- Búsqueda semántica en corpus de telecomunicaciones: indexar documentos sobre cobertura 4G/5G, espectro o fibra en pgvector y recuperar pasajes relevantes mediante similitud coseno con el operador `<=>`, aprovechando la especialización del vocabulario del dominio.
- Agente RAG sobre documentación técnica: usar el embedder como componente de recuperación en un pipeline RAG (como en el proyecto U3T01) para alimentar un LLM generativo con fragmentos relevantes de economía digital e IA.
- Deduplicación y agrupación de fragmentos: calcular embeddings de chunks de documentos y agrupar por similitud para eliminar contenido redundante antes de la indexación.
- Búsqueda cruzada español-inglés: recuperar pasajes en inglés a partir de consultas en español (o viceversa) gracias al entrenamiento con pares cruzados es-en.
- Clasificación semántica ligera: usar las distancias coseno entre textos y prototipos de categorías para etiquetar documentos por subtema (conectividad, asequibilidad, I+D, brecha digital).
- Evaluación de pipelines de chunking: comparar la calidad de recuperación de distintas estrategias de fragmentación midiendo Acc@1 y MRR sobre conjuntos de tríadas del dominio.
- Prototipado en CPU: al ser un modelo de 117 millones de parámetros y 0,5 GB, permite experimentar con recuperación semántica sin GPU.

## Benchmarks y rendimiento

Evaluación sobre 12 tríadas de temas no vistos (cada consulta compite contra 24 textos):

| Metrica | Modelo base | U2T02 (ajustado) | Cambio |
|---|---|---|---|
| Coseno medio ancla-positivo | 0.6014 | 0.6139 | +0.0125 |
| Coseno medio ancla-negativo dificil | 0.3067 | 0.2900 | -0.0167 |
| Margen (pos - neg) | 0.2948 | 0.3239 | +0.0291 |
| Exactitud de triadas | 0.9167 | 0.9167 | +0.0000 |
| Acc@1 (recuperacion) | 0.9167 | 0.8333 | -0.0834 |
| MRR (recuperacion) | 0.9583 | 0.9167 | -0.0416 |

Verificación de pares con el modelo ajustado:

| Texto A | Texto B | Coseno |
|---|---|---|
| ¿Qué mide la cobertura 4G? | Population covered by at least a 4G/LTE mobile network | 0.5160 |
| búsqueda semántica con embeddings | semantic search retrieves passages by meaning | 0.7152 |
| gasto en investigación y desarrollo | receta de pastel de chocolate con nueces | -0.0354 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; no aplican a un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en FP32 (117 millones de parámetros); menos de 0,3 GB en FP16.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona correctamente en CPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, GTX 1660, etc.) e incluso en entornos sin GPU.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI), Hugging Face Endpoints, integración con pgvector para el almacenamiento de vectores.
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento completo se realizó en CPU en 99,6 segundos, lo que sugiere una inferencia muy ligera.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| u2t02-sentence-embedder | 117,6 M | 256 tokens | 384 | es, en | apache-2.0 | Ajuste de dominio con 48 triadas; evaluacion muy reducida |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | 117,6 M | 128 tokens | 384 | multilingue | apache-2.0 | Modelo base; proposito general, sin especializacion |
| Modelos de embeddings multilingues de mayor tamano (p. ej. familia BGE-M3) | no disponible | no disponible | no disponible | multilingue | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Dataset de entrenamiento muy pequeño (48 tríadas): especializa el vocabulario del dominio pero no sustituye un entrenamiento con miles de pares; puede perder rendimiento general fuera del dominio.
- Evaluación con solo 12 tríadas: sirve para verificar la dirección del cambio, no para afirmar diferencias pequeñas con significancia estadística. De hecho, Acc@1 y MRR empeoran respecto al modelo base en el conjunto de evaluación.
- Truncamiento a 256 tokens: los fragmentos más largos se recortan, lo que exige diseñar el chunking por debajo de ese límite.
- Idiomas limitados a español e inglés; no se ha validado su comportamiento en otras lenguas.
- Riesgo de sesgos y alucinaciones: al ser un modelo de embeddings no genera texto, pero puede producir similitudes espurias en vocabulario fuera del dominio de entrenamiento.
- Licencia apache-2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento deben verificarse por separado.
- Para producción se recomienda validar con métricas de recuperación sobre el corpus real (Recall@5, MRR@5, nDCG@5), tal como plantea el proyecto U3T01.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elianaStacks/u2t02-sentence-embedder
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Librería sentence-transformers: https://www.sbert.net/
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
- pgvector: https://github.com/pgvector/pgvector
