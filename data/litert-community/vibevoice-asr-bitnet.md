# litert-community/VibeVoice-ASR-BitNet

## Resumen

VibeVoice-ASR-BitNet es un modelo de reconocimiento automático del habla (ASR) desarrollado por Microsoft como variante para dispositivos de borde (edge) de su familia VibeVoice-ASR. Emplea el mismo par de tokenizadores acústico y semántico σ-VAE que el modelo original (audio de 24 kHz → 7,5 tramas latentes por segundo) y un modelo de lenguaje con arquitectura Qwen2.5-1.5B entrenado con pesos ternarios BitNet b1.58, lo que reduce drásticamente el coste computacional de la inferencia.

La variante publicada en `litert-community/VibeVoice-ASR-BitNet` es una conversión al formato `.litertlm` de LiteRT-LM, el runtime de Google AI Edge para ejecución en dispositivo. El archivo integra el codificador de audio, el modelo de lenguaje y el tokenizador en un único artefacto de 1,98 GB, de modo que la entrada de audio se decodifica, pasa por el codificador y se transcribe sin extracción de características en el host. El modelo cubre siete idiomas (inglés, chino, francés, italiano, coreano, portugués y vietnamita) bajo licencia MIT.

Su relevancia radica en que permite ejecutar ASR multilingüe de alta calidad íntegramente en un teléfono o en un portátil: el modelo obtiene un WER del 2,46 % en 20 clips de LibriSpeech dev-clean en GPU, con velocidades de decodificación de 51,2 tokens/s en un Galaxy S26 y de 138,6 tokens/s en un Mac Studio M4 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio σ-VAE (acústico + semántico) + modelo de lenguaje tipo Qwen2.5-1.5B con pesos ternarios BitNet b1.58 |
| Parametros totales | No disponible (modelo base de 1,5B en el LM; el total del archivo empaquetado es de 1,98 GB) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | LM: pesos ternarios por tensor almacenados como int4 blockwise-128 (exacto), embeddings int8. Codificador de audio: lineales dinámicos int8, convoluciones fp32, ventana de 30 s |
| Idiomas soportados | Inglés (en), chino (zh), francés (fr), italiano (it), coreano (ko), portugués (pt), vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (LiteRT-LM); secciones: prefill/decode 793 MB, embedder 237 MB, codificador de audio 951 MB, tokenizador |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura de VibeVoice-ASR: dos tokenizadores σ-VAE (uno acústico y otro semántico) que convierten audio a 24 kHz en 7,5 tramas latentes por segundo, y un modelo de lenguaje con la forma de Qwen2.5-1.5B entrenado con pesos ternarios BitNet b1.58. La cuantización ternaria reduce el coste de memoria y de operaciones, lo que hace viable la ejecución en dispositivo. En el archivo `.litertlm`, los pesos ternarios del LM se almacenan como int4 por bloques de 128 sin pérdida (representación exacta del valor ternario), los embeddings en int8 y el codificador de audio en int8 dinámico con convoluciones fp32.

La conversión a LiteRT-LM integra el codificador de audio y el LM en un único archivo: el runtime decodifica el clip, ejecuta el codificador de audio y pasa los latentes al LM para la transcripción. El 17 de noviembre de 2026 se sustituyó el archivo del repositorio por uno con los grafos de prefill y decode reescritos para GPU, sin cambiar ningún peso; con LiteRT-LM 0.19.0 en un Galaxy S26 la decodificación pasó de 46,7 a 51,2 tokens/s tras un prefill de 1.024 tokens. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla multilingüe en siete idiomas (en, zh, fr, it, ko, pt, vi).
- Transcripción con emisión de marcas temporales (diarización implícita por segmentos, según el formato de salida del modelo base).
- Entrada de audio nativa en el runtime: acepta wav, mp3, flac y otros contenedores que el decodificador de LiteRT-LM pueda leer, con remuestreo automático a 24 kHz.
- Acepta indicación de duración en el prompt (`This is a X.XX seconds audio, please transcribe it.`), que mejora la precisión; sin ella, el template usa `Please transcribe it.`.
- Ejecución en dispositivo sin extracción de características en el host.
- Despliegue en CPU o GPU (el codificador de audio debe ejecutarse en CPU; el LM puede ir en CPU o GPU).
- Decodificación genérica (greedy) con `top_k=1`, `temperature=0.0` como configuración recomendada.

## Casos de uso

- **Transcripción en tiempo real en móviles**: el archivo de 1,98 GB y la decodificación a 51,2 tokens/s en un Galaxy S26 permiten transcribir dictados o reuniones sin conexión, con latencia de primer token de 430 ms en GPU.
- **Subtitulado automático de vídeo y audio**: el modelo emite marcas temporales por segmento, por lo que puede alimentar un pipeline de generación de subtítulos SRT/VTT en siete idiomas.
- **Asistentes de voz sin conexión**: integrado en una aplicación Android mediante LiteRT-LM, permite dictado y comandos de voz sin enviar audio a la nube, útil en entornos con requisitos de privacidad.
- **Transcripción de reuniones y notas de voz**: con clips de hasta 30 s por ventana del codificador de audio, se pueden encadenar segmentos para notas de voz y grabaciones de llamadas en portugués, italiano o coreano.
- **Accesibilidad**: subtitulado en directo de conversaciones para personas con discapacidad auditiva en dispositivos de gama alta (Galaxy S26, Mac con chip M4), con WER del 2,46 % en inglés.
- **Procesamiento de audio en el borde en entornos industriales o sanitarios**: al no requerir conexión, se puede desplegar en equipos con GPU integrada para transcribir informes dictados sin salida de datos.
- **Evaluación y benchmarking de ASR en dispositivo**: el modelo sirve como referencia para medir el impacto de la cuantización ternaria frente al modelo fp32 original (WER idéntico en CPU en 20 clips de LibriSpeech).

