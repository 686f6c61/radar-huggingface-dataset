# litert-community/VibeVoice-ASR-BitNet

## Resumen

VibeVoice-ASR-BitNet (formato LiteRT-LM) es la variante para dispositivos edge del modelo de reconocimiento automático de voz VibeVoice-ASR de Microsoft, convertida por la comunidad litert-community al formato `.litertlm` para ejecutarse con el runtime LiteRT-LM de Google. El modelo realiza reconocimiento de voz multilingüe (audio de entrada, texto de salida) en un único archivo que integra el decodificador de audio, el codificador de audio y el modelo de lenguaje, sin necesidad de extracción de características en el host.

La arquitectura combina los tokenizadores acústico y semántico σ-VAE de VibeVoice (24 kHz, 7,5 tramas latentes por segundo) con un modelo de lenguaje con la forma de Qwen2.5-1.5B entrenado con pesos ternarios BitNet b1.58. Soporta siete idiomas (inglés, chino, francés, italiano, coreano, portugués y vietnamita) y se distribuye bajo licencia MIT. Su relevancia radica en que permite transcripción de voz en tiempo real completamente en dispositivo (móviles Android y equipos de escritorio), con un archivo de 1,98 GB y latencias de decodificación de decenas de tokens por segundo en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje tipo Qwen2.5-1.5B con pesos ternarios BitNet b1.58 + tokenizadores σ-VAE acústico y semántico (24 kHz, 7,5 tramas latentes/s) + codificador de audio int8 |
| Parametros totales | No disponible (modelo de lenguaje con forma Qwen2.5-1.5B; el recuento exacto de parámetros del modelo ternario no se indica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el runtime usa ventanas de audio de 30 s; el contexto del LM no se especifica) |
| Tipos de cuantizacion | LM: pesos ternarios por tensor almacenados como int4 blockwise-128 (exacto), embeddings int8; codificador de audio: lineales dinámicos int8, convoluciones fp32, ventana de 30 s |
| Idiomas soportados | Inglés (en), chino (zh), francés (fr), italiano (it), coreano (ko), portugués (pt), vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (LiteRT-LM); archivo único de 1,98 GB (prefill/decode 793 MB, embedder 237 MB, codificador de audio 951 MB, tokenizador) |

## Arquitectura y entrenamiento

El modelo es una conversión al formato LiteRT-LM del modelo `microsoft/VibeVoice-ASR-BitNet`. La parte de audio emplea los mismos tokenizadores σ-VAE acústico y semántico que VibeVoice-ASR, que convierten audio a 24 kHz en 7,5 tramas latentes por segundo. Estas representaciones alimentan un modelo de lenguaje con la forma de Qwen2.5-1.5B entrenado con pesos ternarios BitNet b1.58 (valores -1, 0, +1), lo que reduce drásticamente el tamaño de los pesos y el coste computacional.

La conversión almacena los pesos ternarios del LM como int4 blockwise-128 (representación exacta de los valores ternarios) con embeddings en int8, mientras que el codificador de audio usa lineales dinámicos int8 y convoluciones fp32. El archivo integra todo el pipeline (decodificador de audio, codificador de audio, LM y tokenizador), de modo que el runtime decodifica el clip, ejecuta el codificador de audio y el LM transcribe sin extracción de características en el host. El archivo se actualizó el 17 de noviembre de 2026 con un grafo de prefill/decode reescrito para GPU sin cambios en los pesos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Reconocimiento automático de voz (ASR) multilingüe en siete idiomas: inglés, chino, francés, italiano, coreano, portugués y vietnamita.
- Procesamiento de audio de entrada y generación de texto en un único archivo `.litertlm`, sin extracción de características en el host.
- Acepta contenedores de audio y frecuencias de muestreo que el decodificador del runtime pueda leer (wav, mp3, flac), con remuestreo interno a 24 kHz.
- Ventana de audio de 30 s en el codificador de audio.
- Funcionamiento en dispositivo (edge) con backend de audio en CPU y LM en CPU o GPU.
- No se documentan capacidades de tool calling, agentes, visión ni razonamiento multi-paso; el modelo está especializado en transcripción de voz.

## Casos de uso

- Transcripción de voz en tiempo real en móviles Android: el modelo se ejecuta con LiteRT-LM sobre GPU o CPU (por ejemplo, 51,2 tokens/s de decodificación en un Galaxy S26 con GPU), lo que permite dictado y subtitulado en directo sin conexión a la nube.
- Aplicaciones de accesibilidad sin conexión: transcripción de conversaciones para personas con discapacidad auditiva en dispositivos de consumo, gracias a la licencia MIT y al despliegue local sin dependencias externas.
- Notas de reuniones y actas en dispositivos de escritorio: con un Mac Studio M4 Max el modelo alcanza 138,6 tokens/s de decodificación y 134 ms de TTFT, adecuado para transcribir grabaciones de forma interactiva en local.
- Asistentes de voz embebidos en dispositivos IoT o automoción: el formato `.litertlm` de 1,98 GB y la cuantización ternaria reducen el consumo de memoria y permiten integrar ASR en hardware con recursos limitados.
- Transcripción multilingüe de contenido audiovisual: el soporte de siete idiomas (en, zh, fr, it, ko, pt, vi) permite subtitular vídeos o podcasts en esos idiomas en un flujo local.
- Procesamiento de audio en entornos con requisitos de privacidad: al ejecutarse completamente en dispositivo, los datos de voz no salen del equipo, lo que resulta adecuado para aplicaciones sanitarias o corporativas con datos sensibles.

