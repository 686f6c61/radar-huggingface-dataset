# ghostwriter-app/moonshine-base-gguf

## Resumen

Moonshine base es un modelo de reconocimiento automatico del habla (ASR) de tipo encoder-decoder desarrollado por Useful Sensors, disenado especificamente para transcripcion de ingles con un coste computacional muy inferior al de Whisper. Esta ficha describe la conversion a formato GGUF publicada por ghostwriter-app para su uso con la libreria transcribe.cpp, una implementacion en C++ optimizada para inferencia local en CPU y GPU. El modelo base fue presentado en el paper "Moonshine: Speech Recognition for Live Transcription and Voice Commands" (arXiv:2410.15608) en octubre de 2024.

La innovacion principal de Moonshine frente a Whisper radica en su preprocesamiento: consume directamente PCM a 16 kHz mediante un stem de tres capas Conv1d, sin STFT ni calculo de mel-espectrogramas. Ademas, su ventana de entrada es variable y proporcional a la duracion real del audio, en lugar de los 30 segundos fijos de Whisper, lo que reduce drasticamente el coste en audios cortos. La variante base aqui descrita cuenta con 8 capas de encoder y 8 de decoder, hidden size 416 y RoPE parcial (0.62), con 61,5 millones de parametros totales.

Esta conversion GGUF es relevante porque permite ejecutar el modelo en entornos sin Python ni PyTorch, con binarios de 77 MB en cuantizacion Q8_0 y un WER de 3,26 % en LibriSpeech test-clean. Es una opcion especialmente atractiva para transcripcion en dispositivos de borde, aplicaciones de escritorio y pipelines de bajo consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer con stem Conv1d (sin STFT/mel) |
| Parametros totales | 61.513.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio variable (proporcional a la duracion); max_length de decodificacion 194 tokens |
| Tipos de cuantizacion | F32, F16, Q8_0 |
| Idiomas soportados | Ingles unicamente |
| Licencia | MIT |
| Formato de pesos | GGUF (conversion desde safetensors del modelo base) |

## Arquitectura y entrenamiento

Moonshine base es un transformer encoder-decoder simetrico de 8 capas en cada bloque, con hidden size 416 y atencion con RoPE parcial (factor 0.62). La entrada de audio se procesa mediante un stem de tres capas Conv1d que opera directamente sobre PCM crudo a 16 kHz, eliminando el coste del calculo de mel-espectrogramas y permitiendo que la longitud de la secuencia de entrada escale con la duracion real del audio. El decoder genera unicamente el texto de la transcripcion, sin tokens especiales de idioma, timestamps ni tareas auxiliares.

Los detalles completos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada; se remite al paper arXiv:2410.15608 para la descripcion exhaustiva. La model card indica que el modelo es unicamente en ingles y que no soporta traduccion, deteccion de idioma ni timestamps. La conversion GGUF fue validada contra la referencia de transformers en el commit 07a8a84 de transcribe.cpp, con un WER de 3,28 % en F32 que coincide con el 3,27 % reportado upstream dentro del margen de redondeo.

## Capacidades

- Transcripcion de voz a texto en ingles a partir de audio PCM mono a 16 kHz.
- Procesamiento de audio de duracion variable sin relleno a 30 segundos (ventana proporcional a la duracion real).
- Inferencia en CPU y GPU (Metal, Vulkan) mediante transcribe.cpp.
- Decodificacion greedy con num_beams=1 y max_length=194 por defecto.
- No soporta streaming (indicador `streaming: false` en la configuracion de transcribe.cpp).
- No soporta traduccion (`translate: false`).
- No soporta deteccion de idioma (`lang_detect: false`).
- No genera timestamps (`timestamps: none`).
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo puramente ASR).

## Casos de uso

- Transcripcion local en aplicaciones de escritorio: el binario Q8_0 de 77 MB puede integrarse en una app nativa sin dependencias de Python, transcribiendo notas de voz o reuniones en el propio equipo del usuario.
- Subtitulado offline de contenido en ingles: dado que no genera timestamps, se usaria para generar el texto completo y segmentarlo posteriormente con herramientas externas de alineamiento forzado.
- Dictado por voz en herramientas de productividad: con un RTF de 80,5 en CPU (M4 Max) o 85,55 con Metal, la transcripcion es mas rapida que tiempo real, adecuada para dictado interactivo.
- Procesamiento por lotes de archivos de audio: el bajo coste por utterance (ventana proporcional a la duracion) lo hace adecuado para transcribir grandes volumenes de audios cortos en servidores sin GPU.
- Comandos de voz en dispositivos de borde: el reducido tamano del modelo (61,5 M de parametros, 77 MB en Q8_0) permite ejecutarlo en hardware embebido con CPU modesta.
- Pipelines de analisis de llamadas o entrevistas en ingles: transcripcion previa a etapas de NLP (resumen, extraccion de entidades) en entornos donde no se quiere enviar audio a la nube.
- Prototipado e investigacion en ASR: al ser MIT y estar disponible en GGUF, sirve como baseline reproducible para experimentos de cuantizacion o comparativas con Whisper.

