# e3chovivi/ZhuangLLM-reranker

## Resumen

ZhuangLLM-reranker es un modelo cross-encoder de reordenación (reranking) especializado en la recuperación de memorias de traducción entre zhuang (Vahcuengh) y chino. Lo desarrolla el autor independiente e3chovivi y se construye mediante fine-tuning sobre ZhuangLLM-embedding, que a su vez deriva de Qwen/Qwen3-Embedding-0.6B. Su función no es generar texto, sino puntuar pares (consulta en zhuang, candidato en chino) para reordenar los resultados que previamente ha recuperado el modelo de embeddings.

El modelo resuelve un problema muy concreto dentro de un pipeline de recuperación en dos etapas: la primera etapa (embedding) hace un recall aproximado del top-20 de candidatos y esta segunda etapa (reranker) reordena esa lista para colocar la traducción correcta en las primeras posiciones. Es relevante para el procesamiento del zhuang, una lengua de bajos recursos con escasa cobertura en modelos multilingües generales.

Arquitectura transformer de 28 capas y dimensión oculta 1024, con 595,8 millones de parámetros en bfloat16 y una cabeza de clasificación de una sola etiqueta. La longitud máxima de posiciones es de 32.768 tokens, aunque el entrenamiento se realizó con 256. La licencia es Apache-2.0, heredada del modelo base, y el repo ocupa 1,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cross-encoder (Qwen3-Embedding-0.6B, 28 capas, hidden 1024) con cabeza Qwen3ForSequenceClassification de 1 etiqueta |
| Parametros totales | 595.777.536 (595,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 posiciones máximas; entrenamiento con 256 |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | zhuang (zha), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3-Embedding-0.6B (28 capas, hidden 1024) y sustituye la cabeza de embedding por una cabeza de clasificación de secuencia con una única etiqueta (`num_labels = 1`). El pooling se realiza sobre el último token no de padding y la puntuación se calcula como `score = W · h`, un único logit lineal sin sesgo (`bias = None`). Los pesos se publican en bfloat16.

El entrenamiento utiliza un esquema listwise dentro de cada grupo de candidatos: un positivo y cinco negativos compitiendo mediante softmax, con pérdida de entropía cruzada group-wise sobre el logit único. Los negativos son otras frases similares de artículos distintos, con longitud limitada al rango 0,7–1,4× la del positivo. El conjunto de datos consta de 3.398 grupos de entrenamiento, 594 de desarrollo y 383 de test, divididos por artículo (no por frase) para evitar fuga de información. Los hiperparámetros son: batch 2, learning rate 2e-5, 3 épocas, bf16, gradient checkpointing, warmup del 10 % y weight decay 0,01. El entrenamiento se completó en una única RTX 4090 de 24 GB en aproximadamente 22 minutos.

Una innovación destacable es el diseño de la semántica de la puntuación: al entrenarse con softmax listwise dentro de un grupo, los valores absolutos no están calibrados y solo el orden relativo dentro de un mismo conjunto de candidatos tiene significado. El autor documenta explícitamente esta decisión y advierte de que no debe fijarse un umbral de corte fijo.

## Capacidades

- Reordenación de pares (consulta en zhuang, candidato en chino) mediante puntuación cross-encoder.
- Recuperación de memorias de traducción: identifica si un candidato chino es la traducción de una frase zhuang.
- Integración en pipelines de recuperación en dos etapas (embedding + reranking).
- Soporte de ranking por `rank()` o `top_k`, o softmax dentro del grupo de candidatos.
- Compatible con la librería `sentence_transformers` (clase `CrossEncoder`) y con `transformers`.
- Idiomas: zhuang (Vahcuengh estándar) y chino.
- No genera texto: emite una única puntuación por par.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo generativo).

## Casos de uso

- Recuperación de memorias de traducción zhuang-chino: dado un segmento zhuang, el modelo reordena los candidatos chinos recuperados por el embedding para colocar la traducción correcta en primera posición, mejorando R@1 de 0,507 a 0,663.
- Asistencia a traductores humanos: integrado en una herramienta CAT (traducción asistida por ordenador), sugiere la coincidencia más probable de la memoria para cada segmento zhuang, reduciendo el tiempo de búsqueda manual.
- Construcción de corpus paralelos: en la alineación de frases zhuang-chino, el reranker valida pares candidatos generados por el embedding, descartando alineaciones incorrectas antes de incorporarlas al corpus.
- Preservación lingüística del zhuang: en proyectos de digitalización de documentación en lenguas de bajos recursos, ayuda a emparejar textos zhuang con sus traducciones chinas de referencia.
- Evaluación de sistemas de traducción: como componente de un pipeline de evaluación, reordena las traducciones candidatas de un sistema para estimar cuál es la más fiel al original zhuang.
- Búsqueda semántica bilingüe en bases documentales: en repositorios con documentos en zhuang y chino, permite localizar el pasaje chino correspondiente a una consulta zhuang, siempre que el embedding haya recuperado el candidato correcto en el top-20.
- Filtrado en pipelines de datos de entrenamiento: descarta pares zhuang-chino mal alineados antes de usarlos para entrenar modelos de traducción, gracias a la mejora de MRR de 0,569 a 0,696.

