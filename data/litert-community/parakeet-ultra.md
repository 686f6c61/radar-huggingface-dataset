# litert-community/parakeet-ultra

## Resumen

parakeet-ultra para LiteRT es una conversión a LiteRT del modelo de reconocimiento automático de voz moondream/parakeet-ultra, que a su vez es un post-entrenamiento de NVIDIA parakeet-tdt-0.6b-v3. El modelo transcribe audio en 25 idiomas europeos y está empaquetado como ficheros `.tflite` listos para ejecutarse en Android con aceleración por NPU, GPU o CPU. Lo publica litert-community y la conversión se realizó con litert-torch 0.9.4 y ai-edge-quantizer 0.10.0 para LiteRT 2.3.0.

La relevancia actual radica en su rendimiento en dispositivo: en un Galaxy S26, los encoders float16 sobre NPU transcriben 115 veces más rápido que el tiempo real, 39 veces sobre GPU, y los encoders int8 alcanzan 34 veces sobre CPU (10 veces en la CPU de un Pixel 8a), medido sobre 655 enunciados de LibriSpeech test-clean. La tasa de error de palabra (WER) en todo LibriSpeech test-clean sobre la NPU del Galaxy S26 es del 1,417 %, frente al 1,426 % de la ejecución float32 en PyTorch de las mismas ventanas.

