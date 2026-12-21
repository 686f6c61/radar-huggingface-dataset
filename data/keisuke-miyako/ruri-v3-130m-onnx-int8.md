# keisuke-miyako/ruri-v3-130m-onnx-int8

## Resumen

`ruri-v3-130m-onnx-int8` es una versión cuantizada a INT8 y exportada al formato ONNX del modelo `cl-nagoya/ruri-v3-130m`, un encoder basado en la arquitectura ModernBERT orientado a japonés. Lo publica el usuario keisuke-miyako como derivado del modelo original de cl-nagoya, y su propósito principal es facilitar la inferencia en entornos con recursos limitados o sin soporte nativo de PyTorch, aprovechando las ventajas de ONNX Runtime.

El modelo conserva la arquitectura ModernBERT del original, con 130 millones de parámetros y una ventana de contexto larga característica de esta familia (hasta 8192 tokens en ModernBERT, aunque la model card no lo detalla). Al estar cuantizado a INT8, reduce el tamaño del repositorio a aproximadamente 0,1 GB, lo que permite desplegarlo en CPU, dispositivos edge o entornos con poca memoria.

Su relevancia radica en que ofrece una alternativa ligera y portable para tareas de representación de texto en japonés (embeddings, clasificación, recuperación semántica) sin necesidad de GPU, aunque con la contrapartida de una comunidad mínima (3 descargas, 0 likes) y ausencia de documentación detallada sobre el proceso de cuantización o evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parámetros totales | 130 millones (según nombre del modelo) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ModernBERT soporta hasta 8192 tokens, no confirmado en la ficha) |
| Tipos de cuantización | INT8 (ONNX) |
| Idiomas soportados | Japonés (ja) |
| Licencia | no disponible |
| Formato de pesos | ONNX (cuantizado INT8) |

## Arquitectura y entrenamiento

El modelo se basa en `cl-nagoya/ruri-v3-130m`, un encoder de la familia ModernBERT desarrollado por cl-nagoya para japonés. ModernBERT es una arquitectura transformer encoder-only que incorpora mejoras sobre BERT clásico: rotary positional embeddings (RoPE), atención con flash attention, y una ventana de contexto extendida (hasta 8192 tokens en la versión original). El modelo original ruri-v3 está orientado a generar representaciones de texto (embeddings) de alta calidad para japonés, útil en tareas de búsqueda semántica, RAG y clasificación.

La versión aquí descrita es una exportación a ONNX con cuantización INT8 realizada por keisuke-miyako. No se dispone de información sobre el proceso de cuantización (calibración, método de cuantización dinámica o estática), ni sobre datos de entrenamiento del modelo base, ni sobre si hubo ajuste fino posterior. Tampoco se documentan innovaciones técnicas adicionales más allá de las propias de ModernBERT y de la cuantización para reducir el tamaño y acelerar la inferencia en CPU.

## Capacidades

- Generación de embeddings de texto en japonés (representaciones vectoriales para búsqueda semántica, similitud y recuperación).
- Clasificación de texto y análisis de sentimiento (como encoder, requiere cabezales adicionales).
- Extracción de características y fine-tuning para tareas downstream en japonés.
- Inferencia en CPU y entornos sin GPU gracias al formato ONNX e INT8.
- Soporte de contexto largo (hasta 8192 tokens en ModernBERT original, no confirmado en esta versión).
- No soporta generación de texto autoregresiva, tool calling, agentes ni capacidades multimodales (es un encoder, no un modelo generativo).

## Casos de uso

