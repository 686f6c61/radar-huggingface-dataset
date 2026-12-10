# ghostwriter-app/parakeet-ctc-1.1b-gguf

## Resumen

parakeet-ctc-1.1b-gguf es la conversión a formato GGUF del modelo de reconocimiento automático del habla (ASR) nvidia/parakeet-ctc-1.1b, publicada por el usuario ghostwriter-app para su uso con el runtime transcribe.cpp. El modelo original fue desarrollado conjuntamente por los equipos de NVIDIA NeMo y Suno.ai, y está pensado para transcripción de voz en inglés en modo offline, sin streaming ni traducción.

Se trata de un modelo de arquitectura FastConformer-XL con cabeza CTC lineal y aproximadamente 1.062 millones de parámetros. Su relevancia reside en que ofrece una precisión muy alta en inglés (WER del 1,85 % en LibriSpeech test-clean con decodificación greedy y sin modelo de lenguaje externo) en un paquete que, cuantizado a Q4_K_M, ocupa apenas 818 MB y puede ejecutarse en CPU o GPU de consumo mediante el runtime transcribe.cpp.

Esta ficha describe la variante GGUF, que hereda la licencia CC-BY-4.0 del modelo base y está validada numéricamente contra la referencia de NeMo. No es un modelo generativo de texto: es un transcriptor especializado que produce salida en minúsculas y sin puntuación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer-XL con cabeza CTC lineal (Conformer) |
| Parámetros totales | 1.062.626.305 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio no especificada en la información) |
| Tipos de cuantización | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Tamaño del repositorio | 10,4 GB |
| Runtime | transcribe.cpp |
| Pipeline | automatic-speech-recognition |
| Entrada de audio | WAV mono a 16 kHz |
| Decodificación | CTC greedy, sin LM externo |
| Streaming | no |
| Traducción | no |
| Detección de idioma | no |
| Timestamps | a nivel de token |

## Arquitectura y entrenamiento

El modelo es un FastConformer-XL, una variante del Conformer (transformer con convoluciones) optimizada para ASR, con un encoder de unos 1.100 millones de parámetros y una cabeza CTC lineal que produce directamente la secuencia de tokens. La decodificación es CTC greedy sin modelo de lenguaje externo, lo que simplifica el despliegue y reduce la latencia, a costa de no aprovechar contexto lingüístico adicional.

El modelo base fue entrenado por NVIDIA NeMo y Suno.ai; la model card original no detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset. La conversión a GGUF fue portada desde el commit a707e81 (fijado el 2026-05-10) y validada contra la referencia de NeMo en el commit 42528dd de transcribe.cpp. La salida es en minúsculas, sin puntuación, y no soporta streaming ni traducción.

## Capacidades

- Transcripción de voz a texto en inglés, offline, con decodificación CTC greedy.
- Salida en minúsculas y sin puntuación (limitación inherente del modelo).
- Timestamps a nivel de token.
- Ejecución en CPU y GPU mediante transcribe.cpp (soporte de Metal y Vulkan según la model card).
- No soporta streaming.
- No soporta traducción.
- No soporta detección de idioma.
- No soporta tool calling ni function calling (no es un modelo generativo).
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe: solo inglés.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo convierte grabaciones en inglés a texto con alta precisión (WER del 1,85 % en LibriSpeech test-clean), adecuado para generar actas o resúmenes posteriores.
- Subtitulado offline de contenido audiovisual en inglés: con timestamps a nivel de token, se pueden alinear subtítulos con el audio, aunque la ausencia de puntuación requiere un post-procesado.
- Procesamiento por lotes de archivos de audio: al ser un modelo de 818 MB en Q4_K_M, se puede ejecutar en CPU para transcribir grandes volúmenes sin GPU dedicada.
- Integración en aplicaciones de escritorio: el runtime transcribe.cpp y el tamaño reducido permiten empaquetar el modelo en herramientas locales de dictado o accesibilidad.
- Investigación en ASR: sirve como referencia cuantizada para comparar precisiones entre niveles de cuantización (WER estable entre F32 y Q5_K_M, con ligero aumento en Q4_K_M).
- Pre-procesado para pipelines de NLP: transcribir audio en inglés para alimentar sistemas de análisis de sentimiento, búsqueda o indexación, dado el bajo coste computacional.
- Evaluación de runtimes: útil para validar transcribe.cpp frente a NeMo con fines de benchmarking o portabilidad.

## Benchmarks y rendimiento

