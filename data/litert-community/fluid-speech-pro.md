# litert-community/fluid-speech-pro

## Resumen

Fluid Speech Pro es un modelo de reconocimiento automatico del habla (ASR) de 0,63 mil millones de parametros desarrollado por FluidVoice-Labs, construido sobre la arquitectura Parakeet TDT de NVIDIA y derivado del trabajo de Moondream (parakeet-ultra). Transcribe voz a texto con puntuacion y mayusculas en 25 idiomas, la mayoria europeos. Esta ficha cubre la version empaquetada en LiteRT (`litert-community/fluid-speech-pro`), que convierte los pesos del modelo en archivos `.tflite` optimizados para el CPU, la GPU y la NPU Qualcomm de telefonos Android.

La relevancia de este empaquetado radica en su rendimiento en dispositivo: en un Snapdragon Galaxy S26 transcribe 117 veces mas rapido que el tiempo real en la NPU, 74 veces en la GPU y 40 veces en el CPU, con una tasa de error de palabras (WER) de entre 1,464 % y 1,494 % sobre 655 enunciados de LibriSpeech test-clean, frente al 1,479 % del modelo original del autor. Incluye ademas un encoder compilado ahead-of-time para la NPU del SM8850, que reduce el tiempo de arranque a 0,84-1,00 s.

El repositorio ocupa 7,0 GB y se publica bajo licencia CC-BY-4.0, lo que permite uso comercial con atribucion. Es una opcion especificamente orientada a ASR local en moviles, con ventana de audio de hasta 30 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer), encoder-decoder con prediccion de duracion de tokens |
| Parametros totales | 0,63 mil millones (630 M) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica en sentido textual; ventana de audio de hasta 30 s por segmento |
| Tipos de cuantizacion | int8 (pesos int8 con una escala por canal de salida en capas lineales y convoluciones; convoluciones depthwise y tablas de posicion relativa en float32); float16 para GPU/NPU; float32 para tablas de posicion relativa |
| Idiomas soportados | 25: en, bg, hr, cs, da, nl, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | TFLite (`.tflite`), con front ends mel separados |
| Tamano del repositorio | 7,0 GB |
| Modelo base | FluidVoice-Labs/fluid-speech-pro |
| Libreria | litert |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Parakeet TDT de NVIDIA (parakeet-tdt-0.6b-v3) y se deriva tambien de Moondream parakeet-ultra. Se trata de un modelo de transcripcion end-to-end con prediccion de duracion de tokens, que decodifica emitiendo varios tokens por paso, lo que reduce el numero de iteraciones del decodificador y acelera la inferencia. Los archivos de este repositorio se generan a partir de los pesos en formato Transformers del modelo base, que decodifica de forma greedy y omite un pequeno bloque extra del checkpoint original.

Los archivos se distribuyen por backend: encoders int8 para CPU (616-665 MB segun la ventana de 10, 20 o 30 s), encoders float16 para GPU y NPU (1,19-1,24 GB), y un encoder float16 compilado ahead-of-time para la NPU del Qualcomm SM8850 con siete ventanas de longitud (5, 7,5, 10, 15, 20, 25 y 30 s) que comparten pesos en un unico contexto QNN. Las capas lineales y convolucionales usan int8 o float16 segun el archivo; las convoluciones depthwise y las tablas de posicion relativa permanecen en float32 para preservar precision. No se dispone en la informacion proporcionada de detalles sobre volumen de tokens de entrenamiento, composicion del dataset ni etapas de RLHF o DPO del modelo base.

## Capacidades

- Transcripcion automatica de voz a texto con puntuacion y mayusculas en 25 idiomas europeos.
- Decodificacion con prediccion de duracion de tokens (TDT), que reduce pasos de decodificacion.
- Segmentacion del audio en ventanas fijas de hasta 30 s, con encoders especializados por longitud de ventana (5, 7,5, 10, 15, 20, 25 y 30 s).
- Ejecucion en CPU, GPU y NPU Qualcomm de telefonos Android mediante LiteRT.
- Front ends log-mel a 16 kHz incluidos en el repositorio.
- No dispone de modo de texto limpio (eliminacion de palabras repetidas y de relleno) en estos archivos; esa funcion existe en el modelo del autor pero no se incluye aqui.
- No hay soporte documentado de tool calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Dictado en aplicaciones moviles: integracion del encoder float16 en una app Android para transcribir notas de voz en tiempo real a 74x-117x tiempo real en GPU/NPU, con puntuacion y mayusculas automaticas.
- Transcripcion de reuniones multilingues en local: procesar grabaciones de hasta 30 s por segmento en cualquiera de los 25 idiomas soportados sin enviar audio a la nube, util para entornos con requisitos de privacidad.
- Subtitulado offline de video: cortar el audio en segmentos de 10-30 s y pasarlos por el encoder int8 en CPU a 20x-40x tiempo real, apto para procesado por lotes en dispositivos sin acelerador.
- Asistentes de voz en el dispositivo: usar la inferencia a 1,464-1,494 % WER como entrada ASR de comandos o busquedas locales en el telefono, con latencias reducidas por el encoder compilado ahead-of-time.
- Aplicaciones de accesibilidad: dictado continuo para personas con dificultades motoras utilizando la NPU de chips Qualcomm compatibles, donde el modelo carga en menos de 1 s.
- Procesado de call centers europeos: transcripcion batch de llamadas en 25 idiomas en servidores con CPU, aprovechando los encoders int8 de 616-665 MB.
- Investigacion en ASR en dispositivo: uso como linea base reproducible de TDT cuantizado sobre LibriSpeech test-clean, con WER publicado para comparar tecnicas de cuantizacion.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| WER en 655 enunciados de LibriSpeech test-clean (todas las ejecuciones en telefono) | 1,464 % - 1,494 % (modelo del autor en float32: 1,479 %) |
| Diferencia frente al modelo del autor en LibriSpeech test-clean completo y FLEURS de, fr, ru (CPU de Mac) | No supera 0,032 puntos peor en ningun conjunto |
| Velocidad en Snapdragon Galaxy S26 (NPU) | 117x tiempo real |
| Velocidad en Snapdragon Galaxy S26 (GPU) | 74x tiempo real |
| Velocidad en Snapdragon Galaxy S26 (CPU) | 40x tiempo real |
| Velocidad en Snapdragon Galaxy S26 con encoder AOT en NPU | 179-180x tiempo real |
| Velocidad en Pixel 11 Pro (GPU / CPU) | 23x / 20x tiempo real |
| Velocidad en Pixel 8a (CPU) | 12x tiempo real |
| Tiempo de compilacion del encoder en NPU (primera ejecucion, f16) | 58-155 s por encoder, pico de 4,8-6,0 GB de memoria |
| Carga del encoder AOT para NPU SM8850 | 0,84-1,00 s |
| Pico de memoria del encoder AOT en ejecucion | 1,63 GB |
| Pico de memoria de las ejecuciones en GPU | 7,1-7,6 GB |

