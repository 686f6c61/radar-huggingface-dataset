# alphaedge-ai/mmBERT-small-mlg-32768

## Resumen

mmBERT-small-mlg-32768 es una versión recortada (trimmed) del modelo codificador multilingüe jhu-clsp/mmBERT-small, publicada por alphaedge-ai y optimizada específicamente para el idioma malgache (código ISO `mg`). El proceso de trimming reduce el vocabulario original de 256.000 tokens a 32.768, lo que recorta el tamaño del modelo un 61,01% (de 140.493.696 a 54.772.608 parámetros) y disminuye drásticamente su huella en memoria.

Se trata de un encoder basado en la arquitectura ModernBERT, orientado a tareas de extracción de características y fill-mask. Al eliminar los tokens poco frecuentes en malgache, el modelo conserva un comportamiento esperado similar al original en esa lengua, pero pierde capacidad para otros idiomas cuyo vocabulario fue podado. Es relevante para despliegues en entornos con recursos limitados que necesiten procesamiento de texto en malgache, como clasificación, búsqueda semántica o embeddings, con un coste mucho menor que el modelo completo.

El modelo se distribuye en formato safetensors bajo licencia MIT, con 54,77 millones de parámetros y un tamaño de repositorio de 0,2 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parámetros totales | 54.772.608 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; el tag indica relación `quantized` respecto al base, pero no se detallan formatos de cuantización) |
| Idiomas soportados | malgache (`mg`) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Vocabulario | 32.768 tokens (original: 256.000; reducción del 87,20%) |
| Modelo base | jhu-clsp/mmBERT-small |
| Pipeline | fill-mask / feature-extraction |

## Arquitectura y entrenamiento

El modelo deriva de jhu-clsp/mmBERT-small, un encoder multilingüe de la familia ModernBERT presentado en el paper arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). La arquitectura es de tipo transformer encoder con atención bidireccional, adecuada para tareas de comprensión y representación de texto más que para generación autoregresiva.

El ajuste realizado por alphaedge-ai consiste en un trimming de vocabulario: se minaron 99.745 textos del conjunto lbourdois/fineweb-2-trimming para identificar los tokens relevantes en malgache y eliminar el resto del vocabulario original. No se indica en la información disponible si hubo reentrenamiento adicional, fine-tuning posterior ni datos sobre número de tokens de entrenamiento, composición del dataset o técnicas de alineación como RLHF o DPO. La reducción de parámetros (61,01%) proviene principalmente del recorte de la matriz de embeddings y de la capa de salida del vocabulario.

## Capacidades

- Extracción de características y generación de embeddings de texto en malgache.
- Relleno de máscaras (fill-mask) para predicción de tokens enmascarados.
- Codificación bidireccional de contexto, apta para comprensión de texto.
- No dispone de generación autoregresiva de texto ni de modo de razonamiento.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente.
- Capacidad multilingüe limitada al malgache: los tokens de otros idiomas fueron eliminados del vocabulario.
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Clasificación de textos en malgache: usar los embeddings del encoder como entrada a un clasificador ligero (por ejemplo, regresión logística o una cabeza entrenada) para moderación de contenido, detección de spam o categorización de noticias, aprovechando el reducido tamaño del modelo.
- Búsqueda semántica y recuperación de información: generar embeddings de documentos y consultas en malgache para un motor de búsqueda vectorial, con una huella de memoria mucho menor que el modelo base completo.
- Sistemas de preguntas y respuestas extractivas: emplear el modelo como codificador en pipelines de QA donde se localiza la respuesta dentro de un pasaje, tarea para la que los encoders bidireccionales son adecuados.
- Análisis de sentimiento y minería de opiniones: procesar reseñas o comentarios en malgache en entornos con GPU consumer o incluso CPU, gracias a los 54,77 millones de parámetros.
- Deduplicación y agrupamiento de documentos: calcular similitud entre textos mediante embeddings para eliminar duplicados o agrupar contenidos temáticamente en corpus en malgache.
- Etiquetado de secuencias (NER, POS): afinar el encoder con una cabeza de clasificación token a token para extracción de entidades en textos en malgache, con coste de entrenamiento reducido.
- Preprocesamiento en pipelines de NLP de bajo recurso: servir como componente de codificación en aplicaciones donde el presupuesto de memoria es crítico (dispositivos edge, contenedores pequeños).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que el modelo recortado "debería rendir de forma similar al original" en malgache, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 54,77 millones de parámetros en safetensors (aproximadamente 0,2 GB de pesos en precisión de 32 bits), la inferencia cabe holgadamente en cualquier GPU consumer; en fp16 rondaría los 110 MB de pesos.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requieren A100 ni H100. Funciona en RTX 4090, RTX 3090, GPUs de gama media e incluso en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), y previsiblemente vLLM, TGI, llama.cpp u Ollama no están documentados para este modelo; al ser un encoder, las opciones habituales son transformers, ONNX Runtime o servidores de embeddings.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Contexto | Licencia | Idiomas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-mlg-32768 | 54.772.608 | 32.768 | no disponible | MIT | malgache (`mg`) |
| jhu-clsp/mmBERT-small (base) | 140.493.696 | 256.000 | no disponible | no disponible en la información | multilingüe |
| Otros encoders multilingües (p. ej. XLM-R base) | no disponible en la información | no disponible | no disponible | no disponible | multilingüe |

El modelo recortado ofrece un 61,01% menos de parámetros que su base, a cambio de perder cobertura multilingüe fuera del malgache. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otros idiomas: el modelo no es adecuado para textos multilingües ni para idiomas distintos del malgache.
- Riesgo de alucinación no aplica en el mismo sentido que en modelos generativos, pero sí puede producir predicciones de fill-mask incorrectas o poco fiables en dominios especializados.
- No se han publicado benchmarks que validen el rendimiento real frente al modelo original en malgache.
- La longitud de contexto no está documentada en la información disponible, lo que dificulta planificar entradas largas.
- Licencia MIT: permite uso comercial con atribución, sin restricciones adicionales conocidas.
- El modelo tiene muy pocas descargas (28) y 0 likes, por lo que su validación comunitaria es escasa; conviene evaluarlo en el caso de uso concreto antes de llevarlo a producción.
- Al ser un encoder, no genera texto libre ni soporta modos de razonamiento o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-mlg-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
