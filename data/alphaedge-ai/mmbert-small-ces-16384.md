# alphaedge-ai/mmBERT-small-ces-16384

## Resumen

mmBERT-small-ces-16384 es una versión recortada (trimmed) del modelo de codificación multilingüe jhu-clsp/mmBERT-small, especializada en checo (cs) mediante reducción del vocabulario. El modelo original, desarrollado por el grupo JHU CLSP, es un encoder moderno de tipo ModernBERT orientado a extracción de características y fill-mask, y esta variante lo adapta eliminando los tokens poco frecuentes en checo para reducir drásticamente su huella de memoria.

El recorte reduce el vocabulario de 256.000 a 16.384 tokens (un 93,60% menos) y los parámetros de 140.493.696 a 48.481.152 (un 65,49% menos), manteniendo la arquitectura del modelo base. El resultado es un encoder compacto de ~48M de parámetros y ~0,2 GB en el repositorio, pensado para tareas de representación de texto en checo con menor coste de memoria y despliegue.

Es relevante porque demuestra una técnica práctica de compresión de vocabulario (trimming) aplicada a modelos multilingües modernos, útil para escenarios donde solo se necesita un idioma concreto y el ahorro de memoria y almacenamiento es crítico. La licencia es MIT y el modelo está disponible en Hugging Face con la librería transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parámetros totales | 48.481.152 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; el modelo base se describe como "quantized" en los metadatos del Hub, sin detalle de tipos) |
| Idiomas soportados | checo (cs) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del base jhu-clsp/mmBERT-small, un encoder transformer moderno orientado a tareas de comprensión y representación de texto (feature-extraction y fill-mask). La innovación principal de esta variante no está en la arquitectura sino en el proceso de trimming: se reduce el vocabulario del tokenizador de 256.000 a 16.384 tokens, eliminando los tokens no utilizados habitualmente en checo, y se recortan las matrices de embeddings correspondientes, lo que explica la reducción del 65,49% en parámetros.

El proceso de minería de vocabulario utilizó 200.000 textos del dataset lbourdois/fineweb-2-trimming para determinar qué tokens conservar. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de preentrenamiento ni si hubo fases de RLHF o DPO; estos datos corresponden al modelo base mmBERT y no se detallan en la información proporcionada. El modelo base se describe en el paper arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning").

## Capacidades

- Extracción de características (feature-extraction): genera representaciones vectoriales de texto en checo para tareas downstream como clasificación, similitud semántica o recuperación.
- Fill-mask: predicción de tokens enmascarados, útil para tareas de lenguaje enmascarado y evaluación de conocimiento léxico.
- Procesamiento de texto en checo: optimizado para este idioma tras el recorte de vocabulario.
- No soporta generación de texto autoregresiva, tool calling, agentes ni razonamiento multi-paso (es un encoder, no un modelo generativo).
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada: el recorte elimina tokens de otros idiomas, por lo que su rendimiento fuera del checo puede degradarse.

## Casos de uso

- Clasificación de textos en checo: usar los embeddings del modelo como entrada para un clasificador (por ejemplo, análisis de sentimiento o categorización de documentos) en pipelines de NLP en producción, aprovechando su reducido tamaño de ~48M de parámetros.
- Búsqueda semántica y recuperación de información: generar embeddings de documentos y consultas en checo para un motor de búsqueda vectorial, con menor coste de memoria que el modelo original de 140M de parámetros.
- Reranking en pipelines RAG: emplear el encoder para puntuar la relevancia de pasajes recuperados en checo antes de pasarlos a un modelo generativo.
- Detección de similitud y deduplicación: comparar representaciones de textos checos para agrupar o deduplicar contenidos en bases de datos documentales.
- Fill-mask para corrección o autocompletado léxico: usar la cabeza de fill-mask para sugerir tokens enmascarados en tareas de edición o evaluación lingüística en checo.
- Despliegue en entornos con recursos limitados: al ocupar ~0,2 GB y ~48M de parámetros, es adecuado para inferencia en CPU o en GPUs de gama baja en servicios de procesamiento de texto en checo.
- Evaluación de técnicas de compresión: servir como caso de estudio reproducible para medir el impacto del trimming en tareas downstream en checo frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que el modelo recortado "debería comportarse de forma similar al original" con 16.384 tokens, pero no aporta métricas concretas (MMLU, GLUE, etc.) ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~48M de parámetros en safetensors el modelo ocupa ~0,2 GB en disco, por lo que la inferencia en precisión completa requiere del orden de unos pocos cientos de MB de memoria.
- GPU recomendadas: no disponible; por su tamaño, cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) es sobrada, y es viable en CPU.
- Cabe en GPU consumer: sí, con amplio margen, dado su tamaño de ~48M de parámetros.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer, según la model card); no se detallan otras opciones como vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-ces-16384 | 48.481.152 | 16.384 | no disponible | MIT | Hugging Face |
| jhu-clsp/mmBERT-small (base) | 140.493.696 | 256.000 | no disponible | no disponible en la información | Hugging Face |
| Otros encoders multilingües (p. ej. familia mBERT/XLM-R) | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base mmBERT-small es el comparable directo: mismo origen arquitectónico, pero con 140M de parámetros y vocabulario completo de 256.000 tokens, lo que implica mayor huella de memoria y mejor cobertura multilingüe. Esta variante sacrifica cobertura de idiomas por eficiencia en checo.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del checo: el recorte elimina tokens no frecuentes en checo, por lo que el modelo puede fallar o comportarse peor en otros idiomas.
- Riesgo de alucinación: al ser un encoder, no genera texto libre, pero la cabeza de fill-mask puede producir predicciones incorrectas en contextos ambiguos.
- Sesgos: no se documentan sesgos específicos en la información proporcionada; hereda los posibles sesgos del modelo base y del dataset de minería (fineweb-2-trimming).
- Limitaciones de contexto: la longitud máxima de contexto no está especificada en la información disponible.
- Licencia MIT: permite uso comercial con atribución, pero conviene verificar las condiciones del modelo base jhu-clsp/mmBERT-small, cuya licencia no se detalla en la información proporcionada.
- Caveat para producción: la model card advierte explícitamente de que el modelo "puede no funcionar bien para otros idiomas"; no debe usarse como encoder multilingüe general.
- No apto para tareas generativas, agentes, tool calling ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-ces-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
