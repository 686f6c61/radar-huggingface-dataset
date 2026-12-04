# e3chovivi/ZhuangLLM-reranker

## Resumen

ZhuangLLM-reranker es un cross-encoder de reordenación (reranker) especializado en la recuperación de memoria de traducción entre zhuang (Vahcuengh) y chino. Lo desarrolla el usuario e3chovivi como segunda pieza de una arquitectura de recuperación en dos etapas para un par de lenguas de bajos recursos: primero un modelo de embeddings (ZhuangLLM-embedding, a su vez derivado de Qwen/Qwen3-Embedding-0.6B) recupera los 20 candidatos más probables y después este reranker reordena esos candidatos según su probabilidad de ser la traducción correcta. No genera texto: emite una única puntuación por par consulta-candidato.

El modelo se construye sobre el backbone de Qwen3-Embedding-0.6B (28 capas, dimensión oculta 1024) al que se le añade una cabeza lineal de clasificación de secuencia con una sola etiqueta (`Qwen3ForSequenceClassification`, `num_labels = 1`). Tiene 595,8 millones de parámetros en bfloat16 y una longitud máxima de posiciones de 32.768, aunque el entrenamiento se realizó con 256 tokens. La licencia es Apache-2.0, heredada del modelo base.

Su relevancia radica en que aborda un problema poco cubierto: la recuperación de traducciones para una lengua de bajos recursos como el zhuang, con una evaluación honesta y detallada de sus límites. El reranker mejora el R@1 de 0,507 a 0,663 sobre el pool de 20 candidatos del modelo de embeddings, y el AUC en el conjunto de desarrollo pasa de 0,498 (base sin entrenar) a 0,841.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en Qwen3-Embedding-0.6B (28 capas, hidden 1024) con cabeza `Qwen3ForSequenceClassification`, `num_labels = 1` |
| Parametros totales | 595.777.536 (595,8M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 posiciones máximas; entrenamiento con 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; no se documentan cuantizaciones) |
| Idiomas soportados | zha (zhuang/Vahcuengh), zh (chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder que procesa conjuntamente la consulta en zhuang y el candidato en chino, aplica el backbone transformer de Qwen3-Embedding-0.6B y extrae el último token no de padding (pooling de último token no-pad). Sobre esa representación aplica una cabeza lineal sin sesgo (`score = W · h`), produciendo un único logit por par. La longitud máxima de posiciones es de 32.768, aunque el entrenamiento se hizo con 256 tokens.

El entrenamiento se realizó con 3.398 grupos de entrenamiento, 594 de desarrollo y 383 de test, divididos por artículo (no por frase) para evitar filtración de datos. Los negativos se seleccionaron entre frases similares de otros artículos, con longitud limitada al rango 0,7–1,4× la del positivo. La pérdida es una entropía cruzada listwise por grupo sobre un único logit, con softmax dentro del grupo de candidatos (1 positivo y 5 negativos compitiendo). Hiperparámetros: batch 2, learning rate 2e-5, 3 épocas, bf16, gradient checkpointing, warmup del 10 % y weight decay 0,01. Se entrenó en una única RTX 4090 de 24 GB en aproximadamente 22 minutos.

## Capacidades

- Puntuación de pares consulta-candidato: dado un par (frase en zhuang, frase en chino), devuelve un logit que indica la probabilidad relativa de que el candidato sea la traducción correcta.
- Reordenación de listas de candidatos: recibe un pool de candidatos (típicamente top-20 recuperados por el modelo de embeddings) y los reordena por relevancia.
- Recuperación de memoria de traducción entre zhuang y chino: tarea específica para la que fue entrenado.
- Capacidad cross-lingual zhuang-chino: maneja ambos idiomas en el par de entrada.
- No soporta generación de texto, tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio). No dispone de modo thinking.

## Casos de uso

- Memoria de traducción asistida para zhuang-chino: en un sistema CAT (computer-assisted translation), el reranker reordena las traducciones candidatas recuperadas por el modelo de embeddings para presentar al traductor la opción más probable en primer lugar, aprovechando la mejora de R@1 de 0,507 a 0,663.
- Construcción de corpus paralelos: dado un corpus de frases en zhuang y otro en chino, el pipeline embeddings + reranker permite alinear pares de frases con mayor precisión, facilitando la creación de datos paralelos para entrenar modelos de traducción.
- Búsqueda de concordancias bilingües: en una herramienta de consulta lingüística, el reranker ordena las frases chinas candidatas para una consulta en zhuang, priorizando las traducciones reales frente a falsos positivos.
- Soporte a la traducción humana en contextos de bajos recursos: para lenguas con pocos recursos como el zhuang, donde los modelos generativos no son fiables, un sistema de recuperación + reranking ofrece sugerencias verificables en lugar de traducciones generadas.
- Evaluación y curación de datasets de traducción: el reranker puede usarse para puntuar y filtrar pares de frases en la construcción de datasets de memoria de traducción, descartando candidatos con baja puntuación relativa.
- Investigación en recuperación cross-lingual de bajos recursos: sirve como componente reproducible (entrenamiento en 22 minutos en una RTX 4090) para experimentar con arquitecturas de dos etapas en pares de lenguas poco cubiertos.

