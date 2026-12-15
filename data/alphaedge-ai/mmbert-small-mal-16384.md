# alphaedge-ai/mmBERT-small-mal-16384

## Resumen

`alphaedge-ai/mmBERT-small-mal-16384` es una versión recortada (trimmed) de `jhu-clsp/mmBERT-small`, un encoder multilingüe basado en la arquitectura ModernBERT desarrollado por el JHU Center for Language and Speech Processing. La variante ha sido optimizada específicamente para malabar (código `ml`) mediante reducción del vocabulario: pasa de 256.000 tokens a 16.384, lo que reduce el tamaño del modelo un 65,49% (de 140,5M a 48,5M de parámetros) y su huella de memoria de forma proporcional.

El modelo está pensado para tareas de extracción de características y fill-mask en malabar, con una ventana de contexto de 16.384 tokens (de ahí el sufijo del nombre). Al eliminar los tokens poco frecuentes en malabar, el modelo pierde capacidad multilingüe y queda especializado en ese idioma. Es relevante para despliegues en entornos con recursos limitados donde se necesite un encoder de calidad para comprensión de texto en malabar, sin el coste de un vocabulario de 256.000 tokens.

La ficha se basa en la información pública disponible en Hugging Face; no se han publicado resultados de benchmarks específicos para esta variante recortada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 48.481.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se puede cuantizar a 8/4 bits con herramientas estándar) |
| Idiomas soportados | malabar (`ml`) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,2 GB |
| Vocabulario | 16.384 tokens (original: 256.000; reducción del 93,6%) |
| Pipeline | fill-mask / feature-extraction |
| Modelo base | jhu-clsp/mmBERT-small |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT de `jhu-clsp/mmBERT-small`, un encoder transformer multilingüe con atención eficiente y soporte de contextos largos. Sobre ese modelo base se aplicó la técnica de *trimming* descrita en el blog de Hugging Face: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens más relevantes en malabar y se recortó el vocabulario de 256.000 a 16.384 entradas, eliminando los tokens poco frecuentes en ese idioma.

El recorte reduce el número de parámetros de la matriz de embeddings y de la capa de salida, lo que explica la reducción del 65,49% en parámetros totales. No se detalla en la información disponible si hubo reentrenamiento posterior al recorte ni qué datos adicionales se usaron; la model card indica que el modelo recortado debería comportarse de forma similar al original en malabar, pero puede degradarse en otros idiomas.

## Capacidades

- Extracción de características (embeddings) para texto en malabar.
- Relleno de máscaras (fill-mask) para predicción de tokens enmascarados.
- Comprensión de contexto largo: ventana de 16.384 tokens.
- Especialización en malabar; el vocabulario recortado elimina tokens de otros idiomas.
- No dispone de capacidades de generación de texto libre, tool calling, agentes ni visión (es un encoder, no un modelo generativo).
- No se menciona modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación de texto en malabar: usar los embeddings del encoder como entrada para un clasificador ligero (por ejemplo, detección de spam o categorización de noticias) en producción, aprovechando su tamaño reducido de 48,5M de parámetros.
- Búsqueda semántica en malabar: indexar documentos malabares con embeddings del modelo y construir un sistema de recuperación vectorial; el contexto de 16.384 tokens permite procesar documentos largos sin truncar.
- Rellenado de huecos (fill-mask) en herramientas de corrección o autocompletado para editores de texto en malabar.
- Análisis de sentimiento en reseñas y redes sociales en malabar, integrando el encoder en un pipeline de transformers con una cabeza de clasificación.
- Sistemas de preguntas y respuestas extractivas: combinar los embeddings con un modelo de QA ligero para localizar respuestas en documentos malabares.
- Despliegue en entornos con recursos limitados (edge, CPU): el modelo de 0,2 GB cabe en memoria de dispositivos modestos y permite inferencia en CPU con latencia baja para tareas de extracción de características.
- Filtrado y deduplicación de corpus en malabar: usar similitud de embeddings para detectar documentos duplicados o casi duplicados en pipelines de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~0,2 GB (48,5M parámetros × 4 bytes); en fp16/bf16: ~0,1 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y también en CPU.
- GPU recomendadas: no se requiere GPU dedicada; para lotes grandes se recomienda cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: `transformers` (AutoModel/AutoTokenizer), `sentence-transformers` para embeddings, y exportación a ONNX para inferencia en CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-mal-16384 | 48,5M | 16.384 | malabar | MIT | Versión recortada para malabar |
| jhu-clsp/mmBERT-small | 140,5M | 8.192 (según model card del base) | multilingüe | MIT | Modelo base original, vocabulario de 256.000 tokens |
| jhu-clsp/mmBERT-base | no disponible en la información | no disponible | multilingüe | MIT | Variante base más grande de la familia mmBERT |

La comparativa se limita a la familia mmBERT porque no se dispone de datos de otros encoders multilingües en la información proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otros idiomas: el modelo puede degradarse notablemente fuera del malabar.
- Es un encoder (fill-mask/feature-extraction), no un modelo generativo: no sirve para chat, generación de texto ni razonamiento multi-paso.
- Riesgo de alucinación no aplica en el mismo sentido que en modelos generativos, pero el fill-mask puede producir predicciones incorrectas en contextos ambiguos.
- No se han publicado benchmarks que validen el rendimiento tras el recorte; la afirmación de que "debería comportarse de forma similar" al original no está respaldada por métricas públicas.
- Licencia MIT: permite uso comercial con atribución; revisar los términos del modelo base `jhu-clsp/mmBERT-small` por si hubiera condiciones adicionales.
- El modelo tiene muy pocas descargas (28) y 0 likes: no hay evidencia comunitaria de validación en producción.
- El contexto de 16.384 tokens debe verificarse en la práctica; la model card no detalla si se mantiene la atención eficiente de ModernBERT tras el recorte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-mal-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT (arXiv): https://arxiv.org/abs/2509.06888
