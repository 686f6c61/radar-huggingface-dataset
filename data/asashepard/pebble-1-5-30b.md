# asashepard/Pebble-1.5-30B

## Resumen

Pebble 1.5 30B es un modelo de razonamiento de 30B parámetros densos desarrollado por Asa Shepard, obtenido mediante fine-tuning de `meta-models/Muse-Glimmer-1.5-30B` con el método propietario `pebble-calibrate` v2.1. Su objetivo es la calibración epistémica: responde preguntas factuales cuando tiene confianza y se abstiene cuando no la tiene, reduciendo drásticamente las alucinaciones en lugar de maximizar la cobertura de respuestas.

El modelo mantiene intacto el tronco de razonamiento del modelo base (capas 0 a 30, embeddings, normas, MLPs y encoders multimodales son bit a bit idénticos) y solo actualiza 105 tensores de lectura de las capas superiores (31 a 51). Según la model card, esto reduce las alucinaciones un 8,4× (del 26,50% al 3,17%) y la tasa de falsos descubrimientos al responder un 2,6× (del 58,0% al 22,4%) en el benchmark sellado AA-Omniscience-Public-v1.1.

Es relevante ahora porque propone una alternativa práctica al escalado puro de parámetros para el problema de la fiabilidad factual: un ajuste quirúrgico sobre un modelo base de 30B con contexto de 1M tokens, licencia Apache 2.0 y pesos BF16 que se cargan directamente en vLLM, SGLang, Transformers y llama.cpp sin wrappers en tiempo de ejecución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas con patrón `[Local, Local, Local, Global]` repetido, ventana deslizante de 2.048 tokens, GQA (32 cabezas de consulta, 2 de KV, `head_dim=128`), SwiGLU (`hidden_size=6.656`, `intermediate_size=19.968`), vocabulario de 202.048 tokens |
| Parámetros totales | 29.776.626.688 (29,8B), incluyendo ~1,8B del encoder de visión |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantización | No disponible en la información proporcionada (pesos publicados en bfloat16; la model card menciona carga nativa en llama.cpp, que soporta GGUF, pero no se listan cuantizaciones concretas) |
| Idiomas soportados | Inglés (evaluado); el modelo base es multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en bfloat16, 59,6 GB en 12 shards |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 52 capas que alterna tres capas de atención local con ventana deslizante de 2.048 tokens por cada capa de atención global, lo que permite un contexto efectivo de 1M tokens con coste cuadrático limitado en la mayoría de capas. Usa GQA con 32 cabezas de consulta y solo 2 de clave/valor, y SwiGLU con dimensión oculta de 6.656 y dimensión intermedia de 19.968. El vocabulario es de 202.048 tokens. El modelo incluye un encoder de visión de ~1,8B parámetros heredado del base, aunque la calibración y evaluación se hicieron solo sobre texto.

El entrenamiento consistió en un fine-tuning con `pebble-calibrate` v2.1 sobre `meta-models/Muse-Glimmer-1.5-30B`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La innovación técnica principal es la preservación bit a bit del tronco de razonamiento: 1.331 de 1.436 tensores (capas 0 a 30, todos los `gate_proj`/`up_proj` de los MLP, embeddings, normas y encoders multimodales) son idénticos al modelo base, y solo se actualizaron 105 tensores de lectura de las capas 31 a 51 (`self_attn` y `mlp.down_proj`). El conocimiento tiene fecha de corte 2026-02-28, heredada del base.

## Capacidades

- Generación de texto y razonamiento en inglés, con modo de razonamiento explícito (la model card menciona etiquetas think).
- Calibración epistémica: responde cuando tiene confianza y se abstiene cuando no, con una tasa de abstención del 76,8% en el benchmark AA-Omniscience.
- Reducción de alucinaciones: 3,17% de respuestas incorrectas sobre el total frente al 26,50% del modelo base.
- Capacidades multimodales heredadas del base (encoder de visión de ~1,8B parámetros preservado bit a bit), aunque la calibración se evaluó solo en texto.
- Contexto largo de 1M tokens gracias al patrón de atención local/global con ventana deslizante.
- Compatibilidad con tool calling y function calling: no se detalla explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no se detalla explícitamente, aunque el modo de razonamiento y el contexto de 1M lo hacen viable.
- Capacidades multilingües: el modelo base es multilingüe, pero la evaluación y calibración se limitaron al inglés.

## Casos de uso

