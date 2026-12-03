# bcckfdn/cevher3-test-21

## Resumen

cevher3-test-21 es un modelo de lenguaje de 1.256 millones de parámetros (1,26 B) desarrollado por el usuario bcckfdn y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo causal para generación de texto construido sobre la arquitectura gemma3_text, con una variante que el autor denomina "Gemma3-SWA" (atención de ventana deslizante), y está especializado en turco e inglés. Con 1576 descargas registradas, es un modelo de tamaño compacto orientado a experimentación y despliegue en entornos con recursos limitados.

El modelo emplea 34 capas con dimensión oculta de 1792, 28 cabezas de atención para consultas y 4 para claves/valores (GQA), un vocabulario de 65.536 tokens y una ventana de contexto de 8192 tokens. Según la model card, fue entrenado con 50.627 millones de tokens y alcanzó una pérdida de validación de 2,7091.

Su relevancia radica en ser un modelo pequeño y abierto, con licencia permisiva, que puede ejecutarse en hardware de consumo y sirve como base para fine-tuning en tareas conversacionales en turco, un idioma con menos cobertura en el ecosistema de modelos abiertos que el inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma3_text, variante SWA de atención de ventana deslizante) |
| Parámetros totales | 1.256.312.832 (1,26 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura gemma3_text, un transformer decoder-only con 34 capas, dimensión oculta de 1792 y atención con 28 cabezas de consulta y 4 de clave/valor (GQA, grouped-query attention), lo que reduce el coste de memoria del KV cache. La variante "SWA" indica el uso de atención de ventana deslizante, que limita el alcance de la atención a una ventana local para abaratar el cómputo en secuencias largas, combinada presumiblemente con capas de atención global. El vocabulario es de 65.536 tokens.

Según la model card, el entrenamiento utilizó 50.627 millones de tokens y alcanzó una pérdida de validación de 2,7091. No se especifica la composición del dataset, si hubo fases de RLHF, DPO o ajuste por instrucciones, ni detalles sobre la estrategia de preentrenamiento. Tampoco se documentan innovaciones adicionales como decodificación especulativa.

## Capacidades

- Generación de texto causal en turco e inglés.
- Conversación multi-turno (etiqueta "conversational" en el repositorio).
- Razonamiento y generación de texto general derivados del preentrenamiento; no se documenta un modo de razonamiento explícito.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües limitadas a turco e inglés según la model card.
- Capacidades de visión o audio: no disponibles (es un modelo exclusivamente de texto).
- Compatible con text-generation-inference y endpoints de Hugging Face.

## Casos de uso

- Generación de texto en turco: el modelo puede producir contenido redactado en turco gracias a su vocabulario de 65.536 tokens y su entrenamiento específico en ese idioma, útil para borradores, resúmenes o paráfrasis.
- Chatbots ligeros de atención al cliente en turco: con una ventana de 8192 tokens puede mantener conversaciones multi-turno de longitud moderada en hardware modesto.
- Base para fine-tuning: al ser un modelo de 1,26 B con licencia Apache 2.0, sirve como punto de partida para ajuste supervisado en dominios específicos (legal, sanitario, atención al cliente) sin restricciones comerciales.
- Experimentación e investigación: su tamaño compacto permite iterar rápidamente en pruebas de arquitectura, evaluación de técnicas de entrenamiento o ablaciones con presupuesto reducido.
- Prototipado en local: puede ejecutarse en GPU de consumo para validar ideas de producto antes de escalar a modelos mayores.
- Traducción y adaptación turco-inglés: aunque no está entrenado explícitamente para traducción, su bilingüismo permite tareas básicas de reformulación y adaptación entre ambos idiomas.
- Generación de datos sintéticos en turco: útil para aumentar datasets de entrenamiento en un idioma con menor disponibilidad de corpus abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta la pérdida de validación (2,7091) y el número de tokens de entrenamiento (50.627 M).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 2,5 GB solo para los pesos; con KV cache y overhead, en torno a 3-4 GB.
- VRAM estimada en cuantización de 8 bits: ~1,3 GB para pesos.
- VRAM estimada en cuantización de 4 bits: ~0,7-1 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 (RTX 3050, RTX 4060, T4); para mayor throughput, A10, L4 o A100.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM en fp16 y en 2 GB o más con cuantización de 4 bits.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag endpoints_compatible), y presumiblemente llama.cpp/Ollama si se generan cuantizaciones GGUF, aunque el autor no las publica.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cevher3-test-21 | 1,26 B | 8192 | tr, en | Apache 2.0 | Hugging Face |
| Gemma 2 2B | 2,6 B | 8192 | multilingüe | Gemma license | Hugging Face, Google |
| Qwen2.5 1.5B | 1,5 B | 32.768 | multilingüe | Apache 2.0 | Hugging Face, Alibaba |
| SmolLM2 1.7B | 1,7 B | 8192 | inglés principalmente | Apache 2.0 | Hugging Face |

cevher3-test-21 se posiciona en el segmento de modelos de ~1-2 B, con la particularidad de estar especializado en turco. Frente a Qwen2.5 1.5B o SmolLM2 1.7B, ofrece menos contexto (8192 frente a 32.768 en Qwen) y menor cobertura idiomática, pero su licencia Apache 2.0 y su enfoque en turco lo hacen adecuado para ese nicho. No hay datos de benchmarks que permitan comparar rendimiento de forma objetiva.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo; al entrenarse en datos de origen desconocido, puede reproducir sesgos presentes en el corpus.
- Riesgo de alucinación inherente a un modelo de 1,26 B con pérdida de validación de 2,7091, relativamente alta; no es fiable para tareas que exijan precisión factual.
- Ventana de contexto de 8192 tokens, inferior a la de modelos contemporáneos de tamaño similar.
- Cobertura idiomática limitada a turco e inglés; el rendimiento en otros idiomas no está garantizado.
- No se documenta soporte de tool calling ni de razonamiento multi-paso, lo que limita su uso en pipelines de agentes.
- El nombre "test-21" sugiere que puede tratarse de una versión experimental; conviene verificar la estabilidad antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/bcckfdn/cevher3-test-21
- Repositorio de transformers: https://github.com/huggingface/transformers
- Documentación de Gemma 3 (arquitectura base): https://ai.google.dev/gemma/docs
- Text Generation Inference: https://github.com/huggingface/text-generation-inference
