# AndrOidBB7/hams-bge-m3-ft

## Resumen

hams-bge-m3-ft es un modelo de embeddings de frases (sentence-transformers) obtenido por ajuste fino completo del modelo BAAI/bge-m3, un XLM-RoBERTa-large de 568 millones de parametros que produce representaciones densas de 1024 dimensiones mediante pooling CLS. Lo desarrolla el autor AndrOidBB7 en el contexto del sistema Hams RAG, una arquitectura de generacion aumentada por recuperacion (RAG) autoalojada orientada a conocimiento empresarial en arabe e ingles. El modelo resuelve el problema de la recuperacion densa bilingue, incluyendo consultas translinguisticas y con cambio de codigo (code-switching) entre ambos idiomas.

La relevancia del modelo es acotada y conviene entenderla con precision: el ajuste fino apenas modifico el rendimiento del embedder original. Segun los resultados publicados por el autor, el nDCG@10 denso paso de 0,820 a 0,823 y el Recall@5 de 0,925 a 0,937, diferencias dentro del ruido estadistico. El autor reconoce explicitamente que la ganancia de recuperacion del sistema Hams RAG proviene del reranker, no de este embedder. El valor practico del modelo radica, por tanto, en su entrenamiento con MatryoshkaLoss, que permite truncar las representaciones a 512 dimensiones manteniendo practicamente la misma calidad que 1024 dimensiones (0,869 frente a 0,867), una opcion util para reducir latencia y memoria en produccion.

