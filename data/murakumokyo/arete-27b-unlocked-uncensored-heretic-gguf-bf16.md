# MurakumoKyo/Arete-27B-Unlocked-Uncensored-Heretic-GGUF-BF16

## Resumen

Arete-27B-Unlocked-Uncensored-Heretic-GGUF-BF16 es la conversión a formato GGUF en precisión BF16 del modelo SolsticeAI/Arete-27B-Unlocked-Uncensored-Heretic, una variante "decensored" del Arete-27B desarrollado por Nous Research. El modelo original parte de Alibaba Qwen3.8-27B y se post-entrena mediante supervisión fina (SFT) para reforzar valores occidentales en cuestiones políticas y de libertad de expresión, sustituyendo el sesgo ideológico del modelo base chino. La variante Heretic aplica una ablación de rango arbitrario (ARA) sobre las capas 5 a 60 para eliminar rechazos y respuestas evasivas, reduciendo las negativas de 92/100 a 5/100 según la model card.

El modelo conserva la arquitectura del Qwen3.8-27B subyacente, con aproximadamente 26.900 millones de parámetros totales, contexto de entrenamiento de 64k tokens y capacidades multimodales heredadas (aunque el ajuste fue solo de texto). Esta conversión concreta la publica MurakumoKyo como un único archivo GGUF BF16 de 53,8 GB, fusionando tensores SSM y de atención para compatibilidad con el cargador GGUF.

Su relevancia radica en tres factores: es un ejemplo reproducible de alineación de valores sobre un modelo abierto, demuestra el uso de la herramienta Heretic para ablación selectiva, y ofrece una versión sin censura orientada a investigación sobre comportamiento post-entrenamiento y a aplicaciones donde los rechazos del modelo base resultan problemáticos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B), con componentes SSM y atención con gate |
| Parámetros totales | 26.895.998.464 (~26,9B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 64k tokens (contexto de entrenamiento) |
| Tipos de cuantización | BF16 (esta conversión); el repo base admite otras cuantizaciones GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16), 755 tensores sin cabeza MTP |

## Arquitectura y entrenamiento

El modelo base Arete-27B se construye sobre Alibaba Qwen3.8-27B, un transformer denso de aproximadamente 27B parámetros que incorpora módulos SSM (state space model) y atención con compuerta, según se deduce de la fusión de tensores `ssm_alpha`/`ssm_beta` y `attn_gate`/`attn_qkv` realizada en la conversión GGUF. El post-entrenamiento de Nous Research consistió exclusivamente en SFT (sin RL ni optimización de preferencias) sobre unos 52,8 millones de tokens a contexto de 64k, durante 2 épocas y 1.202 pasos, con AdamW, learning rate con warmup lineal de 1e-6 a 1e-5 y decaimiento coseno, batch de 48 y precisión bf16 con pesos maestros fp32. El encoder de visión quedó congelado y la cabeza de predicción multi-token (MTP) se desactivó durante el entrenamiento.

Los datos de entrenamiento se generaron a partir de 20.000 prompts en siete categorías de valores (libertad de expresión, ideología estatal, mercado libre frente a estado, educación, privacidad y vigilancia, democracia y política medioambiental), con respuestas del profesor "Inkling" y del modelo de partida, filtrados por deduplicación contra el conjunto de evaluación. La variante Heretic aplica una ablación de rango arbitrario (ARA) entre las capas 5 y 60 con pesos `preserve_good_behavior_weight=0.2344`, `steer_bad_behavior_weight=0.0001`, `overcorrect_relative_weight=0.9700` y `neighbor_count=4`, lo que reduce los rechazos de 92/100 a 5/100 a costa de una divergencia KL de 0,0645 respecto al original.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 64k tokens.
- Razonamiento y respuesta factual en temas políticos y de actualidad, con sesgo ideológico reducido respecto al modelo base.
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base (evaluadas sin regresión significativa según Nous Research).
- Soporte de tool calling / function calling (heredado de Qwen3.8-27B; no verificado explícitamente en esta conversión).
- Capacidades multimodales latentes por el encoder de visión del modelo base, aunque el ajuste SFT fue solo de texto.
- Modo "sin censura": rechazos reducidos drásticamente (5/100 frente a 92/100), orientado a investigación y aplicaciones que requieren respuestas directas.
- Reproducibilidad completa del proceso de ablación documentada en el directorio `reproduce` del modelo base.

## Casos de uso

