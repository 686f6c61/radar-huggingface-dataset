# ghostwriter-app/SenseVoiceSmall-gguf

## Resumen

SenseVoiceSmall-gguf es una conversión al formato GGUF del modelo de reconocimiento automático del habla SenseVoiceSmall, desarrollado originalmente por FunAudioLLM (equipo de Alibaba) y portado por el usuario ghostwriter-app para su uso con el runtime transcribe.cpp. El modelo resuelve la transcripción offline multilingüe de audio en cinco idiomas: chino mandarín, cantonés, inglés, japonés y coreano, con un total de 234 millones de parámetros y una arquitectura SAN-M con cabeza CTC.

La relevancia de esta conversión radica en que permite ejecutar un modelo ASR de calidad en hardware de consumo, con cuantizaciones que van desde los 146 MB (Q4_K_M) hasta los 937 MB (F32), manteniendo un WER de 3,13% en LibriSpeech test-clean para las variantes F32, F16 y Q8_0. Además, la misma cabeza CTC emite etiquetas de identificación de idioma, emoción y eventos de audio, lo que amplía su utilidad más allá de la mera transcripción.

El modelo está pensado para inferencia offline por llamada, con un límite de 30 segundos por fragmento de audio de entrada (WAV mono a 16 kHz), y no soporta streaming ni traducción. Es una opción interesante para desarrolladores que necesitan un ASR ligero, multilingüe y ejecutable localmente sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAN-M (encoder) con cabeza CTC única sobre vocabulario SentencePiece de 25.055 tokens |
| Parametros totales | 234.000.287 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada limitado a 30 segundos por llamada) |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | zh, yue, en, ja, ko |
| Licencia | model-license (FunASR MODEL_LICENSE) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base SenseVoiceSmall emplea una arquitectura SAN-M (Self-Attention Network con mejoras) como encoder, seguida de una única cabeza CTC que decodifica sobre un vocabulario SentencePiece de 25.055 tokens. La decodificación es greedy CTC, sin mecanismos de atención autorregresiva ni decodificación especulativa. La misma cabeza CTC produce, además de la transcripción, etiquetas auxiliares de identificación de idioma, emoción simple, eventos de audio y control de normalización inversa de texto (ITN), que permanecen ocultas salvo que se pase el flag `--raw-tokens`.

Los detalles sobre el número de tokens de entrenamiento, la composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada. La conversión GGUF se realizó a partir del commit upstream 3eb3b4e (fijado el 2026-05-06) y se validó contra la referencia FunASR en el commit f094d28 de transcribe.cpp el 2026-05-06. La innovación técnica destacable es la integración de múltiples tareas de comprensión del habla (ASR, LID, SER, AED) en una sola cabeza CTC, lo que simplifica el despliegue.

## Capacidades

- Transcripción automática del habla (ASR) offline en chino mandarín, cantonés, inglés, japonés y coreano.
- Identificación de idioma (LID) integrada en la misma cabeza CTC.
- Reconocimiento de emoción simple (SER) y etiquetado de eventos de audio (AED).
- Normalización inversa de texto (ITN) activada por defecto para producir mayúsculas, puntuación y dígitos legibles; se puede desactivar con `--no-itn` para obtener la forma hablada original.
- Soporte de etiquetas de control ITN en la salida.
- No soporta streaming (streaming: false).
- No soporta traducción (translate: false).
- No genera timestamps (timestamps: none).
- Entrada limitada a WAV mono a 16 kHz, con un máximo de 30 segundos por llamada.
- No dispone de tool calling ni capacidades de agente.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo puede procesar fragmentos de hasta 30 segundos de audio en cinco idiomas, adecuado para aplicaciones de dictado o resumen de reuniones que segmentan el audio previamente.
- Subtitulado offline de vídeos cortos: con cuantizaciones Q4_K_M de 146 MB, se puede integrar en pipelines de edición que generan subtítulos en inglés, chino, japonés o coreano sin conexión a internet.
- Análisis de atención al cliente: la capacidad de detección de emoción y eventos de audio permite enriquecer las transcripciones de llamadas con etiquetas de estado emocional del cliente, útil para sistemas de calidad.
- Investigación lingüística y sociolingüística: la identificación de idioma integrada facilita el estudio de code-switching y variación dialectal en corpus de audio en cantonés y mandarín.
- Asistentes de voz embebidos: al caber en hardware de consumo (por ejemplo, una Raspberry Pi o un portátil con CPU), se puede desplegar en dispositivos con recursos limitados para comandos de voz multilingües.
- Archivado y búsqueda de audio histórico: la transcripción local con ITN activado permite indexar grabaciones antiguas en varios idiomas sin enviar datos sensibles a la nube.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en entornos donde no se permite el procesamiento en la nube.

