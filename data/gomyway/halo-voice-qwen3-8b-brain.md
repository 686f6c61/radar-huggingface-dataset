# gomyway/halo-voice-qwen3-8b-brain

## Resumen

Halo voice Qwen3 8B brain es un adaptador LoRA de rango 16 entrenado sobre Qwen/Qwen3-8B por el autor gomyway con el framework Halo (whitehalo 1.3.0) para la competición White Circle Halo, en la pista ft-hf. A pesar del nombre, el artefacto publicado no es un modelo de generación de respuestas habladas: es un rescorer de ASR que selecciona la mejor transcripción de una lista de hipótesis generada por un modelo "ears" congelado (VoiceEdge sobre MOSS-Audio-4B-Thinking). El componente de respuestas (reply brain) está declarado como no entrenado todavía.

El adaptador se obtuvo mediante preentrenamiento continuado de Qwen3-8B sobre texto de dominio LibriSpeech escrito en la forma de hipótesis del modelo de reconocimiento, con 250 pasos de entrenamiento LoRA. Los pesos se seleccionaron exclusivamente sobre el split de desarrollo y se evaluaron una única pasada sobre el conjunto de test de LibriSpeech (2620 enunciados test-clean y 2939 test-other).

La relevancia del modelo es acotada y muy específica: demuestra que un LM de 8B con un adaptador LoRA ligero (0,1 GB de repositorio) puede actuar como rescorer de n-best lists y mejorar el WER de un sistema ASR congelado, alcanzando 0,0245 en test-clean y 0,0649 en test-other con el normalizador de VoiceEdge. No es un modelo de propósito general ni un chat model listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptador LoRA de rango 16 |
| Parametros totales | 8B en el modelo base; el adaptador LoRA es de rango 16 (tamano exacto del adaptador no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B, valor no confirmado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre texto de dominio LibriSpeech, que es ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-8B, un transformer decoder-only de 8B parámetros. Sobre él se aplica un adaptador LoRA de rango 16 entrenado durante 250 pasos con Halo (whitehalo 1.3.0) mediante preentrenamiento continuado. El entrenamiento usa texto de dominio LibriSpeech (shards 0-3 de train-clean-100) reescrito en la forma de hipótesis del modelo de reconocimiento, de modo que el LM aprende a puntuar candidatos de transcripción. La selección de pesos se hizo solo sobre el split de desarrollo.

La innovación técnica no está en la arquitectura sino en el uso: el adaptador convierte un LM generativo en un rescorer de n-best lists que elige la mejor transcripción entre las hipótesis de un sistema ASR congelado (VoiceEdge, con encoder MOSS-Audio-4B-Thinking, cabezas STT y de emoción y filtros mel). El pipeline completo incluye un modelo KenLM n-grama y un tokenizer BPE congelados de VoiceEdge, un normalizador de texto Whisper EnglishTextNormalizer para la evaluación y datos de augmentación de ruido y reverberación (OpenSLR 28 RIRS_NOISES). El componente de respuestas habladas (reply brain) figura como no entrenado y sus métricas están en blanco.

## Capacidades

- Rescoring de ASR: selecciona la mejor transcripción de una lista de hipótesis n-best generada por un modelo de reconocimiento congelado.
- Puntuación de texto en forma de hipótesis ASR: el adaptador está especializado en el formato de salida del modelo "ears", no en texto libre.
- Mejora del WER sobre el sistema base: reduce el error de 0,0350 a 0,0249 en dev-clean y de 0,0863 a 0,0666 en dev-other.
- Evaluación en dominio real: incluye slices de VoxPopuli en test (300) y AMI SDM test (300) para rescoring en condiciones de campo lejano.
- No soporta tool calling ni function calling de forma declarada.
- No soporta agentes ni razonamiento multi-paso de forma declarada.
- Capacidades multilingües: no disponibles; el entrenamiento es sobre texto en inglés de LibriSpeech.
- El componente de respuestas habladas (reply brain) no está entrenado, por lo que no hay capacidad de generación conversacional publicada.
- No hay modo thinking, visión ni audio nativos en este adaptador.

## Casos de uso

- Mejora de pipelines ASR existentes: integrar el adaptador como rescorer sobre las n-best lists de un sistema de reconocimiento congelado para reducir el WER sin reentrenar el modelo acústico, aprovechando la mejora medida de 0,0350 a 0,0249 en habla limpia.
- Transcripción de audio en condiciones ruidosas: usar el rescoring sobre slices de AMI SDM y VoxPopuli para mejorar la precisión en campo lejano y audio real, donde el sistema base comete más errores.
- Evaluación comparativa de sistemas ASR: emplear el adaptador como referencia de rescoring en benchmarks internos con el normalizador Whisper EnglishTextNormalizer para comparar candidatos de reconocimiento de forma reproducible.
- Investigación en rescoring con LM: servir como punto de partida para estudiar el efecto de adaptadores LoRA de bajo rango sobre la selección de hipótesis en ASR, dado que el repositorio incluye scripts de evaluación y selección en dev.
- Prototipado de asistentes de voz en inglés: combinar el rescorer con el pipeline de VoiceEdge y un TTS candidato (Kokoro-82M) para construir una cadena de reconocimiento y síntesis, teniendo en cuenta que el reply brain no está entrenado.
- Reproducción de resultados de competición: el repositorio incluye el writeup y los scripts de evaluación, lo que permite reproducir las cifras de WER publicadas sobre LibriSpeech test-clean y test-other.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| LibriSpeech test-clean WER (normalizador matched) | 0,0245 | VoiceEdge publicado: 0,0254 |
| LibriSpeech test-other WER (normalizador matched) | 0,0649 | VoiceEdge publicado: 0,0692 |
| LibriSpeech test-clean WER (normalizador basico) | 0,0257 | no disponible |
| LibriSpeech test-other WER (normalizador basico) | 0,0667 | no disponible |
| LibriSpeech dev-clean WER (rescorer seleccionado) | 0,0249 | ears congelados solos: 0,0350 |
| LibriSpeech dev-other WER (rescorer seleccionado) | 0,0666 | ears congelados solos: 0,0863 |
| Ratio real frente a ears 1-best (matched, clean) | 0,9325 | no disponible |
| Ratio real frente a ears 1-best (matched, augmented) | 0,9523 | no disponible |

Las cifras de test se calcularon en una única pasada sobre 2620 enunciados test-clean y 2939 test-other de LibriSpeech, con la fusión bloqueada de Qwen3-32B-250 y Qwen3-8B v2. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es de 0,1 GB, pero requiere cargar el modelo base Qwen3-8B. En FP16 el base ocupa aproximadamente 16 GB; en cuantización de 8 bits unos 8 GB; en 4 bits unos 5 GB (estimaciones estándar para 8B, no confirmadas en la información proporcionada).
- GPU recomendadas: A100 o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 con margen; RTX 3090 o RTX 4080 para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y GPUs con 12-16 GB usando cuantización de 4 u 8 bits.
- Opciones de despliegue: PEFT para cargar el adaptador sobre el base; vLLM o TGI para servir el modelo fusionado; llama.cpp u Ollama si se convierte a GGUF (no confirmado en la información disponible).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo voice Qwen3 8B brain (este) | 8B + LoRA r16 | no disponible | Rescoring ASR | Apache 2.0 | Hugging Face (44 descargas) |
| Qwen3-8B base | 8B | no disponible | LM generativo general | Apache 2.0 | Hugging Face |
| VoiceEdge (ears congelados) | MOSS-Audio-4B-Thinking | no disponible | ASR con encoder de audio | Apache 2.0 | Hugging Face (gomyway/VoiceEdge) |
| whisper-large-v3-turbo | no disponible | no disponible | ASR | MIT | Hugging Face (solo comparación, no incluido) |

La comparación directa con otros rescorers basados en LM no está disponible en la información proporcionada. El modelo se distingue por ser un adaptador ligero sobre un LM de 8B, frente a los componentes congelados de VoiceEdge y frente a whisper-large-v3-turbo, que se usa solo como referencia de comparación y no forma parte del stack medido.

## Limitaciones y advertencias

- El modelo no es un chat model ni un generador de respuestas: el componente de reply brain está declarado como no entrenado y sus métricas están en blanco.
- El adaptador está especializado en el formato de hipótesis del modelo "ears" de VoiceEdge; fuera de ese formato su comportamiento no está validado.
- El entrenamiento se realizó sobre texto de dominio LibriSpeech en inglés; no hay soporte multilingüe declarado.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información proporcionada.
- La evaluación se hizo con un normalizador específico (Whisper EnglishTextNormalizer); los resultados con otros normalizadores pueden diferir (0,0257/0,0667 con el normalizador básico).
- El repositorio tiene 44 descargas y 0 likes, lo que indica adopción muy baja y poca validación externa.
- La licencia Apache 2.0 permite uso comercial y redistribución, con obligación de conservar los archivos de licencia y atribuir el modelo base Qwen3-8B y los componentes de VoiceEdge y OpenMOSS.
- El TTS Kokoro-82M figura como candidato y no forma parte del stack medido; no debe asumirse que el pipeline completo de voz esté validado de extremo a extremo.

## Enlaces

- Hugging Face: https://huggingface.co/gomyway/halo-voice-qwen3-8b-brain
- Repositorio Halo: https://github.com/whitecircle/halo
- Writeup de la competición: https://github.com/gomyway/halo/blob/voice/competition/SUBMISSION.md
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- VoiceEdge (ears congelados): https://huggingface.co/gomyway/VoiceEdge
- MOSS-Audio-4B-Thinking: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-4B-Thinking
- Kokoro-82M (TTS candidato): https://huggingface.co/hexgrad/Kokoro-82M
- whisper-large-v3-turbo (comparación): https://huggingface.co/openai/whisper-large-v3-turbo