| Benchmark | F32 | F16 | Q8_0 | Q6_K | Q5_K_M | Q4_K_M |
|---|---|---|---|---|---|---|
| WER LibriSpeech test-clean (%) | 1,85 | 1,85 | 1,85 | 1,85 | 1,84 | 1,90 |
| WER FLEURS en (%) | no disponible | no disponible | 5,61 | no disponible | no disponible | no disponible |

| Métrica de velocidad | Plataforma | Valor |
|---|---|---|
| RTF (CPU) | Apple M4 Max | 23,16 |
| RTF (Metal) | Apple M4 Max | 170,08 |
| RTF (CPU) | AMD Ryzen 4750U | 8,93 |
| RTF (Vulkan) | AMD Ryzen 4750U | 16,79 |

Nota: el WER de LibriSpeech test-clean se midió sobre las 2.620 utterances completas con batch size 1 y sin timestamps. El dato autoinformado por NVIDIA para el mismo split es del 1,83 %. Los valores de RTF se presentan tal como aparecen en la model card; su interpretación exacta (factor de tiempo real) no se detalla en la información disponible.

## Requisitos de hardware

- VRAM estimada: F32 ≈ 4,25 GB; F16 ≈ 2,13 GB; Q8_0 ≈ 1,26 GB; Q6_K ≈ 1,04 GB; Q5_K_M ≈ 929 MB; Q4_K_M ≈ 818 MB.
- GPU recomendadas: no se especifican modelos concretos en la información; la model card reporta ejecución en Metal (Apple M4 Max) y Vulkan (AMD Ryzen 4750U).
- Cabe en GPU de consumo: sí, incluso en Q4_K_M con menos de 1 GB de memoria.
- Opciones de despliegue: transcribe.cpp (compilación desde fuente con CMake); el modelo base también es compatible con NeMo y Transformers.
- Latencia y throughput: se reportan valores de RTF para CPU, Metal y Vulkan (ver tabla de benchmarks); no se detallan latencias absolutas ni throughput en tokens por segundo.
- Requiere audio de entrada en WAV mono a 16 kHz; se recomienda convertir con ffmpeg.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER LibriSpeech test-clean | Licencia | Formato |
|---|---|---|---|---|---|
| parakeet-ctc-1.1b-gguf | 1.062 M | no disponible | 1,85 % (F32) | CC-BY-4.0 | GGUF |
| nvidia/parakeet-ctc-1.1b (base) | 1,1 B | no disponible | 1,83 % (auto-reportado) | CC-BY-4.0 | safetensors |
| Alternativas de ASR en inglés | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks de otros modelos ASR comparables para establecer una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas ni detección de idioma.
- Salida en minúsculas y sin puntuación, lo que limita su uso directo en productos finales sin post-procesado.
- No es streaming: requiere el audio completo (o segmentos) para transcribir.
- No traduce.
- Riesgo de errores en audio con ruido, acentos no nativos o vocabulario especializado; el WER de FLEURS en (5,61 % en Q8_0) es notablemente superior al de LibriSpeech.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario conservar el aviso de licencia y el NOTICE del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una conversión reciente y poco validada por la comunidad.
- La variante Q4_K_M introduce un ligero aumento del WER (1,90 % frente a 1,85 %), aceptable en la mayoría de casos pero relevante en aplicaciones de alta precisión.
- No se detalla la ventana máxima de audio soportada, lo que puede afectar a la transcripción de archivos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghostwriter-app/parakeet-ctc-1.1b-gguf
- Modelo base: https://huggingface.co/nvidia/parakeet-ctc-1.1b
- Commit del modelo base: https://huggingface.co/nvidia/parakeet-ctc-1.1b/commit/a707e81
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación: https://github.com/handy-computer/transcribe.cpp/tree/42528dd
- Documentación del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/parakeet-ctc-1.1b.md
- Licencia: https://huggingface.co/handy-computer/parakeet-ctc-1.1b-gguf/blob/main/LICENSE
- NOTICE: https://huggingface.co/handy-computer/parakeet-ctc-1.1b-gguf/blob/main/NOTICE
- Paper de FastConformer (arXiv): https://arxiv.org/abs/2305.05084
- NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- Documentación de FastConformer en NeMo: https://docs.nvidia.com/deeplearning/nemo/user-guide/docs/en/main/asr/models.html#fast-conformer
- Suno.ai: https://www.suno.ai/
- Transformers: https://github.com/huggingface/transformers
