# mammadsh/cohere-transcribe-2.0-az-mlx-4bit

## Resumen

`mammadsh/cohere-transcribe-2.0-az-mlx-4bit` es una cuantización de 4 bits en formato MLX del modelo de reconocimiento automático del habla (ASR) `cohere-transcribe-2.0-az`, una adaptación al azerbaiyano del modelo base `CohereLabs/cohere-transcribe-2.0` de Cohere. El modelo original tiene 2.15B parámetros y esta versión está optimizada para ejecutarse en Apple Silicon (M1/M2/M3/M4) mediante la librería `mlx-audio`, reduciendo el peso a 1.5 GiB (1.6 GB de repositorio) con una carga de 0.37 s.

Resuelve el problema de transcripción de audio en azerbaiyano con alta precisión (7.06 % WER y 2.18 % CER en FLEURS-az test con beam=4 en el modelo BF16 de origen) y un rendimiento de 21.3× tiempo real en un M2 Max. Es relevante porque permite desplegar ASR de calidad en portátiles Mac sin GPU dedicada ni conexión a la nube, manteniendo una degradación mínima (+0.25 pp de WER frente a la versión de 8 bits).

La ficha describe la versión cuantizada de 4 bits; las métricas oficiales declaradas en el model-index corresponden al modelo fuente BF16, mientras que las métricas de la versión 4 bits proceden de evaluación local del autor en un conjunto "RealWorld-360".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cohere ASR v2 (`cohere_asr_v2`), encoder-decoder para reconocimiento automático del habla |
| Parametros totales | 2.15B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX); el repositorio familiar incluye 8 bits, BF16 y ONNX q4/q4f16 |
| Idiomas soportados | Azerbaiyano (`az`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX), 1.5 GiB |

## Arquitectura y entrenamiento

El modelo base `CohereLabs/cohere-transcribe-2.0` es un sistema ASR de tipo encoder-decoder con 2.15B parámetros. La adaptación al azerbaiyano (`mammadsh/cohere-transcribe-2.0-az`) fue ajustada con múltiples datasets de audio en ese idioma, entre ellos `LocalDoc/azerbaijani_asr`, `disco-eth/WorldSpeech`, `espnet/yodas3`, `tahmaz/azerbaijani-asr-news1`, `tahmaz/azerbaijani-asr-zenfira`, `asmarhajizada/azerbaijani-audiobooks`, `LocalDoc/fleurs-azerbaijani-asr`, `fsicoli/common_voice_22_0`, `shunyalabs/azerbaijani-speech-dataset` y varios datasets TTS de `ughurabbasov` y `Vaqif0000/sara-az-tts`.

Esta versión concreta aplica cuantización de 4 bits con MLX para Apple Silicon, manteniendo el pipeline de inferencia de `mlx-audio`. El autor reporta el uso de normalización específica para azerbaiyano (NFC Unicode, mapeo `İ→i` y `I→ı`, minúsculas, eliminación de puntuación), `max_new_tokens=512`, un guardia de bucles (`ConsecutiveCycleLoopGuard`) y `repetition_penalty=1.08` para decodificación beam=4. No se detalla en la información disponible el número de tokens de entrenamiento ni si hubo etapas de RLHF/DPO.

## Capacidades

- Transcripción de audio a texto en azerbaiyano (`az`).
- Decodificación greedy y beam search (beam=4) con parámetros de repetición configurables.
- Ejecución local en Apple Silicon mediante `mlx-audio` con carga rápida (0.37 s).
- Inferencia en tiempo real con throughput de 21.3× tiempo real en M2 Max.
- Soporte de normalización de texto específica para azerbaiyano (caracteres `İ`/`I`, puntuación).
- No se documentan capacidades de traducción, diarización de hablantes, timestamps por palabra ni tool calling.

## Casos de uso

- Transcripción de reuniones y entrevistas en azerbaiyano en un Mac local: el modelo procesa audio a 21.3× tiempo real en M2 Max, permitiendo transcribir una hora de audio en menos de tres minutos sin enviar datos a la nube.
- Subtitulado de vídeo y pódcasts en azerbaiyano: la ventana de inferencia con `max_new_tokens=512` y el guardia de bucles evitan repeticiones, adecuado para contenido largo dividido en segmentos.
- Accesibilidad y actas para hablantes de azerbaiyano: transcripción en dispositivos Apple Silicon sin GPU dedicada, útil en entornos educativos o administrativos con requisitos de privacidad.
- Análisis de grabaciones de centros de atención telefónica: el bajo consumo de memoria (1.5 GiB) permite ejecutar el modelo junto con otros procesos en un mismo Mac.
- Pipelines de etiquetado de datos de audio para investigación lingüística en azerbaiyano: generar transcripciones iniciales que luego revisa un humano, aprovechando el rendimiento de 21.3× tiempo real.
- Demos y prototipos offline en portátiles Mac: la carga de 0.37 s y el formato MLX permiten iterar rápidamente en aplicaciones de voz sin infraestructura cloud.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados). Las métricas del model-index corresponden al modelo fuente BF16; las de la versión MLX 4-bit proceden de evaluación local en M2 Max.

