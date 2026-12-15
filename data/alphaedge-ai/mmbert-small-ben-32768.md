# alphaedge-ai/mmBERT-small-ben-32768

## Resumen

mmBERT-small-ben-32768 es una versión recortada (trimmed) del encoder multilingüe jhu-clsp/mmBERT-small, especializada en bengalí (bn) mediante reducción del vocabulario. La desarrolla el usuario alphaedge-ai aplicando la técnica de trimming descrita por Loïck Bourdois y colaboradores, que elimina del vocabulario los tokens poco frecuentes en el idioma objetivo y conserva solo 32.768 tokens frente a los 256.000 originales. El resultado es un modelo un 61,01% más pequeño en parámetros (54.772.608 frente a 140.493.696) con una huella de memoria mucho menor.

El modelo mantiene la arquitectura ModernBERT del original y se distribuye para tareas de feature-extraction y fill-mask en bengalí. Es relevante porque permite desplegar un encoder multilingüe de calidad en entornos con recursos limitados, a costa de perder cobertura en otros idiomas. La reducción de vocabulario abarata tanto el almacenamiento de embeddings como el coste de inferencia, algo crítico en aplicaciones de búsqueda semántica, clasificación y reranking en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parámetros totales | 54.772.608 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | bengalí (bn) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-small, un encoder multilingüe presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). ModernBERT incorpora mejoras sobre BERT clásico como atención con rotaciones posicionales (RoPE), capas de atención alternando atención local y global, y un diseño optimizado para eficiencia en GPUs modernas.

El proceso de trimming parte del modelo original y reduce el vocabulario de 256.000 a 32.768 tokens usando 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes en bengalí. No se ha realizado un reentrenamiento completo: los pesos de las capas transformer se conservan y solo se recortan las filas correspondientes de la matriz de embeddings y de la capa de salida. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO (los encoders no suelen usar estas técnicas).

## Capacidades

- Extracción de características (feature-extraction): genera embeddings de texto para búsqueda semántica, similitud y clustering.
- Relleno de máscaras (fill-mask): predice tokens enmascarados, útil para tareas de comprensión.
- Procesamiento de texto en bengalí con vocabulario optimizado para ese idioma.
- Codificación eficiente gracias a un vocabulario 87,20% más pequeño, lo que reduce el coste de la capa de embeddings.
- No soporta generación de texto autoregresiva, tool calling, agentes ni razonamiento multi-paso (es un encoder, no un modelo causal).
- No dispone de capacidades de visión, audio ni modo de pensamiento.

## Casos de uso

- Búsqueda semántica en bengalí: el modelo genera embeddings que permiten indexar y recuperar documentos por similitud semántica con una huella de memoria reducida, adecuado para sistemas de recuperación en producción con presupuesto limitado.
- Clasificación de texto: se puede usar como backbone con una cabeza de clasificación para moderación de contenido, análisis de sentimiento o categorización de noticias en bengalí.
- Reranking en pipelines RAG: al ser un encoder compacto, puede puntuar pares consulta-documento en bengalí con baja latencia y desplegarse junto a un generador en un sistema de preguntas y respuestas.
- Deduplicación y clustering de corpus: los embeddings permiten agrupar documentos similares en pipelines de curación de datos para entrenamiento de modelos en bengalí.
- Sistemas de recomendación de contenido: representar ítems y usuarios en un espacio vectorial para sugerir artículos o productos en bengalí.
- Análisis de opiniones y encuestas: extraer representaciones de reseñas y comentarios en bengalí para agregar tendencias o detectar temas.
- Búsqueda en bases de conocimiento internas: indexar documentación en bengalí y ofrecer recuperación semántica sin necesidad de GPUs de gran capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que el modelo recortado "debería comportarse de forma similar al original" con 32.768 tokens, sin cifras concretas de MMLU, HumanEval, GSM8K ni métricas de recuperación o clasificación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB en precisión completa (el tamaño del repo es de 0,2 GB) y menos de 0,1 GB en cuantización de 8 bits o 4 bits, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; el modelo cabe holgadamente en GPUs de gama baja como GTX 1650 o en Apple Silicon.
- Cabe en cualquier GPU consumer y en la mayoría de CPUs con al menos 1 GB de RAM libre.
- Opciones de despliegue: transformers (librería indicada en la model card), y por compatibilidad con ModernBERT, potencialmente ONNX Runtime y Text Embeddings Inference; no se confirma soporte oficial de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-ben-32768 | 54,8 M | no disponible | bn | MIT | Hugging Face (34 descargas) |
| jhu-clsp/mmBERT-small (original) | 140,5 M | no disponible | multilingüe | no disponible en la información | Hugging Face |
| mBERT (bert-base-multilingual-cased) | ~178 M | 512 tokens | 104 idiomas | Apache 2.0 | Hugging Face |
| XLM-RoBERTa base | ~278 M | 512 tokens | 100 idiomas | MIT | Hugging Face |

El modelo recortado es el más pequeño de la comparativa y el único especializado exclusivamente en bengalí, lo que reduce su versatilidad multilingüe a cambio de eficiencia. Frente a mBERT y XLM-RoBERTa, ofrece una arquitectura ModernBERT más moderna y un tamaño muy inferior, aunque no hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en bengalí, por lo que el rendimiento en otros idiomas puede degradarse severamente; la model card advierte explícitamente de que "puede no funcionar bien para otros idiomas".
- Riesgo de alucinación: al ser un encoder de relleno de máscaras, puede producir predicciones incorrectas o sesgadas en contextos ambiguos; no está diseñado para generar texto libre.
- No hay benchmarks publicados que validen la pérdida de rendimiento frente al modelo original; el autor solo afirma que "debería comportarse de forma similar".
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base jhu-clsp/mmBERT-small no tiene licencia explícita en la información disponible, lo que conviene verificar antes de un despliegue comercial.
- El modelo tiene solo 34 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.
- No se especifica la longitud de contexto efectiva ni el soporte de cuantizaciones oficiales; en producción habría que validar ambos aspectos.
- Al ser un modelo de tipo fill-mask, no es adecuado para tareas generativas, agentes ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-ben-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
