# alphaedge-ai/mmBERT-small-ben-16384

## Resumen

mmBERT-small-ben-16384 es una versión recortada (trimmed) del modelo de codificación multilingüe jhu-clsp/mmBERT-small, especializada en bengalí mediante reducción del vocabulario. Lo publica alphaedge-ai y hereda la arquitectura ModernBERT del modelo base. El recorte reduce el vocabulario de 256.000 a 16.384 tokens, lo que disminuye el tamaño del modelo un 65,49 % (de 140.493.696 a 48.481.152 parámetros) y reduce la huella de memoria en disco a unos 0,2 GB.

El modelo está pensado para tareas de extracción de características y fill-mask en bengalí, con una ventana de contexto de 16.384 tokens (indicada en el nombre del modelo). Su relevancia radica en que permite desplegar un codificador multilingüe ModernBERT en entornos con recursos limitados cuando solo se necesita un idioma, a costa de perder cobertura en el resto de lenguas.

La licencia es MIT y los pesos están en formato safetensors, compatibles con la librería transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 48.481.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (segun el nombre del modelo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bengali (bn) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de jhu-clsp/mmBERT-small, un encoder ModernBERT multilingüe presentado en el paper arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). La arquitectura es un transformer encoder con atención bidireccional, orientado a tareas de representación y fill-mask, no a generación autoregresiva.

El proceso de recorte (trimming) se aplicó sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes en bengalí. Se eliminaron los tokens poco frecuentes en ese idioma, reduciendo el vocabulario un 93,60 % (de 256.000 a 16.384 tokens) y el número de parámetros un 65,49 %. No se dispone de información sobre el número de tokens de entrenamiento original ni sobre si hubo ajuste fino posterior al recorte.

## Capacidades

- Extracción de características (embeddings) para textos en bengalí.
- Relleno de máscaras (fill-mask) en bengalí.
- Codificación bidireccional de secuencias de hasta 16.384 tokens.
- Tareas derivadas de representación: clasificación, similitud semántica y recuperación de información, siempre que se añada una cabeza de tarea.
- No soporta generación de texto autoregresiva, tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe muy limitada: el recorte de vocabulario elimina tokens de otras lenguas, por lo que el rendimiento fuera del bengalí se degrada.

## Casos de uso

- Clasificación de documentos en bengalí: usar los embeddings del modelo como entrada a un clasificador ligero (regresión logística o MLP) para categorizar noticias, reseñas o formularios; el tamaño reducido permite ejecutarlo en CPU.
- Búsqueda semántica en corpus bengalíes: generar embeddings de párrafos y documentos para un índice vectorial, aprovechando la ventana de 16.384 tokens para fragmentos largos sin trocear en exceso.
- Relleno de máscaras para corrección o autocompletado: usar la cabeza fill-mask en herramientas de asistencia de escritura en bengalí.
- Deduplicación y agrupación de textos: calcular similitud coseno entre embeddings para detectar duplicados o agrupar documentos similares en pipelines de limpieza de datos.
- Filtrado de contenido en plataformas: clasificar comentarios o publicaciones en bengalí para moderación, con un modelo de 48 millones de parámetros desplegable en servidores modestos.
- Extracción de características para modelos downstream: servir como backbone congelado en tareas de NER o análisis de sentimiento en bengalí, reduciendo el coste de entrenamiento frente al modelo original de 140 millones de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (48 millones de parámetros, unos 194 MB de pesos) y aproximadamente 100 MB en fp16; el repositorio ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer sirve; no requiere GPU dedicada, funciona en CPU con latencia aceptable para tareas de codificación.
- Cabe en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) e incluso en entornos sin GPU.
- Opciones de despliegue: transformers (librería nativa), y potencialmente ONNX o servidores de inferencia de embeddings; no se indica soporte específico de vLLM, llama.cpp ni Ollama, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-ben-16384 | 48,5 M | 16.384 | bengalí | MIT | Recorte del mmBERT-small para bengalí |
| jhu-clsp/mmBERT-small | 140,5 M | no disponible | multilingüe | no disponible | Modelo base original, vocabulario de 256.000 tokens |
| mBERT (bert-base-multilingual-cased) | ~178 M | 512 | multilingüe | Apache 2.0 | Encoder multilingüe clásico, contexto corto |

## Limitaciones y advertencias

- El recorte de vocabulario degrada el rendimiento en idiomas distintos del bengalí; no debe usarse como modelo multilingüe general.
- Riesgo de alucinación no aplica directamente por ser un encoder, pero los embeddings pueden reflejar sesgos presentes en los datos de fineweb-2.
- La ventana de contexto de 16.384 tokens se deduce del nombre del modelo; no se detalla en la model card.
- No se han publicado benchmarks que confirmen que el rendimiento en bengalí se mantiene respecto al modelo original.
- Licencia MIT: permite uso comercial con atribución, pero conviene revisar las condiciones del modelo base jhu-clsp/mmBERT-small, cuya licencia no se indica en la información disponible.
- El número de descargas (28) y likes (0) es muy bajo, por lo que el modelo tiene poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-ben-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de recorte: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
