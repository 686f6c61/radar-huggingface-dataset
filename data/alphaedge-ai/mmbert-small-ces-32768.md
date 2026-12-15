# alphaedge-ai/mmBERT-small-ces-32768

## Resumen

mmBERT-small-ces-32768 es una versión "trimmed" (poda de vocabulario) del modelo jhu-clsp/mmBERT-small, publicada por alphaedge-ai y optimizada específicamente para checo (cs). Mediante la técnica de trimming se reduce el vocabulario original de 256.000 tokens a 32.768 tokens, lo que disminuye el número de parámetros del modelo de 140.493.696 a 54.772.608 (un 61,01% menos) y el tamaño del repositorio a unos 0,2 GB. Es un encoder moderno basado en la arquitectura ModernBERT, orientado a tareas de extracción de características y fill-mask.

El modelo resuelve el problema del coste de memoria y almacenamiento de los encoders multilingües de vocabulario masivo cuando solo se necesita un idioma concreto: al eliminar los tokens poco frecuentes en checo, se conserva el rendimiento esperado en ese idioma con una huella mucho menor. Es relevante para despliegues en producción con recursos limitados, inferencia en CPU o entornos donde se sirven muchos modelos pequeños en paralelo. La poda se realizó a partir de 200.000 textos del dataset lbourdois/fineweb-2-trimming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 54.772.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | checo (cs) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de jhu-clsp/mmBERT-small, un encoder moderno de la familia ModernBERT presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). La arquitectura es un transformer encoder con atención bidireccional, adecuado para representaciones de texto y tareas de fill-mask, no para generación autoregresiva.

El proceso de trimming reduce el vocabulario de 256.000 a 32.768 tokens (un 87,20% de reducción) usando 200.000 textos en checo del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes. No se dispone de información sobre el número total de tokens de entrenamiento del modelo base ni sobre si hubo fases de ajuste adicionales tras la poda. El modelo base tiene 140.493.696 parámetros; la versión podada conserva 54.772.608.

## Capacidades

- Extracción de características (embeddings de texto) para checo.
- Relleno de máscaras (fill-mask) en textos en checo.
- Codificación bidireccional de contexto, apta para clasificación, recuperación semántica y reranking.
- No soporta generación de texto autoregresiva.
- No se documenta soporte de tool calling ni de agentes.
- Capacidad multilingüe muy limitada: al eliminar tokens de otros idiomas, el rendimiento fuera del checo puede degradarse notablemente.
- No se documentan capacidades de visión, audio ni modo de razonamiento.

## Casos de uso

- Búsqueda semántica en checo: usar los embeddings del modelo para indexar y recuperar documentos en checo con una huella de memoria reducida frente al modelo multilingüe original.
- Clasificación de textos en checo: ajustar una cabeza de clasificación sobre las representaciones del encoder para moderación de contenido, análisis de sentimiento o etiquetado de tickets.
- Reranking en pipelines RAG: emplear el modelo como reranker ligero en checo, aprovechando su tamaño de 54,7 millones de parámetros para reducir latencia.
- Relleno de máscaras en herramientas de edición o corrección: usar la tarea fill-mask para sugerir tokens en textos checos.
- Despliegue en CPU o entornos con poca VRAM: el tamaño de 0,2 GB permite servir el modelo en contenedores pequeños o dispositivos edge para tareas de NLP en checo.
- Detección de similitud y deduplicación: calcular embeddings para agrupar o deduplicar corpus en checo con menor coste de almacenamiento.
- Preprocesamiento en pipelines de datos: generar representaciones para filtrar o anotar grandes volúmenes de texto checo antes de alimentar modelos generativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (54,7 millones de parámetros, repositorio de 0,2 GB); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: transformers (uso documentado en la model card), así como servidores de inferencia compatibles con modelos de la librería transformers; no se documentan despliegues específicos con vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-ces-32768 | 54.772.608 | 32.768 | no disponible | MIT | Hugging Face |
| jhu-clsp/mmBERT-small | 140.493.696 | 256.000 | no disponible | no disponible en la informacion | Hugging Face |
| Modelos multilingües de encoder de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La ventaja principal frente al modelo base es la reducción del 61,01% en parámetros y del 87,20% en vocabulario, a cambio de perder cobertura multilingüe fuera del checo.

## Limitaciones y advertencias

- El modelo está optimizado solo para checo; su rendimiento en otros idiomas puede degradarse porque se eliminaron tokens poco frecuentes en checo.
- No es un modelo generativo: no debe usarse para generar texto, sino para embeddings y fill-mask.
- Riesgo de alucinación no aplicable en el sentido generativo, pero los embeddings y predicciones de máscara pueden ser inexactos en dominios muy especializados.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base jhu-clsp/mmBERT-small, cuya licencia no figura en la información proporcionada.
- No se documentan la longitud de contexto máxima ni datos de cuantización; habrá que consultar la model card del modelo base para esos detalles.
- El modelo tiene pocas descargas (30) y ningún like en el Hub, por lo que su validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-ces-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
