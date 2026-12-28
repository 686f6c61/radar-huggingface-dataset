# laion/Humaneness-Voice-1.8-Streaming-GRPO-v3-FullFT

## Resumen
Humaneness Voice 1.8 Streaming GRPO v3 (etiqueta Anti-Groan EmoSwitch) es un modelo de síntesis de voz (TTS) con streaming simultáneo de entrada y salida, desarrollado por LAION. Su arquitectura combina un transformer Qwen3 de 4,13 miles de millones de parámetros con un transformer local MOSS-v2 de cuantización vectorial de 12 codebooks que opera a 12,5 Hz y genera audio a 48 kHz. Permite introducir fragmentos de texto mientras emite tramas de audio expresivas dentro de una única caché KV continua.

El modelo parte de la versión Humaneness-Voice-1.8-Streaming-GRPO-v2-FullFT y se ha afinado con cuatro iteraciones de GRPO en las que se han auditado las muestras por escucha. La innovación principal es una recompensa de "vocal bursts" con compuerta por clase y filtro anti-gruñido, junto con un suelo de EOS de streaming de 10 tramas (0,80 s). El objetivo es corregir dos fallos de la v2 en modo de referencia en streaming sin cabecera VOICE_REF: la inercia emocional (variación emocional `sw_dZ = -0,034`, solo un 22,2 % de bursts provocados) y la caída silenciosa de fragmentos en mitad de la generación.

Es relevante para desarrolladores que necesitan voz expresiva de baja latencia con clonación de hablante por referencia en streaming y cambio emocional en una sola pasada. Soporta inglés, alemán, francés, español y neerlandés bajo licencia CC-BY-4.0. El repositorio pesa 8,3 GB en safetensors.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (4.13B) + transformer local MOSS-v2 con 12 codebooks VQ, 12.5 Hz, salida a 48 kHz |
| Parametros totales | 4.129.990.144 (4,13 B) |
| Parametros activos | No es MoE; no disponible (no aplica) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo safetensors publicados) |
| Idiomas soportados | Ingles (en), aleman (de), frances (fr), espanol (es), neerlandes (nl) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (`moss_tts_local`, `custom_code`) |

## Arquitectura y entrenamiento
El modelo es un TTS de streaming bidireccional: un transformer Qwen3 de 4,13 B como columna vertebral y un transformer local MOSS-v2 con 12 codebooks de cuantización vectorial que produce audio a 12,5 Hz de frecuencia de tramas y 48 kHz de sample rate. La entrada de texto y la salida de audio comparten una única caché KV continua, de modo que se pueden inyectar fragmentos de texto nuevos mientras se emiten tramas ya generadas. Incluye modo de clonación de voz por referencia en streaming (transcripción literal de un clip neutro de 4–8 s inyectado como fragmentos previos del asistente, sin cabecera `VOICE_REF:`).

El ajuste se ha hecho con Full Fine-Tuning sobre `laion/Humaneness-Voice-1.8-Streaming-GRPO-v2-FullFT` y cuatro iteraciones de GRPO auditadas por escucha. La recompensa clave es una recompensa de vocal bursts con compuerta por clase y filtro anti-gruñido, más un mínimo de 10 tramas (0,80 s) antes de permitir EOS en streaming. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO adicionales aparte del GRPO descrito.

## Capacidades
- Síntesis de voz expresiva a 48 kHz con streaming simultáneo de entrada de texto y salida de audio.
- Clonación de voz mediante referencia en streaming (clip de 4–8 s).
- Cambio emocional en una sola pasada: se documentan transiciones de shock, miedo, ira, sarcasmo, disgusto y alivio, con vocal bursts (jadeos, suspiros) gatillados por el texto.
- Modo "Pure In-Stream Reference" que conserva la identidad del hablante sin cabecera VOICE_REF.
- Multilingüe en en, de, fr, es y nl.
- No disponible la información sobre tool calling, function calling, uso agéntico o razonamiento multi-paso: es un modelo de TTS, no de texto.