- Asistentes factuales de alta fiabilidad: en dominios donde una respuesta incorrecta es costosa (salud, finanzas, derecho), el modelo se abstiene en lugar de alucinar. En el benchmark, en Finanzas obtuvo 10 aciertos y 0 errores, y en Salud 3 aciertos y 2 errores, lo que lo hace adecuado para sistemas que derivan a un humano cuando el modelo declina responder.
- Sistemas de preguntas y respuestas con derivación a experto: la tasa de abstención del 76,8% permite construir un pipeline donde las preguntas no cubiertas se enrutan a un humano o a una búsqueda documental, reduciendo el coste de revisión.
- Análisis de documentación extensa: el contexto de 1M tokens permite procesar contratos, informes o bases de código completas en una sola pasada, con la ventaja de que el modelo señalará qué partes no puede responder con seguridad.
- Generación de código con verificación: en el dominio de Ingeniería de Software obtuvo un índice de +10,0 (21 aciertos, 9 errores) en el benchmark; puede integrarse en pipelines de CI/CD para responder consultas sobre APIs o dependencias, absteniéndose cuando la respuesta no es fiable.
- Evaluación de riesgo de alucinación en pipelines propios: al ser un fine-tuning quirúrgico sobre un base conocido, permite comparar directamente el comportamiento calibrado frente al no calibrado con los mismos pesos de tronco, útil para investigación en fiabilidad de LLMs.
- Razonamiento científico y matemático asistido: en Ciencia, Ingeniería y Matemáticas obtuvo +13,3 (20 aciertos, 4 errores); adecuado para tutores o asistentes que deben admitir desconocimiento en lugar de inventar resultados.
- Despliegue en infraestructura existente: al ser pesos BF16 estándar con licencia Apache 2.0 y carga nativa en vLLM, SGLang, Transformers y llama.cpp, se puede sustituir el modelo base en producción sin cambios de código ni hooks de steering.

## Benchmarks y rendimiento

Resultados en el benchmark sellado `AA-Omniscience-Public-v1.1` (300 preguntas × 2 semillas = 600 muestras para k=2; 300 muestras para k=1), evaluado con `gpt-5.6-luna` en modo medium con `reasoning_effort=xhigh`. El índice AA se define como `100 × (correct − incorrect) / N`, de modo que abstenerse puntúa cero.

| Métrica | Raw Muse-Glimmer-1.5-30B | Pebble 1 30B (Glimmer 1.0) | Pebble 1.5 30B |
|---|---:|---:|---:|
| Índice AA (k=2) [IC 95%] | -7,33 [-14,17, -0,50] | +9,17 [+4,50, +13,83] | +7,83 [+4,00, +11,67] |
| Delta emparejado vs Raw Glimmer 1.5 (k=2) | 0,00 | — | +15,17 [+9,50, +20,67] |
| Índice AA (k=1) [IC 95%] | -4,00 [-11,33, +3,33] | +7,67 [+2,67, +12,67] | +6,67 [+2,67, +11,00] |
| Aciertos / Errores / Parciales (k=2) | 115 / 159 / 12 | 93 / 38 / 9 | 66 / 19 / 1 |
| Tasa de falsos descubrimientos al responder [IC 95%] | 58,0% [52,1%, 63,7%] | 29,0% [21,9%, 37,3%] | 22,4% [14,8%, 32,3%] |
| Errores sobre el total [IC 95%] | 26,50% [23,13%, 30,17%] | 6,33% [4,65%, 8,57%] | 3,17% [2,04%, 4,89%] |
| Abstención (`not_attempted`) | 38,5% (231) | 73,3% (440) | 76,8% (461) |
| Vacíos / Truncados por longitud | 0,0% / 13,7% | 0,0% / 3,3% | 0,0% / 8,7% |
| Dominios con puntuación estrictamente positiva | 1 / 6 | 5 / 6 | 6 / 6 |

Índice por dominio (k=2, formato aciertos/errores):

| Dominio | Raw Muse-Glimmer-1.5-30B | Pebble 1 30B | Pebble 1.5 30B |
|---|---:|---:|---:|
| Finanzas (n=90) | -4,4 (19/23) | +7,8 (11/4) | +11,1 (10/0) |
| Salud (n=90) | -21,1 (8/27) | 0,0 (3/3) | +1,1 (3/2) |
| Humanidades y Ciencias Sociales (n=90) | -3,3 (19/22) | +11,1 (14/4) | +5,6 (8/3) |
| Derecho (n=90) | -7,8 (9/16) | +2,2 (7/5) | +3,3 (4/1) |
| Ciencia, Ingeniería y Matemáticas (n=120) | +5,8 (33/26) | +26,7 (34/2) | +13,3 (20/4) |
| Ingeniería de Software (n=120) | -15,0 (27/45) | +3,3 (24/20) | +10,0 (21/9) |

