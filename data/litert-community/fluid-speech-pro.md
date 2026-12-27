# litert-community/fluid-speech-pro

## Resumen

Fluid Speech Pro for LiteRT es la conversión a formato LiteRT (`.tflite`) del modelo de reconocimiento automático del habla FluidVoice-Labs/fluid-speech-pro, un sistema de speech-to-text con puntuación y capitalización en 25 idiomas europeos. La conversión la mantiene la comunidad litert-community y está orientada a la ejecución en dispositivos Android, con backends diferenciados para CPU, GPU y NPU de Qualcomm.

El modelo subyacente tiene 0,63 mil millones de parámetros y está construido sobre NVIDIA parakeet-tdt-0.6b-v3 y Moondream parakeet-ultra, empleando arquitectura TDT (Token-and-Duration Transducer) con encoder y decoder separados. Esta versión LiteRT cuantiza el encoder a int8 o float16 según el backend y elimina el bloque extra del modelo original, decodificando de forma greedy.

Su relevancia radica en el rendimiento en dispositivo: en un Snapdragon Galaxy S26 transcribe 117 veces más rápido que tiempo real en NPU, 74 veces en GPU y 40 veces en CPU, con una tasa de error de palabra (WER) de 1,464-1,494 % sobre 655 enunciados de LibriSpeech test-clean, prácticamente idéntica al modelo original (1,479 %). Esto lo convierte en una opción viable para transcripción offline y privada en móviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), encoder + decoder, basada en parakeet-tdt-0.6b-v3 y parakeet-ultra |
| Parametros totales | 0,63 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de audio de hasta 30 s (10, 20 y 30 s; el encoder AOT cubre 5, 7,5, 10, 15, 20, 25 y 30 s) |
| Tipos de cuantizacion | int8 (pesos, receta dynamic_wi8_afp32 en 242 capas lineales y 2 convoluciones CONV_2D), float16 (pesos redondeados desde float32), float32 para tablas de posición relativa y convoluciones depthwise en la variante int8 |
| Idiomas soportados | 25 idiomas europeos: en, bg, hr, cs, da, nl, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | cc-by-4.0 |
| Formato de pesos | LiteRT `.tflite` (encoder, decoder y front-end mel) |
| Tamano del repositorio | 7,0 GB |
| Libreria | litert |
| Modelo base | FluidVoice-Labs/fluid-speech-pro |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TDT (Token-and-Duration Transducer) heredada de NVIDIA parakeet-tdt-0.6b-v3 y Moondream parakeet-ultra: un encoder que procesa ventanas de audio de hasta 30 s (con variantes de 10, 20 y 30 s) y un decoder que genera texto con puntuación y capitalización. La conversión a LiteRT procede de los pesos de Transformers del modelo original, omite el pequeño bloque adicional que incluye dicho modelo y emplea decodificación greedy.

Los archivos del repositorio se generan siguiendo el mismo procedimiento que litert-community/parakeet-ultra con los pesos de Fluid Speech Pro. El encoder está disponible en tres variantes de backend: int8 para CPU (con las 27 convoluciones depthwise y las 24 tablas de posición relativa en float32), float16 para GPU y NPU (con los inputs de LayerNorm reescalados para evitar desbordamiento en float16), y una versión compilada ahead-of-time (AOT) para la NPU de Qualcomm SM8850 con siete firmas (`enc5` a `enc30`) que comparten pesos en un único contexto QNN. El front-end mel es independiente y viene en versiones para 5, 7,5, 10, 15, 20, 25 y 30 s de audio a 16 kHz.

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. El modelo original de FluidVoice-Labs se basa en los modelos parakeet mencionados y añade capacidades de puntuación y capitalización en 25 idiomas europeos.

## Capacidades

- Reconocimiento automático del habla (ASR) con puntuación y capitalización en 25 idiomas europeos.
- Transcripción offline en dispositivo, sin conexión a servicios en la nube.
- Ejecución acelerada en CPU, GPU y NPU de Qualcomm (SM8850) mediante archivos específicos por backend.
- Procesamiento por ventanas de audio de hasta 30 s (cortadas en puntos fijos de 30 s, no en pausas).
- Front-end mel incluido en el repositorio para audio de 16 kHz.
- Decodificación greedy.
- No incluye el modo "clean" del modelo original (texto editado sin palabras repetidas ni muletillas).

## Casos de uso

- Transcripción en tiempo real en móviles Android: el encoder compilado AOT para la NPU SM8850 logra 179-180 veces tiempo real, lo que permite subtitular conversaciones o reuniones en vivo con latencia mínima.
- Dictado offline en aplicaciones de notas: con ventanas de hasta 30 s y ejecución en CPU (40 veces tiempo real), el modelo funciona sin conexión y preserva la privacidad al no enviar audio a servidores.
- Atención al cliente con transcripción local: en dispositivos de campo o entornos sin conectividad, el modelo transcribe llamadas o mensajes de voz en 25 idiomas europeos con puntuación y capitalización automáticas.
- Procesamiento por lotes de archivos de audio en el propio dispositivo: el rendimiento de 40 a 180 veces tiempo real permite transcribir horas de grabaciones en minutos directamente desde el teléfono.
- Accesibilidad para personas sordas o con discapacidad auditiva: la transcripción con puntuación y capitalización facilita la lectura de conversaciones en tiempo real en un dispositivo de bolsillo.
- Asistentes de voz embebidos en aplicaciones Android: la integración mediante LiteRT y el runner `ultra_asr_runner_p` permite añadir entrada de voz multilingüe sin servicios externos.
- Investigación y evaluación de ASR en dispositivos: el repositorio incluye métricas de WER verificadas (1,464-1,494 % en LibriSpeech test-clean) que sirven como referencia para comparar backends (CPU, GPU, NPU).