## Casos de uso
- Asistentes de voz conversacionales en tiempo real: el streaming bidireccional permite que el texto del LLM llegue en fragmentos y el modelo empiece a hablar antes de tener la frase completa, lo que reduce la latencia percibida en atención al cliente automatizada.
- Doblaje y audiolibros expresivos: la clonación de voz y los vocal bursts permiten generar narración con cambios emocionales (shock, sarcasmo, alivio) sin reentrenar el modelo por cada personaje.
- NPCs y personajes de videojuegos: el streaming de 48 kHz y el control emocional dentro de una misma caché KV permiten reacciones de voz dinámicas a eventos del juego en en, de, fr, es y nl.
- Interfaces de accesibilidad: TTS de alta calidad con clonación de la voz del usuario para lectura de contenido en tiempo real, con transiciones emocionales coherentes con el texto.
- Generación de anuncios y locuciones: producción de variedades de una misma frase con distinta emoción (irónico, entusiasmado, alarmado) para pruebas A/B de locución.
- Sistemas de alertas y avisos: el mínimo de 10 tramas (0,80 s) antes de EOS y la recompensa anti-gruñido reducen el riesgo de cortes o artefactos en mensajes cortos y urgentes.
- Investigación en TTS expresivo: al publicar el playbook de GRPO y las muestras auditadas v2/v3c/v3d, sirve de base reproducible para experimentar con recompensas de vocal bursts.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos de evaluación son auditorías por escucha (ear audit) y métricas de WER medios en muestras de demostración, no comparables de forma estándar: inglés shock 0,0 % WER y 9,4/10; inglés ironía 0,0 % WER y 9,2/10; alemán shock 7,9/10 (+2,4 sobre v3c); alemán ironía 0 % dropouts frente a 4/6 de v2; francés shock chunks 0–4 8,4/10; español shock 100 % bursts provocados; neerlandés shock 0,0 % WER en 6/6 chunks.

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial; con 4,13 B de parámetros en safetensors, en bf16 ocuparía aproximadamente 8–9 GB solo de pesos, más caché KV y buffers de audio.
- GPU recomendadas: no disponibles en la información; por tamaño, cabría en GPUs consumer de gama alta (por ejemplo, RTX 4090 de 24 GB en bf16) y en A100/H100 para despliegue de producción.
- Opciones de despliegue: no se especifican en la información; el modelo usa `moss_tts_local` con `custom_code`, por lo que requiere código personalizado del repositorio y no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Streaming | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| Humaneness Voice 1.8 Streaming GRPO v3 | 4,13 B | no disponible | Sí (entrada y salida simultánea) | en, de, fr, es, nl | CC-BY-4.0 | Base Qwen3 + MOSS-v2 local, GRPO |
| Humaneness Voice 1.8 Streaming GRPO v2 | 4,13 B | no disponible | Sí | en, de, fr, es, nl | CC-BY-4.0 | Modelo base; inercia emocional y dropouts |
| Humaneness Voice 1.8 Streaming GRPO v3c | 4,13 B | no disponible | Sí | en, de, fr, es, nl | CC-BY-4.0 | Checkpoint padre sin recompensa anti-gruñido |
| Otras familias TTS comparables | no disponible | no disponible | no disponible | no disponible | no disponible | No hay datos comparativos en la información |

## Limitaciones y advertencias
- Es una versión experimental: los propios autores la etiquetan como tal y basan la validación en auditorías por escucha sobre muestras concretas, no en una evaluación estandarizada.
- Las métricas de WER y audit obtenidas corresponden a escenarios específicos (shock, ironía); no hay garantía de extrapolación a otros dominios.
- Riesgo de alucinación relevante en TTS: caída silenciosa de fragmentos (dropouts) documentada en v2 y mitigada parcialmente con `min_frames=10`; pueden persistir artefactos o vocalizaciones no deseadas ("gruñidos").
- La ventana de contexto no está documentada, por lo que no se conoce el límite máximo de texto o audio acumulado en la caché KV.
- Idiomas limitados a en, de, fr, es, nl; no hay soporte documentado para otras lenguas.
- Clonación de voz: requiere cumplimiento legal sobre consentimiento de la voz; la licencia CC-BY-4.0 exige atribución.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no se detallan restricciones adicionales sobre clones de voz, por lo que conviene revisar el texto completo de la licencia.
- Requiere código personalizado (`custom_code`, `moss_tts_local`); no hay pesos cuantizados ni GGUF publicados, por lo que el despliegue depende del repositorio del autor.

## Enlaces
- Hugging Face: https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-GRPO-v3-FullFT
- Demo de escucha interactiva y comparativas: https://huggingface.co/spaces/laion/humaneness-voice-1.8-streaming-demo
- Playbook de GRPO: https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-GRPO-v3-FullFT/blob/main/GRPO_RECIPES_AND_BEST_PRACTICES.md
- Modelo base: https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-GRPO-v2-FullFT
- LAION: https://laion.ai/
- LAION en Wikipedia: https://en.m.wikipedia.org/wiki/Laion
- LAION AI en GitHub: https://github.com/LAION-AI