## Benchmarks y rendimiento

Protocolo: conjunto de test held-out de 383 grupos (dividido por artículo, verificación de fuga 0 %). Para cada consulta, el modelo de embedding recupera el pool completo, se entrega el top-20 al reranker y se calculan las métricas sobre la lista reordenada. Ejecución única.

| Etapa de reordenación | R@1 | R@5 | R@10 | MRR |
|---|---:|---:|---:|---:|
| Solo embedding (pool top-20) | 0,507 | 0,629 | 0,692 | 0,569 |
| Embedding + este reranker | 0,663 | 0,702 | 0,708 | 0,696 |

El AUC en el conjunto de desarrollo sube de 0,498 (base sin entrenar) a 0,841.

Comprobaciones de atajos (shortcut checks):

| Regla de ordenación | R@1 |
|---|---:|
| Más largo es mejor | 0,047 |
| Más corto es mejor | 0,084 |
| Aleatorio | 0,167 |
| Este reranker | 0,663 |

Ordenar por longitud resulta peor que el azar, lo que indica que la puntuación no es un proxy de la longitud. En la tarea más difícil de "¿es este pasaje de referencia útil para traducir esta frase?", el R@1 es solo de 0,376 frente a un baseline aleatorio de 0,167.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en bfloat16 (595,8 M de parámetros); en fp16 similar; en cuantización de 8 bits alrededor de 0,6 GB y en 4 bits alrededor de 0,3 GB (estimación teórica, no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente; el autor entrenó en una RTX 4090 de 24 GB, pero la inferencia cabe en GPUs mucho menores.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU para volúmenes moderados.
- Opciones de despliegue: `sentence_transformers` (CrossEncoder), `transformers`, y potencialmente vLLM o TGI para servir el backbone con cabeza de clasificación (no documentado por el autor); llama.cpp y Ollama no están confirmados para esta cabeza de clasificación.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento completo requirió unos 22 minutos en una RTX 4090, lo que sugiere una inferencia muy ligera por par.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZhuangLLM-reranker | 595,8 M | 32.768 (entrenado a 256) | Reranking zhuang-chino | Apache-2.0 | Hugging Face |
| Qwen3-Embedding-0.6B (base) | 595,8 M | 32.768 | Embedding multilingüe | Apache-2.0 | Hugging Face |
| BGE-reranker-base | ~278 M | 512 | Reranking multilingüe general | MIT | Hugging Face |
| BGE-reranker-v2-m3 | ~568 M | 8.192 | Reranking multilingüe general | Apache-2.0 | Hugging Face |

La comparación directa con rerankers multilingües generales no está disponible en la información proporcionada; los datos de BGE se incluyen como referencia de categoría, no como resultados medidos en el mismo benchmark. El modelo destaca por su especialización en zhuang, idioma con cobertura prácticamente nula en los rerankers generalistas.

## Limitaciones y advertencias

- Sin capacidad de generación: emite una puntuación por par; no puede producir texto ni usarse como traductor.
- Solo reordena, no recupera: cualquier candidato que el embedding no haya recuperado en el top-20 es irrecuperable; el R@10 sobre el pool top-20 está limitado a 0,708.
- Específico de tarea: resuelve "¿es esta la traducción de esta frase?" (memoria de traducción); en la tarea más difícil de "¿es este pasaje de referencia útil para traducir esta frase?", el R@1 es solo de 0,376.
- Evaluación estrecha: 383 grupos, un único dominio (noticias y ensayos de estudiantes) y una sola ejecución; los números deben interpretarse como in-domain.
- Puntuaciones no calibradas: los valores absolutos no tienen significado; no debe fijarse un umbral de corte fijo ni comparar puntuaciones entre consultas.
- Variantes ortográficas del zhuang más allá del Vahcuengh estándar no han sido probadas.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede asignar puntuaciones altas a candidatos incorrectos si el embedding los ha recuperado.
- Sesgos: no documentados por el autor; al entrenarse con un corpus limitado de noticias y ensayos, puede no generalizar a otros registros.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento fuera del dominio evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/e3chovivi/ZhuangLLM-reranker
- Repositorio GitHub: https://github.com/e3chovivi/ZhuangLLM
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