- Búsqueda semántica en japonés: el modelo puede generar embeddings de documentos y consultas para un motor de búsqueda vectorial, aprovechando su contexto largo para indexar fragmentos extensos sin truncar.
- Sistemas RAG (retrieval-augmented generation) en japonés: se usaría como encoder de recuperación para seleccionar los pasajes más relevantes antes de pasarlos a un LLM generativo, reduciendo costes al ejecutarse en CPU.
- Clasificación de documentos y correos en japonés: añadiendo un cabezal de clasificación sobre el embedding del token [CLS] o mediante pooling, puede categorizar tickets, reseñas o noticias en producción con baja latencia.
- Detección de duplicados y clustering de textos: al generar embeddings normalizados, permite agrupar documentos similares o detectar near-duplicates en corpus japoneses.
- Análisis de sentimiento y moderación de contenido: fine-tuning ligero sobre el encoder para clasificar opiniones o filtrar contenido en plataformas con tráfico japonés.
- Despliegue en dispositivos edge o entornos sin GPU: al ser ONNX INT8 de ~0,1 GB, puede ejecutarse en servidores CPU, contenedores ligeros o incluso dispositivos embebidos para tareas de NLP en japonés.
- Indexación offline de grandes corpus: la cuantización INT8 reduce el uso de memoria y acelera el procesamiento por lotes en CPU, adecuado para pipelines de ingesta masiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: al ser ONNX INT8 de ~0,1 GB, requiere aproximadamente 100-200 MB de RAM para los pesos, más overhead de ONNX Runtime (típicamente 200-500 MB adicionales según el batch).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Si se usa GPU, cualquier GPU con soporte CUDA y ONNX Runtime-GPU (por ejemplo, RTX 3060, RTX 4090, A100) funcionaría, aunque el modelo es demasiado pequeño para aprovechar GPUs de gama alta.
- Cabe en consumer GPU: sí, en cualquier GPU consumer, e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), posiblemente integrable en vLLM o TGI no aplica (es encoder, no generativo); se puede usar con Hugging Face Optimum, transformers.js o servidores de embeddings compatibles con ONNX.
- Latencia y throughput estimados: no disponible. Para un encoder de 130M en INT8 en CPU moderna, se esperan latencias de decenas de milisegundos por secuencia corta, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| ruri-v3-130m-onnx-int8 (este) | 130M | no disponible (ModernBERT hasta 8192) | ja | no disponible | ONNX INT8 | Hugging Face, 3 descargas |
| cl-nagoya/ruri-v3-130m (base) | 130M | hasta 8192 (ModernBERT) | ja | no disponible | safetensors/PyTorch | Hugging Face, modelo original |
| cl-nagoya/ruri-v3-310m | 310M | hasta 8192 | ja | no disponible | safetensors/PyTorch | Hugging Face |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | ~118M | 512 | multilingüe (incl. ja) | Apache 2.0 | PyTorch/ONNX | Hugging Face, muy popular |

El modelo aquí descrito es una variante cuantizada del original, por lo que su rendimiento en tareas de embeddings debería ser cercano al de `ruri-v3-130m`, con posible pérdida menor por la cuantización INT8. Frente a alternativas multilingües como MiniLM, ruri-v3 está especializado en japonés y ofrece contexto mucho más largo (hasta 8192 tokens en ModernBERT), aunque su licencia no está documentada en esta ficha.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si permite uso comercial; es necesario consultar el repositorio del modelo base `cl-nagoya/ruri-v3-130m` para conocer los términos.
- Documentación mínima: la model card no detalla el proceso de cuantización, la evaluación ni los datos de entrenamiento, lo que dificulta validar su calidad en producción.
- Comunidad muy reducida: solo 3 descargas y 0 likes, sin evidencia de uso en producción ni reportes de rendimiento.
- Es un encoder, no un modelo generativo: no puede generar texto, mantener conversaciones ni ejecutar tool calling.
- Especializado en japonés: su rendimiento en otros idiomas no está garantizado y probablemente sea pobre.
- Posible pérdida de precisión por cuantización INT8: aunque suele ser pequeña en encoders, no hay benchmarks que lo confirmen.
- Sin información sobre sesgos: al no haber documentación, no se conocen sesgos específicos del modelo base ni de la cuantización.
- Riesgo de alucinación no aplica directamente (no genera texto), pero los embeddings pueden reflejar sesgos del corpus de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/keisuke-miyako/ruri-v3-130m-onnx-int8
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-130m
- Organización cl-nagoya: https://huggingface.co/cl-nagoya
- ModernBERT (arquitectura): no se proporciona enlace en la información disponible.