## Requisitos de hardware

- CPU: encoders int8 de 616-665 MB; adecuados para servidores y telefonos modernos. Velocidades de referencia: 40x tiempo real en Snapdragon Galaxy S26, 20x en Pixel 11 Pro, 12x en Pixel 8a.
- GPU: encoders float16 de 1,19-1,24 GB; pico de memoria documentado de 7,1-7,6 GB en ejecucion. Velocidad de 74x en Galaxy S26 y 23x en Pixel 11 Pro.
- NPU: encoders float16 de 1,19-1,24 GB, con opcion compilada ahead-of-time para Qualcomm SM8850 (1,40 GB, siete ventanas de 5 a 30 s). Velocidad de 117x-180x tiempo real en Galaxy S26.
- Dispositivos probados: Snapdragon Galaxy S26 (NPU y GPU con QAIRT 2.50.0.260828), Pixel 11 Pro, Pixel 8a y CPU de Mac. No hay datos publicados para GPUs de escritorio dedicadas como A100, H100 o RTX 4090.
- Despliegue: runner de linea de comandos `ultra_asr_runner_p` (compilado con `build_android.sh`) para backends CPU/GPU/NPU, y `fluid_asr_runner_p8` (compilado con `build_android_p8.sh` tras el primero) para el encoder AOT. Se despliega en Android via `adb shell`. No hay informacion de soporte para vLLM, llama.cpp, Ollama o TGI, dado que es un modelo ASR empaquetado en TFLite.

## Comparativa con modelos similares

| Modelo | Parametros | Ventana de audio | WER LibriSpeech test-clean | Licencia | Plataforma |
|---|---|---|---|---|---|
| litert-community/fluid-speech-pro (este) | 0,63 B | Hasta 30 s | 1,464-1,494 % (655 enunciados) | CC-BY-4.0 | Android (CPU/GPU/NPU), LiteRT |
| FluidVoice-Labs/fluid-speech-pro | 0,63 B | No disponible en esta informacion | 1,479 % (mismos 655 enunciados) | No disponible en esta informacion | Transformers/PyTorch |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6 B | No disponible en esta informacion | No disponible en esta informacion | No disponible en esta informacion | NVIDIA/NeMo |
| litert-community/parakeet-ultra | No disponible en esta informacion | No disponible en esta informacion | No disponible en esta informacion | No disponible en esta informacion | LiteRT/Android |

## Limitaciones y advertencias

- El audio se corta en puntos fijos de 30 s, no en pausas naturales, lo que puede partir palabras o frases al cruzar el limite de ventana.
- El modo limpio del modelo del autor (texto sin palabras repetidas ni de relleno) no esta incluido en estos archivos.
- Los pesos derivan de la version Transformers del modelo base y decodifican de forma greedy, lo que puede diferir del checkpoint NeMo original del autor.
- El encoder AOT para NPU solo se ha ejecutado en un Snapdragon Galaxy S26 (SM8850) y depende de las librerias QNN de QAIRT 2.50.0.260828; no se garantiza en otros chips Qualcomm.
- La primera ejecucion del encoder f16 en NPU exige compilarlo en el dispositivo (58-155 s) y alcanza picos de 4,8-6,0 GB de memoria, lo que puede provocar problemas en telefonos con poca RAM.
- Las ejecuciones en GPU alcanzan picos de 7,1-7,6 GB de memoria, un valor alto para moviles.
- El empaquetado para LiteRT limita el despliegue a Android en el estado documentado; no hay instrucciones para servidores Linux.
- El repositorio ocupa 7,0 GB e incluye archivos por backend; es necesario descargar solo los correspondientes al dispositivo objetivo.
- La licencia CC-BY-4.0 exige atribucion en usos comerciales.
- No se dispone de datos publicados sobre sesgos linguisticos, tasas de alucinacion en transcripcion ni rendimiento fuera de los idiomas y conjuntos probados.

## Enlaces

- Repositorio Hugging Face de este empaquetado: https://huggingface.co/litert-community/fluid-speech-pro
- Modelo base FluidVoice-Labs/fluid-speech-pro: https://huggingface.co/FluidVoice-Labs/fluid-speech-pro
- Parakeet TDT 0.6B v3 de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Parakeet-ultra de Moondream: https://huggingface.co/moondream/parakeet-ultra
- Empaquetado LiteRT de parakeet-ultra: https://huggingface.co/litert-community/parakeet-ultra
