# alphaedge-ai/mmBERT-small-ceb-16384

## Resumen

mmBERT-small-ceb-16384 es un modelo encoder multilingüe derivado de jhu-clsp/mmBERT-small, especializado en cebuano (ceb) mediante una reducción drástica de vocabulario. Lo publica alphaedge-ai aplicando la técnica de trimming documentada por Hugging Face: se recorta el vocabulario original de 256.000 tokens hasta 16.384, conservando los tokens más relevantes para el idioma objetivo. El resultado es un modelo un 65,49% más pequeño en parámetros (48,48 M frente a 140,49 M) y con un footprint de memoria mucho menor.

La arquitectura subyacente es ModernBERT, un encoder transformer con atención lineal y contexto extendido, orientado a tareas de extracción de características y fill-mask. El modelo está pensado para aplicaciones de procesamiento del lenguaje natural en cebuano donde el coste de despliegue importa: clasificación de texto, búsqueda semántica, reranking o enmascarado de tokens.

Su relevancia radica en demostrar que es posible especializar encoders multilingües masivos a un idioma concreto reduciendo agresivamente el vocabulario, manteniendo un comportamiento cercano al original en ese idioma y reduciendo el coste computacional y de almacenamiento. La licencia MIT facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atención lineal) |
| Parametros totales | 48.481.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el sufijo 16384 sugiere ventana de 16.384 tokens, pero no se confirma en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | cebuano (ceb) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un recorte (trimming) de jhu-clsp/mmBERT-small, un encoder multilingüe presentado en el paper mmBERT: A Modern Multilingual Encoder with Annealed Language Learning (arXiv:2509.06888). ModernBERT combina atención lineal y RoPE para manejar contextos largos con menor coste computacional que un transformer estándar.

El proceso de trimming reduce el vocabulario de 256.000 a 16.384 tokens (un 93,60% de reducción) y los parámetros de 140,49 M a 48,48 M (65,49% de reducción). Para seleccionar qué tokens conservar se utilizaron 173.644 textos del dataset lbourdois/fineweb-2-trimming. No se especifican detalles sobre el entrenamiento posterior al recorte (fine-tuning, destilación o ajuste de embeddings); la model card indica únicamente que el modelo recortado debería comportarse de forma similar al original en cebuano.

## Capacidades

- Extracción de características (feature-extraction): genera representaciones vectoriales de texto para tareas downstream.
- Fill-mask: predicción de tokens enmascarados, útil para modelado de lenguaje enmascarado.
- Procesamiento de texto en cebuano con vocabulario especializado.
- Codificación de secuencias largas (hasta 16.384 tokens según el nombre del modelo, si bien no confirmado en la model card).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un encoder, no un modelo generativo conversacional.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Clasificación de texto en cebuano: el modelo puede usarse como backbone para clasificar reseñas, noticias o comentarios en cebuano, aprovechando su vocabulario especializado y su reducido tamaño para despliegues con recursos limitados.
- Búsqueda semántica y recuperación de información: los embeddings generados por el encoder permiten construir índices vectoriales para búsqueda en corpus en cebuano con un coste de memoria muy inferior al del mmBERT original.
- Reranking de resultados: al ser un encoder compacto, puede puntuar pares consulta-documento en pipelines de RAG o búsqueda en producción con latencia baja.
- Enmascarado de tokens y corrección: la tarea fill-mask permite completar palabras o detectar errores en textos en cebuano.
- Análisis de sentimiento y moderación de contenido: clasificación de opiniones o detección de contenido inapropiado en plataformas que operan en cebuano.
- Extracción de entidades o etiquetado de secuencias: como base para fine-tuning en tareas token-level (NER, POS) en cebuano.
- Sistemas embebidos o edge: con 48 M de parámetros y 0,2 GB de repo, cabe en dispositivos con poca memoria para inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,2 GB para los pesos (48,48 M de parámetros). En FP16/BF16, alrededor de 0,1 GB. En cuantización de 8 bits, menos de 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU sin problemas.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (librería nativa), y potencialmente ONNX Runtime, TensorRT o cualquier runtime compatible con safetensors. No se indica compatibilidad con vLLM, llama.cpp u Ollama (son orientados a modelos generativos).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-ceb-16384 | 48,48 M | no disponible (sufijo 16384) | ceb | MIT | Hugging Face |
| jhu-clsp/mmBERT-small | 140,49 M | no disponible | multilingüe | no disponible en la ficha | Hugging Face |
| jhu-clsp/mmBERT-base | no disponible en la ficha | no disponible | multilingüe | no disponible en la ficha | Hugging Face |

El modelo recortado ofrece menos de la mitad de parámetros que el mmBERT-small original, a cambio de perder cobertura multilingüe fuera del cebuano. Frente a otros encoders multilingües (XLM-R, mBERT), mmBERT-small-ceb-16384 es sustancialmente más pequeño y especializado, aunque no se dispone de datos comparativos de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en cebuano; el modelo puede degradarse notablemente en otros idiomas distintos del cebuano.
- Sesgos conocidos: no se documentan sesgos específicos en la model card; al derivar de un modelo entrenado con datos web, es esperable heredar sesgos de dichos datos.
- Riesgo de alucinación: al ser un encoder (no generativo), no produce texto libre; el riesgo se limita a predicciones de fill-mask incorrectas.
- Limitaciones de idioma: solo se declara soporte para cebuano (ceb); no se garantiza un rendimiento adecuado en tagalo, inglés u otros idiomas.
- Restricciones de licencia: MIT, sin restricciones para uso comercial, siempre que se respete la atribución.
- Caveat de producción: no se han publicado benchmarks que validen el rendimiento tras el trimming; se recomienda evaluar en el dominio concreto antes de desplegar.
- La longitud de contexto real no está confirmada explícitamente en la model card; el sufijo 16384 del nombre sugiere 16.384 tokens, pero debe verificarse en la configuración del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-ceb-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