## Benchmarks y rendimiento

Precisión (WER tras pasar a mayúsculas y eliminar puntuación, 20 clips de LibriSpeech dev-clean, 448 palabras, decodificación greedy):

| Configuracion | WER |
|---|---|
| Referencia PyTorch fp32 (LM ternarizado, latentes deterministas) | 2,68 % (12/448) |
| LiteRT-LM 0.16.1, Apple M4 Max, CPU | 2,68 % (12/448), transcripciones idénticas a la referencia |
| LiteRT-LM 0.16.1, Apple M4 Max, LM en GPU Metal, audio en CPU | 2,46 % (11/448) |
| LiteRT-LM 0.16.1 CLI, Galaxy S26 (Snapdragon SM8850), CPU | 3,12 % (14/448) |
| LiteRT-LM 0.16.1 CLI, Galaxy S26, LM en GPU OpenCL, audio en CPU | 2,46 % (11/448) |
| Sin frase de duración en el prompt (mismo conjunto) | 3,57 % |
| Referencia de Microsoft (VibeASR.cpp, LibriSpeech test-clean completo) | 2,41 % |

Rendimiento:

| Plataforma | Backend | Decode (tok/s) | Prefill (tok/s) | TTFT |
|---|---|---|---|---|
| Galaxy S26 | GPU | 36,1 (archivo anterior) / 51,2 (archivo nuevo, prefill 1.024 tokens) | 653 | 430 ms |
| Mac Studio M4 Max | GPU | 138,6 | 2.045 | 134 ms |
| Galaxy S26 | CPU | 35,4 | 163 | 1,65 s |

## Requisitos de hardware

- **VRAM/RAM**: el archivo empaquetado ocupa 1,98 GB; la carga en memoria requiere al menos ~2 GB más el búfer de audio (ventana de 30 s).
- **GPU recomendadas**: GPU integradas de móviles de gama alta (Snapdragon SM8850 del Galaxy S26), GPU Metal en Apple M4 Max; en escritorio se puede ejecutar con CPU.
- **Cabe en GPU de consumo**: sí, en un móvil de gama alta (Galaxy S26) y en un Mac con chip M4; no requiere GPU dedicada de escritorio.
- **Opciones de despliegue**: LiteRT-LM (Python API `litert-lm-api` y CLI); en Android mediante el runtime LiteRT-LM. El codificador de audio debe ir en CPU (`audio_backend=CPU()`).
- **Latencia y throughput**: TTFT de 134 ms a 1,65 s según plataforma y backend; decodificación de 35,4 a 138,6 tokens/s. Se han medido las versiones de runtime 0.16.0, 0.16.1, 0.17.1, 0.19.0, 0.19.1 y 0.19.2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| litert-community/VibeVoice-ASR-BitNet | 1,5B en el LM, 1,98 GB empaquetado | No disponible | 7 | MIT | `.litertlm` (LiteRT-LM) |
| microsoft/VibeVoice-ASR-BitNet | No disponible | No disponible | 7 | MIT | Pesos PyTorch / VibeASR.cpp |
| Whisper (variantes de tamaño similar) | No disponible en la información proporcionada | No disponible | No disponible | MIT | No disponible |
| No disponible | — | — | — | — | — |

No se dispone de datos comparativos de benchmarks frente a modelos alternativos en la información proporcionada; la única referencia directa es el propio modelo original de Microsoft.

## Limitaciones y advertencias

- **WER dependiente de la plataforma**: en Galaxy S26 con CPU se observa un error más que en Mac (3,12 % frente a 2,68 %), atribuido a un cambio de numeración int8 en Arm; el GPU LM coincide palabra por palabra con el resultado de Mac GPU.
- **Dependencia de la frase de duración en el prompt**: omitirla empeora el WER del 2,46-2,68 % al 3,57 %.
- **Duplicación de CPU en mediciones**: en LiteRT-LM 0.19.2 con un solo hilo de CPU se obtuvieron 18/448 errores (4,02 %), superior a los 12/448 de la tabla; no se ha identificado la causa de la diferencia.
- **Codificador de audio en CPU obligatorio**: no puede ejecutarse en GPU en el runtime actual, lo que limita el rendimiento máximo.
- **Contexto y ventana de audio**: el codificador de audio trabaja con ventanas de 30 s; no se ha publicado la longitud de contexto del LM.
- **Datasets de entrenamiento no documentados**: no se conoce la composición del dataset ni si hubo RLHF/DPO.
- **Idiomas**: solo siete idiomas; no soporta español.
- **Versiones de runtime**: el archivo nuevo solo se ha probado con LiteRT-LM 0.19.0 a 0.19.2; versiones anteriores no se probaron.
- **Riesgo de alucinación**: al ser un modelo de lenguaje, puede producir transcripciones plausibles pero incorrectas en audio con ruido o acentos no cubiertos; no se han publicado métricas de alucinación.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/VibeVoice-ASR-BitNet
- Modelo base: https://huggingface.co/microsoft/VibeVoice-ASR-BitNet
- Registro de mediciones edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/vibevoice-asr-bitnet/CARD.md
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
