# litert-community/VibeVoice-ASR-BitNet

## Resumen

VibeVoice-ASR-BitNet en formato LiteRT-LM es una conversión del modelo de reconocimiento automático del habla `microsoft/VibeVoice-ASR-BitNet` a un único fichero `.litertlm` de 1,98 GB, listo para ejecutarse en dispositivo con el runtime LiteRT-LM de Google. El modelo original es la variante edge de VibeVoice-ASR de Microsoft y sitúa el audio de entrada y el texto de salida dentro del mismo fichero: el runtime decodifica el clip, ejecuta el codificador de audio incluido y el modelo de lenguaje transcribe, sin extracción de características en el host.

La arquitectura combina los tokenizadores acústicos y semánticos σ-VAE de VibeVoice (audio de 24 kHz convertido en 7,5 tramas latentes por segundo) con un modelo de lenguaje con la forma de Qwen2.5-1,5B entrenado con pesos ternarios BitNet b1.58. Es multilingüe (en, zh, fr, it, ko, pt, vi) y se distribuye bajo licencia MIT. El repo acumula 321 descargas y 2 likes, con última actualización el 27 de diciembre de 2026.

Su relevancia ahora radica en que es el primer modelo de audio en formato `.litertlm` de esta colección comunitaria: hace viable la transcripción local sin servidor en smartphones y portátiles, con métricas de WER cercanas a la referencia en fp32 (2,46-3,12 % en LibriSpeech dev-clean frente a 2,68 % del fp32) y tasas de decodificación de 35-139 tokens/s según plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM tipo Qwen2.5-1.5B con pesos ternarios BitNet b1.58 (prefill/decode, embedder, encoder de audio σ-VAE y tokenizer en un único `.litertlm`) |
| Parametros totales | No disponible (repo de 5,9 GB; fichero `.litertlm` de 1,98 GB; secciones: prefill/decode 793 MB, embedder 237 MB, audio encoder 951 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; ventana de audio del codificador de 30 s; se cita prefill de 1.024 tokens en las pruebas de rendimiento |
| Tipos de cuantizacion | LM: ternario por tensor almacenado como int4 blockwise-128 (exacto), embeddings int8. Audio encoder: lineales dinámicos int8, convoluciones fp32 |
| Idiomas soportados | en, zh, fr, it, ko, pt, vi |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base publicado también presumably en formato Hugging Face/GGUF (no detallado en la ficha) |

## Arquitectura y entrenamiento

El modelo reutiliza la pila de VibeVoice-ASR: tokenizadores acústico y semántico basados en σ-VAE que convierten audio a 24 kHz en 7,5 tramas latentes por segundo, alimentando un LLM con la forma de Qwen2.5-1,5B. La particularidad de esta variante es que los pesos del LLM son ternarios según BitNet b1.58 ({-1, 0, +1}), lo que reduce sustancialmente el tamaño del modelo y el coste de cómputo en dispositivo. En el fichero `.litertlm` los pesos ternarios se almacenan como int4 con bloques de 128 de forma exacta (sin pérdida respecto al ternario), y los embeddings en int8.

La conversión a `.litertlm` empaqueta en un único archivo cuatro secciones: grafo prefill/decode (793 MB), embedder (237 MB), codificador de audio (951 MB) y tokenizer. El codificador de audio trabaja con ventanas de 30 s y debe ejecutarse en CPU (`audio_backend`), mientras que el LLM puede ir en CPU o GPU. El 17 de noviembre de 2026 el fichero fue reemplazado por una versión con el grafo prefill/decode reescrito para GPU, manteniendo los pesos idénticos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) de extremo a extremo: audio de entrada, texto de salida, en un solo fichero.
- Aceptación de audio en cualquier contenedor y frecuencia de muestreo que decodifique el runtime (wav, mp3, flac), con re-muestreo interno a 24 kHz.
- Transcripción multilingüe en 7 idiomas: inglés, chino, francés, italiano, coreano, portugués y vietnamita.
- Plantilla de prompt con duración opcional ("This is a X.XX seconds audio, please transcribe it."); sin la frase de duración usa "Please transcribe it." con ligero empeoramiento de WER.
- Ejecución en dispositivo (on-device / edge) mediante LiteRT-LM, sin extracción de características en el host.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento.

## Casos de uso

