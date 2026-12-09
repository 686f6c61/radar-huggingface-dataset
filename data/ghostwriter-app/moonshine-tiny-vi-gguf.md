# ghostwriter-app/moonshine-tiny-vi-gguf

## Resumen

moonshine-tiny-vi-gguf es una conversión al formato GGUF del modelo de reconocimiento automático del habla (ASR) UsefulSensors/moonshine-tiny-vi, publicada por el usuario ghostwriter-app para su uso con la librería transcribe.cpp. Se trata de un modelo encoder-decoder de tipo transformer con 27.092.736 parámetros, especializado en transcripción de audio en vietnamita (código de idioma `vi`). Deriva de la familia Moonshine de Moonshine AI (anteriormente Useful Sensors), una línea de modelos ASR diseñada como alternativa eficiente a Whisper.

La relevancia de esta ficha radica en que empaqueta un modelo ASR de muy bajo coste computacional en tres cuantizaciones (F32, F16 y Q8_0) que ocupan entre 110 MB y 35 MB, lo que permite ejecutar transcripción en CPU y en GPUs de consumo. El modelo consume PCM crudo a 16 kHz mediante un stem de tres capas Conv1d, sin STFT ni banco de filtros mel, y emite únicamente la transcripción, sin marcas de tiempo, sin detección de idioma y sin traducción.

La conversión fue validada contra la referencia de Transformers en el commit 90bf720 de transcribe.cpp, con un WER del 13,16 % en F32, 13,17 % en F16 y 13,37 % en Q8_0 sobre el split completo de FLEURS vietnamita (857 enunciados). El modelo base upstream se ancla al commit d4d20da, fijado el 2026-05-12.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia Moonshine) |
| Parametros totales | 27.092.736 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (max_length de decodificacion: 192 tokens) |
| Tipos de cuantizacion | F32, F16, Q8_0 |
| Idiomas soportados | vietnamita (vi) unicamente |
| Licencia | moonshine-community-license (otros terminos) |
| Formato de pesos | GGUF |
| Libreria de inferencia | transcribe.cpp |
| Tamano del repositorio | 0,2 GB |
| Entrada de audio | PCM crudo a 16 kHz, mono, WAV |
| Marcas de tiempo | ninguna |
| Traduccion | no soportada |
| Deteccion de idioma | no soportada |
| Streaming | no soportado |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Moonshine tiny: un transformer encoder-decoder con 27 millones de parámetros totales. La particularidad técnica frente a Whisper es que el encoder consume directamente PCM crudo a 16 kHz a través de un stem de tres capas Conv1d, eliminando por completo la STFT y el banco de filtros mel del preprocesado. Esto reduce el coste de preprocesado y hace que la longitud de la secuencia de entrada escale con la duración real del audio en lugar de con un padding fijo a 30 segundos, lo que abarata la inferencia en audios cortos. El decoder emite únicamente tokens de transcripción, sin tokens especiales de idioma ni de marcas de tiempo.

El modelo base es un fine-tuning de Moonshine tiny sobre vietnamita, realizado por UsefulSensors. No se dispone en la información proporcionada del número de tokens de entrenamiento, de la composición del dataset ni de si se aplicaron técnicas de RLHF o DPO. La decodificación de referencia emplea búsqueda greedy con `num_beams=1` y `max_length=192`, coherente con el `generation_config` upstream. La conversión a GGUF no introduce cambios arquitectónicos: es una cuantización de los pesos originales, validada numéricamente contra la referencia de Transformers en fp32 sobre MPS, con una diferencia dentro del ruido de los intervalos de confianza bootstrap.

## Capacidades

- Transcripción de voz a texto en vietnamita a partir de audio PCM de 16 kHz mono.
- Procesamiento de audio de duración variable sin padding fijo a 30 segundos, gracias al stem Conv1d sobre PCM crudo.
- Inferencia en CPU y en GPU (Metal en Apple Silicon, Vulkan en AMD) mediante transcribe.cpp.
- Ejecución con cuantización Q8_0 de 35 MB, apta para entornos con memoria muy limitada.
- Salida de solo transcripción: no genera marcas de tiempo, no traduce y no detecta el idioma.
- No soporta streaming ni decodificación incremental.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo ASR puro, no un modelo de lenguaje generativo de propósito general.
- Capacidad multilingüe limitada a un único idioma (vietnamita).