## Benchmarks y rendimiento

| Benchmark | Metrica | Q8_0 | F32 | F16 | Q6_K | Q5_K_M | Q4_K_M |
|---|---|---|---|---|---|---|---|
| LibriSpeech test-clean | WER (%) | 3,13 | 3,13 | 3,13 | 3,14 | 3,18 | 3,45 |
| FLEURS en | WER (%) | 7,14 | no disponible | no disponible | no disponible | no disponible | no disponible |
| FLEURS ja | CER (%) | 7,63 | no disponible | no disponible | no disponible | no disponible | no disponible |
| FLEURS ko | CER (%) | 8,27 | no disponible | no disponible | no disponible | no disponible | no disponible |
| FLEURS yue | CER (%) | 37,44 | no disponible | no disponible | no disponible | no disponible | no disponible |
| FLEURS zh | CER (%) | 10,12 | no disponible | no disponible | no disponible | no disponible | no disponible |

Los valores de LibriSpeech test-clean se midieron con ITN desactivado para coincidir con la referencia FunASR 1.3.1 (3,13%, IC 95% [2,93%, 3,34%]). El port F32 de transcribe.cpp coincide con esa referencia dentro de +0,002 puntos porcentuales. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un modelo de 234 millones de parámetros, las cuantizaciones Q4_K_M (146 MB) y Q8_0 (253 MB) caben en cualquier GPU de consumo con al menos 1 GB de VRAM libre; la variante F32 (937 MB) requiere alrededor de 1,5 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere una A100 ni H100. Una RTX 4090 o una GPU integrada reciente pueden ejecutar el modelo sin problemas.
- Cabe en GPU de consumo: sí, en todas las GPU de consumo actuales, e incluso en CPU.
- Opciones de despliegue: transcribe.cpp (runtime oficial de esta conversión), con soporte para CPU, Metal y Vulkan según la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: los valores de RTF (real-time factor) reportados son 49,53 en CPU y 266,99 en Metal para un M4 Max; 19,73 en CPU y 27,69 en Vulkan para un Ryzen 4750U. Estos valores indican la velocidad de procesamiento relativa al tiempo real (cuanto mayor, mejor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| SenseVoiceSmall-gguf (este) | 234 M | 30 s por llamada | zh, yue, en, ja, ko | model-license (FunASR) | GGUF |
| Whisper small (referencia) | 244 M | 30 s por llamada | multilingüe (99 idiomas) | MIT | varios |
| Whisper base | 74 M | 30 s por llamada | multilingüe (99 idiomas) | MIT | varios |

No se dispone de datos de benchmarks comparativos directos con Whisper en la información proporcionada. La comparativa se limita a parámetros, contexto, idiomas y licencia; el rendimiento relativo no está disponible.

## Limitaciones y advertencias

- No soporta streaming: requiere audio completo por llamada, lo que limita su uso en aplicaciones de tiempo real.
- Límite de 30 segundos por llamada: no incluye chunking de audio largo incorporado; el desarrollador debe segmentar manualmente.
- No soporta traducción: solo transcribe en el idioma de entrada.
- No genera timestamps: no se pueden obtener marcas temporales por palabra o segmento.
- El CER en cantonés es elevado (37,44% en FLEURS yue), lo que indica un rendimiento notablemente inferior en ese idioma frente al resto.
- El rendimiento en LibriSpeech (inglés) es bueno, pero el punto fuerte del modelo es el mandarín; se recomienda validar con AISHELL-1 para casos de uso en chino.
- Riesgo de alucinación inherente a los modelos CTC, especialmente en audio con ruido o solapamiento de hablantes.
- La licencia model-license (FunASR MODEL_LICENSE) puede imponer restricciones para uso comercial; es necesario revisar los términos completos en el enlace de la licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es una conversión reciente y poco validada por la comunidad.
- Los sesgos conocidos no están documentados en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/ghostwriter-app/SenseVoiceSmall-gguf
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Documentación del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/sensevoice-small.md
- Repositorio SenseVoice: https://github.com/FunAudioLLM/SenseVoice
- Página del proyecto FunAudioLLM: https://fun-audio-llm.github.io/
- Licencia FunASR: https://github.com/modelscope/FunASR/blob/main/MODEL_LICENSE
- Commit upstream del modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall/commit/3eb3b4e
