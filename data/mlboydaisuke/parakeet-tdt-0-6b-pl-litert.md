# mlboydaisuke/parakeet-tdt-0.6b-pl-LiteRT

## Resumen

parakeet-tdt-0.6b-pl-LiteRT es una conversión al formato LiteRT-LM del modelo de reconocimiento automático del habla shefowl/parakeet-tdt-0.6b-pl, especializado en transcripción de audio en polaco. Lo publica el usuario mlboydaisuke y su propósito es permitir la inferencia en dispositivos móviles y entornos con recursos limitados mediante un único fichero int8 de aproximadamente 614 MB que se ejecuta en CPU.

El modelo original es un fine-tune de FluidVoice-Labs/fluid-speech-pro, que a su vez se construye sobre NVIDIA Parakeet TDT 0.6B v3 y Moondream Parakeet Ultra. La arquitectura subyacente es la de Parakeet TDT (token-and-duration transducer), diseñada específicamente para ASR y no para generación de texto libre. El resultado es un modelo de 0,6 mil millones de parámetros orientado a transcripción de voz con marcas temporales implícitas.

La relevancia de esta ficha radica en que documenta una ruta de despliegue edge para ASR en polaco: cuantización int8, empaquetado LiteRT-LM y ejecución verificada en la CPU de un Pixel 8a. Es un caso práctico de cómo llevar un modelo de voz a producción móvil, con la contrapartida de una pérdida medible de precisión respecto al original en punto flotante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (token-and-duration transducer) para ASR |
| Parametros totales | 0,6 mil millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (receta `int8` de hf-to-litertlm) |
| Idiomas soportados | polaco (pl); el modelo base evalua tambien ingles |
| Licencia | CC BY 4.0 |
| Formato de pesos | `.litertlm` (un unico fichero de 613.917.456 bytes) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Parakeet TDT, un transductor que combina la predicción de tokens con la predicción de duración, lo que permite emitir varios tokens por fotograma de audio y acelerar la decodificación. Esta variante procede de NVIDIA Parakeet TDT 0.6B v3 y Moondream Parakeet Ultra, y ha sido adaptada al polaco mediante un fine-tune intermedio (FluidVoice-Labs/fluid-speech-pro) y posteriormente por shefowl.

Los detalles de entrenamiento del modelo original (número de horas de audio, composición del corpus, uso de RLHF o DPO) no están disponibles en la información proporcionada. La conversión a LiteRT-LM se realizó con la herramienta hf-to-litertlm a partir de la revisión `7c18d10a360b` del modelo base, aplicando la receta int8 con la cadena de conversión `lt0.9.4-b0.18.0-t2.13.0`. La innovación destacable es el empaquetado en un solo fichero `.litertlm` ejecutable en CPU móvil mediante LiteRT-LM v0.19.0.

## Capacidades

- Reconocimiento automático del habla en polaco a partir de audio de 16 kHz mono en formato WAV.
- Transcripción con decodificación SentencePiece, tal como especifica la model card del modelo original.
- Ejecución en CPU de dispositivos Android (verificado en Pixel 8a con LiteRT-LM v0.19.0).
- Procesamiento de audio en inglés con calidad razonable, aunque el idioma objetivo es el polaco.
- No soporta tool calling ni function calling: es un modelo ASR, no un modelo de lenguaje conversacional.
- No dispone de modo de razonamiento extendido ni capacidades de agente multi-paso.
- No soporta visión, audio generativo ni otras modalidades distintas de la transcripción.

## Casos de uso

- Transcripción de notas de voz en aplicaciones Android: el fichero int8 se ejecuta en la CPU del Pixel 8a, lo que permite transcribir audio localmente sin enviar datos a la nube y preservar la privacidad del usuario.
- Subtitulado offline de contenido en polaco: integrado en un pipeline que alimente WAV de 16 kHz, el modelo genera transcripciones que pueden sincronizarse con vídeo sin depender de servicios externos.
- Asistentes de voz embebidos: al ser un modelo de 0,6 B en int8, cabe en dispositivos con memoria limitada y puede alimentar comandos de voz en aplicaciones de productividad.
- Archivado y búsqueda de reuniones: transcripción por lotes de grabaciones en polaco para indexación y búsqueda textual, usando el runner de LiteRT-LM en servidores Linux con CPU.
- Accesibilidad para personas con discapacidad auditiva: generación de texto en tiempo casi real a partir del micrófono del dispositivo, con la ventaja de que no requiere conectividad.
- Investigación en ASR de bajo consumo: base para experimentos de cuantización y despliegue edge, comparando la precisión int8 frente al modelo original en float32.

