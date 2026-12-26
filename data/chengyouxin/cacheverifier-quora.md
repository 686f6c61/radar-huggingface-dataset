# ChengyouXin/cacheverifier-quora

## Resumen

`ChengyouXin/cacheverifier-quora` es un cross-encoder de tipo MiniLM (familia BERT, 6 capas, 22,7 millones de parámetros) afinado por el autor ChengyouXin para una tarea muy concreta: decidir si una respuesta almacenada en una caché semántica de LLM puede reutilizarse para una pregunta nueva. Recibe un par `(pregunta nueva, pregunta cacheada)` y devuelve una única puntuación; puntuaciones altas indican que la reutilización es correcta. Se construye sobre `cross-encoder/ms-marco-MiniLM-L6-v2` y forma parte de la investigación "Synchronous Online Verification Gating in Semantic Caches", que da lugar al servicio CacheVerifier.

El interés técnico está en que ataca un problema poco cubierto: la verificación de aciertos en cachés semánticas, donde un umbral de similitud de embedding no basta. Este checkpoint se entrenó específicamente en la "zona gris" de Quora Question Pairs (pares con similitud entre 0,80 y 0,97), con 11.928 pares de entrenamiento y un split por posición de flujo (70 % inicial para entrenamiento, 30 % final reservado). La mejora reportada es de AUC 0,6309 del modelo base sin afinar a 0,7407 en el conjunto reservado.

Es relevante ahora porque demuestra que un verificador ligero (22,7 M de parámetros, repo de 0,1 GB) puede añadirse a una tubería de caché semántica con coste de cómputo mínimo, pero también documenta sus límites: solo inglés, entrenado en un único dominio, licencia restrictiva y datos de etiquetas ruidosas. No es el modelo que sirve el producto comercial CacheVerifier, que reentrena un verificador distinto por cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en transformer BERT/MiniLM (clasificación de secuencias, salida de 1 logit) |
| Parametros totales | 22.713.601 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud máxima de secuencia indicada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización adicional no documentada por el autor) |
| Idiomas soportados | inglés (la model card indica "English only"; los metadatos del Hub no listan idiomas) |
| Licencia | other / all-rights-reserved (modelo base entrenado con datos MS MARCO de uso exclusivo no comercial) |
| Formato de pesos | safetensors |
| Libreria | sentence-transformers |
| Pipeline | text-ranking |
| Modelo base | cross-encoder/ms-marco-MiniLM-L6-v2 |
| Dataset de entrenamiento | 11.928 pares de Quora Question Pairs (zona gris) |
| Funcion de perdida | BinaryCrossEntropyLoss |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de clasificación por pares: concatena ambas entradas en una sola secuencia y aplica el transformer sobre el par completo, lo que permite modelar interacciones token a token entre la pregunta nueva y la cacheada. La cabecera produce un único logit que se interpreta como puntuación de reutilización. La arquitectura subyacente es un MiniLM de 6 capas (BERT destilado) con 22,7 M de parámetros y ventana de 512 tokens.

El afinado se hizo sobre la "zona gris" de Quora Question Pairs, es decir, pares de paráfrasis cuya similitud de embedding cae entre τ_low = 0,80 y τ_high = 0,97, justo donde un umbral de similitud no decide con fiabilidad. El split no es aleatorio: respeta la posición en el flujo de datos (70 % inicial para entrenamiento, 30 % final reservado), con 11.928 pares de entrenamiento y pérdida de entropía cruzada binaria. Se indica que el checkpoint de julio de 2026 no se guardó y que este es un reentrenamiento con el mismo split, en el que el AUC del base sin afinar coincide exactamente (0,6309) y el afinado obtiene 0,7407 frente a 0,7393 del original.

## Capacidades

