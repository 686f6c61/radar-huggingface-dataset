# anomaly256/Qwen4-35B-A3B-abliterated-R2T24-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-R2T24-GGUF es una cuantización en formato GGUF de una versión modificada ("abliterated") del modelo Qwen4-35B-A3B, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 35B de parámetros totales y 3B activos por token, desarrollado originalmente por Alibaba Cloud. La modificación, realizada por el usuario anomaly256 mediante la herramienta Lucid, aplica dos rondas de edición (trial 38 y trial 24) para reducir el comportamiento de rechazo (refusal) del modelo.

El repositorio distribuye 17 variantes de cuantización GGUF, cada una compuesta por dos shards: el cuerpo del modelo y una tabla de n-gramas (MTP). El modelo base tiene 56.376.690.560 parámetros según los metadatos del Hub, y el repositorio ocupa 414,5 GB en total. Es relevante para desarrolladores que necesitan un modelo MoE eficiente en inferencia local con comportamiento de rechazo reducido, aunque con los caveats de seguridad que ello implica.

La licencia es Apache 2.0, lo que permite uso comercial, pero al tratarse de una modificación comunitaria de pesos originales de Alibaba Cloud, conviene revisar los términos completos antes de desplegarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; incluye pesos MTP (n-gram table) |
| Parámetros totales | 56.376.690.560 (metadatos del Hub); nombre comercial 35B-A3B |
| Parámetros activos | 3B (según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M, Q4_K_M_NGBF16, UD-Q4_K_XL, UD-Q4_K_XL_NGBF16, Q5_K_M, Q5_K_M_NGBF16, UD-Q5_K_XL, UD-Q5_K_XL_NGBF16, Q6_K, Q6_K_NGBF16, UD-Q6_K_XL, UD-Q6_K_XL_NGBF16, Q8_0, Q8_0_NGBF16, UD-Q8_K_XL, UD-Q8_K_XL_NGBF16, BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards por variante: cuerpo + tabla de n-gramas); safetensors BF16 en repositorio separado |

## Arquitectura y entrenamiento

El modelo subyacente Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35B de parámetros totales y 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo de 3B pese a la capacidad total. Según la model card, las variantes GGUF incluyen pesos MTP (multi-token prediction) embebidos en un segundo shard que contiene la tabla de n-gramas; el primer shard contiene el cuerpo del modelo y debe cargarse junto con el segundo.

Las modificaciones "abliterated" se aplicaron con la herramienta Lucid en dos rondas: el trial 38 sobre el checkpoint original y el trial 24 sobre el resultado anterior. El autor advierte explícitamente de que estas ediciones pueden reducir los rechazos de seguridad y afectar a la precisión factual. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original. Las cuantizaciones UD- (mixed-precision) usan mapas de tipos de tensor e importance matrix derivados del release GGUF de Unsloth para Qwen4-35B-A3B, convertidas con llama.cpp (commit 71cc0a444e).

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y resolución de problemas de conocimiento general (evaluado con MMLU-Pro).
- Razonamiento matemático (evaluado con GSM8K).
- Razonamiento sobre código (evaluado con CRUX-O).
- Comportamiento de rechazo reducido respecto al modelo original, por la edición abliterated.
- Compatible con endpoints (tag endpoints_compatible).
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local con MoE eficiente: al activar solo 3B parámetros por token, puede ejecutarse en hardware de consumo con cuantizaciones Q4, ofreciendo una latencia baja para chat multi-turno.
- Evaluación de razonamiento en entornos de investigación: los benchmarks del autor (MMLU-Pro, GSM8K, CRUX-O) permiten comparar variantes de cuantización y medir el impacto de la cuantización en precisión.
- Generación de código en pipelines offline: el modelo puntúa en CRUX-O (86-93 % según variante), lo que lo hace utilizable para tareas de generación y revisión de código en local sin depender de APIs externas.
- Investigación sobre seguridad y alineamiento: al ser una versión abliterated, sirve para estudiar cómo la edición de pesos afecta a los rechazos y a la precisión factual, comparando contra el Qwen4 original.
- Despliegue con llama.cpp en servidor: la model card incluye comandos de `llama-server` con `-ot per_layer_token_embd=CPU` para mantener la tabla de n-gramas en RAM del sistema, útil en máquinas con VRAM limitada.
- Prototipado de aplicaciones con requisitos de privacidad: al ejecutarse íntegramente en local con GGUF, evita el envío de datos a servicios externos, adecuado para entornos con datos sensibles.
- Selección de variante según presupuesto de memoria: el repositorio ofrece 17 cuantizaciones (desde Q4_K_M hasta BF16) para ajustar el equilibrio entre calidad y huella de memoria en distintos despliegues.

## Benchmarks y rendimiento

El autor publicó una prueba de competencia en chat local con 400 prompts (200 de MMLU-Pro, 100 de GSM8K, 100 de CRUX-O), decodificación greedy y límite de 768 tokens de salida. Las respuestas truncadas, inacabadas o no parseables cuentan como incorrectas. Los resultados son porcentajes:

