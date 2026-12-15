# alphaedge-ai/mmBERT-base-nep-32768

## Resumen

mmBERT-base-nep-32768 es una versión reducida mediante trimming del modelo jhu-clsp/mmBERT-base, un encoder multilingüe moderno desarrollado por el grupo JHU CLSP. El trimming consiste en recortar el vocabulario del tokenizador y, en consecuencia, las filas correspondientes de la matriz de embeddings, para adaptar el modelo a un idioma concreto: en este caso, el nepalí (código `ne`). El resultado es un modelo un 55,86 % más pequeño en número de parámetros (135.497.472 frente a 306.939.648) y con un vocabulario de 32.768 tokens frente a los 256.000 originales, lo que reduce drásticamente la huella de memoria.

La relevancia de esta ficha radica en que muestra una técnica práctica de optimización de encoders multilingües para despliegues monolingües: mantener la calidad del modelo original en el idioma objetivo con una fracción de los parámetros. El modelo se publica con licencia MIT y pipeline de `fill-mask`, aunque su uso principal es la extracción de características (embeddings) para tareas downstream en nepalí. El repositorio ocupa 0,5 GB y está en formato safetensors compatible con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, según el modelo base mmBERT) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base se referencia como quantized en metadatos) |
| Idiomas soportados | nepalí (`ne`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un encoder transformer multilingüe presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). ModernBERT incorpora mejoras sobre BERT clásico como atención con rotación posicional (RoPE), atención lineal para contextos largos y capas normalizadas modernas, aunque la longitud de contexto concreta de esta versión recortada no se detalla en la información disponible.

El proceso de trimming se aplicó sobre el vocabulario original de 256.000 tokens, reduciéndolo a 32.768 tokens específicos para nepalí. Para determinar qué tokens conservar se utilizó un conjunto de 29.721 textos del dataset lbourdois/fineweb-2-trimming. Al eliminar tokens poco frecuentes en nepalí, se reducen las filas de la matriz de embeddings y, con ello, el número total de parámetros en un 55,86 %. No se especifica si hubo un reentrenamiento posterior del modelo tras el recorte, ni datos sobre fases de RLHF o DPO (no aplicables típicamente a encoders).

## Capacidades

- Extracción de características y generación de embeddings de texto en nepalí.
- Relleno de máscaras (`fill-mask`), tarea declarada en el pipeline del modelo.
- Codificación de texto para tareas downstream: clasificación, NER, similitud semántica, recuperación de información.
- Soporte multilingüe limitado: el recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento fuera del nepalí puede degradarse.
- No dispone de generación de texto autoregresiva, tool calling, capacidades de agente ni visión (es un encoder, no un modelo generativo).
- No se menciona modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación de textos en nepalí: usar los embeddings del modelo como entrada para un clasificador ligero (regresión logística o una cabeza fine-tuned) en tareas como detección de spam, categorización de noticias o análisis de sentimiento, aprovechando que el modelo está optimizado para ese idioma.
- Búsqueda semántica y recuperación de información en nepalí: generar embeddings de documentos y consultas para un motor de búsqueda vectorial, con una huella de memoria reducida gracias al vocabulario recortado.
- Reconocimiento de entidades nombradas (NER) en nepalí: fine-tuning del encoder para etiquetar personas, lugares y organizaciones en corpus nepalíes, tarea para la que los encoders tipo BERT siguen siendo el estándar.
- Relleno de máscaras en herramientas de asistencia de escritura: completar palabras enmascaradas en textos nepalíes para corrección ortográfica o sugerencias contextuales.
- Sistemas de moderación de contenido en nepalí: clasificar comentarios o publicaciones mediante embeddings y un clasificador, con despliegue en CPU o GPU de gama baja gracias al tamaño reducido.
- Agrupamiento y deduplicación de documentos nepalíes: calcular embeddings de grandes colecciones de texto y aplicar clustering para organizar o deduplicar corpus, con un coste de memoria notablemente inferior al del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,54 GB solo para pesos (135,5 M de parámetros), más overhead de activaciones; en fp16/bf16 alrededor de 0,27 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequeños.
- GPU recomendadas: no se requieren GPU de datacenter; A100 o H100 solo tendrían sentido para procesamiento masivo en lote.
- Opciones de despliegue: transformers (librería declarada), y por compatibilidad con safetensors y arquitectura encoder, es habitual poder exportarlo a ONNX o usar infraestructura de inferencia de embeddings; no se confirma soporte explícito de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-nep-32768 | 135,5 M | 32.768 | nepalí | MIT | no disponible |
| jhu-clsp/mmBERT-base (original) | 306,9 M | 256.000 | multilingüe | no disponible en la información | no disponible |
| Modelos BERT multilingües clásicos (p. ej. mBERT) | ~178 M | ~119.000 | multilingüe | no disponible en la información | 512 típicamente |

La ventaja principal del modelo recortado frente al mmBERT-base original es el tamaño (55,86 % menos parámetros) y la memoria, a costa de perder cobertura multilingüe. Frente a encoders multilingües clásicos, ofrece un vocabulario mucho más compacto y específico para nepalí, aunque no hay datos de benchmarks que permitan comparar calidad.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otros idiomas: el rendimiento fuera del nepalí puede degradarse significativamente.
- No hay resultados de benchmarks publicados que confirmen que el rendimiento en nepalí se mantiene respecto al modelo original; la model card afirma que "debería" comportarse de forma similar, sin datos que lo respalden.
- Al ser un encoder, no genera texto libre ni soporta tool calling o razonamiento multi-paso; no debe usarse como modelo conversacional.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí puede producir representaciones pobres en dominios o vocabulario nepalí poco representados en los 29.721 textos usados para el trimming.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base jhu-clsp/mmBERT-base, no detallada en la información disponible.
- El modelo tiene muy poca tracción en el Hub (25 descargas, 0 likes) y fue creado en 2026; no hay evidencia de validación comunitaria.
- La longitud de contexto no está documentada en la información disponible, lo que dificulta planificar despliegues con textos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-nep-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
