# litert-community/parakeet-ultra

## Resumen

parakeet-ultra para LiteRT es una conversión del modelo de reconocimiento automático de voz moondream/parakeet-ultra, un post-entrenamiento de NVIDIA parakeet-tdt-0.6b-v3 con arquitectura Token-and-Duration Transducer (TDT) y 0,6 mil millones de parámetros. El repositorio lo publica el colectivo litert-community con el objetivo de ejecutar el modelo en dispositivos Android mediante LiteRT 2.3.0, acelerando la inferencia sobre NPU, GPU o CPU.

El modelo transcribe audio de 16 kHz mono en 25 idiomas europeos con una ventana máxima de 30 segundos por segmento. La conversión prioriza el despliegue en móvil: incluye grafos `.tflite` cuantizados a int8 para CPU y a float16 para GPU y NPU, un front end log-mel, el decodificador TDT y un runner de línea de comandos para Android. Según la model card, en un Galaxy S26 los encoders float16 logran velocidades de 115× tiempo real en NPU y 39× en GPU, con una tasa de error de palabra del 1,417 % en LibriSpeech test-clean.

Es relevante porque demuestra que un modelo ASR de 0,6B parámetros de calidad competitiva puede ejecutarse íntegramente en hardware de consumo con aceleración heterogénea, sin depender de la nube. La licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Token-and-Duration Transducer (TDT), encoder + prediction network + joint network |
| Parámetros totales | 0,6 mil millones (0,6B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de hasta 30 s por segmento (479.840 muestras a 16 kHz) |
| Tipos de cuantización | int8 (CPU), float16 (GPU/NPU) |
| Idiomas soportados | 25: en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt |
| Licencia | CC-BY-4.0 |
| Formato de pesos | TFLite (`.tflite`); checkpoint original en float16 con normas en float32 |

## Arquitectura y entrenamiento

El modelo base es moondream/parakeet-ultra, un post-entrenamiento de NVIDIA parakeet-tdt-0.6b-v3 que conserva la misma arquitectura, tokenizador y número de parámetros (0,6B); su `config.json` es byte a byte idéntico al de v3. La arquitectura es un Transformer Transducer con decodificación TDT (Token-and-Duration Transducer), que predice conjuntamente tokens y duraciones (0–4 frames). El checkpoint almacena las matrices de pesos de capas lineales, convoluciones y LSTM en float16, y las normas en float32.

La conversión a LiteRT se realizó con litert-torch 0.9.4 y ai-edge-quantizer 0.10.0 para LiteRT 2.3.0. Los grafos se construyen con el mismo código que litert-community/parakeet-redux, el hermano ternario de la misma arquitectura. El pipeline completo es: audio 16 kHz mono → ventanas de 30 s → front end log-mel (pre-énfasis, STFT de 512 puntos, ventana Hann de 400 muestras, hop 160, 128 bins mel Slaney) → encoder → decodificación TDT greedy → texto. Los grafos se organizan en cubos de 10, 20 y 30 s para evitar trabajo de padding en audio corto. Los encoders int8 cuantizan las capas lineales y las dos convoluciones 1×1 del subsampling con una escala por canal de salida; las convoluciones depthwise y las 24 tablas de posición relativa permanecen en float32. Los encoders float16 reescalan las entradas de LayerNorm para evitar desbordamiento en aritmética float16.

No se detalla en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el post-entrenamiento de moondream/parakeet-ultra: no disponible.

## Capacidades

- Reconocimiento automático de voz (ASR) en 25 idiomas europeos, con transcripción de audio de 16 kHz mono.
- Decodificación TDT conjunta de tokens y duraciones, con 8.193 tokens de vocabulario y 5 clases de duración (0–4 frames).
- Segmentación en ventanas de hasta 30 s con cubos adaptativos de 10, 20 y 30 s.
- Ejecución en dispositivos Android con aceleración por NPU, GPU o CPU mediante LiteRT 2.3.0 C API.
- Runner de línea de comandos para Android (`ultra_asr_runner_p.cc`) con opciones `--pipeline` y `--pipeline-depth` para procesamiento en pipeline.
- Conversión de ids de token a texto mediante `tdt_text.py`.
- No dispone de cabecera de detección de actividad de voz (VAD) en la conversión, por lo que el corte de audio largo es a intervalos fijos de 30 s.

## Casos de uso

- Transcripción en dispositivo móvil: integración del encoder int8 y el decodificador en una app Android para dictado o subtitulado sin conexión, con la ventaja de que el modelo ocupa 1,95 GB en CPU (int8) y funciona a 34× tiempo real en el CPU de un Galaxy S26.
- Subtitulado en tiempo real de reuniones o llamadas: el modelo procesa ventanas de 30 s con una latencia baja gracias a la aceleración NPU (115× tiempo real en float16), lo que permite generar subtítulos casi inmediatos en 25 idiomas.
- Transcripción de notas de voz en aplicaciones de mensajería: el pipeline mel → encoder → decoder puede ejecutarse en el propio dispositivo, evitando enviar audio a servidores y reduciendo el coste de infraestructura.
- Procesamiento por lotes en CPU de grabaciones cortas: usando el conjunto int8 (1,95 GB con mel y decoder), se pueden transcribir archivos de hasta 30 s en servidores sin GPU, con la ventaja de que los grafos de 10 s y 20 s evitan el trabajo de padding.
- Alimentación de pipelines de análisis de audio en Android: el runner de línea de comandos con `--pipeline` y `--pipeline-depth` permite encadenar ventanas de audio para transcripciones largas divididas en segmentos de 30 s.
- Investigación en modelos ASR en dispositivo: el repositorio sirve como referencia reproducible para comparar cuantización int8 frente a float16 y para estudiar el rendimiento de TDT en NPU/GPU, con la tasa de error de palabra medida (1,417 % en NPU frente a 1,426 % en PyTorch float32).

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| WER LibriSpeech test-clean (NPU Galaxy S26, float16) | 1,417 % |
| WER LibriSpeech test-clean (PyTorch float32, mismas ventanas) | 1,426 % |
| Velocidad en NPU (Galaxy S26, encoders float16) | 115× tiempo real |
| Velocidad en GPU (Galaxy S26, encoders float16) | 39× tiempo real |
| Velocidad en CPU (Galaxy S26, encoders int8) | 34× tiempo real |

Las mediciones de velocidad se realizaron con 655 utterances de LibriSpeech test-clean procesadas una tras otra, medidas el 2026-10-31. Las velocidades corresponden a los archivos `.tflite` de este repositorio ejecutados con la C API de LiteRT 2.3.0, no a LiteRT-LM ni a otras conversiones de esta arquitectura.

## Requisitos de hardware

- VRAM estimada: el conjunto int8 (encoder + mel + decoder) ocupa 1,95 GB; el conjunto float16 ocupa 3,68 GB. El decoder int8 son 17,9 MB y el front end mel entre 1,6 y 2,9 MB según la ventana.
- GPU recomendadas: no se especifican modelos de escritorio; el rendimiento reportado es en Galaxy S26 (NPU, GPU y CPU integrados). Para escritorio se podría usar cualquier GPU compatible con LiteRT, aunque no se dan datos concretos: no disponible.
- ¿Cabe en GPU de consumo? El conjunto float16 de 3,68 GB cabe en GPUs de consumo con 4 GB o más de VRAM; el conjunto int8 de 1,95 GB cabe en GPUs con 2 GB. No hay mediciones publicadas en GPUs de escritorio.
- Opciones de despliegue: LiteRT 2.3.0 C API en Android (runner incluido `ultra_asr_runner_p.cc`), con backend CPU (int8), GPU o NPU (float16). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 115× tiempo real en NPU, 39× en GPU y 34× en CPU en Galaxy S26 con las mediciones indicadas. La latencia por ventana no se reporta explícitamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/parakeet-ultra | 0,6B | 30 s por segmento | 25 | CC-BY-4.0 | Hugging Face (LiteRT/TFLite) |
| moondream/parakeet-ultra | 0,6B | 30 s por segmento (según arquitectura base) | No disponible | No disponible | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6B | No disponible | No disponible | No disponible | Hugging Face |
| litert-community/parakeet-redux | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La información disponible solo confirma que parakeet-ultra y parakeet-tdt-0.6b-v3 comparten arquitectura, tokenizador y 0,6B parámetros, y que parakeet-redux es el hermano ternario de la misma arquitectura. No se han publicado resultados de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La cabecera de detección de actividad de voz (VAD) del checkpoint no se ha convertido: el audio largo se corta a intervalos fijos de 30 s, por lo que una palabra que cruce un corte puede dividirse, perderse o repetirse.
- Las ventanas de menos de 320 muestras (dos frames mel) se descartan y no generan texto.
- Los grafos de 10 s y 20 s solo omiten el trabajo de padding; en float32 dieron los mismos tokens que los grafos de 30 s en las 83 ventanas de la prueba de 82 utterances.
- El modelo está orientado a audio de 16 kHz mono; no se documenta soporte para otras frecuencias de muestreo.
- La licencia CC-BY-4.0 exige atribución; permite uso comercial con esa condición.
- No se documentan sesgos conocidos ni tasas de alucinación específicas: no disponible.
- Las cifras de rendimiento son específicas de LiteRT 2.3.0 y de los `.tflite` de este repositorio; no son extrapolables a LiteRT-LM ni a otras conversiones.
- Los encoders int8 cuantizan solo capas lineales y convoluciones 1×1; las depthwise y las tablas de posición relativa permanecen en float32, lo que afecta al tamaño y al comportamiento numérico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/parakeet-ultra
- Modelo base moondream/parakeet-ultra: https://huggingface.co/moondream/parakeet-ultra
- Modelo de referencia NVIDIA parakeet-tdt-0.6b-v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Hermano ternario en LiteRT: https://huggingface.co/litert-community/parakeet-redux