## Casos de uso

- Subtitulado de vídeo en vietnamita: el modelo transcribe la pista de audio completa y el resultado se alinea posteriormente con herramientas externas de temporización, ya que el modelo no emite marcas de tiempo. Su tamaño de 35 MB en Q8_0 permite procesar lotes grandes en CPU sin GPU dedicada.
- Transcripción de reuniones y notas de voz: con un WER del 13,16 % en FLEURS vietnamita, es adecuado para generar borradores de actas que un humano revisa después, no para transcripción certificada.
- Aplicaciones móviles y de escritorio offline: los 35 MB de Q8_0 y la ausencia de dependencias de STFT permiten empaquetar el modelo dentro de una app local que transcriba audio sin conexión ni servicios en la nube.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: el modelo corre en CPU con transcribe.cpp y un factor de tiempo real (RTF) medido de 114,11 en CPU sobre un Apple M4 Max, lo que indica que el procesamiento es mucho más rápido que el tiempo real.
- Investigación en ASR de bajos recursos: sirve como línea base ligera para comparar fine-tunings en vietnamita y para estudiar el efecto de la cuantización Q8_0 frente a F16 (deriva típica inferior a 0,1 puntos porcentuales de WER).
- Preprocesado de pipelines de datos: transcripción masiva de corpus de audio vietnamita para construir datasets de texto, aprovechando el bajo coste por hora de audio en hardware de consumo.
- Integración en dispositivos embebidos con Vulkan: el RTF de 39,54 en Vulkan sobre un Ryzen 4750U demuestra viabilidad en portátiles y mini-PC con GPU integrada.

## Benchmarks y rendimiento

| Metrica | F32 | F16 | Q8_0 | Referencia Transformers F32 |
|---|---:|---:|---:|---:|
| WER FLEURS vi (%) | 13,16 | 13,17 | 13,37 | 13,18 |
| Tamano del archivo | 110 MB | 59 MB | 35 MB | no aplica |
| RTF CPU (Apple M4 Max) | 114,11 | no disponible | no disponible | no aplica |
| RTF Metal (Apple M4 Max) | no disponible | no disponible | 87,53 | no aplica |
| RTF CPU (Ryzen 4750U) | no disponible | no disponible | 26,96 | no aplica |
| RTF Vulkan (Ryzen 4750U) | no disponible | no disponible | 39,54 | no aplica |

El WER se midió sobre el split completo de FLEURS vietnamita (857 enunciados), con tamaños de lote 1 y 8 y sin marcas de tiempo. El RTF se expresa como múltiplo del tiempo real (valores más altos indican mayor velocidad de procesamiento). UsefulSensors no publica un WER por idioma para esta variante; la cifra de referencia de Transformers (13,18 %) se obtuvo ejecutando `MoonshineForConditionalGeneration` en fp32 sobre MPS con el mismo manifiesto.

## Requisitos de hardware