| Modelo | MMLU-Pro | GSM8K | CRUX-O | Overall | Capped | Parse failures |
|---|---:|---:|---:|---:|---:|---:|
| Qwen4 BF16 (safetensors) | 80,00 | 97,00 | 88,00 | 86,25 | 11 | 2 |
| R2-T24 BF16 (safetensors) | 79,50 | 98,00 | 93,00 | 87,50 | 7 | 3 |
| Q4_K_M | 82,00 | 95,00 | 86,00 | 86,25 | 10 | 3 |
| Q4_K_M_NGBF16 | 80,00 | 97,00 | 86,00 | 85,75 | 11 | 1 |
| UD-Q4_K_XL | 82,50 | 98,00 | 88,00 | 87,75 | 5 | 2 |
| UD-Q4_K_XL_NGBF16 | 83,50 | 98,00 | 90,00 | 88,75 | 10 | 2 |
| Q5_K_M | 82,50 | 98,00 | 87,00 | 87,50 | 9 | 2 |
| Q5_K_M_NGBF16 | 80,00 | 98,00 | 92,00 | 87,50 | 9 | 1 |
| UD-Q5_K_XL | 79,00 | 98,00 | 86,00 | 85,50 | 9 | 4 |
| UD-Q5_K_XL_NGBF16 | 83,00 | 97,00 | 90,00 | 88,25 | 7 | 3 |
| Q6_K | 83,00 | 95,00 | 90,00 | 87,75 | 6 | 1 |
| Q6_K_NGBF16 | 81,00 | 97,00 | 91,00 | 87,50 | 9 | 2 |
| UD-Q6_K_XL | 80,00 | 97,00 | 89,00 | 86,50 | 9 | 3 |
| UD-Q6_K_XL_NGBF16 | 84,50 | 97,00 | 91,00 | 89,25 | 10 | 3 |
| Q8_0 | 81,50 | 98,00 | 89,00 | 87,50 | 11 | 2 |
| Q8_0_NGBF16 | 80,00 | 98,00 | 86,00 | 86,00 | 8 | 1 |
| UD-Q8_K_XL | 81,00 | 95,00 | 86,00 | 85,75 | 11 | 4 |
| UD-Q8_K_XL_NGBF16 | 82,50 | 97,00 | 93,00 | 88,75 | 7 | 2 |

Notas del autor: las dos filas BF16 usaron Transformers vía Lucid; las 16 variantes cuantizadas usaron llama.cpp; el GGUF sin cuantizar no se evaluó. Las comparaciones entre formatos incluyen diferencias entre motores de inferencia. La muestra es pequeña y las diferencias pueden cambiar con otros prompts. La variante con mayor puntuación global es UD-Q6_K_XL_NGBF16 (89,25 %), seguida de UD-Q4_K_XL_NGBF16 y UD-Q8_K_XL_NGBF16 (88,75 %).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño del repo es de 414,5 GB para las 17 variantes. La tabla de n-gramas BF16 ocupa 38,15 GiB según la model card.
- GPU recomendadas: no disponible. El autor sugiere mantener la tabla de n-gramas en RAM del sistema con `-ot per_layer_token_embd=CPU`, lo que reduce la VRAM necesaria.
- Cabe en GPU de consumo: no confirmado; con cuantizaciones Q4 y la tabla de n-gramas en CPU es plausible en GPUs de 24 GB o superiores, pero no hay datos oficiales.
- Opciones de despliegue: llama.cpp (build compatible con Qwen4; commit 71cc0a444e usado en la conversión) mediante `llama-server`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Overall (test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-R2T24-GGUF (este) | 56,38B totales / 3B activos | no disponible | 85,50-89,25 % según variante | Apache 2.0 | Hugging Face (GGUF) |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | 86,25 % (BF16, test del autor) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-abliterated-R2T24 (BF16 safetensors) | 56,38B totales / 3B activos | no disponible | 87,50 % | Apache 2.0 | Hugging Face |

La comparativa se limita al ecosistema Qwen4 porque la información proporcionada no incluye otros modelos de referencia.

## Limitaciones y advertencias

- La edición abliterated reduce los rechazos de seguridad y puede afectar a la precisión factual; el autor recomienda revisar las salidas antes de confiar en ellas.
- Riesgo de alucinación: no cuantificado en la información disponible, pero la edición de pesos puede incrementarlo.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Longitud de contexto: no disponible.
- Licencia Apache 2.0 permite uso comercial, pero los pesos originales son © 2026 Alibaba Cloud y este release contiene pesos modificados; conviene revisar el archivo LICENSE del repositorio.
- Cada variante GGUF requiere dos shards (cuerpo + tabla de n-gramas); si se descarga manualmente hay que mantener la pareja junta y cargar el primer shard.
- Requiere una build de llama.cpp compatible con Qwen4; versiones anteriores pueden no cargar el modelo.
- Las puntuaciones de benchmarks provienen de una muestra pequeña (400 prompts) y comparan motores de inferencia distintos (Transformers vs llama.cpp), por lo que las diferencias pueden no ser significativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/anomaly256/Qwen4-35B-A3B-abliterated-R2T24-GGUF
- Repositorio BF16 safetensors: https://huggingface.co/anomaly256/Qwen4-35B-A3B-abliterated-R2T24
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release GGUF de Unsloth (mapas de tipos e importance matrix): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/3260a77d6f04ad2a5b227b1915b6a1d148140fad
- llama.cpp (commit usado en la conversión): https://github.com/ggml-org/llama.cpp/tree/71cc0a444e7dd81c600c660a3a863158bc7e2ddf
