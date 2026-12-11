# ghostwriter-app/whisper-tiny.en-gguf

## Resumen

whisper-tiny.en-gguf es una conversión al formato GGUF del modelo de reconocimiento automático del habla openai/whisper-tiny.en, publicada por el usuario ghostwriter-app para su uso con el motor de inferencia transcribe.cpp. No se trata de un modelo nuevo: es una cuantización del checkpoint tiny.en de OpenAI, la variante más pequeña de la familia Whisper y restringida al inglés, con 37,7 millones de parámetros en su forma original en safetensors.

El modelo base es un transformer encoder-decoder entrenado por OpenAI sobre 680.000 horas de audio etiquetado mediante supervisión débil, según el paper "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022). Procesa ventanas de audio de 30 segundos y admite decodificación por trozos para audio de formato largo. La conversión a GGUF tiene como objetivo hacer viable su ejecución en CPU y en GPUs de consumo mediante el runtime transcribe.cpp, con cuantizaciones que van de F32 (153 MB) a Q4_K_M (44 MB).

Su relevancia actual es práctica: ofrece transcripción en inglés con un WER de en torno al 5,7-6,0 % en LibriSpeech test-clean con un coste computacional mínimo, lo que lo sitúa como opción para transcripción en local, sistemas embebidos y prototipado rápido. La licencia Apache-2.0 heredada del modelo original permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq), ventanas de 30 s |
| Parametros totales | 37.776.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s; decodificacion por trozos para audio largo |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | ingles unicamente (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (runtime transcribe.cpp) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper: un transformer encoder-decoder que recibe espectrogramas log-Mel de 80 canales calculados sobre ventanas de 30 segundos a 16 kHz y genera tokens de texto de forma autorregresiva. La variante tiny.en cuenta con 37,7 millones de parámetros y está entrenada exclusivamente con datos en inglés para la tarea de reconocimiento del habla, sin capacidad de traducción. El entrenamiento del modelo original se realizó sobre 680.000 horas de audio etiquetado con supervisión débil, sin fine-tuning posterior por tarea, lo que explica su capacidad de generalización a dominios no vistos.

La conversión a GGUF no modifica los pesos más allá de la cuantización. Según la model card, el port se realizó desde el commit 87c7102 del repositorio upstream (fijado el 2026-04-25) y se validó numéricamente contra la referencia de transformers en el commit 0a26478 de transcribe.cpp (2026-09-13). El runtime soporta timestamps a nivel de segmento, pero no streaming, traducción ni detección de idioma. No se dispone de información sobre etapas de RLHF o DPO en la información proporcionada.

## Capacidades

- Transcripción de voz a texto en inglés (ASR) sobre audio de 16 kHz mono.
- Procesamiento de audio de formato largo mediante decodificación por trozos sobre ventanas de 30 segundos.
- Generación de timestamps a nivel de segmento.
- Ejecución en CPU y GPU (Metal en Apple Silicon, Vulkan en GPUs compatibles) mediante transcribe.cpp.
- Cuantizaciones ligeras que permiten despliegue en entornos con memoria muy limitada (desde 44 MB en Q4_K_M).
- No soporta streaming, traducción de voz ni detección automática de idioma.
- No dispone de tool calling, function calling ni capacidades de agente.
- Sin capacidades multimodales más allá del audio de entrada y texto de salida.

## Casos de uso

- Transcripción local de reuniones y notas de voz: el modelo procesa audio de 16 kHz mono en ventanas de 30 segundos y puede transcribir grabaciones completas mediante decodificación por trozos, sin enviar datos a servicios externos.
- Subtitulado automático en inglés: los timestamps a nivel de segmento permiten generar subtítulos sincronizados para vídeos y pódcasts en pipelines de postproducción.
- Prototipado de aplicaciones de voz: con un peso de 44-46 MB en Q8_0 o Q4_K_M, es adecuado para validar arquitecturas de ASR antes de invertir en modelos mayores.
- Transcripción en dispositivos embebidos o de bajos recursos: el rendimiento en CPU (RTF de 130,6 en M4 Max y 41,22 en Ryzen 4750U) permite ejecución en tiempo real o más rápido que tiempo real en hardware modesto.
- Indexación y búsqueda de contenido audiovisual: la transcripción de archivos de audio en inglés facilita la construcción de índices de texto para motores de búsqueda internos.
- Automatización de actas y documentación: integración en flujos de trabajo que convierten grabaciones de llamadas o sesiones en texto estructurado, con la ventaja de la licencia Apache-2.0 para uso comercial.
- Preprocesado para pipelines de NLP: transcripción rápida de grandes volúmenes de audio en inglés como paso previo a análisis de sentimiento, resumen o clasificación.

## Benchmarks y rendimiento

| Benchmark | F32 | F16 | Q8_0 | Q6_K | Q5_K_M | Q4_K_M |
|---|---|---|---|---|---|---|
| WER LibriSpeech test-clean (%) | 5,77 | 5,78 | 5,72 | 5,83 | 5,91 | 5,96 |
| WER Fleurs en (%) | no disponible | no disponible | 10,72 | no disponible | no disponible | no disponible |

| Plataforma | Aceleracion | RTF |
|---|---|---|
| Apple M4 Max | CPU | 130,6 |
| Apple M4 Max | Metal | 268,07 |
| AMD Ryzen 4750U | CPU | 41,22 |
| AMD Ryzen 4750U | Vulkan | 47,48 |

El WER de referencia publicado por OpenAI en el mismo split es del 5,66 %. Las cifras de transcribe.cpp se obtuvieron sobre el split completo de LibriSpeech test-clean (2.620 enunciados), con batch size 1 y sin timestamps; la model card advierte que reducciones en GPU pueden desplazar el WER del corpus unas 0,1 pp entre ejecuciones. El RTF (real-time factor) indica veces más rápido que tiempo real.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones; el fichero más grande (F32) ocupa 153 MB y el más pequeño (Q4_K_M) 44 MB.
- GPU recomendadas: cualquier GPU con soporte Metal (Apple Silicon) o Vulkan; no requiere GPUs de datacenter como A100 o H100.
- Cabe en cualquier GPU de consumo, incluida la gama integrada; también funciona íntegramente en CPU.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli`), compilado desde fuente con CMake. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: RTF de 130,6 (CPU) y 268,07 (Metal) en M4 Max; RTF de 41,22 (CPU) y 47,48 (Vulkan) en Ryzen 4750U. Valores superiores a 1 indican procesamiento más rápido que tiempo real.
- El audio de entrada debe convertirse previamente a WAV de 16 kHz mono (por ejemplo, con `ffmpeg -i input.mp3 -ar 16000 -ac 1 output.wav`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-tiny.en (este, GGUF) | 37,7 M | ventana de 30 s | en | Apache-2.0 | GGUF |
| openai/whisper-tiny | 37,7 M | ventana de 30 s | multilingue | Apache-2.0 | safetensors, PyTorch |
| openai/whisper-base.en | 74,4 M | ventana de 30 s | en | Apache-2.0 | safetensors, PyTorch |
| openai/whisper-small.en | 244 M | ventana de 30 s | en | Apache-2.0 | safetensors, PyTorch |

La variante tiny.en ofrece menor latencia y tamaño que base.en y small.en a costa de un WER superior; la versión multilingüe tiny cubre más idiomas pero es más lenta según la model card. Las cifras de WER de los modelos comparables no se incluyen en la información proporcionada, por lo que no se ofrece una comparación numérica de rendimiento.

## Limitaciones y advertencias

- Solo transcribe inglés; no traduce ni detecta el idioma del audio.
- No soporta streaming: la transcripción requiere el audio completo o troceado manualmente.
- Riesgo de alucinación en clips cortos o con ruido: la model card señala que las diferencias de WER entre ejecuciones se concentran en resultados de alucinación cerca del nivel de ruido.
- El WER en Fleurs en (10,72 % con Q8_0) es notablemente superior al de LibriSpeech, lo que indica degradación en audio menos limpio o con acentos diversos.
- La cuantización Q4_K_M incrementa el WER hasta el 5,96 % frente al 5,72 % de Q8_0; para producción con requisitos de precisión conviene usar Q8_0 o F16.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no es el equipo de OpenAI; la validación numérica se documenta contra transformers, pero la procedencia de las cifras sin commit no está registrada.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE de derivación incluidos en el repositorio.
- Requiere audio en WAV de 16 kHz mono; no acepta directamente MP3 u otros formatos sin conversión previa.
- El modelo base está fijado a un commit concreto (87c7102); cambios posteriores en upstream no se reflejan automáticamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghostwriter-app/whisper-tiny.en-gguf
- Modelo base: https://huggingface.co/openai/whisper-tiny.en
- Commit upstream del modelo base: https://huggingface.co/openai/whisper-tiny.en/commit/87c7102
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/0a26478
- Documentación del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/whisper-tiny.en.md
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Repositorio original de OpenAI Whisper: https://github.com/openai/whisper
- Licencia en el repositorio: https://huggingface.co/handy-computer/whisper-tiny.en-gguf/blob/main/LICENSE
- NOTICE de derivación: https://huggingface.co/handy-computer/whisper-tiny.en-gguf/blob/main/NOTICE