## Benchmarks y rendimiento

| Metrica | F32 | F16 | Q8_0 | Referencia upstream |
|---|---:|---:|---:|---:|
| WER LibriSpeech test-clean (%) | 3,28 | 3,28 | 3,26 | 3,27 |
| WER FLEURS EN (%) | no disponible | no disponible | 12,25 | no disponible |
| RTF CPU (M4 Max) | no disponible | no disponible | 80,5 | no disponible |
| RTF Metal (M4 Max) | no disponible | no disponible | 85,55 | no disponible |
| RTF CPU (Ryzen 4750U) | no disponible | no disponible | 23,49 | no disponible |
| RTF Vulkan (Ryzen 4750U) | no disponible | no disponible | 35,59 | no disponible |

El WER en LibriSpeech test-clean se midio sobre las 2.620 utterances del split completo, con batch size 1 y sin timestamps. La diferencia entre Q8_0 (3,26 %) y F32 (3,28 %) esta dentro del intervalo de confianza bootstrap del 95 % y se considera ruido, no una mejora real. No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros), ya que el modelo no cubre esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en todas las cuantizaciones (F32 248 MB, F16 132 MB, Q8_0 77 MB de pesos); el consumo real depende del buffer de audio y del runtime.
- GPU recomendadas: cualquier GPU con soporte Metal (Apple Silicon) o Vulkan; no requiere GPU dedicada de datacenter.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU moderna; tambien funciona en CPU pura.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli`), y el modelo base es compatible con transformers (`MoonshineForConditionalGeneration`). No se menciona soporte para vLLM, TGI, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: RTF de 80,5 en CPU (M4 Max), 85,55 con Metal (M4 Max), 23,49 en CPU (Ryzen 4750U) y 35,59 con Vulkan (Ryzen 4750U); valores superiores a 1 indican velocidad superior a tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | WER LibriSpeech test-clean |
|---|---|---:|---|---|---:|
| Moonshine base (este) | 61,5 M | Variable (proporcional) | Ingles | MIT | 3,26-3,28 % |
| Moonshine tiny | no disponible | Variable (proporcional) | Ingles | MIT | no disponible |
| Whisper small | 244 M | 30 s fijos | Multilingue | MIT | no disponible |
| Whisper base | 74 M | 30 s fijos | Multilingue | MIT | no disponible |

Los datos de WER de Whisper y Moonshine tiny no estan disponibles en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia. Moonshine base ofrece un tamano comparable a Whisper base pero con ventana de audio variable y sin preprocesamiento mel, lo que reduce el coste en audios cortos; a cambio, solo soporta ingles y carece de timestamps y traduccion.

## Limitaciones y advertencias

- Solo soporta ingles; no hay traduccion ni deteccion de idioma.
- No genera timestamps, lo que limita su uso directo en subtitulado sincronizado.
- No soporta streaming; la transcripcion es por utterance completa.
- Riesgo de alucinacion en audio con ruido, silencios largos o habla no inglesa, heredado del comportamiento tipico de modelos ASR.
- Sesgos de dominio y acento no documentados en la informacion disponible; el WER en FLEURS EN (12,25 %) es notablemente superior al de LibriSpeech, lo que sugiere degradation en audio menos limpio.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero se recomienda revisar el NOTICE y la model card upstream para atribucion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una conversion reciente y poco validada por la comunidad.
- Requiere audio de entrada en WAV mono a 16 kHz; es necesario convertirlo previamente con ffmpeg u otra herramienta.

## Enlaces

- Repositorio Hugging Face de esta conversion: https://huggingface.co/ghostwriter-app/moonshine-base-gguf
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-base
- Commit upstream referenciado: https://huggingface.co/UsefulSensors/moonshine-base/commit/7a73d8d
- Paper Moonshine: https://arxiv.org/abs/2410.15608
- Paper Model Cards for Model Reporting: https://arxiv.org/abs/1810.03993
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validacion transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/07a8a84
- Pagina del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/moonshine-base.md
- Blog de presentacion: https://petewarden.com/2024/10/21/introducing-moonshine-the-new-state-of-the-art-for-speech-to-text/
- Instalacion upstream: https://github.com/usefulsensors/moonshine/blob/main/README.md
- Podcast: https://notebooklm.google.com/notebook/d787d6c2-7d7b-478c-b7d5-a0be4c74ae19/audio
- Pesos F32: https://huggingface.co/handy-computer/moonshine-base-gguf/resolve/main/moonshine-base-F32.gguf
- Pesos F16: https://huggingface.co/handy-computer/moonshine-base-gguf/resolve/main/moonshine-base-F16.gguf
- Pesos Q8_0: https://huggingface.co/handy-computer/moonshine-base-gguf/resolve/main/moonshine-base-Q8_0.gguf
- Licencia: https://huggingface.co/handy-computer/moonshine-base-gguf/blob/main/LICENSE
- NOTICE: https://huggingface.co/handy-computer/moonshine-base-gguf/blob/main/NOTICE