## Benchmarks y rendimiento

| Metrica | Fluid Speech Pro LiteRT | Fluid Speech Pro (original) | Condiciones |
|---|---|---|---|
| WER LibriSpeech test-clean (655 enunciados) | 1,464-1,494 % | 1,479 % | Open ASR Leaderboard, decodificación greedy |
| Velocidad de transcripción (Snapdragon Galaxy S26, NPU) | 117x tiempo real | no disponible | 655 enunciados, 2026-11-30 |
| Velocidad de transcripción (Snapdragon Galaxy S26, GPU) | 74x tiempo real | no disponible | 655 enunciados, 2026-11-30 |
| Velocidad de transcripción (Snapdragon Galaxy S26, CPU) | 40x tiempo real | no disponible | 655 enunciados, 2026-11-30 |
| Velocidad con encoder AOT en NPU | 179-180x tiempo real | no disponible | 655 enunciados, 2026-12-01 |
| Diferencia máxima en WER (LibriSpeech test-clean completo, FLEURS de, fr, ru, CPU) | 0,032 puntos | referencia | Mac CPU |

## Requisitos de hardware

- VRAM/memoria estimada en inferencia: NPU con encoder f16 compilado en dispositivo, pico de 4,8-6,0 GB durante la compilación y 1,63 GB en ejecución de 655 enunciados (Snapdragon Galaxy S26, encoder AOT). GPU en Snapdragon Galaxy S26 con pico de 7,1 GB.
- GPU recomendadas: no se especifican modelos de GPU de escritorio; las pruebas se realizaron en Snapdragon Galaxy S26 (SM8850), ejecutando en CPU, GPU integrada y NPU Qualcomm. En Mac, el modelo se ejecutó en CPU para las pruebas de precisión.
- Consumer GPU: no se han publicado resultados para GPUs de escritorio; la orientación principal es Android (teléfonos con Snapdragon).
- Opciones de despliegue: LiteRT `.tflite` en Android, con el runner `ultra_asr_runner_p` (compilado con `build_android.sh`) y `fluid_asr_runner_p8` (compilado con `build_android_p8.sh`, para el encoder AOT). Se envían archivos por `adb shell`.
- Latencia y throughput: 117x, 74x y 40x tiempo real en NPU, GPU y CPU respectivamente (Snapdragon Galaxy S26), y 179-180x con el encoder AOT en NPU. Carga del encoder AOT en 0,84-1,00 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Velocidad (movil) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fluid Speech Pro (LiteRT) | 0,63 B | hasta 30 s | 117x NPU / 74x GPU / 40x CPU (Galaxy S26) | cc-by-4.0 | Hugging Face litert-community |
| Fluid Voice/fluid-speech-pro (original) | 0,63 B | no disponible | no disponible en movil | no disponible | Hugging Face FluidVoice-Labs |
| NVIDIA parakeet-tdt-0.6b-v3 | 0,6 B | no disponible | no disponible | no disponible | Hugging Face nvidia |
| Moondream parakeet-ultra | no disponible | no disponible | no disponible | no disponible | Hugging Face moondream |

La ventaja diferencial de la versión LiteRT frente al modelo original es el despliegue en dispositivo Android con aceleración NPU; frente a parakeet-tdt-0.6b-v3, añade 25 idiomas europeos con puntuación y capitalización y una implementación TFLite lista para producción.

## Limitaciones y advertencias

- No incluye el modo "clean" del modelo original (texto editado sin palabras repetidas ni muletillas), por lo que la salida puede contener repeticiones y muletillas del hablante.
- El audio se corta en puntos fijos de 30 s, no en pausas naturales, lo que puede fragmentar palabras en los cortes.
- La conversión omite el bloque adicional del modelo original y decodifica de forma greedy; esto puede implicar alguna pérdida de precisión frente a la decodificación completa.
- Las pruebas de NPU se realizaron únicamente en un Snapdragon Galaxy S26 (SM8850) con las librerías QNN de QAIRT 2.50.0.260828; la compatibilidad con otros modelos de teléfono no está verificada.
- El encoder AOT está compilado específicamente para el SM8850; no es portable a otras NPUs.
- La compilación en dispositivo del encoder f16 en NPU requiere 58-155 s por encoder y un pico de 4,8-6,0 GB de memoria.
- Riesgo de sesgos y alucinaciones: no se han publicado análisis específicos en la documentación proporcionada.
- La licencia cc-by-4.0 permite uso comercial con atribución; verificar los términos del modelo base (FluidVoice-Labs/fluid-speech-pro) y de los modelos derivados (parakeet-tdt-0.6b-v3, parakeet-ultra) antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/fluid-speech-pro
- Modelo base: https://huggingface.co/FluidVoice-Labs/fluid-speech-pro
- NVIDIA parakeet-tdt-0.6b-v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Moondream parakeet-ultra: https://huggingface.co/moondream/parakeet-ultra
- Conversión de referencia (parakeet-ultra LiteRT): https://huggingface.co/litert-community/parakeet-ultra