| Modelo | Parametros | Decodificacion | FLEURS-az test WER / CER | WorldSpeech-az dev WER / CER | RealWorld-360 WER / CER (loops) | Velocidad |
|---|---|---|---|---|---|---|
| cohere-transcribe-2.0-az (BF16) | 2.15B | beam=4 | 7.06 % / 2.18 % | 8.60 % / 3.92 % | 16.32 % / 7.12 % (0) | 44–64× RT |
| cohere-transcribe-2.0-az (BF16) | 2.15B | greedy | 7.17 % / 2.22 % | 8.55 % / 3.79 % | 16.32 % / 7.07 % (0) | 121–181× RT |
| cohere-transcribe-2.0-az-mlx-8bit (M2 Max) | 2.15B | greedy | — | — | 16.27 % / 7.00 % (0) | 20.1× RT |
| **cohere-transcribe-2.0-az-mlx-4bit (M2 Max)** | 2.15B | greedy | — | — | **16.52 % / 7.20 % (0)** | **21.3× RT** |
| cohere-transcribe-2.0-nano-az (456M, BF16) | 456M | beam=4 | 10.87 % / 3.21 % | 10.75 % / 4.89 % | 18.76 % / 8.71 % (0) | 92–139× RT |
| cohere-transcribe-2.0-nano-az-mlx-8bit (M2 Max) | 456M | greedy | — | — | 19.20 % / 8.95 % (0) | 42.9× RT |
| ai-sage/GigaAM-Multilingual-v2 | 776M | RNN-T az | 6.67 % (reportado) | — | — | GPU rápida |

## Requisitos de hardware

- VRAM/memoria: 1.5 GiB para los pesos en 4 bits; el modelo cabe holgadamente en la memoria unificada de cualquier Mac con Apple Silicon.
- GPU recomendadas: Apple Silicon M1, M2, M3 o M4; validado en M2 Max a 21.3× tiempo real.
- No es compatible con CUDA/GPU NVIDIA: requiere el runtime MLX de Apple.
- Despliegue: librería `mlx-audio`. Para entornos no Apple existen versiones alternativas del mismo autor en ONNX (q4f16: 1.66 GB; q4: 2.29 GB) y PyTorch BF16 (4.1 GiB).
- Latencia de carga: 0.37 s según el autor.
- Throughput: 21.3× tiempo real en M2 Max con decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | WER FLEURS-az | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cohere-transcribe-2.0-az-mlx-4bit (este) | 2.15B | MLX 4-bit | 1.5 GiB | 16.52 % (RealWorld-360, M2 Max) | Apache-2.0 | Hugging Face |
| cohere-transcribe-2.0-az-mlx-8bit | 2.15B | MLX 8-bit | 2.4 GiB | 16.27 % (RealWorld-360) | Apache-2.0 | Hugging Face |
| cohere-transcribe-2.0-nano-az (456M) | 456M | PyTorch BF16 | 932 MiB | 10.87 % (FLEURS-az, beam=4) | Apache-2.0 | Hugging Face |
| ai-sage/GigaAM-Multilingual-v2 | 776M | RNN-T | No disponible | 6.67 % (reportado) | No disponible | No disponible en la información |

La versión 4-bit sacrifica 0.25 pp de WER frente a 8-bit a cambio de 0.9 GiB menos de memoria; el modelo nano de 456M es más pequeño pero peor en precisión (10.87 % vs 7.06 % WER en FLEURS-az).

## Limitaciones y advertencias

- Las métricas del model-index (7.06 % WER, 2.18 % CER) están marcadas como no verificadas y corresponden al modelo fuente BF16, no a esta cuantización de 4 bits.
- La cuantización a 4 bits introduce una degradación medible aunque pequeña (+0.25 pp de WER frente a 8-bit en RealWorld-360).
- El modelo solo soporta azerbaiyano (`az`); no se documenta multilingüismo en esta variante.
- Requiere hardware Apple Silicon y la librería `mlx-audio`; no se puede ejecutar en GPU NVIDIA ni en CPU convencional con este formato.
- Riesgo de bucles de repetición en decodificación beam si no se aplica el guardia de bucles (`ConsecutiveCycleLoopGuard`) y `repetition_penalty`; el autor documenta 0 bucles con la configuración recomendada.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `CohereLabs/cohere-transcribe-2.0` y de los datasets empleados en el ajuste.
- No se documentan sesgos específicos; al ser un modelo ajustado sobre datasets de audio mayoritariamente controlados (TTS, audiolibros, Common Voice), puede degradarse en acentos o dominios no representados.
- No disponible: longitud de contexto de audio, número de tokens de entrenamiento y detalles de RLHF/DPO.

## Enlaces

- Hugging Face: https://huggingface.co/mammadsh/cohere-transcribe-2.0-az-mlx-4bit
- Modelo fuente BF16: https://huggingface.co/mammadsh/cohere-transcribe-2.0-az
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Versión MLX 8-bit: https://huggingface.co/mammadsh/cohere-transcribe-2.0-az-mlx-8bit
- Versión ONNX: https://huggingface.co/mammadsh/cohere-transcribe-2.0-az-ONNX
- Versión nano: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az
