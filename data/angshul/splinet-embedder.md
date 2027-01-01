# Angshul/SpliNet-Embedder

## Resumen

SpliNet-Embedder es la versión de generación de embeddings de frases del modelo SpliNet, publicado por el autor Angshul (Angshul Majumdar) en Hugging Face. Su propósito es la extracción de características y la similitud semántica entre frases en inglés, emitiendo vectores de 768 dimensiones L2-normalizados mediante *masked mean pooling* sobre un encoder de 82,3 millones de parámetros.

El modelo se ha afinado de extremo a extremo con aprendizaje contrastivo simétrico sobre 134.378 pares positivos duplicados del corpus QQP, durante una única época y 8.958 pasos de optimización. Se distribuye como TorchScript desplegable (`splinet_embedder.ts`) junto con el checkpoint original, el tokenizador SentencePiece, una interfaz FastAPI y los resultados de evaluación.

Su relevancia es limitada pero concreta: es un encoder compacto, desplegable sin dependencias de frameworks pesados y con métricas de recuperación publicadas (STSBenchmark, SciFact y Twenty Newsgroups), lo que permite evaluar su idoneidad para tareas de búsqueda semántica antes de adoptarlo. La licencia AGPL-3.0 condiciona seriamente su uso en productos propietarios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer (SpliNet), exportado a TorchScript |
| Parámetros totales | 82.270.464 (solo encoder) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens máximo de entrada |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | TorchScript (`.ts`) y checkpoint PyTorch (`.pt`) |
| Dimensión de embedding | 768 |
| Pooling | Media enmascarada (*masked mean*) |
| Normalización de salida | L2 |
| Tokenizador | SentencePiece (`spiece.model`) |
| Tamaño del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

SpliNet-Embedder reutiliza el encoder del modelo base SpliNet y lo adapta a la tarea de similitud de frases mediante ajuste fino completo de extremo a extremo. La salida se obtiene aplicando *masked mean pooling* sobre las representaciones del encoder y normalizando el vector resultante a norma L2, de modo que la similitud coseno entre dos frases equivale directamente al producto escalar de sus embeddings.

El ajuste se realizó con aprendizaje contrastivo simétrico sobre 134.378 pares positivos de duplicados del dataset QQP (Quora Question Pairs). El entrenamiento duró una época y 8.958 pasos de optimización. No se documenta en la información disponible el volumen total de tokens de preentrenamiento, la composición del dataset base, ni si hubo etapas adicionales de RLHF o DPO (en un modelo de embeddings estos procedimientos no aplican del mismo modo que en modelos generativos). El checkpoint resultante se exporta a TorchScript para eliminar la dependencia de la definición de clase original en el momento del despliegue.

## Capacidades

- Generación de embeddings de frases en inglés con dimensión fija de 768 y norma L2 unitaria.
- Cálculo de similitud semántica y similitud coseno entre dos o más textos.
- Extracción de características (*feature-extraction*) como pipeline principal del repositorio.
- Búsqueda semántica y recuperación de documentos densa (evaluada en SciFact con MRR@10, nDCG@10 y Recall@10/100).
- Agrupamiento y clasificación no supervisada de textos (evaluada en Twenty Newsgroups con V-measure, homogeneidad y complitud).
- Soporte de lotes de frases mediante la función `encode` de la API.
- Servicio HTTP con FastAPI con los endpoints `/health`, `/model-info`, `/embed` y `/similarity`.
- No dispone de generación de texto, tool calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Búsqueda semántica en corpus técnicos: el modelo transforma consultas y documentos en vectores de 768 dimensiones comparables por producto escalar, adecuado para índices vectoriales en inglés con fragmentos de hasta 512 tokens.
- Deduplicación de preguntas y contenido en plataformas de soporte: los pares QQP usados en el entrenamiento son directamente análogos a detección de duplicados en foros y bases de conocimiento.
- Recuperación de evidencia científica: las métricas publicadas en SciFact (Recall@100 de 0,4413) permiten usarlo como primera etapa de un pipeline de recuperación seguido de un reranker.
- Agrupamiento de noticias y tickets: la evaluación en Twenty Newsgroups (V-measure 0,1532) sirve como referencia de partida para clustering temático no supervisado.
- Clasificación por similitud a prototipos: para etiquetado de textos cortos en inglés comparando cada documento con embeddings de ejemplos representativos de cada clase.
- Microservicio de similitud en producción: el repositorio incluye `api.py` con FastAPI y un TorchScript autónomo, lo que permite desplegar un endpoint `/similarity` sin cargar la clase original del modelo.
- Filtrado previo en pipelines de RAG: como etapa de recuperación densa en inglés sobre fragmentos de documentos, antes de pasar los candidatos a un modelo generador.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---:|
| STSBenchmark | Pearson | 0,5257 |
| STSBenchmark | Spearman | 0,5174 |
| SciFact | nDCG@10 | 0,1928 |
| SciFact | MAP@10 | 0,1686 |
| SciFact | MRR@10 | 0,1766 |
| SciFact | Recall@10 | 0,2614 |
| SciFact | Recall@100 | 0,4413 |
| Twenty Newsgroups | V-measure medio | 0,1532 |
| Twenty Newsgroups | Homogeneidad media | 0,1510 |
| Twenty Newsgroups | Complitud media | 0,1555 |