El modelo conserva la arquitectura, el tokenizador y los 0,6B parámetros del checkpoint original, con ventanas de audio de hasta 30 segundos y decodificación TDT voraz en el host. Está disponible bajo licencia CC-BY-4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer) con encoder convolucional/recurrente, red de predicción LSTM y red conjunta; conversión a grafos LiteRT |
| Parámetros totales | 0,6B (según la model card del modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de hasta 30 s (479.840 muestras a 16 kHz); buckets de 10, 20 y 30 s |
| Tipos de cuantización | int8 (encoders CPU y decoder) y float16 (encoders GPU/NPU); front-end mel sin pesos |
| Idiomas soportados | 25: en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt |
| Licencia | CC-BY-4.0 |
| Formato de pesos | LiteRT `.tflite` (grafo); `tokenizer.json` para el tokenizador |

## Arquitectura y entrenamiento

El modelo base es un post-entrenamiento de NVIDIA parakeet-tdt-0.6b-v3 con la misma arquitectura, el mismo tokenizador y los mismos 0,6B parámetros; su `config.json` es idéntico byte a byte al de v3. La arquitectura es un TDT (Token-and-Duration Transducer): un encoder que procesa las características log-mel y produce representaciones de 640 dimensiones con submuestreo temporal de 8, seguido de una red de predicción LSTM y una red conjunta que emite 8.198 logits (8.193 tokens más el blank en la posición 8.192, y 5 logits de duración para 0 a 4 frames).

La conversión a LiteRT separa el pipeline en cuatro etapas: front-end mel (pre-énfasis, STFT de 512 puntos con ventana Hann de 400 muestras y hop de 160, 128 bins mel Slaney, log y normalización por ventana), encoder (int8 o float16 según backend), decoder TDT int8 (`predict` y `joint`) y decodificación voraz en el host. El checkpoint original almacena las matrices de peso (lineales, convolucionales y LSTM) en float16 y las normas en float32. En las variantes int8 se cuantizan los pesos de las capas lineales y las dos convoluciones 1×1 del submuestreo con una escala por canal de salida, mientras que las convoluciones depthwise y las 24 tablas de posición relativa permanecen en float32. En las variantes float16 las entradas de LayerNorm se reescalan para evitar desbordamiento aritmético. No se dispone de datos sobre el conjunto de entrenamiento, el número de tokens o el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Reconocimiento automático de voz (ASR) en 25 idiomas europeos, con audio de entrada mono a 16 kHz.
- Transcripción por ventanas de hasta 30 segundos con decodificación TDT voraz.
- Manejo de audio de duración arbitraria mediante troceado en ventanas consecutivas de 30 s (última ventana más corta; ventanas de menos de 320 muestras se descartan).
- Selección automática de bucket (10, 20 o 30 s) para reducir trabajo de padding en audios cortos.
- Ejecución en dispositivo con aceleración NPU, GPU y CPU mediante LiteRT 2.3.0.
- Runner de línea de comandos para Android (`ultra_asr_runner_p.cc`) con opciones `--pipeline` y `--pipeline-depth`.
- Conversión de ids de token a texto mediante `tdt_text.py`.
- No se ha convertido la cabeza de detección de actividad de voz (VAD) del checkpoint original.

## Casos de uso

- Dictado y transcripción en aplicaciones Android: el modelo se ejecuta enteramente en el dispositivo con los ficheros `.tflite` y LiteRT, sin enviar audio a la nube, lo que resulta adecuado para aplicaciones de notas de voz y accesibilidad.
- Subtitulado y actas de reuniones offline: el troceado en ventanas de 30 s permite procesar grabaciones largas en lotes, con la advertencia de que los cortes son fijos y no por pausas.
- Transcripción multilingüe en kioscos o dispositivos embebidos: cubre 25 idiomas europeos (incluidos es, de, fr, it, pt, pl, nl, ru, uk) con una única conversión y sin dependencias de servidor.
- Procesamiento por lotes en CPU de servidor: la variante int8 (1,95 GB con mel y decoder) ofrece 34 veces tiempo real en la CPU del Galaxy S26 y 10 veces en la CPU de un Pixel 8a, lo que permite transcripción masiva sin GPU.
- Integración en pipelines de audio en Android mediante el runner C: los ficheros `ultra_asr_runner_p.cc` y `build_android.sh` permiten compilar un binario que lee los modelos desde argumentos y emite ids de token convertibles a texto con `tdt_text.py`.
- Evaluación y benchmarking de aceleradores: los grafos separados por backend (i8 para CPU, f16 para GPU/NPU) sirven para comparar latencia y precisión entre aceleradores en dispositivos concretos, como las mediciones publicadas sobre Galaxy S26 y Pixel 8a.
- Transcripción de audio corto con bajo coste de padding: los buckets de 10 y 20 s evitan procesar relleno en clips cortos, útil en comandos de voz o respuestas breves en tiempo real.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| WER en LibriSpeech test-clean | 1,417 % | NPU del Galaxy S26, float16 |
| WER en LibriSpeech test-clean (referencia) | 1,426 % | Ejecución float32 en PyTorch de las mismas ventanas |
| Velocidad de transcripción | 115× tiempo real | NPU del Galaxy S26, encoders float16 |
| Velocidad de transcripción | 39× tiempo real | GPU del Galaxy S26, encoders float16 |
| Velocidad de transcripción | 34× tiempo real | CPU del Galaxy S26, encoders int8 |
| Velocidad de transcripción | 10× tiempo real | CPU del Pixel 8a, encoders int8 |

Las mediciones de velocidad se realizaron sobre 655 enunciados de LibriSpeech test-clean procesados uno tras otro el 2026-10-31, con los ficheros `.tflite` de este repositorio ejecutados mediante la API C de LiteRT 2.3.0 (no con LiteRT-LM ni con otras conversiones). La comparación de buckets se validó en float32 sobre las 83 ventanas de un subconjunto de 82 enunciados: los grafos de 10 y 20 s produjeron los mismos tokens que los de 30 s. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el conjunto int8 para CPU ocupa 1,95 GB (encoders, mel y decoder); el conjunto float16 para GPU/NPU ocupa 3,68 GB. Cada encoder individual va de 616 MB (10 s int8) a 1,24 GB (30 s float16).
- GPU recomendadas: no se especifican GPU de escritorio; las mediciones publicadas corresponden a aceleradores móviles (NPU y GPU de Galaxy S26, CPU de Pixel 8a).
- Dispositivos de consumo: el modelo está diseñado para ejecutarse en teléfonos Android con LiteRT 2.3.0, incluidos dispositivos con NPU, GPU o solo CPU.
- Opciones de despliegue: LiteRT 2.3.0 con API C; runner de línea de comandos para Android (`ultra_asr_runner_p.cc` y `build_android.sh`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 115× tiempo real en NPU (float16), 39× en GPU (float16), 34× en CPU del Galaxy S26 (int8) y 10× en CPU del Pixel 8a (int8).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/parakeet-ultra | 0,6B | Ventanas de 30 s | WER 1,417 % en LibriSpeech test-clean (NPU Galaxy S26) | CC-BY-4.0 | LiteRT `.tflite` en Hugging Face |
| moondream/parakeet-ultra (base) | 0,6B | Ventanas de 30 s | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face |
| litert-community/parakeet-redux | Misma arquitectura (variante ternaria) | Ventanas de 30 s | No disponible en la información proporcionada | No disponible en la información proporcionada | LiteRT `.tflite` en Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6B | Ventanas de 30 s | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face |

Las cuatro entradas comparten arquitectura TDT y tokenizador. La información disponible no incluye datos de benchmarks de las alternativas, por lo que la comparación de rendimiento se limita a la referencia float32 en PyTorch mencionada en la model card.

## Limitaciones y advertencias

- El troceado de audio largo se hace en puntos fijos de 30 s, no en pausas, porque la cabeza de detección de actividad de voz no está convertida: una palabra que cruce un corte puede dividirse, perderse o repetirse.
- Las ventanas de menos de 320 muestras (dos frames mel) se descartan y no producen texto.
- El decoder se ejecuta en el host en decodificación voraz; no se describe decodificación con haz ni rescoring.
- Las filas del encoder más allá de los frames válidos son indefinidas.
- Las variantes int8 cuantizan solo las capas lineales y las dos convoluciones 1×1 del submuestreo; las convoluciones depthwise y las tablas de posición relativa quedan en float32.
- Las velocidades publicadas aplican exclusivamente a los `.tflite` de este repositorio con la API C de LiteRT 2.3.0, no a LiteRT-LM ni a otras conversiones.
- La licencia CC-BY-4.0 exige atribución en uso comercial.
- No se dispone de información sobre sesgos, tasas de alucinación por idioma ni rendimiento fuera de LibriSpeech test-clean.
- No se dispone de datos del conjunto de entrenamiento ni de las técnicas de alineación empleadas en el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/parakeet-ultra
- Modelo base: https://huggingface.co/moondream/parakeet-ultra
- Checkpoint original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Hermano ternario: https://huggingface.co/litert-community/parakeet-redux
