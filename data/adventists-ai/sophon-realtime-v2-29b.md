# adventists-ai/Sophon-Realtime-v2-29B

## Resumen

Sophon-Realtime-v2-29B es un modelo de voz "speech-to-speech" (audio-a-audio) de tipo full-duplex desarrollado por adventists-ai. Su rasgo distintivo es que mantiene un flujo de razonamiento paralelo mientras habla: empieza a responder aproximadamente 0,25-0,5 segundos después de que el usuario deja de hablar, mientras un "thinking stream" interno sigue razonando y guiando cada frase. Está construido sobre el modelo base adventists-ai/DuplexJev-27B y consta de 29.000 millones de parámetros, con licencia Apache-2.0, lo que lo hace utilizable comercialmente.

El modelo resuelve el problema de la latencia y la naturalidad en agentes de voz conversacionales: gestiona turnos, interrupciones y solapamientos de habla sin pisar al usuario. Según la model card, ocupa el primer puesto entre modelos full-duplex abiertos en Big Bench Audio (97,1), por delante de los modelos de voz realtime de OpenAI citados (GPT-Realtime-2 High: 96,6). Es relevante ahora porque ofrece una alternativa abierta y desplegable en una sola GPU a los sistemas propietarios de voz en tiempo real.

La arquitectura concreta no se detalla en la información disponible más allá de su naturaleza full-duplex y su base DuplexJev-27B; el contexto máximo, la composición del dataset de entrenamiento y los detalles de alineación no están especificados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Full-duplex speech-to-speech (audio-a-audio); detalles internos no disponibles |
| Parametros totales | 29B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Full precision (80 GB), 4-bit (32 GB), MLX para Apple Silicon (~23 GB), GGUF para llama.cpp |
| Idiomas soportados | en, zh, ja, ko, de, fr, es, ru, it, pt, vi, th, ar, yue (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX, GGUF, MLX; librería vllm |

## Arquitectura y entrenamiento

El modelo es un sistema audio-a-audio full-duplex: procesa y genera audio de forma simultánea en ambos sentidos, lo que permite escuchar y hablar a la vez. Se apoya en un flujo de razonamiento paralelo ("thinking stream") que opera mientras se emite la voz y condiciona la generación de cada frase. El modelo base es adventists-ai/DuplexJev-27B, del que hereda la arquitectura subyacente; no se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Como innovaciones destacables, la model card menciona la decodificación en tiempo real con latencia mínima (0,25 s desde el fin del turno del usuario hasta la primera palabra), la gestión robusta de interrupciones (detiene la respuesta en el 100 % de las interrupciones) y la evitación de solapamientos ante señales de continuidad como "mm-hm" (0 % de invasiones, frente al 34,5 % en la v1). No se detallan innovaciones de atención o arquitectura más allá de lo indicado.

## Capacidades

- Generación de voz en tiempo real (speech-to-speech) con razonamiento paralelo mientras habla.
- Comprensión paralingüística: detecta tono, énfasis y pausas (51,5 en la evaluación sobre 11 datasets públicos).
- Gestión de turnos conversacionales: no interrumpe ante señales de continuidad y se detiene ante interrupciones reales.
- Tool calling / function calling con razonamiento multi-paso (49 % Pass@1 en Full-Duplex-Bench v3).
- Capacidades de agente conversacional con flujo de pensamiento visible.
- Soporte multilingüe en 14 idiomas: en, zh, ja, ko, de, fr, es, ru, it, pt, vi, th, ar, yue.
- Razonamiento verbal evaluado en VoiceBench (BBH 88,5; MMSU 82,3; OpenBookQA 93,6).

## Casos de uso

- Atención al cliente por voz: el modelo mantiene conversaciones multi-turno fluidas, respeta las pausas del usuario y gestiona interrupciones sin pisar el turno, lo que encaja en centralitas telefónicas automatizadas.
- Asistentes de voz para dispositivos: con latencia de 0,25 s y despliegue en una sola GPU, permite integrar un agente conversacional en altavoces o terminales de voz con respuesta casi inmediata.
- Agentes telefónicos con tool calling: puede invocar funciones (consultar pedidos, agendar citas) mientras conversa, gracias al soporte de function calling evaluado en Full-Duplex-Bench v3.
- Entrevistas y podcasts automatizados: el flujo de razonamiento paralelo permite respuestas coherentes y contextualizadas en conversaciones de varias preguntas, como demuestra la demo de entrevista tipo podcast.
- Transcripción y respuesta en tiempo real para accesibilidad: un sistema que escucha y responde por voz en directo, útil para asistencia a personas con discapacidad auditiva o del habla.
- Soporte multilingüe en centros de contacto internacionales: cubre 14 idiomas, lo que permite un único modelo para atención en distintas lenguas.
- Evaluación de agentes de voz en investigación: al ser abierto y desplegable localmente (vLLM, llama.cpp, MLX), sirve como base para experimentos de interacción full-duplex.

## Benchmarks y rendimiento

| Métrica | Sophon-Realtime v2 | Mejor modelo de voz de OpenAI | Sophon-Realtime v1 |
|---|---:|---:|---:|
| Big Bench Audio (respuestas habladas) | 97,1 | 96,6 (GPT-Realtime-2 High) | 81,8 |
| Comprensión paralingüística (11 datasets) | 51,5 | 40,9 (GPT-audio-1.5) | 50,2 |
| Full-Duplex-Bench v1.0 (media de 4 tareas) | 98,2 | no disponible | 84,3 |
| Invasión ante "mm-hm" (menor es mejor) | 0 % | no disponible | 34,5 % |
| Invasión ante pausa, real / sintética (menor es mejor) | 3,2 % / 0 % | no disponible | 35,2 % / 22,6 % |
| Detención ante interrupción | 100 % | no disponible | 97,5 % |
| Tool calling, Full-Duplex-Bench v3 Pass@1 | 49 % | no disponible | 43 % |
| VoiceBench BBH / MMSU / OpenBookQA | 88,5 / 82,3 / 93,6 | no disponible | 77,5 / 74,4 / 92,1 |
| Latencia fin de turno → primera palabra | 0,25 s | no disponible | no disponible |

Los datos son autoevaluados por el autor en una H100; las puntuaciones de Big Bench Audio de otros modelos provienen del leaderboard de speech-to-speech de Artificial Analysis.

## Requisitos de hardware

- VRAM estimada: 80 GB en precisión completa; 32 GB en la versión 4-bit; ~23 GB en la versión MLX para Apple Silicon.
- GPU recomendadas: H100 (usada en las evaluaciones), A100 de 80 GB; la versión 4-bit cabe en GPUs de 32 GB como la RTX 5090 o A100 de 40 GB.
- En GPU de consumo: la versión 4-bit (32 GB) y la GGUF (llama.cpp) permiten despliegue en GPUs de gama alta; la versión MLX funciona en Macs con Apple Silicon.
- Opciones de despliegue: vLLM (librería principal), llama.cpp vía GGUF, MLX en Mac, ONNX.
- Latencia y throughput: latencia de 0,25 s desde el fin del turno hasta la primera palabra, medida en una sola H100 con pensamiento y voz en la misma GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Big Bench Audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sophon-Realtime-v2-29B | 29B | no disponible | 97,1 | Apache-2.0 | Hugging Face, ModelScope |
| GPT-Realtime-2 (High) | no disponible | no disponible | 96,6 | propietaria | API de OpenAI |
| GPT-Realtime-2.1 (High) | no disponible | no disponible | 95,8 | propietaria | API de OpenAI |
| Sophon-Realtime v1 | no disponible | no disponible | 81,8 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- No se detallan sesgos conocidos en la información disponible; al ser un modelo de voz, puede heredar sesgos acústicos y lingüísticos de sus datos de entrenamiento.
- Riesgo de alucinación en las respuestas habladas y en el razonamiento paralelo; no se documentan mecanismos de mitigación.
- Las métricas de benchmarks son autoevaluadas por el autor y no han sido verificadas de forma independiente en la información disponible.
- El contexto máximo y las limitaciones por idioma no están especificados; el soporte de 14 idiomas no implica el mismo rendimiento en todos ellos.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones de los modelos derivados (4-bit, MLX, GGUF) publicados por el autor.
- El despliegue en precisión completa requiere 80 GB de VRAM; en producción con GPUs menores hay que recurrir a cuantización, con la posible pérdida de calidad asociada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B
- Versión 4-bit: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B-4bit
- Versión MLX (Mac): https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B-MLX
- Versión GGUF (llama.cpp): https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B-GGUF
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/adventists-ai/Sophon-Realtime-v2
- Repositorio GitHub: https://github.com/adventists-ai/sophon-realtime
- ModelScope: https://www.modelscope.cn/models/AdventistsAI/Sophon-Realtime-v2-29B
- Paper arXiv 2612.12517: https://arxiv.org/abs/2612.12517
- Paper arXiv 2612.14317: https://arxiv.org/abs/2612.14317
