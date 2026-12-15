# alphaedge-ai/mmBERT-base-est-32768

## Resumen

mmBERT-base-est-32768 es una versión recortada (trimmed) del codificador multilingüe jhu-clsp/mmBERT-base, optimizada específicamente para el idioma estonio (código ISO `et`). El recorte se realizó mediante reducción del vocabulario: se pasó de 256.000 tokens a 32.768 tokens, lo que reduce el tamaño del modelo un 55,86% (de 306.939.648 a 135.497.472 parámetros) y el 87,20% del vocabulario. El modelo lo publica la organización alphaedge-ai bajo licencia MIT.

La relevancia de esta variante radica en su menor huella de memoria y en su utilidad como encoder especializado en estonio para tareas de extracción de características y fill-mask, manteniendo un comportamiento cercano al modelo original en ese idioma. Al eliminar los tokens poco frecuentes en estonio, el modelo deja de ser adecuado para otros idiomas. El repositorio ocupa 0,5 GB y se distribuye en formato safetensors compatible con la librería transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base aparece como `quantized` en los metadatos) |
| Idiomas soportados | estonio (`et`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de jhu-clsp/mmBERT-base, un encoder multilingüe de la familia ModernBERT descrito en el paper arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). La arquitectura es un transformer encoder bidireccional orientado a extracción de características y fill-mask, no a generación autoregresiva.

El proceso de recorte (trimming) se aplicó sobre el vocabulario original de 256.000 tokens, reduciéndolo a 32.768 tokens mediante minería de tokens frecuentes en estonio. Para ello se utilizaron 200.000 textos del conjunto de datos lbourdois/fineweb-2-trimming. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo ajuste fino posterior al recorte.

## Capacidades

- Extracción de características (embeddings contextuales) para textos en estonio.
- Relleno de máscaras (fill-mask) en estonio.
- Codificación bidireccional apta para tareas de clasificación, NER, similitud semántica y recuperación, siempre que se añada una cabeza de tarea.
- Capacidades multilingües limitadas: el vocabulario recortado está optimizado para estonio, por lo que el rendimiento en otros idiomas puede degradarse.
- No dispone de generación de texto autoregresiva, tool calling ni modo de razonamiento, al ser un encoder.

## Casos de uso

- Clasificación de textos en estonio: usar los embeddings del encoder como entrada a un clasificador ligero (por ejemplo, regresión logística o una cabeza lineal) para moderación de contenido o categorización de documentos.
- Búsqueda semántica y recuperación en estonio: generar embeddings de documentos y consultas para un sistema de búsqueda vectorial, aprovechando el menor tamaño del modelo para reducir costes de indexación.
- Reconocimiento de entidades nombradas (NER): añadir una cabeza token-classification y ajustar el modelo sobre corpus etiquetados en estonio.
- Relleno de huecos en textos estonios: aplicar la tarea fill-mask para autocompletado de palabras o corrección asistida en editores.
- Análisis de similitud semántica: comparar pares de frases en estonio para detección de duplicados o agrupación de documentos.
- Despliegue en entornos con recursos limitados: al ocupar 0,5 GB y requerir menos memoria que el modelo original, es adecuado para servicios de inferencia en CPU o GPUs de gama baja dedicados a procesamiento de texto en estonio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,54 GB solo para pesos (135,5 M de parámetros); en fp16/bf16 alrededor de 0,27 GB. La memoria total dependerá del tamaño de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; también es viable en CPU.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 o inferiores.
- Opciones de despliegue: transformers (librería indicada en el repositorio), y potencialmente ONNX o servidores de embeddings compatibles con encoders; no se detallan configuraciones específicas de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-est-32768 | 135.497.472 | 32.768 | no disponible | MIT | Encoder especializado en estonio |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | no disponible | no disponible | Encoder multilingüe original |
| Otros encoders para estonio | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El vocabulario recortado elimina tokens poco frecuentes en estonio, por lo que el rendimiento en otros idiomas puede ser deficiente.
- Es un encoder: no genera texto ni soporta tool calling, agentes o razonamiento multi-paso.
- Riesgo de alucinación no aplica en el sentido generativo, pero los embeddings y predicciones fill-mask pueden reflejar sesgos presentes en los datos de minería y en el modelo base.
- La longitud de contexto no está especificada en la información disponible; conviene verificarla antes de usarlo con secuencias largas.
- Aunque la licencia es MIT, el modelo base jhu-clsp/mmBERT-base tiene su propia licencia que debe revisarse para uso comercial.
- El modelo tiene pocas descargas (21) y ningún like en el momento de la consulta, lo que indica un uso limitado y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-est-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
