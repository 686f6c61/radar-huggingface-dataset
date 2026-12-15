# alphaedge-ai/mmBERT-small-ceb-32768

## Resumen

mmBERT-small-ceb-32768 es una versión podada (trimmed) del codificador multilingüe jhu-clsp/mmBERT-small, especializada en cebuano (código ISO 639-3 `ceb`). El autor, alphaedge-ai, ha reducido el vocabulario original de 256.000 tokens a 32.768 tokens mediante la técnica de trimming descrita por Loïck Bourdois, lo que reduce el número de parámetros de 140.493.696 a 54.772.608 (un 61,01% menos) y el tamaño del repositorio a 0,2 GB.

El modelo conserva la arquitectura ModernBERT del original y está pensado para tareas de extracción de características y fill-mask en cebuano, con una huella de memoria notablemente menor que el modelo base. Es relevante para despliegues en entornos con recursos limitados o para aplicaciones centradas exclusivamente en cebuano, donde el vocabulario multilingüe completo resulta innecesario.

La poda se realizó a partir de 173.644 textos del conjunto de datos lbourdois/fineweb-2-trimming, seleccionando los tokens más frecuentes en cebuano. El modelo se distribuye bajo licencia MIT y en formato safetensors compatible con la librería transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 54.772.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | cebuano (ceb) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-small, un codificador transformer multilingüe presentado en el artículo arXiv:2509.06888 (Marone et al., 2025) con aprendizaje lingüístico annealing. La innovación principal de esta versión concreta no es arquitectónica sino de vocabulario: se ha aplicado trimming para eliminar los tokens del vocabulario original de 256.000 que no son relevantes para el cebuano, reduciendo el vocabulario a 32.768 tokens.

La selección de tokens se realizó minando 173.644 textos del dataset lbourdois/fineweb-2-trimming. No se dispone de información sobre el proceso de entrenamiento posterior a la poda (fine-tuning, ajuste de embeddings, etc.) ni sobre el número de tokens de entrenamiento empleados. El modelo base fue entrenado por el equipo JHU CLSP; esta versión es una derivación cuantizada/podada del mismo.

## Capacidades

- Extracción de características (feature-extraction) y representaciones contextuales en cebuano.
- Relleno de máscaras (fill-mask) para predicción de tokens enmascarados.
- Codificación de texto para tareas downstream: clasificación, NER, similitud semántica, reranking.
- Capacidades multilingües limitadas: el vocabulario podado elimina tokens de otros idiomas, por lo que el rendimiento fuera del cebuano será degradado.
- No dispone de soporte documentado de tool calling, agentes, razonamiento multi-paso ni generación de texto libre (es un encoder, no un modelo causal).
- No dispone de capacidades de visión, audio ni modo de razonamiento.

## Casos de uso

- Clasificación de textos en cebuano: usar las representaciones del encoder como entrada para un clasificador ligero (regresión logística o MLP) en tareas como detección de spam, análisis de sentimiento o categorización de noticias, aprovechando el menor tamaño del modelo para entrenamiento rápido.
- Búsqueda semántica y recuperación en cebuano: generar embeddings de documentos y consultas para un motor de búsqueda vectorial; el modelo es adecuado por su tamaño reducido y su especialización en el idioma.
- Relleno de máscaras en herramientas de asistencia de escritura: predecir tokens faltantes en textos en cebuano para corrección ortográfica o autocompletado.
- Extracción de entidades nombradas (NER): ajustar una cabeza de clasificación token a token sobre las representaciones del encoder para identificar personas, lugares y organizaciones en corpus en cebuano.
- Reranking en pipelines RAG: puntuar pares consulta-documento en cebuano con un modelo compacto que cabe en CPU o GPU de gama baja.
- Análisis de similitud y deduplicación de corpus: calcular similitud coseno entre embeddings para detectar documentos duplicados o casi duplicados en conjuntos de datos en cebuano.
- Despliegue en entornos con recursos limitados: servir el modelo en dispositivos edge o contenedores pequeños gracias a sus 54,7 millones de parámetros y 0,2 GB de repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas comparativas con el modelo original ni con alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 220 MB para los pesos (54,7 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador.
- VRAM estimada en fp16/bf16: aproximadamente 110 MB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer y en CPU sin problemas; el modelo es adecuado para entornos sin GPU.
- Opciones de despliegue: transformers (librería nativa), y potencialmente ONNX Runtime o TensorRT para optimización; no hay confirmación de soporte en vLLM, llama.cpp u Ollama al ser un encoder y no un modelo generativo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-ceb-32768 | 54,77 M | no disponible | ceb | MIT | Hugging Face |
| jhu-clsp/mmBERT-small | 140,49 M | no disponible | multilingüe | no disponible en la informacion | Hugging Face |
| Modelos encoder especializados en cebuano | no disponible | no disponible | ceb | no disponible | no disponible |

La comparativa principal es con el modelo base jhu-clsp/mmBERT-small: esta versión reduce parámetros un 61,01% y vocabulario un 87,20%, a costa de perder cobertura multilingüe. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- El vocabulario podado elimina tokens de otros idiomas; el modelo puede degradarse significativamente en textos que no sean cebuano o que mezclen idiomas.
- Al ser un encoder, no genera texto libre ni mantiene conversaciones; no es adecuado para tareas generativas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede producir predicciones de fill-mask incorrectas en contextos ambiguos.
- No se han publicado benchmarks que validen que el rendimiento en cebuano sea equivalente al del modelo original, pese a que la model card afirma que "debería comportarse de forma similar".
- La licencia MIT permite uso comercial, pero se recomienda verificar la licencia del modelo base jhu-clsp/mmBERT-small, no disponible en la información proporcionada.
- El modelo tiene muy pocas descargas (8) y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación comunitaria.
- No se dispone de información sobre la longitud de contexto soportada, lo que dificulta planificar despliegues con textos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-ceb-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Artículo mmBERT: https://arxiv.org/abs/2509.06888