El modelo se distribuye con licencia MIT, admite uso comercial y esta pensado para despliegue con sentence-transformers o Text Embeddings Inference. Su corpus de entrenamiento es sintetico y de una unica empresa, lo que limita su generalizacion fuera del dominio de atencion al cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa-large (transformer encoder), pooling CLS, 1024 dimensiones |
| Parametros totales | 567.754.752 (568M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 384 tokens en entrenamiento (consultas truncadas a 64) |
| Tipos de cuantizacion | FP16 en servicio; INT8 escalar en el indice Qdrant HNSW; Matryoshka a 1024/512/256 dimensiones |
| Idiomas soportados | arabe (ar) e ingles (en) |
| Licencia | MIT (heredada del modelo base), uso comercial permitido |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo parte de BAAI/bge-m3, un encoder XLM-RoBERTa-large de 24 capas que genera embeddings densos de 1024 dimensiones a partir del token CLS. El ajuste fino cubre las 24 capas del transformer y congela la matriz de embeddings de palabras, lo que deja 311,8 millones de parametros entrenables. La funcion de perdida es CachedMultipleNegativesRankingLoss (InfoNCE con escala 20 y mini-batch de 16) envuelta en MatryoshkaLoss sobre dimensiones 1024, 512 y 256, de modo que el modelo aprende representaciones truncables sin perdida apreciable de calidad.

El entrenamiento emplea 1.157 filas del corpus Hams KB (split de entrenamiento mas aumentaciones) y 2.665 filas de entrenamiento de MIRACL-ar (licencia Apache-2.0). Los negativos duros se construyen con tres fuentes: confusores disenados manualmente, negativos BM25 y mineria sobre el modelo base (rangos 5-50, margen relativo 0,05, tres por consulta), con la regla de que un fragmento que comparte un hecho con un positivo nunca se usa como negativo. Un sampler consciente de hechos evita que dos consultas sobre el mismo hecho caigan en el mismo lote. Los hiperparametros son 3 epocas, batch 64, learning rate 2e-5, warmup 0,1, weight decay 0,01, decaimiento lineal, FP16, longitud maxima 384, validacion cada 10 pasos y early stopping con paciencia 3 sobre nDCG@10 macro. El entrenamiento se ejecuto en 2x Tesla T4 de 16 GB durante 58,7 minutos, lo que equivale a unos 60 pasos de optimizador.

## Capacidades

- Generacion de embeddings densos de frases para recuperacion semantica, con pooling CLS y normalizacion.
- Recuperacion bilingue arabe-ingles, incluyendo consultas translinguisticas (consulta en un idioma, documento en otro).
- Manejo de consultas con cambio de codigo entre arabe e ingles.
- Representaciones Matryoshka truncables a 512 y 256 dimensiones para ajustar latencia y memoria.
- Similitud semantica entre frases (pipeline sentence-similarity).
- Compatible con Text Embeddings Inference y con endpoints de Hugging Face.
- Integracion con indices vectoriales como Qdrant mediante cuantizacion INT8 escalar.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es exclusivamente un encoder de recuperacion.

## Casos de uso

- Recuperacion densa en un sistema RAG corporativo bilingue: el modelo indexa fragmentos de documentacion empresarial en arabe e ingles y permite que una consulta en cualquiera de los dos idiomas recupere pasajes relevantes en el otro, gracias a su entrenamiento translinguistico sobre MIRACL-ar.
- Busqueda semantica en bases de conocimiento de atencion al cliente: con 384 tokens de contexto por fragmento, encaja en pipelines de chunking de articulos de ayuda y FAQs donde las consultas de usuario son cortas (truncadas a 64 tokens en entrenamiento).
- Deduplicacion y agrupacion de tickets de soporte: comparando embeddings normalizados se pueden agrupar incidencias semanticamente equivalentes aunque esten redactadas en idiomas distintos o con variaciones de redaccion.
- Filtrado previo a un reranker: el modelo actua como recuperador de primera etapa (Recall@5 de 0,937 en el split de test) y deja al reranker la precision final, que es donde el autor situa la ganancia real del sistema.
- Despliegue con latencia reducida mediante truncado Matryoshka a 512 dimensiones: al mantener 0,869 de nDCG@10 frente a 0,867 con 1024 dimensiones, permite reducir el tamano del indice y el coste de comparacion en Qdrant sin degradar la calidad de forma medible.
- Servicio de embeddings en CPU o GPU de gama baja: con 1,1 GB en FP16 y aproximadamente 1,1 GB de VRAM para los pesos, se puede ejecutar en entornos sin aceleradores dedicados, aunque con mayor latencia en CPU.
- Evaluacion de similitud semantica entre pares de frases en aplicaciones de moderacion o clasificacion de contenido bilingue.

## Benchmarks y rendimiento

Resultados publicados por el autor en el split de test (254 consultas):

| Metrica | Base (bge-m3) | Ajustado (hams-bge-m3-ft) |
|---|---|---|
| Denso solo, nDCG@10 | 0,820 | 0,823 |
| Denso solo, Recall@5 | 0,925 | 0,937 |
| Evaluador del trainer, nDCG@10 macro (1024 dim) | 0,866 | 0,867 |
| Evaluador del trainer, nDCG@10 macro (512 dim) | no disponible | 0,869 |
| Evaluador del trainer, nDCG@10 macro (256 dim) | no disponible | 0,847 |
| MIRACL-ar dev, nDCG@10 (fuera de dominio) | 0,900 | 0,893 |

La caida en MIRACL-ar dev (de 0,900 a 0,893) es la comprobacion de olvido catastrofico que el autor incluye; el ajuste no degrada de forma significativa el rendimiento fuera de dominio. No se han publicado resultados de benchmarks estandar adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,1 GB para los pesos en FP16; el consumo real depende del tamano de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para lotes moderados; el entrenamiento se realizo en 2x Tesla T4 de 16 GB. Para servicio de alta concurrencia se recomienda A10, L4 o superiores.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores, dado el reducido tamano del modelo.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (etiqueta text-embeddings-inference), endpoints compatibles de Hugging Face e integracion con Qdrant para indexacion.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor indica que funciona en CPU, aunque lentamente, y que el entrenamiento completo requirio 58,7 minutos en 2x T4.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| hams-bge-m3-ft | 568M | 1024 (Matryoshka 512/256) | 384 tokens | ar, en | MIT | Ajuste fino de dominio sobre bge-m3; ganancia marginal en recuperacion |
| BAAI/bge-m3 | 568M | 1024 | 8192 tokens | multilingue (amplio) | MIT | Modelo base; mayor cobertura de idiomas y contexto mucho mayor |
| Multilingual E5 (base/large) | 278M / 560M | 768 / 1024 | 512 tokens | multilingue | MIT | Alternativa multilingue consolidada para recuperacion densa |
| paraphrase-multilingual-MiniLM | 118M | 384 | 128-256 tokens | multilingue | Apache-2.0 | Mucho mas ligero, menor calidad en recuperacion de dominio |

La comparacion con el modelo base es la mas relevante: hams-bge-m3-ft mejora marginalmente en el dominio especifico (Recall@5 de 0,937 frente a 0,925) pero reduce la cobertura a dos idiomas y mantiene el contexto de 384 tokens del entrenamiento, mientras que bge-m3 original soporta contexto de 8192 tokens y cobertura multilingue amplia. Los datos de rendimiento de las alternativas en el mismo conjunto de evaluacion no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste fino no produjo una mejora medible del embedder: las diferencias en nDCG@10 (0,820 a 0,823) estan dentro del ruido, y el propio autor atribuye la ganancia del sistema al reranker.
- Entrenado sobre un corpus sintetico de una unica empresa; la generalizacion a otros dominios o a documentacion tecnica muy distinta no esta validada.
- Cobertura dialectal limitada: el dataset solo incluye consultas en dialecto saudita, no otros dialectos arabes.
- Documentos largos deben fragmentarse, ya que el entrenamiento uso 384 tokens como longitud maxima.
- Fuera de alcance: idiomas distintos del arabe y el ingles, tareas que no sean de recuperacion y documentos alejados del estilo de atencion al cliente.
- Riesgo de alucinacion no aplica directamente al ser un encoder, pero los resultados de recuperacion pueden ser incompletos o sesgados segun la distribucion del corpus de entrenamiento.
- Licencia MIT que permite uso comercial, heredada del modelo base; conviene verificar las condiciones de los datos MIRACL-ar (Apache-2.0) si se redistribuye el modelo.
- El modelo tiene 37 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AndrOidBB7/hams-bge-m3-ft
- Modelo base BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- Dataset de entrenamiento: https://huggingface.co/datasets/AndrOidBB7/hams-kb-rag
- Repositorio del sistema Hams RAG: https://github.com/andrew-adel-labib/hams-rag
- Resultados antes/despues: https://github.com/andrew-adel-labib/hams-rag/blob/main/results/before_after.md
- Ablacion de componentes: https://github.com/andrew-adel-labib/hams-rag/blob/main/results/ablation.md
