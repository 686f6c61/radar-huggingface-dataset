# alphaedge-ai/mmBERT-base-mlt-32768

## Resumen

mmBERT-base-mlt-32768 es una versión recortada (trimmed) del modelo de codificación multilingüe jhu-clsp/mmBERT-base, publicada por alphaedge-ai y especializada en maltés. El recorte consiste en reducir el vocabulario del tokenizador de 256.000 a 32.768 tokens, lo que elimina los tokens poco frecuentes en maltés y reduce el tamaño del modelo de 306.939.648 a 135.497.472 parámetros (un 55,86 % menos). El resultado es un encoder moderno de tipo ModernBERT con una huella de memoria mucho menor, pensado para tareas de extracción de características y fill-mask en maltés.

El modelo se distribuye bajo licencia MIT, en formato safetensors y con integración nativa en la librería transformers. Su relevancia radica en que permite desplegar un encoder multilingüe de última generación en entornos con recursos limitados cuando solo se necesita un idioma concreto, manteniendo un rendimiento cercano al modelo original en ese idioma a costa de perder cobertura en el resto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base se distribuye en precisión completa) |
| Idiomas soportados | maltés (mt) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un encoder transformer multilingüe presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). ModernBERT incorpora mejoras sobre BERT clásico como atención con rotación posicional (RoPE), activaciones GeGLU y normalización de capas modernizada, orientadas a mayor eficiencia y mejor manejo de secuencias largas.

El proceso de trimming se aplicó sobre el vocabulario del tokenizador: se usaron 200.000 textos del conjunto lbourdois/fineweb-2-trimming para identificar qué tokens son relevantes en maltés, y se eliminaron los tokens no utilizados, reduciendo el vocabulario un 87,20 % (de 256.000 a 32.768 tokens). Los embeddings correspondientes a los tokens eliminados se descartan, lo que explica la reducción de parámetros. No se dispone de información sobre un reentrenamiento adicional tras el recorte; la model card indica que el modelo recortado debería comportarse de forma similar al original en el idioma objetivo.

## Capacidades

- Extracción de características (feature-extraction): genera representaciones contextuales para clasificación, NER, similitud semántica y búsqueda.
- Fill-mask: predice tokens enmascarados, útil para tareas de completado y evaluación lingüística.
- Procesamiento de texto en maltés con un tokenizador optimizado para ese idioma.
- Encoder bidireccional apto para fine-tuning en tareas supervisadas (clasificación de secuencias, etiquetado de tokens, reranking).
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento.

## Casos de uso

- Clasificación de textos en maltés: fine-tuning sobre el encoder para categorizar documentos, noticias o reseñas; el vocabulario reducido acelera la tokenización y reduce el coste de memoria.
- Reconocimiento de entidades nombradas (NER): etiquetado de tokens sobre corpus malteses, aprovechando las representaciones contextuales de ModernBERT.
- Búsqueda semántica y reranking: generación de embeddings para indexar y recuperar documentos en maltés con un modelo de 135 M de parámetros desplegable en CPU.
- Filtrado de contenido y moderación: clasificación binaria o multiclase de textos malteses en pipelines de producción con requisitos de latencia bajos.
- Evaluación lingüística con fill-mask: análisis de probabilidades de tokens enmascarados para estudios de frecuencia léxica o validación de modelos de lenguaje en maltés.
- Extracción de características para modelos downstream: uso como backbone congelado o ajustado en tareas de pregunta-respuesta extractiva o análisis de sentimiento en maltés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,55 GB solo para pesos (135 M de parámetros), más memoria para activaciones y batch.
- En fp16/bf16: aproximadamente 0,27 GB de pesos, apto para GPU consumer de gama baja (GTX 1660, RTX 3060) y para CPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en lotes pequeños; A100/H100 no son necesarias salvo para fine-tuning a gran escala.
- Cabe en GPU consumer sin problemas; también es viable en CPU para inferencia de baja concurrencia.
- Opciones de despliegue: transformers (nativo), ONNX Runtime, y servidores de inferencia compatibles con encoders (por ejemplo, Text Embeddings Inference para feature-extraction). No se documenta soporte específico en vLLM, llama.cpp u Ollama, orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-mlt-32768 | 135.497.472 | 32.768 | maltés | MIT | no disponible |
| jhu-clsp/mmBERT-base (original) | 306.939.648 | 256.000 | multilingüe | no disponible en la información | no disponible |
| Modelos BERT-base multilingües clásicos | ~178 M | ~119.000 | multilingüe | variable | 512 tokens (típico) |

El modelo recortado reduce un 55,86 % los parámetros respecto al mmBERT-base original, a cambio de perder cobertura multilingüe. Frente a encoders multilingües clásicos, ofrece la arquitectura ModernBERT y un vocabulario específico para maltés mucho más compacto.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en maltés; el rendimiento en otros idiomas puede degradarse notablemente, según advierte la propia model card.
- Al ser un encoder, no genera texto ni mantiene diálogos; no debe usarse para tareas generativas.
- Riesgo de alucinación bajo en tareas de clasificación, pero las predicciones fill-mask pueden ser incorrectas en contextos ambiguos.
- No se han publicado benchmarks que validen el rendimiento tras el recorte; conviene evaluar en el dominio concreto antes de producción.
- La licencia MIT permite uso comercial, pero el modelo base y los datos de trimming pueden tener condiciones propias que conviene revisar.
- La longitud máxima de contexto no está documentada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-mlt-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