## Benchmarks y rendimiento

Resultados de corrección (WER) sobre 20 clips de LibriSpeech dev-clean (448 palabras, 2–29 s), decodificación greedy, con el prompt del proveedor (`This is a X.XX seconds audio, please transcribe it.`), WER tras pasar a mayúsculas y eliminar puntuación:

| Configuracion | WER |
|---|---|
| Referencia PyTorch fp32 (LM ternarizado, latentes deterministas) | 2,68 % (12/448) |
| LiteRT-LM 0.16.1, Apple M4 Max, CPU | 2,68 % (12/448), transcripciones idénticas a la referencia |
| LiteRT-LM 0.16.1, Apple M4 Max, LM en GPU Metal, audio en CPU | 2,46 % (11/448) |
| LiteRT-LM v0.16.1 CLI, Galaxy S26 (Snapdragon SM8850), CPU | 3,12 % (14/448) |
| LiteRT-LM v0.16.1 CLI, Galaxy S26, LM en GPU OpenCL, audio en CPU | 2,46 % (11/448) |
| Sin frase de duración en el prompt | 3,57 % |

Nota: Microsoft reporta 2,41 % en el conjunto completo LibriSpeech test-clean con su runtime VibeASR.cpp.

Rendimiento medido en dispositivo (archivo anterior, edge-compat):

| Dispositivo | Backend | Decode | Prefill | TTFT |
|---|---|---|---|---|
| Galaxy S26, LiteRT-LM 0.16.1 | GPU | 36,1 tok/s | 653 tok/s | 430 ms |
| Mac Studio M4 Max, LiteRT-LM 0.16.0 | GPU | 138,6 tok/s | 2045 tok/s | 134 ms |
| Galaxy S26, LiteRT-LM 0.16.1 | CPU | 35,4 tok/s | 163 tok/s | 1,65 s |
| Galaxy S26, LiteRT-LM 0.19.0 (archivo nuevo) | GPU | 51,2 tok/s (tras prefill de 1024 tokens) | No disponible | No disponible |

## Requisitos de hardware

- Tamaño del archivo: 1,98 GB en formato `.litertlm` (prefill/decode 793 MB, embedder 237 MB, codificador de audio 951 MB, tokenizador).
- VRAM/RAM estimada: no se indica de forma explícita; el archivo de 1,98 GB debe caber en memoria del dispositivo, con el codificador de audio ejecutándose en CPU.
- GPU recomendadas: no hay lista oficial; se han medido Apple M4 Max (GPU Metal) y Snapdragon SM8850 de Galaxy S26 (GPU OpenCL). No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en el sentido de que se ejecuta en GPU integradas de móviles y en Apple Silicon; no hay datos de RTX 4090.
- Opciones de despliegue: runtime LiteRT-LM (Python `litert-lm-api`, CLI de LiteRT-LM 0.16.1 y 0.19.0–0.19.2). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (36,1–138,6 tok/s de decodificación y TTFT de 134 ms a 1,65 s según dispositivo y backend).
- Requisito importante: el codificador de audio debe ejecutarse en CPU (`audio_backend`); el LM puede ir en CPU o GPU. El archivo nuevo (17-11-2026) solo se probó con LiteRT-LM 0.19.0–0.19.2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VibeVoice-ASR-BitNet (LiteRT-LM) | LM forma Qwen2.5-1.5B, pesos ternarios | No disponible (ventana de audio 30 s) | WER 2,46–3,12 % en LibriSpeech dev-clean (20 clips) | MIT | Hugging Face (litert-community) |
| microsoft/VibeVoice-ASR-BitNet (original) | Misma arquitectura | No disponible | 2,41 % en LibriSpeech test-clean (según Microsoft) | MIT | Hugging Face (microsoft) |
| Otros modelos ASR edge | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas como Whisper u otros modelos ASR.

## Limitaciones y advertencias

- El codificador de audio debe ejecutarse en CPU; ejecutarlo en GPU no está soportado según la documentación.
- El archivo actualizado el 17-11-2026 solo se probó con LiteRT-LM 0.19.0 a 0.19.2; no se probaron runtimes anteriores con él.
- Diferencias numéricas entre plataformas: la fila de CPU en Android difiere de la de Mac en un clip (inversión numérica de int8 dinámico en Arm), lo que puede producir transcripciones ligeramente distintas según el dispositivo.
- El WER empeora (3,57 % frente a 2,46–3,12 %) si se omite la frase de duración en el prompt; se recomienda incluirla.
- El conteo de errores en CPU con LiteRT-LM 0.19.2 (18/448, 4,02 %) es mayor que el de la tabla con 0.16.1 (12/448); no se ha determinado la causa.
- Riesgo de alucinación en transcripciones: no se documentan métricas específicas, pero como todo modelo ASR puede generar texto incorrecto en audio ruidoso o con acentos no representados.
- Cobertura lingüística limitada a siete idiomas; no se garantiza el rendimiento en otros.
- Sesgos conocidos: no se documentan en la información disponible.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del modelo base de Microsoft.
- Es un modelo especializado en ASR; no debe esperarse razonamiento general, generación de código ni capacidades de agente.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/VibeVoice-ASR-BitNet
- Modelo base: https://huggingface.co/microsoft/VibeVoice-ASR-BitNet
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Ficha de compatibilidad edge: https://github.com/john-rocky/edge-compat/blob/main/cards/vibevoice-asr-bitnet/CARD.md
