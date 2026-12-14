# keras/modern_bert_large_en

## Resumen

ModernBERT Large es un modelo de lenguaje de tipo encoder-only publicado originalmente por Answer.AI y LightOn, y empaquetado aquí por el equipo de Keras para su uso dentro del ecosistema KerasHub. Se trata de un reemplazo modernizado de BERT: incorpora Rotary Position Embeddings (RoPE), atención alterna local y global, y capas feed-forward GeGLU, lo que le permite operar con una ventana de contexto nativa de 8.192 tokens, muy superior a los 512 tokens de BERT clásico.

El modelo se preentrenó sobre 2 billones de tokens de inglés y código, y está diseñado específicamente para tareas de clasificación, recuperación (retrieval) y generación de embeddings, no para generación de texto. La variante Large cuenta con 394,78 millones de parámetros y 28 capas, frente a los 149,01 millones y 22 capas de la variante Base.

Este checkpoint concreto (`keras/modern_bert_large_en`) es la implementación en Keras de los pesos originales, lo que facilita su integración en flujos de trabajo con Keras, JAX, TensorFlow o PyTorch. Su relevancia actual radica en que ofrece un encoder moderno con contexto largo y licencia Apache 2.0, adecuado para sustituir a BERT en pipelines de producción sin reentrenar desde cero.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (ModernBERT) con RoPE, atención alterna local/global y GeGLU |
| Parámetros totales | 394,78 M (variante Large) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | Inglés (preentrenado en inglés y código) |
| Licencia | Apache 2.0 (pesos y código Keras) |
| Formato de pesos | Pesos Keras (KerasHub); no se especifican safetensors ni GGUF en la información disponible |

## Arquitectura y entrenamiento

ModernBERT es un transformer encoder-only que moderniza el diseño original de BERT con varias innovaciones: Rotary Position Embeddings (RoPE) en lugar de embeddings posicionales absolutos, atención alterna entre capas locales y globales para reducir el coste computacional en contextos largos, y capas feed-forward con activación GeGLU. La variante Large consta de 28 capas y 394,78 millones de parámetros.

El preentrenamiento se realizó sobre 2 billones de tokens de inglés y código con el objetivo de masked language modeling (MLM). No se detalla en la información proporcionada si hubo fases de RLHF o DPO, ni la composición exacta del dataset más allá de la mención a inglés y código. La ventana de contexto nativa de 8.192 tokens es una de las diferencias clave frente a BERT, que se limita a 512.

## Capacidades

- Modelado de lenguaje enmascarado (masked language modeling) para predicción de tokens ocultos.
- Clasificación de texto (clasificación de secuencias, análisis de sentimiento, detección de temas).
- Generación de embeddings para búsqueda semántica y recuperación de información.
- Reranking de resultados en pipelines de retrieval.
- Procesamiento de contextos largos de hasta 8.192 tokens, útil para documentos extensos.
- Comprensión de inglés y código (preentrenado en ambos dominios).
- No soporta generación de texto autoregresiva.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Clasificación de documentos largos: gracias a su contexto de 8.192 tokens, puede clasificar contratos, artículos o informes completos sin truncar, algo imposible con BERT clásico.
- Búsqueda semántica y recuperación: genera embeddings de calidad para indexar y recuperar pasajes en sistemas RAG, con la ventaja de procesar fragmentos más largos por consulta.
- Reranking en pipelines de retrieval: puede puntuar pares consulta-documento para reordenar resultados de un primer recuperador, mejorando la precisión final.
- Análisis de sentimiento y moderación de contenido: clasificador fine-tuneado sobre el encoder para etiquetar comentarios o reseñas en inglés.
- Procesamiento de código: al haberse preentrenado con código, puede emplearse para clasificar fragmentos, detectar lenguaje o generar embeddings de funciones para búsqueda en repositorios.
- Detección de duplicados y similitud semántica: comparar embeddings de documentos largos para identificar near-duplicates en corpus grandes.
- Extracción de información y NER: fine-tuning sobre la cabeza de token classification para etiquetar entidades en textos extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,6 GB (394,78 M de parámetros × 4 bytes).
- VRAM estimada en FP16/BF16: aproximadamente 0,8 GB.
- Cabe holgadamente en cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4090, etc.) e incluso en GPUs de gama baja con 4 GB o menos.
- GPU recomendadas para producción: A100, H100 o L4 para alto throughput; RTX 4090 para desarrollo y despliegues pequeños.
- Opciones de despliegue: KerasHub (JAX, TensorFlow, PyTorch), exportación a ONNX, y servidores de inferencia compatibles con los backends de Keras. No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ModernBERT Large (este) | 394,78 M | 8.192 | Apache 2.0 | KerasHub / Hugging Face |
| ModernBERT Base | 149,01 M | 8.192 | Apache 2.0 | KerasHub / Hugging Face |
| BERT Large | ~340 M | 512 | Apache 2.0 | Amplia (Hugging Face, TF Hub) |
| RoBERTa Large | ~355 M | 512 | MIT | Amplia (Hugging Face) |

ModernBERT Large ofrece un contexto 16 veces mayor que BERT Large y RoBERTa Large con un número de parámetros comparable, además de incorporar RoPE y atención alterna. La comparación de rendimiento en benchmarks no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para generar texto, solo para comprensión, clasificación y embeddings.
- Entrenado principalmente en inglés; su rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Riesgo de sesgos heredados de los datos de preentrenamiento (2 billones de tokens de inglés y código), que pueden reflejar sesgos sociales y culturales.
- Riesgo de alucinación en tareas de clasificación o extracción cuando el texto de entrada es ambiguo o está fuera de dominio.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los datos de preentrenamiento originales para usos sensibles.
- Requiere fine-tuning para la mayoría de tareas downstream; el checkpoint base solo hace MLM.
- No se documentan limitaciones específicas de contexto más allá de los 8.192 tokens, pero secuencias más largas requerirán truncado o segmentación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keras/modern_bert_large_en
- Model card original de ModernBERT: https://huggingface.co/answerdotai/ModernBERT-base
- Documentación de la API en Keras: https://keras.io/keras_hub/api/models/modern_bert/
- Notebook de inicio rápido: https://www.kaggle.com/code/ruchithaxwf/modernbert-quickstart
- Guía de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guía de publicación de modelos KerasHub: https://keras.io/guides/keras_hub/upload/
- Repositorio de ModernBERT (licencia): https://github.com/AnswerDotAI/ModernBERT/blob/main/LICENSE
- Repositorio de KerasHub (licencia): https://github.com/keras-team/keras-hub/blob/master/LICENSE
- Answer.AI: https://www.answer.ai/
- LightOn: https://www.lighton.ai/