- Transcripción en smartphone sin conexión: con 1,98 GB de fichero y decodificación de ~35-51 tokens/s en un Galaxy S26, permite dictado y notas de voz en local sin enviar audio a la nube, útil por privacidad y para entornos sin cobertura.
- Subtitulado y actas de reuniones en portátil: en un Mac Studio M4 Max el modelo decodifica a 138,6 tokens/s con prefill de 2.045 tokens/s, suficiente para transcribir clips de hasta 30 s por ventana con latencia TTFT de 134 ms.
- Atención al cliente con grabaciones: el soporte multilingüe (7 idiomas) y el formato de un solo fichero simplifican desplegar transcripción local de llamadas en dispositivos edge o pasarelas on-premise.
- Accesibilidad y lectura de contenido en dispositivos Android: integración mediante LiteRT-LM en apps que convierten voz a texto en tiempo real, con el codificador de audio en CPU y el LLM en GPU OpenCL para reducir latencia.
- Pipelines de ASR para idiomas menos cubiertos (ko, vi, pt, it): alternativa ligera a Whisper para transcripción de corpus en estos idiomas dentro de flujos de investigación, con licencia MIT que facilita la redistribución.
- Prototipado de ASR local en Python: la API `litert-lm-api` permite cargar el `.litertlm` y transcribir un clip con unas pocas líneas, adecuado para validar prototipos antes de llevar el modelo a producción en móvil.
- Transcripción de audios de 30 s con ventana fija: el codificador trabaja con ventanas de 30 s, por lo que encaja en casos de comandos de voz, entrevistas cortas o mensajes de audio de mensajería.

## Benchmarks y rendimiento

WER medido por la colección sobre 20 clips de LibriSpeech dev-clean (448 palabras, 2-29 s), decodificación greedy, prompt con frase de duración, tras pasar a mayúsculas y eliminar puntuación:

| Configuración | WER |
|---|---|
| Referencia PyTorch fp32 (LM ternarizado, latentes deterministas) | 2,68 % (12/448) |
| LiteRT-LM 0.16.1, Apple M4 Max, CPU | 2,68 % (12/448), transcripciones idénticas a la referencia |
| LiteRT-LM 0.16.1, Apple M4 Max, LM en Metal GPU y audio en CPU | 2,46 % (11/448) |
| LiteRT-LM 0.16.1 CLI, Galaxy S26 (SM-S942Q, Snapdragon SM8850), CPU | 3,12 % (14/448) |
| LiteRT-LM 0.16.1 CLI, Galaxy S26, LM en OpenCL GPU y audio en CPU | 2,46 % (11/448) |
| Sin frase de duración en el prompt (mismo conjunto) | 3,57 % |
| Microsoft, conjunto completo LibriSpeech test-clean con VibeASR.cpp | 2,41 % |

Rendimiento en dispositivo medido con ficheros anteriores:

| Plataforma | Decode | Prefill | TTFT |
|---|---|---|---|
| Galaxy S26, LiteRT-LM 0.16.1, GPU | 36,1 tok/s | 653 tok/s | 430 ms |
| Mac Studio M4 Max, LiteRT-LM 0.16.0, GPU | 138,6 tok/s | 2.045 tok/s | 134 ms |
| Galaxy S26, LiteRT-LM 0.16.1, CPU | 35,4 tok/s | 163 tok/s | 1,65 s |

Con el fichero del 17 de noviembre de 2026 (grafo reescrito para GPU) y LiteRT-LM 0.19.0, el Galaxy S26 GPU alcanza 51,2 tokens/s tras un prefill de 1.024 tokens, frente a 46,7 tokens/s del fichero anterior. Comparación directa de ficheros con LiteRT-LM 0.19.2 (16 de noviembre de 2026, greedy, frase de duración, audio en CPU): ambos ficheros producen transcripciones idénticas byte a byte en los 20 clips, con 18/448 errores de palabra (4,02 %) en CPU con 1 hilo y 11/448 (2,46 %) con el LM en GPU del Mac.

## Requisitos de hardware