La evaluación de Twenty Newsgroups se realizó sobre 59.545 textos de los diez subconjuntos. No se han publicado en la información disponible resultados comparativos con otros modelos de embeddings en los mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,33 GB solo para pesos (82,3 millones de parámetros), más el *overhead* de activaciones, que depende del tamaño de lote y de la longitud de las secuencias hasta 512 tokens.
- En FP16/BF16, los pesos ocupan aproximadamente 0,16 GB, por lo que cabe con holgura en cualquier GPU de consumo con 4 GB o más de VRAM.
- GPU recomendadas: cualquier RTX 3060/4060 o superior para uso en producción moderada; A100, H100 o L4 si se necesita alto *throughput* por lotes grandes. El modelo también puede ejecutarse en CPU para volúmenes bajos.
- Opciones de despliegue: TorchScript nativo (archivo `splinet_embedder.ts`), carga del checkpoint `.pt` con PyTorch, y el servidor FastAPI incluido (`python api.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo ni dispone de pesos GGUF.
- Latencia y *throughput* estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas directas con otros modelos de embeddings, ni datos de parámetros, contexto o licencia de alternativas. Los modelos de la misma categoría y tamaño (encoders de 80-110 millones de parámetros con salida de 768 dimensiones) no se incluyen aquí por falta de datos verificables en la ficha.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SpliNet-Embedder | 82,3 M | 512 tokens | AGPL-3.0 | Hugging Face (TorchScript + checkpoint) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso en un servicio de red obliga a liberar el código fuente del servicio bajo la misma licencia, lo que impide su integración en productos propietarios cerrados.
- Solo inglés: no hay soporte documentado para otros idiomas, por lo que su uso en corpus multilingües degradará la calidad de los embeddings.
- Ventana máxima de 512 tokens: los documentos más largos deben trocearse, lo que puede romper la coherencia semántica de pasajes extensos.
- Métricas de recuperación bajas: en SciFact el MRR@10 es de 0,1766 y el Recall@10 de 0,2614, valores que indican que el modelo no es competitivo como recuperador denso de primera línea; conviene validarlo sobre el dominio concreto antes de adoptarlo.
- Calidad de similitud moderada: el Pearson de 0,5257 en STSBenchmark sugiere que la ordenación de pares por similitud será imprecisa en casos matizados.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos en similitud: dos frases distintas pueden recibir una puntuación alta al estar próximas en el espacio de embeddings.
- Sesgos: al entrenarse solo con pares QQP, puede heredar los sesgos de dominio y estilo de ese corpus (preguntas de Quora), con peor generalización a otros registros.
- Entrenamiento mínimo: una sola época y 8.958 pasos sobre 134.378 pares es un ajuste ligero, lo que sugiere margen de mejora pero también riesgo de un ajuste pobre de la tarea.
- Repositorio con cero descargas y cero *likes* en el momento de la consulta: no hay evidencia de uso en producción ni de mantenimiento continuado.
- No se documentan tipos de cuantización ni soporte para formatos de inferencia optimizados (GGUF, ONNX), lo que limita las opciones de despliegue en entornos sin PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Angshul/SpliNet-Embedder
- Modelo base: https://huggingface.co/Angshul/SpliNet
- Código fuente del modelo: https://github.com/AngshulMajumdar/SpliNet
- API y despliegue: https://github.com/AngshulMajumdar/SpliNet-Embedder-API
