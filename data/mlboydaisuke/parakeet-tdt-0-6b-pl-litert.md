# mlboydaisuke/parakeet-tdt-0.6b-pl-LiteRT

## Resumen

`parakeet-tdt-0.6b-pl-LiteRT` es una versión cuantizada a int8 y empaquetada en formato `.litertlm` del modelo de reconocimiento automático del habla `shefowl/parakeet-tdt-0.6b-pl`, un fine-tune para polaco de la familia NVIDIA Parakeet TDT de 0,6 mil millones de parámetros. Lo publica el usuario de Hugging Face `mlboydaisuke` con el objetivo de ejecutar transcripción de voz en polaco directamente en dispositivos móviles Android mediante LiteRT-LM, la librería de inferencia on-device de Google.

El problema que resuelve es llevar un modelo ASR de calidad razonable (6,79 % de WER en el test completo de FLEURS polaco, frente al 6,15 % del original en float32) a un formato ejecutable en CPU de teléfono sin depender de la nube. El repositorio ocupa 1,2 GB e incluye dos ficheros `.litertlm` de unos 615 MB cada uno, uno con ventana de 8 segundos (`_int8_8s`, recomendado) y otro anterior con ventana de 5 segundos.

Es relevante porque demuestra un flujo reproducible de conversión `hf-to-litertlm` para modelos ASR basados en arquitectura TDT (Token-and-Duration Transducer), con verificación empírica en un Pixel 8a y medidas de WER publicadas por el autor de la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Token-and-Duration Transducer (TDT), derivada de NVIDIA Parakeet TDT 0.6B v3 y Moondream Parakeet Ultra |
| Parametros totales | 0,6B (aproximadamente 600 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de audio de 8 s en el fichero `_int8_8s`; 5 s en el fichero `_int8` anterior |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | polaco (pl); el modelo base es multilingue pero esta ficha solo declara `pl` |
| Licencia | CC BY 4.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint `shefowl/parakeet-tdt-0.6b-pl` (revisión `7c18d10a360b`), que a su vez es un fine-tune de `FluidVoice-Labs/fluid-speech-pro`, construido sobre NVIDIA Parakeet TDT 0.6B v3 y Moondream Parakeet Ultra. La arquitectura TDT (Token-and-Duration Transducer) predice simultáneamente tokens de texto y duraciones, lo que permite decodificación no autorregresiva eficiente en ASR. No se dispone de detalles sobre el dataset de fine-tune al polaco, número de horas de audio, ni si hubo etapas de RLHF o DPO; esa información no está en la model card.

La innovación relevante de esta publicación es la cadena de conversión: se ha usado `hf-to-litertlm` con la receta `int8` y dos configuraciones de ventana de audio. La versión `_int8_8s` emplea la gestión de ventana de 8 s y padding del commit `5276047` con toolchain `lt0.11.1-b0.20.1-t2.13.0`; la versión `_int8` anterior usaba ventana de 5 s y toolchain `lt0.9.4-b0.18.0-t2.13.0`. El autor reporta que la versión de 8 s reduce el WER en FLEURS polaco de 8,40 % a 6,79 %, acercándose al 6,15 % del modelo original en float32 ejecutado con Transformers.

## Capacidades

- Reconocimiento automático del habla (ASR) en polaco, con salida de texto plano.
- Transcripción de audio de 16 kHz mono WAV, según el ejemplo de uso con `omni_runner`.
- Procesamiento por ventanas: 8 s en la versión recomendada, 5 s en la anterior.
- Ejecución en CPU de dispositivos Android (probado en Pixel 8a con LiteRT-LM v0.19.0) y en CPU Linux mediante MediaPipe AudioTranscriber.
- Capacidad de transcripción en inglés verificada de forma parcial (73 clips de LibriSpeech dev-clean con WER del 3,48 %), aunque el modelo está orientado a polaco.
- No soporta tool calling, agentes, visión, audio generativo ni modo de razonamiento; es exclusivamente un modelo ASR.
- No se declara soporte multilingüe en esta ficha: el campo `language` solo incluye `pl`.

## Casos de uso

- **Transcripción offline en apps Android**: integración de `parakeet-tdt-0.6b-pl_int8_8s.litertlm` con LiteRT-LM y `omni_runner` en el dispositivo, sin enviar audio a servidores, usando la CPU del teléfono.
- **Dictado por voz en polaco**: captura de voz del usuario en fragmentos de hasta 8 s y transcripción local para campos de formulario o notas, con latencia controlada al no requerir red.
- **Subtitulado de grabaciones cortas**: procesado por ventanas de audio de 8 s en pipelines de escritorio Linux con MediaPipe AudioTranscriber para generar transcripciones de entrevistas o notas de voz.
- **Procesamiento por lotes de audio en servidor**: uso en CPU Linux para transcribir corpus en polaco donde no se justifica el coste de GPU, aceptando el WER del 6,79 % en FLEURS.
- **Prototipado de asistentes de voz locales**: base ASR para sistemas de comandos por voz en polaco que deban funcionar sin conectividad.
- **Evaluación comparativa de cuantización**: referencia reproducible para medir el impacto de int8 y de la ventana de audio frente al modelo original en float32.

## Benchmarks y rendimiento

El autor publica métricas de Word Error Rate (WER, menor es mejor; no se cuentan mayúsculas ni puntuación):

| Conjunto de prueba | `_int8_8s` | `_int8` anterior | Modelo original (shefowl) |
|---|---|---|---|
| FLEURS Polish (pl_pl) test completo, 758 grabaciones, 14.388 palabras | 6,79 % | 8,40 % | 6,15 % |
| Primeros 50 clips de FLEURS Polish (pl_pl) validation, 894 palabras | no ejecutado | 8,05 % | 6,04 % |
| 73 clips de LibriSpeech dev-clean (inglés), 1.150 palabras | 3,48 % | 4,00 % | 3,39 % |

Todas las filas se ejecutaron en CPU Linux con MediaPipe AudioTranscriber; en las filas de polaco el modelo original se ejecutó en Transformers en float32 con decodificación SentencePiece. En tres clips de inglés en un Pixel 8a, la transcripción con los ficheros `.litertlm` en CPU fue idéntica a la obtenida en Linux.

## Requisitos de hardware

- **VRAM / memoria**: los ficheros `.litertlm` pesan 615.506.288 bytes (`_int8_8s`) y 613.917.456 bytes (`_int8`); al ser inferencia en CPU, el requisito es memoria RAM del dispositivo, no VRAM.
- **GPU recomendadas**: no se documenta uso de GPU. El autor probó `--backend=gpu` en un Pixel 8a con el fichero anterior y el runner terminó sin error pero con transcripción vacía; recomienda CPU.
- **Consumer GPU**: no aplica ni está validado; la ruta soportada es CPU de Android y CPU de Linux.
- **Dispositivos verificados**: Pixel 8a (CPU, LiteRT-LM v0.19.0) y Linux CPU (MediaPipe AudioTranscriber).
- **Opciones de despliegue**: LiteRT-LM v0.19.0 con `omni_runner` compilado para arm64 Android (requiere `libwebgpu_dawn.so`); MediaPipe AudioTranscriber en Linux. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles; la model card indica que la velocidad sigue en optimización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | WER polaco (FLEURS test) | Licencia | Disponible como |
|---|---|---|---|---|---|
| `parakeet-tdt-0.6b-pl-LiteRT` (`_int8_8s`) | 0,6B | 8 s | 6,79 % | CC BY 4.0 | `.litertlm` int8 |
| `shefowl/parakeet-tdt-0.6b-pl` (original float32) | 0,6B | no disponible | 6,15 % | CC BY 4.0 | Hugging Face Transformers |
| `nvidia/parakeet-tdt-0.6b-v3` (base) | 0,6B | no disponible | no disponible | CC BY 4.0 | Hugging Face |
| `FluidVoice-Labs/fluid-speech-pro` (base del fine-tune) | no disponible | no disponible | no disponible | CC BY 4.0 | Hugging Face |

Los únicos datos comparables publicados son los del propio modelo original frente a las dos conversiones int8; no se han incorporado cifras de terceros.

## Limitaciones y advertencias

- El modelo está orientado a polaco; el soporte de otros idiomas no está garantizado aunque se hayan medido resultados en inglés.
- Riesgo de alucinación textual inherente a modelos ASR, especialmente en audio ruidoso o con vocabulario técnico fuera del dominio de entrenamiento.
- La ventana de audio es de 8 s: audios más largos deben segmentarse y gestionarse con padding, con posible degradación en los bordes.
- La cuantización int8 introduce una pérdida medible: 6,79 % frente a 6,15 % de WER en FLEURS polaco test.
- El backend GPU en LiteRT-LM no funciona correctamente en el dispositivo probado (devuelve transcripción vacía); usar CPU.
- La licencia CC BY 4.0 permite uso comercial pero exige atribución; la cadena de modelos base (shefowl, FluidVoice, NVIDIA, Moondream) también es CC BY 4.0 y debe atribuirse.
- No se documentan datos de entrenamiento ni sesgos del fine-tune polaco; no hay información sobre sesgos dialectales o de género en la transcripción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/parakeet-tdt-0.6b-pl-LiteRT
- Modelo base polaco: https://huggingface.co/shefowl/parakeet-tdt-0.6b-pl
- Modelo base intermedio: https://huggingface.co/FluidVoice-Labs/fluid-speech-pro
- Modelo original NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Modelo Moondream: https://huggingface.co/moondream/parakeet-ultra
- LiteRT-LM v0.19.0: https://github.com/google-ai-edge/LiteRT-LM/tree/v0.19.0
- Herramienta de conversión hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Commit de conversión: https://github.com/john-rocky/hf-to-litertlm/commit/5276047c9d6db6252436f77f9801a3106a4aa7c8
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Fichero LICENSE en el repo: https://huggingface.co/mlboydaisuke/parakeet-tdt-0.6b-pl-LiteRT/blob/main/LICENSE
