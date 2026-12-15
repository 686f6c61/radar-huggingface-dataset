# alphaedge-ai/mmBERT-small-lvs-32768

## Resumen

mmBERT-small-lvs-32768 es una versión recortada (trimmed) del modelo jhu-clsp/mmBERT-small, publicada por alphaedge-ai y optimizada para el idioma letón (código ISO 639-3 `lvs`). El recorte se ha realizado mediante reducción del vocabulario: se pasa de 256.000 tokens a 32.768 tokens, lo que reduce el número de parámetros de 140.493.696 a 54.772.608 (un 61,01% menos) y el tamaño del repositorio a 0,2 GB.

El modelo conserva la arquitectura ModernBERT del original y está pensado para tareas de extracción de características y fill-mask en letón. Al eliminar los tokens poco frecuentes en ese idioma, se obtiene una huella de memoria mucho menor con un rendimiento que, según el autor, debería ser similar al del modelo original en letón, aunque previsiblemente peor en otros idiomas.

Su relevancia radica en que permite desplegar un encoder multilingüe ModernBERT en entornos con recursos limitados cuando solo se necesita un idioma concreto, manteniendo la compatibilidad con la librería transformers y el formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 54.772.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base aparece como quantized en los metadatos del Hub) |
| Idiomas soportados | letón (`lvs`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-small, un encoder transformer moderno orientado a tareas de comprensión y extracción de características, descrito en el paper arXiv:2509.06888 (mmBERT: A Modern Multilingual Encoder with Annealed Language Learning). No se dispone de detalles adicionales sobre el entrenamiento original en la información proporcionada.

La innovación principal de esta versión es el proceso de trimming: se utilizaron 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes en letón y eliminar del vocabulario los que no se usan habitualmente en ese idioma. El vocabulario se reduce un 87,20% (de 256.000 a 32.768 tokens), lo que elimina las filas correspondientes de la matriz de embeddings y reduce el total de parámetros un 61,01%. No se indica si hubo un reentrenamiento posterior al recorte.

## Capacidades

- Extracción de características (feature-extraction) y representaciones de texto en letón.
- Relleno de máscaras (fill-mask), tarea declarada en el pipeline del modelo.
- Codificación de texto para tareas downstream de comprensión (clasificación, NER, similitud semántica) mediante fine-tuning.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un encoder, no un modelo generativo).
- Capacidades multilingües: limitadas al letón; el propio autor advierte que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens de su vocabulario.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Clasificación de textos en letón: el modelo puede usarse como encoder base para fine-tuning en tareas de clasificación (por ejemplo, moderación de contenido o categorización de noticias) con un coste de memoria muy inferior al del mmBERT-small completo.
- Búsqueda semántica y recuperación de información en letón: generar embeddings de documentos y consultas para un motor de búsqueda vectorial, aprovechando el menor tamaño del repositorio (0,2 GB) para desplegar en servidores modestos.
- Extracción de entidades nombradas (NER) en letón: fine-tuning sobre el encoder para detectar personas, organizaciones y lugares en corpus en letón, con un vocabulario especializado que reduce tokens desconocidos.
- Relleno de máscaras para preprocesado o aumento de datos: usar la tarea fill-mask para completar tokens en plantillas de texto en letón durante la generación de datos sintéticos o la corrección de corpus.
- Servicio de embeddings en producción con recursos limitados: desplegar el modelo en contenedores pequeños o en CPU para calcular representaciones de texto en tiempo real, dado que el tamaño reducido permite menor latencia y menor uso de RAM.
- Análisis de sentimiento o detección de spam en letón: fine-tuning ligero sobre el encoder para tareas de clasificación binaria o multiclase en flujos de atención al cliente o foros.
- Indexación de corpus en letón para pipelines de RAG: generar embeddings de fragmentos de documentos en letón para alimentar un sistema de recuperación aumentada, con la ventaja de un modelo específico de idioma y un vocabulario compacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 54,8 millones de parámetros en safetensors (aproximadamente 0,2 GB en fp32), la inferencia en fp32 requiere del orden de 0,25-0,5 GB de VRAM contando activaciones; en fp16 o int8 el consumo es aún menor. No se han publicado medidas exactas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también puede ejecutarse en CPU para inferencia por lotes pequeños.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU consumer actual e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: transformers (librería declarada), y por compatibilidad con safetensors y arquitectura ModernBERT, potencialmente ONNX Runtime o servidores de inferencia que soporten encoders; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-lvs-32768 | 54,8 M | 32.768 | no disponible | MIT | Hugging Face |
| jhu-clsp/mmBERT-small | 140,5 M | 256.000 | no disponible | no disponible en la informacion | Hugging Face |
| mmBERT (familia completa) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face / arXiv:2509.06888 |

El modelo recortado ofrece un 61,01% menos de parámetros y un vocabulario un 87,20% menor que el mmBERT-small original, a cambio de perder cobertura multilingüe. No se dispone de datos de benchmarks para comparar el rendimiento real frente al original ni frente a otros encoders multilingües.

## Limitaciones y advertencias

- El recorte del vocabulario elimina tokens poco frecuentes en letón, por lo que el rendimiento en otros idiomas puede degradarse notablemente; el autor lo advierte explícitamente.
- Al ser un encoder y no un modelo generativo, no soporta generación de texto libre, tool calling ni razonamiento multi-paso.
- No se han publicado benchmarks que confirmen que el rendimiento en letón sea equivalente al del modelo original.
- Riesgo de alucinación: no aplica en el mismo sentido que en modelos generativos, pero en tareas fill-mask las predicciones pueden ser incorrectas si el contexto contiene tokens fuera del vocabulario recortado.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo base jhu-clsp/mmBERT-small, cuya licencia no se detalla en la información proporcionada.
- La longitud de contexto no está especificada en la información disponible; conviene consultar la model card del modelo base para confirmarla antes de usarlo en producción.
- El modelo tiene muy pocas descargas (7) y ningún like en el momento de la consulta, lo que sugiere una validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-lvs-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
