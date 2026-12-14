# alphaedge-ai/ModernBERT-base-32768

## Resumen

ModernBERT-base-32768 es una variante "trimmed" (recortada) del encoder bidireccional ModernBERT-base de Answer.AI, publicada por el usuario alphaedge-ai. El modelo reduce el vocabulario original de 50.368 a 32.768 tokens mediante la técnica de trimming, lo que disminuye el número de parámetros de 149.655.232 a 136.120.832 (un 9,04 % menos) y el tamaño del repositorio a unos 0,5 GB. Está optimizado exclusivamente para inglés y mantiene la arquitectura y el pipeline de `fill-mask` del modelo original.

La relevancia de esta variante es práctica: al recortar el vocabulario se reduce la huella de memoria y el coste de inferencia sin reentrenar el modelo desde cero, lo que facilita su despliegue en entornos con recursos limitados. El modelo se apoya en el dataset `lbourdois/fineweb-2-trimming` (200.000 textos) para determinar qué tokens del vocabulario conservar, y mantiene la licencia Apache 2.0 del original.

Al tratarse de un derivado cuantizado/recortado de ModernBERT-base, hereda las capacidades del encoder original (comprensión de texto, clasificación, extracción de características y relleno de máscaras) pero no es un modelo generativo ni un modelo de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer bidireccional) |
| Parametros totales | 136.120.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el nombre del modelo sugiere 32.768, pero no se confirma en la model card) |
| Tipos de cuantizacion | no disponible (el modelo se distribuye en safetensors; el tag `base_model:quantized` indica relacion con el base, no un formato de cuantizacion concreto) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer bidireccional de la familia ModernBERT, diseñado para tareas de comprensión y `fill-mask`. No se ha entrenado desde cero: es un derivado de `answerdotai/ModernBERT-base` al que se le ha aplicado la técnica de trimming, que consiste en reducir el vocabulario del tokenizador y eliminar las filas correspondientes de la matriz de embeddings y de la capa de salida. La selección de los 32.768 tokens conservados se realizó minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`.

La reducción de vocabulario es del 34,94 % (de 50.368 a 32.768 tokens), lo que se traduce en una reducción del 9,04 % en el número total de parámetros. No se dispone de información sobre el número de tokens de entrenamiento del modelo original, la composición del dataset de preentrenamiento, ni si hubo fases de RLHF o DPO (en un encoder bidireccional de este tipo no es lo habitual). Tampoco se documentan innovaciones técnicas adicionales más allá de las propias de ModernBERT (atención linear, RoPE, etc.), que no se detallan en la información proporcionada.

## Capacidades

- Relleno de máscaras (`fill-mask`): predice el token enmascarado en una frase, tarea principal declarada en el pipeline.
- Comprensión de texto en inglés: al ser un encoder bidireccional, es adecuado para clasificación, extracción de características y tareas de representación.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones multi-turno.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés (`language: en`).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Relleno de máscaras en herramientas de edición de texto: el modelo puede sugerir la palabra faltante en una frase en inglés, aprovechando su pipeline `fill-mask` nativo y su vocabulario reducido para una inferencia más ligera.
- Clasificación de texto en inglés: usando las representaciones del encoder (por ejemplo, con un clasificador sobre el token CLS) se pueden construir modelos de análisis de sentimiento o detección de spam con un coste de memoria menor que el ModernBERT-base original.
- Extracción de características para búsqueda semántica: el modelo puede generar embeddings de frases en inglés para motores de recuperación, con un footprint de 0,5 GB que facilita el despliegue en servidores modestos.
- Filtrado y moderación de contenido en inglés: al ser un encoder rápido y ligero, es adecuado para pipelines de moderación que requieren baja latencia y clasificación binaria o multiclase.
- Etiquetado de datos (NER, POS) en inglés: sirve como backbone para modelos de etiquetado de secuencias, con la ventaja de un vocabulario más compacto que reduce el tamaño de las capas de embeddings.
- Prototipado e investigación en entornos con recursos limitados: al ser un 9,04 % más pequeño que el original, permite experimentar con ModernBERT en GPUs de consumo o incluso en CPU sin renunciar a las capacidades del encoder base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo recortado "debería comportarse de forma similar al original" con 32.768 tokens, pero no aporta métricas concretas (MMLU, GLUE, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 136 millones de parámetros en safetensors y un repositorio de 0,5 GB, la inferencia en fp32 ocuparía aproximadamente 0,5 GB de pesos, más el overhead de activaciones; en fp16/bf16 rondaría los 0,27 GB.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con al menos 1-2 GB de VRAM libre debería ser suficiente; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) e incluso en CPU, dado el tamaño reducido.
- Opciones de despliegue: la model card muestra uso con `transformers` (`AutoModel` y `AutoTokenizer`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un encoder con `fill-mask`, las opciones habituales serían `transformers` o servidores de inferencia compatibles con encoders.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/ModernBERT-base-32768 | 136.120.832 | no disponible | en | apache-2.0 | Variante trimmed, vocabulario de 32.768 tokens |
| answerdotai/ModernBERT-base | 149.655.232 | no disponible en la informacion | en | apache-2.0 | Modelo original, vocabulario de 50.368 tokens |
| Otros encoders comparables (p. ej. BERT-base) | no disponible | no disponible | no disponible | no disponible | No se aportan datos en la informacion proporcionada |

La comparativa principal es frente a su modelo base: el trimmed reduce un 9,04 % los parámetros y un 34,94 % el vocabulario, con la misma licencia y arquitectura. No se dispone de datos de rendimiento para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al derivar de ModernBERT-base entrenado con datos web en inglés, es previsible que herede sesgos del corpus original, pero no se detallan.
- Riesgo de alucinación: al ser un encoder de `fill-mask` y no un modelo generativo, el riesgo de alucinación en el sentido habitual es bajo; sin embargo, las predicciones de máscaras pueden ser incorrectas o sesgadas.
- Limitaciones de contexto o idioma: el modelo solo soporta inglés (`language: en`). La longitud de contexto no se confirma en la model card, aunque el nombre del modelo sugiere 32.768 tokens; conviene verificarlo antes de usarlo en producción.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribución y aviso de licencia.
- Caveats para producción: el modelo es un derivado "trimmed" y no se han publicado benchmarks que confirmen que el rendimiento se mantiene respecto al original; la reducción de vocabulario puede degradar ligeramente tareas que dependan de tokens poco frecuentes eliminados. El número de descargas (225) y likes (0) es bajo, lo que sugiere poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/ModernBERT-base-32768
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de ModernBERT (arXiv): https://arxiv.org/abs/2412.13663