- Huella del modelo en disco/RAM: fichero `.litertlm` de 1,98 GB; memoria adicional para prefill/decode y búferes según runtime.
- GPU recomendadas: Apple M4 Max (Metal/WebGPU, mejor tasa medida con 138,6 tok/s), Snapdragon SM8850/OpenCL en Galaxy S26 (hasta 51,2 tok/s con el fichero nuevo); en la información disponible no se detallan otras GPU de escritorio o servidor (A100, H100, RTX 4090).
- Cabe en GPU de consumo y móvil: sí, en smartphone (Galaxy S26), Apple M4 Max y presumiblemente en GPUs de consumo por tamaño (no confirmado en la ficha).
- Restricción de despliegue: el codificador de audio debe ejecutarse en CPU (`audio_backend`); el LLM puede ir en CPU o GPU.
- Opciones de despliegue: LiteRT-LM (runtime `.litertlm`) vía CLI y API Python `litert-lm-api` (`pip install litert-lm-api`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para el formato `.litertlm`.
- Versiones validadas: el fichero nuevo del 17 de noviembre solo se probó con LiteRT-LM 0.19.0 a 0.19.2; en Mac, el backend GPU del paquete PyPI usa WebGPU, mientras que las cifras "Metal" proceden de LiteRT-LM 0.16.0 y 0.16.1. La versión 0.21.0 requiere Python 3.11 o superior y no se probó con el fichero nuevo.
- Latencia y throughput: TTFT de 134 ms (M4 Max, GPU), 430 ms (Galaxy S26, GPU) y 1,65 s (Galaxy S26, CPU) con ficheros anteriores; decodificación de 36,1, 138,6 y 35,4 tok/s respectivamente, y 51,2 tok/s con el fichero nuevo en Galaxy S26 GPU.

## Comparativa con modelos similares

| Modelo | Formato | Parámetros | Audio en un solo fichero | Idiomas | Licencia |
|---|---|---|---|---|---|
| litert-community/VibeVoice-ASR-BitNet | `.litertlm` | ~1,98 GB (LM tipo Qwen2.5-1.5B BitNet) | Sí (encoder de audio incluido) | 7 | MIT |
| microsoft/VibeVoice-ASR-BitNet | Hugging Face (formato del repo original, no detallado) | Base del anterior | No detallado | 7 | MIT |
| Whisper (familia) | Múltiples (GGUF, safetensors, etc.) | Tamaños muy variables (tiny a large) | No en formato único unificado | ~99 idiomas | MIT |
| wav2vec2 / MMS | safetensors, GGUF | ~300M-1B según variante | No | Variable | MIT / Apache-2.0 |

No se han publicado en la información disponible comparaciones directas de WER frente a Whisper u otros modelos ASR; los únicos datos de referencia son la cifra de Microsoft (2,41 % en LibriSpeech test-clean con VibeASR.cpp) y las mediciones de la colección sobre dev-clean (2,46-4,02 %).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como modelo ASR generativo, existe riesgo de transcripciones plausibles pero erróneas, aunque no se documenta.
- Limitaciones de idioma: solo 7 idiomas; sin el prompt con frase de duración el WER sube (3,57 % frente a 2,46-2,68 %); ventana de audio del codificador de 30 s.
- Diferencias numéricas por plataforma: la CPU de Android (Galaxy S26) desvía una transcripción respecto a Mac por un salto de rango dinámico int8 en Arm, mientras que la GPU del LM coincide palabra por palabra.
- Dependencia de versión y backend: el fichero nuevo solo se validó en LiteRT-LM 0.19.0-0.19.2; LiteRT-LM 0.21.0 exige Python ≥ 3.11 y no se probó; el encoder de audio debe ir en CPU obligatoriamente.
- Inconsistencia de medición: la CPU con 1 hilo y LiteRT-LM 0.19.2 dio 18/448 errores frente a 12/448 de la tabla con 0.16.1; no está explicada en la información disponible.
- Licencia MIT: permisiva para uso comercial, sin restricciones documentadas de atribución adicionales más allá de la MIT.
- Falta de información sobre versiones oficiales: el fichero proviene de una conversión comunitaria (litert-community) y no se ofrecen datos de entrenamiento ni del proceso de cuantización más allá de la receta descrita.

## Enlaces

- https://huggingface.co/litert-community/VibeVoice-ASR-BitNet
- https://huggingface.co/microsoft/VibeVoice-ASR-BitNet
- https://github.com/google-ai-edge/LiteRT-LM
- https://github.com/john-rocky/edge-compat/blob/main/cards/vibevoice-asr-bitnet/CARD.md