## Benchmarks y rendimiento

Los datos de precisión publicados en la model card comparan este fichero int8 con el modelo original de shefowl. La tasa de error de palabras (WER) es menor cuanto mejor:

| Conjunto de prueba | Este fichero (int8) | Modelo original (shefowl, float32) |
|---|---|---|
| Primeros 50 clips de FLEURS Polish (pl_pl) validation, 894 palabras de referencia | 8,05 % | 6,04 % |
| 73 clips de LibriSpeech dev-clean (ingles), 1.150 palabras de referencia | 4,26 % | 3,39 % |

Ambas filas se ejecutaron en CPU Linux. En la fila polaca, este fichero se ejecutó con MediaPipe AudioTranscriber y el original en Transformers en float32, decodificado con SentencePiece. En la CPU del Pixel 8a, los tres clips en ingles probados dieron la misma transcripción que este fichero produjo en Linux.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo CPU; el fichero ocupa 613.917.456 bytes (unos 0,6 GB) y debe caber en memoria RAM del dispositivo.
- GPU recomendadas: no hay GPU recomendada; en la prueba con `--backend=gpu` en Pixel 8a el runner terminó sin error pero devolvió una transcripción vacía, por lo que se recomienda usar CPU.
- Cabe en dispositivos móviles de gama media: verificado en la CPU de un Pixel 8a con LiteRT-LM v0.19.0.
- Opciones de despliegue: LiteRT-LM v0.19.0 compilando `omni_runner` para arm64 Android, con `libwebgpu_dawn.so` junto al binario; también se ha ejecutado en CPU Linux con MediaPipe AudioTranscriber.
- Latencia y throughput: no disponibles; la model card indica que la velocidad sigue en ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER polaco (FLEURS, muestra) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| parakeet-tdt-0.6b-pl-LiteRT (este) | 0,6 B | no disponible | 8,05 % (int8) | CC BY 4.0 | Hugging Face, formato `.litertlm` |
| shefowl/parakeet-tdt-0.6b-pl (original) | 0,6 B | no disponible | 6,04 % (float32) | CC BY 4.0 | Hugging Face, Transformers |
| FluidVoice-Labs/fluid-speech-pro | no disponible | no disponible | no disponible | CC BY 4.0 | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6 B | no disponible | no disponible | CC BY 4.0 | Hugging Face |

La comparativa se limita a la familia Parakeet porque no se dispone de datos de benchmarks de otros modelos ASR en polaco en la información proporcionada.

## Limitaciones y advertencias

- La cuantización int8 degrada la precisión: el WER en polaco sube del 6,04 % al 8,05 % y en inglés del 3,39 % al 4,26 % respecto al original en float32.
- El backend GPU no es fiable: en la prueba con `--backend=gpu` en Pixel 8a el runner devolvió una transcripción vacía sin error explícito; usar CPU.
- El modelo está orientado al polaco; su uso en otros idiomas, aunque posible, no está validado más allá de las pruebas en inglés.
- Es un modelo ASR, no un modelo de lenguaje: no genera texto libre, no razona y no soporta agentes ni tool calling.
- Riesgo de alucinación en audio con ruido, acentos no estándar o solapamiento de voces, inherente a los sistemas ASR.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero exige mantener los avisos de copyright de NVIDIA, Moondream, FluidVoice y shefowl.
- El rendimiento en velocidad aún está en ajuste según la model card, por lo que no hay cifras de latencia consolidadas para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/parakeet-tdt-0.6b-pl-LiteRT
- Modelo base: https://huggingface.co/shefowl/parakeet-tdt-0.6b-pl
- Modelo intermedio: https://huggingface.co/FluidVoice-Labs/fluid-speech-pro
- Modelo NVIDIA original: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Modelo Moondream: https://huggingface.co/moondream/parakeet-ultra
- Herramienta de conversión: https://github.com/john-rocky/hf-to-litertlm
- LiteRT-LM v0.19.0: https://github.com/google-ai-edge/LiteRT-LM/tree/v0.19.0
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