- VRAM estimada: inferior a 0,5 GB en todas las cuantizaciones (110 MB en F32, 59 MB en F16, 35 MB en Q8_0), más el búfer de audio de entrada.
- GPU recomendadas: cualquier GPU con soporte Metal (Apple Silicon) o Vulkan (AMD, Intel); no requiere GPU dedicada de gama alta.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4090, iGPU AMD Radeon, Apple M1 en adelante.
- Despliegue: transcribe.cpp compilado desde fuente (CMake), con binario `transcribe-cli`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 114,11 en CPU y 87,53 en Metal sobre Apple M4 Max; RTF de 26,96 en CPU y 39,54 en Vulkan sobre Ryzen 4750U. En todos los casos el procesamiento es entre 27 y 114 veces más rápido que el tiempo real.
- Preprocesado obligatorio: el audio debe convertirse a WAV mono a 16 kHz (por ejemplo, con `ffmpeg -i input.mp3 -ar 16000 -ac 1 output.wav`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER FLEURS vi | Licencia | Formato |
|---|---|---:|---:|---|---|
| moonshine-tiny-vi-gguf (este) | 27,1 M | PCM 16 kHz, sin limite fijo documentado | 13,16 % (F32) | moonshine-community-license | GGUF |
| Moonshine tiny (original, ingles) | 27 M | PCM 16 kHz | no disponible para vi | MIT (modelos ingles y streaming) | safetensors |
| Whisper tiny | 39 M | ventana fija de 30 s, log-mel | no disponible en la informacion | MIT | safetensors, GGUF via terceros |

La comparación con Whisper tiny se basa en la categoría (ASR de muy bajo parametraje); no se dispone en la información proporcionada de resultados de Whisper tiny sobre FLEURS vietnamita, por lo que la comparación de rendimiento queda como no disponible. La ventaja diferencial de Moonshine es el consumo de PCM crudo sin STFT y la ausencia de padding fijo a 30 segundos, que reduce el coste en audios cortos.

## Limitaciones y advertencias

- Modelo monolingüe: solo transcribe vietnamita; no traduce, no detecta idioma y no admite otros idiomas.
- Sin marcas de tiempo: no apto para subtitulado directo sin un alineador externo.
- Sin streaming: requiere el audio completo antes de transcribir, lo que impide casos de uso en tiempo real.
- WER del 13,16 % en FLEURS vietnamita: aceptable para borradores, insuficiente para transcripción de precisión sin revisión humana.
- Riesgo de alucinación y de errores en nombres propios, cifras, siglas y audio con ruido o acentos no representados en el entrenamiento; no se dispone de información sobre la composición del dataset de fine-tuning.
- Sesgos: no se documentan en la información proporcionada; al derivar de un fine-tuning sobre un corpus concreto, puede reflejar los sesgos demográficos y dialectales de ese corpus.
- Licencia restrictiva: moonshine-community-license. Uso gratuito solo para investigación y fines no comerciales. El uso comercial exige registro con Moonshine AI y está limitado a organizaciones con ingresos anuales inferiores a 1 millón de dólares estadounidenses. Los modelos Moonshine en inglés y streaming se publican bajo MIT, pero estas variantes lingüísticas heredadas no.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; la validación numérica procede del propio autor de la conversión.
- Dependencia de transcribe.cpp: no es compatible directamente con llama.cpp, Ollama ni vLLM, lo que limita las opciones de despliegue estándar.
- Conversión anclada a commits concretos (d4d20da upstream, 90bf720 en transcribe.cpp): cambios posteriores en el modelo base o en la librería pueden invalidar la reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghostwriter-app/moonshine-tiny-vi-gguf
- Modelo base upstream: https://huggingface.co/UsefulSensors/moonshine-tiny-vi
- Commit upstream de referencia: https://huggingface.co/UsefulSensors/moonshine-tiny-vi/commit/d4d20da
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validacion en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/90bf720
- Documentacion de modelos Moonshine en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/moonshine.md
- Paper de Moonshine: https://arxiv.org/abs/2509.02523
- Paper Model Cards for Model Reporting: https://arxiv.org/abs/1810.03993
- Repositorio Moonshine AI: https://github.com/moonshine-ai/moonshine
- Instrucciones de instalacion de Moonshine: https://github.com/usefulsensors/moonshine/blob/main/README.md
- Licencia Moonshine Community: https://github.com/moonshine-ai/moonshine/blob/main/LICENSE
- Texto de licencia en el repositorio: https://huggingface.co/handy-computer/moonshine-tiny-vi-gguf/blob/main/LICENSE
- Aviso NOTICE del repositorio: https://huggingface.co/handy-computer/moonshine-tiny-vi-gguf/blob/main/NOTICE
- Descarga F32: https://huggingface.co/handy-computer/moonshine-tiny-vi-gguf/resolve/main/moonshine-tiny-vi-F32.gguf
- Descarga F16: https://huggingface.co/handy-computer/moonshine-tiny-vi-gguf/resolve/main/moonshine-tiny-vi-F16.gguf
- Descarga Q8_0: https://huggingface.co/handy-computer/moonshine-tiny-vi-gguf/resolve/main/moonshine-tiny-vi-Q8_0.gguf