- Puntuación de pares de texto para ranking y verificación de reutilización en caché semántica.
- Salida de una única puntuación continua por par, que el usuario debe umbralizar con sus propios datos de validación.
- Reranking de candidatos recuperados por búsqueda de embeddings o búsqueda léxica.
- Detección de equivalencia semántica entre preguntas (paráfrasis) en inglés.
- Integración con el ecosistema `sentence-transformers` mediante la API de `CrossEncoder`.
- Compatible con `text-embeddings-inference` y con endpoints del Hub (tags `endpoints_compatible`).
- No soporta tool calling, razonamiento multi-paso, visión, audio ni generación de texto: es un modelo de clasificación de pares.

## Casos de uso

- Verificación de aciertos en una caché semántica de preguntas frecuentes: el modelo puntúa `(pregunta entrante, pregunta cacheada)` y solo se sirve la respuesta almacenada si la puntuación supera un umbral calibrado, reduciendo respuestas erróneas por similitud engañosa.
- Soporte al cliente en inglés sobre dominio Quora/QA: gestiona preguntas reformuladas y paráfrasis en el rango de similitud 0,80-0,97, donde los umbrales puros fallan; requiere medir la precisión en el tráfico propio antes de producción.
- Reranking de candidatos en búsqueda semántica: tras recuperar con un bi-encoder, el cross-encoder reordena los 5-20 pares más cercanos con la interacción token a token, con coste bajo por su tamaño (22,7 M).
- Reproducción de la investigación CacheVerifier: es el checkpoint del artículo para reproducir la figura de AUC (0,6309 frente a 0,7407) en el conjunto reservado de Quora.
- Filtro de duplicados de preguntas en un corpus de QA en inglés: identifica pares equivalente con un score continuo que permite ajustar el compromiso entre falsos positivos y falsos negativos.
- Gating previo a desduplicación de consultas en un buscador interno: al ser un modelo de 0,1 GB, cabe en CPU y se puede ejecutar como etapa ligera antes de un LLM, aunque el autor advierte que en dominios distintos al entrenado puede resultar perjudicial.
- Evaluación de umbrales en pipelines de caché: sirve como referencia para calibrar τ sobre un conjunto etiquetado propio, dado que el modelo no trae un umbral fijado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AUC en conjunto reservado (Quora, 30 % final por posición de flujo) | 0,7407 |
| AUC del modelo base sin afinar (`cross-encoder/ms-marco-MiniLM-L6-v2`) | 0,6309 |
| AUC del checkpoint original de julio de 2026 (no guardado) | 0,7393 |
| Falsos aceptados en pares adversariales (negación, número, entidad o acción) | no disponible para este checkpoint; el checkpoint de LmArena del mismo estudio reportó 87,6 % |
| MMLU, HumanEval, GSM8K u otros benchmarks estándar | no disponible |

## Requisitos de hardware

- VRAM estimada: inferior a 0,5 GB en precisión completa para pesos de 22,7 M de parámetros (unos 91 MB en fp32, unos 45 MB en fp16); el repo ocupa 0,1 GB.
- Cabe sobradamente en cualquier GPU consumer, incluidas GTX 1060/RTX 2060 o integradas con soporte CUDA; también se ejecuta en CPU.
- GPU recomendadas: no requiere GPU dedicada; en un despliegue de servicio con muchas peticiones por segundo, cualquier GPU consumer o una T4/L4 es más que suficiente.
- Opciones de despliegue: `sentence-transformers` (`CrossEncoder`), Hugging Face `text-embeddings-inference` (etiqueta `text-embeddings-inference` presente en los tags) y endpoints del Hub. No se documenta un GGUF ni soporte oficial en Ollama o llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada; con 22,7 M de parámetros y secuencias de hasta 512 tokens, la latencia esperada por par es de decenas de milisegundos en CPU, sin cifras publicadas por el autor.
- El máximo de tokens de cada entrada es 512, por lo que el par concatenado está limitado por esa ventana.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Rendimiento relevante |
|---|---|---|---|---|---|
| `ChengyouXin/cacheverifier-quora` | 22,7 M | 512 tokens | Cross-encoder de verificación (Quora) | all-rights-reserved; base MS MARCO no comercial | AUC 0,7407 en Quora (reservado) |
| `cross-encoder/ms-marco-MiniLM-L6-v2` | 22,7 M | 512 tokens | Cross-encoder de reranking MS MARCO | MIT (pesos en el Hub), datos MS MARCO no comerciales | AUC 0,6309 en el par reservado de Quora |
| `cross-encoder/nli-MiniLM2-L6-H768` | 22,7 M | 512 tokens | NLI (SNLI/MultiNLI), usado por el servicio CacheVerifier | Apache-2.0 | No disponible comparativa en Quora |
| Verificador del servicio CacheVerifier (propietario) | no disponible | no disponible | Verificación de caché reentrenada por cliente | Comercial | No disponible |