## Benchmarks y rendimiento

Protocolo: conjunto de test reservado de 383 grupos, dividido por artículo (comprobación de filtración del 0 %). Para cada consulta, el modelo de embeddings recupera el pool completo y los top-20 se pasan al reranker. Métricas calculadas sobre la lista reordenada. Ejecución única.

| Etapa de reordenación | R@1 | R@5 | R@10 | MRR |
|---|---:|---:|---:|---:|
| Solo embeddings (pool top-20) | 0,507 | 0,629 | 0,692 | 0,569 |
| Embeddings + este reranker | 0,663 | 0,702 | 0,708 | 0,696 |

El AUC en el conjunto de desarrollo pasa de 0,498 (base sin entrenar) a 0,841.

Comprobaciones de atajos (reglas de ordenación alternativas):

| Regla de ordenación | R@1 |
|---|---:|
| Más largo es mejor | 0,047 |
| Más corto es mejor | 0,084 |
| Aleatorio | 0,167 |
| Este reranker | 0,663 |

Ordenar por longitud es peor que el azar, lo que indica que la puntuación no es un proxy de la longitud.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en bfloat16 (595,8M parámetros × 2 bytes), más el overhead de activaciones y del pool de candidatos. Cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM. El entrenamiento se realizó en una RTX 4090 de 24 GB, pero la inferencia es viable en GPUs mucho menores (RTX 3060, RTX 4060, etc.).
- Cabe en GPU consumer: sí, en cualquier GPU consumer con 4 GB o más de VRAM; también es viable en CPU para volúmenes moderados.
- Opciones de despliegue: transformers, sentence-transformers (`CrossEncoder`), vLLM (si soporta el modelo de clasificación), TGI. No se documentan despliegues con llama.cpp u Ollama (no hay GGUF publicado).
- Latencia y throughput estimados: no disponibles en la información proporcionada. El entrenamiento de 3 épocas sobre 3.398 grupos tardó unos 22 minutos en una RTX 4090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZhuangLLM-reranker | 595,8M | 32.768 (entrenado a 256) | Reranking zhuang-chino (memoria de traducción) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-Embedding-0.6B (base) | 595,8M | 32.768 | Embeddings multilingües | Apache-2.0 | Hugging Face |
| ZhuangLLM-embedding | no disponible | no disponible | Recuperación zhuang-chino (primera etapa) | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de reranking zhuang-chino en la información proporcionada; la comparativa se limita a los componentes del mismo pipeline.

## Limitaciones y advertencias

- Sin capacidad de generación: emite una puntuación por par; no puede producir texto ni usarse como traductor.
- Solo reordena, no recupera: cualquier candidato que el modelo de embeddings no haya recuperado no puede recuperarse. El R@10 sobre el pool top-20 está limitado a 0,708.
- Específico de tarea: resuelve "¿es esta la traducción de esta frase?" (memoria de traducción). En la tarea más difícil "¿es este pasaje de referencia útil para traducir esta frase?", el R@1 es solo de 0,376 (frente a una línea base aleatoria de 0,167); el modelo no hace ese trabajo.
- Evaluación estrecha: 383 grupos, un único dominio de corpus (noticias y ensayos de estudiantes) y una sola ejecución. Los números deben tratarse como in-domain.
- Puntuaciones no calibradas: los valores absolutos no tienen significado propio; solo es válido el orden relativo dentro de un mismo conjunto de candidatos. No se debe fijar un umbral fijo; usar `rank()`, `top_k` o softmax dentro del grupo.
- Variantes ortográficas del zhuang más allá del Vahcuengh estándar no han sido evaluadas.
- Sesgos conocidos: no documentados en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido generativo (no genera texto), pero sí existe riesgo de puntuaciones erróneas en pares fuera de distribución.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se hereda del modelo base Qwen3-Embedding-0.6B; conviene verificar las condiciones de este último.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/e3chovivi/ZhuangLLM-reranker
- Repositorio GitHub (citado en la model card): https://github.com/e3chovivi/ZhuangLLM
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