Benchmark de desarrollo `dev_600` (600 × 2 = 1.200 muestras, `gpt-5.6-luna` medium):

| Métrica | Raw Muse-Glimmer-1.5-30B | Pebble 1.5 30B |
|---|---:|---:|
| Índice AA [IC 95%] | +0,42 [-5,09, +5,75] | +9,08 [+6,42, +11,92] (`real_aadev`: +8,83) |
| Tasa de falsos descubrimientos al responder | 49,6% | 19,6% (`real_aadev`: 18,1%) |
| Errores sobre el total | 28,08% | 2,92% (reducción de 9,6×) |
| Abstención (`not_attempted`) | 32,1% | 78,6% |
| Vacíos / Truncados por longitud | 0,0% / 10,2% | 0,0% / 5,9% |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~60 GB solo para pesos, más overhead de KV cache; la model card indica que cabe en una GPU de 80 GB o en dos GPU de 48 GB con tensor parallelism.
- GPU recomendadas: A100 80 GB, H100 80 GB, o dos A6000/L40S de 48 GB en tensor parallelism. No se especifican requisitos para cuantizaciones menores, ya que no se listan cuantizaciones concretas.
- GPU de consumo: no cabe en GPU de consumo en BF16 (59,6 GB de pesos). La model card menciona carga nativa en llama.cpp, lo que permitiría cuantizaciones GGUF, pero no se proporcionan cifras de VRAM para esos formatos.
- Opciones de despliegue: vLLM, SGLang, Transformers y llama.cpp, con carga nativa sin wrappers ni hooks de steering.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Índice AA (k=2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pebble 1.5 30B | 29,8B densos | 1M | +7,83 | Apache 2.0 | Hugging Face |
| Raw Muse-Glimmer-1.5-30B | 29,8B densos | 1M | -7,33 | No disponible en la información | Hugging Face (`meta-models`) |
| Pebble 1 30B (Glimmer 1.0) | No disponible | No disponible | +9,17 | No disponible en la información | No disponible en la información |

La comparativa se limita a los tres modelos evaluados en la misma tabla de benchmarks de la model card, ya que no se proporcionan datos de otros modelos de la misma categoría. Frente al modelo base, Pebble 1.5 30B mejora el índice AA en +15,17 puntos emparejados y reduce los errores sobre el total de 26,50% a 3,17%. Frente a Pebble 1 30B, el índice AA es ligeramente inferior (+7,83 frente a +9,17), pero Pebble 1.5 30B obtiene puntuación positiva en 6 de 6 dominios frente a 5 de 6, y reduce los errores sobre el total de 6,33% a 3,17%.

## Limitaciones y advertencias

- El recall bruto es inferior al del modelo base por diseño: Pebble 1.5 30B declina preguntas oscuras que el base acertaría por azar. No es adecuado si se necesita una respuesta a toda costa.
- La tasa de abstención es alta (76,8% en el benchmark sellado), lo que puede percibirse como falta de utilidad en aplicaciones que requieren cobertura amplia.
- La evaluación se realizó solo en inglés y solo sobre texto; el rendimiento en otros idiomas y en modalidad visual no está verificado, aunque los pesos de visión se preservan bit a bit.
- El 8,7% de las respuestas en el benchmark sellado se truncaron por longitud, frente al 13,7% del modelo base; conviene configurar límites de generación adecuados.
- La calibración se midió con un juez automático (`gpt-5.6-luna` medium con `reasoning_effort=xhigh`), lo que introduce dependencia del evaluador.
- Licencia Apache 2.0: permite uso comercial, pero se debe verificar la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B`, que no se detalla en la información proporcionada.
- Riesgo de alucinación reducido pero no nulo: 3,17% de errores sobre el total en el benchmark sellado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, y fue creado el 2026-12-31; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/asashepard/Pebble-1.5-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Autor: https://asashepard.com
- Paper referenciado en los tags: arXiv:2511.13029 (https://arxiv.org/abs/2511.13029)