La comparativa directa en el mismo conjunto reservado solo existe para el modelo base (0,6309). El NLI de MiniLM2 se cita en la model card como base por defecto del servicio comercial, no como alternativa con resultados comparables en Quora.

## Limitaciones y advertencias

- Licencia all-rights-reserved: este checkpoint no está cubierto por las licencias Apache-2.0 / CC BY 4.0 del repositorio de investigación; se publica solo para reproducir resultados.
- El modelo base `cross-encoder/ms-marco-MiniLM-L6-v2` se entrenó con MS MARCO, cuyos términos permiten uso no comercial exclusivamente, lo que restringe adicionalmente el uso comercial.
- No es el modelo del servicio CacheVerifier: el producto comercial reentrena un verificador por cliente (por defecto sobre `cross-encoder/nli-MiniLM2-L6-H768`), con su propia licencia.
- Entrenado en un único benchmark y dominio (Quora Question Pairs); en el artículo, un verificador no ajustado al tráfico resultó perjudicial en SearchQueries y uno afinado dejó de ser útil cuando el tráfico real de soporte derivó. Hay que medir en datos propios etiquetados antes de confiar en él.
- Solo inglés.
- Etiquetas de benchmark ruidosas, especialmente en duplicados cercanos (similitud ≥ 0,97); las tasas de error absolutas del artículo son cifras de etiquetas de benchmark.
- Fácil de engañar de forma deliberada: el checkpoint de LmArena del mismo estudio, afinado igual sobre datos naturales, aceptó falsos positivos en el 87,6 % de pares adversariales (negación, número, entidad, acción); este checkpoint no se probó con ese conjunto. No usarlo como filtro de seguridad frente a entradas adversariales.
- La salida es una puntuación sin umbral; el umbral debe calibrarse sobre datos propios de validación.
- Riesgo de alucinación no aplica como en un modelo generativo, pero sí existe riesgo de aceptar una respuesta incorrecta por un falso positivo del verificador.

## Enlaces

- Hugging Face: https://huggingface.co/ChengyouXin/cacheverifier-quora
- Repositorio de investigación CacheVerifier: https://github.com/imxinchengyou/CacheVerifier
- Licencias del checkpoint (PRETRAINED_MODELS.md): https://github.com/imxinchengyou/CacheVerifier/blob/main/results/PRETRAINED_MODELS.md
- Servicio CacheVerifier: https://www.cacheverifier.com
- Página de transparencia: https://www.cacheverifier.com/transparency
- FAQ del servicio: https://www.cacheverifier.com/faq
- Artículo (Parte I, DOI): https://doi.org/10.5281/zenodo.22660440
- Artículo (Paper C, DOI): https://doi.org/10.5281/zenodo.22661311
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
- Documentación de Sentence Transformers: https://sbert.net
- Documentación de Cross Encoder: https://www.sbert.net/docs/cross_encoder/usage/usage.html
- Repositorio de sentence-transformers: https://github.com/huggingface/sentence-transformers
- Artículo Microsoft de referencia (ETag del Hub): https://arxiv.org/abs/1908.10084