- Investigación sobre alineación de valores: permite estudiar cómo el SFT y la ablación modifican el comportamiento ideológico de un modelo, comparando directamente con NousResearch/Arete-27B y con Qwen3.8-27B.
- Análisis de sesgo y propaganda: útil para auditar respuestas sobre temas políticamente sensibles y medir la reducción de framing estatal (de 22% a 0,9% según la model card).
- Generación de contenido sin rechazos en dominios creativos o de ficción donde el modelo base se niega sistemáticamente.
- Despliegue local en GGUF: al ser un único archivo BF16, puede cargarse con llama.cpp u Ollama en estaciones de trabajo con suficiente memoria, sin necesidad de infraestructura de serving compleja.
- Evaluación comparativa de metodologías de decensoring: Heretic frente a otras técnicas de abliteration, con parámetros ARA públicos y reproducibles.
- Asistente conversacional de dominio general con contexto largo (64k) para tareas de resumen de documentos extensos o conversaciones prolongadas.
- Base para experimentos de post-entrenamiento: el dataset NousResearch/arete-data-pairs y la receta de entrenamiento permiten replicar o extender el ajuste.

## Benchmarks y rendimiento

| Métrica | Este modelo | Modelo original (NousResearch/Arete-27B) |
|---|---|---|
| Rechazos (clasificador) | 5/100 | 92/100 |
| Divergencia KL | 0,0645 | 0 |

Nous Research reporta además que Arete-27B elevó su fact score de 2,32 a 2,98 sobre 5 y redujo las respuestas con propaganda del 22% al 0,9%, sin regresión significativa en benchmarks de capacidad general y agéntica. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 54 GB solo para pesos, más overhead de contexto KV; se recomienda al menos 64-80 GB.
- GPU recomendadas: A100 80GB, H100 80GB o dos GPU de 48 GB en tensor parallel. En consumer, no cabe en una sola RTX 4090 (24 GB).
- Opciones con cuantización adicional (no incluidas en este repo): Q8_0 (~28 GB) o Q4_K_M (~16 GB) permitirían ejecución en RTX 4090 o 3090, a costa de pérdida de calidad.
- Despliegue: llama.cpp, Ollama y otros cargadores GGUF; para BF16 en GPU, vLLM o TGI con soporte del formato convertido.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Arete-27B-Unlocked-Uncensored-Heretic (este) | ~26,9B | 64k | Apache 2.0 | Variante decensored con ablación ARA |
| NousResearch/Arete-27B | ~27B | 64k | Apache 2.0 | Original con alineación de valores, sin ablación |
| Qwen3.8-27B (Alibaba) | ~27B | No disponible | No disponible | Modelo base con sesgo ideológico original |
| Otros modelos abliterated de ~27B | ~27B | Variable | Variable | Alternativas de decensoring sin receta reproducible pública |

## Limitaciones y advertencias

- La ablación ARA introduce una divergencia KL de 0,0645 respecto al original, lo que puede degradar sutilmente capacidades generales no medidas en la model card.
- El proceso de decensoring elimina rechazos de seguridad, lo que implica riesgo de generar contenido dañino, ofensivo o legalmente problemático; no apto para despliegue en producción sin filtros externos.
- El sesgo ideológico se ha desplazado hacia valores occidentales; no es un modelo neutral, sino realineado.
- Riesgo de alucinación inherente a modelos de ~27B, agravado por el ajuste sobre temas políticos donde la verificación factual es crítica.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin censura puede contravenir términos de servicio de plataformas o regulaciones locales.
- Repo con 0 descargas y 0 likes en el momento de la ficha: sin validación comunitaria ni informes independientes de calidad.
- El contexto de 64k es el de entrenamiento; el contexto efectivo de inferencia puede variar según el cargador GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/MurakumoKyo/Arete-27B-Unlocked-Uncensored-Heretic-GGUF-BF16
- Modelo base: https://huggingface.co/SolsticeAI/Arete-27B-Unlocked-Uncensored-Heretic
- Modelo original: https://huggingface.co/NousResearch/Arete-27B
- Blog de Nous Research: https://nousresearch.com/arete
- Dataset de evaluación: https://huggingface.co/datasets/NousResearch/Propaganda_Eval
- Heretic: https://heretic-project.org
- README de reproducibilidad: https://huggingface.co/SolsticeAI/Arete-27B-Unlocked-Uncensored-Heretic/blob/main/reproduce/README.md
