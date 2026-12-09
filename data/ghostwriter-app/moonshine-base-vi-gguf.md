# ghostwriter-app/moonshine-base-vi-gguf

## Resumen

moonshine-base-vi-gguf es la conversion al formato GGUF del modelo de reconocimiento automatico del habla (ASR) UsefulSensors/moonshine-base-vi, un fine-tune del Moonshine base de Useful Sensors especializado en vietnamita. El modelo original emplea una arquitectura encoder-decoder transformer de 61.513.920 parametros (62M) que procesa audio PCM crudo a 16 kHz directamente, sin STFT ni banco de filtros mel, mediante un stem Conv1d de tres capas. Esta conversion, publicada por ghostwriter-app, esta pensada para ejecutarse con transcribe.cpp, una implementacion en C++ del pipeline de inferencia.

El interes de esta ficha radica en su naturaleza de artefacto de despliegue: no anade capacidades nuevas respecto al modelo base, sino que empaqueta los pesos en GGUF con tres niveles de cuantizacion (F32, F16 y Q8_0) y valida numericamente la salida frente a la referencia de Transformers. El modelo es mono-idioma (vietnamita), emite solo transcripcion, no traduce, no detecta idioma y no genera marcas temporales.

Es relevante para desarrolladores que necesiten ASR ligero en vietnamita sobre CPU o Apple Silicon, con un peso minimo (77 MB en Q8_0) y sin dependencias de Python en produccion. La licencia Moonshine AI Community limita el uso comercial a organizaciones con ingresos anuales inferiores a 1 millon de dolares y exige registro previo con Moonshine AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Moonshine), stem Conv1d de 3 capas sobre PCM crudo |
| Parametros totales | 61.513.920 (62M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (max_length de generacion: 192 tokens) |
| Tipos de cuantizacion | F32, F16, Q8_0 |
| Idiomas soportados | vietnamita (vi) unicamente |
| Licencia | moonshine-community-license (Moonshine AI Community License) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Moonshine original: un encoder que consume audio PCM crudo a 16 kHz a traves de un stem Conv1d de tres capas (sin STFT ni mel filterbank) y un decoder transformer que genera la transcripcion token a token. Esta diseno elimina el preprocesado espectral tipico de Whisper y reduce el coste computacional en audio de duracion variable. El modelo base Moonshine fue desarrollado por Useful Sensors; esta variante vietnamita es un fine-tune realizado por UsefulSensors sobre el checkpoint base.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset de fine-tune, ni si se aplicaron tecnicas de RLHF o DPO. La model card de origen es una plantilla autogenerada sin datos tecnicos. La conversion GGUF fue realizada por ghostwriter-app a partir del commit upstream 0ee9ce9 (fijado el 2026-05-12) y validada contra la referencia de Transformers en el commit 90bf720 de transcribe.cpp. La decodificacion usa greedy con num_beams=1 y max_length=192, coincidiendo con la generation_config original.

## Capacidades

- Reconocimiento automatico del habla en vietnamita a partir de audio PCM mono a 16 kHz.
- Transcripcion de audio a texto sin puntuacion adicional ni marcas temporales (timestamps: none).
- Entrada de audio crudo sin necesidad de extraccion de caracteristicas espectrales.
- Ejecucion en CPU y aceleracion Metal y Vulkan mediante transcribe.cpp.
- No soporta traduccion (translate: false).
- No soporta deteccion de idioma (lang_detect: false).
- No soporta streaming (streaming: false).
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo ASR puro).
- Sin capacidades de vision, audio generativo ni modo thinking.

## Casos de uso

- Transcripcion de reuniones y entrevistas en vietnamita: el modelo convierte grabaciones mono a 16 kHz en texto con un WER de referencia del 9,66% en FLEURS vi, adecuado para actas y resumenes posteriores.
- Subtitulado offline de contenido audiovisual vietnamita: al no generar timestamps, se usaria junto a un alineador externo o en segmentos pre-cortados, con la ventaja de un binario C++ sin dependencias de Python.
- Integracion en aplicaciones moviles o de escritorio: el peso de 77 MB en Q8_0 y la ejecucion sobre CPU permiten embeber el modelo en apps nativas sin GPU dedicada.
- Procesamiento por lotes en servidores sin GPU: con un RTF de 15,04 en CPU Ryzen 4750U, un solo nucleo puede transcribir aproximadamente 15 veces mas rapido que tiempo real, lo que hace viable el procesamiento masivo de archivos.
- Accesibilidad para hablantes de vietnamita: transcripcion en tiempo casi real de voz a texto para personas con discapacidad auditiva, ejecutada localmente en Apple Silicon con Metal (RTF 58,61 en M4 Max).
- Pipelines de analitica de voz: conversion de llamadas o grabaciones de atencion al cliente en vietnamita a texto para busqueda, clasificacion y mineria de datos, aprovechando el bajo coste de inferencia en CPU.
- Prototipado e investigacion en ASR de bajo资源: el modelo sirve como baseline ligero para experimentos de fine-tune o comparativas de cuantizacion, con validacion numerica ya documentada frente a Transformers.

## Benchmarks y rendimiento

| Metrica | Q8_0 | F16 | F32 |
|---|---:|---:|---:|
| WER FLEURS vi (%) | 9,96 | 9,66 | 9,67 |
| Tamano (MB) | 77 | 132 | 248 |
| RTF CPU (Ryzen 4750U) | no disponible por cuantizacion | no disponible por cuantizacion | no disponible por cuantizacion |
| RTF Vulkan (Ryzen 4750U) | no disponible por cuantizacion | no disponible por cuantizacion | no disponible por cuantizacion |
| RTF CPU (M4 Max) | no disponible por cuantizacion | no disponible por cuantizacion | no disponible por cuantizacion |
| RTF Metal (M4 Max) | no disponible por cuantizacion | no disponible por cuantizacion | no disponible por cuantizacion |

Datos adicionales: el WER se midio sobre el split completo de FLEURS vi (857 enunciados) con batch sizes 1 y 8. La referencia de Transformers en F32 sobre MPS obtiene 9,66% de WER, coincidiendo con F16 dentro del ruido del intervalo de confianza bootstrap. Q8_0 introduce una deriva adicional tipica inferior a 0,1 puntos porcentuales respecto a F16. Los RTF globales reportados son 63,92 (CPU M4 Max), 58,61 (Metal M4 Max), 15,04 (CPU Ryzen 4750U) y 23,93 (Vulkan Ryzen 4750U). No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas de lenguaje, al tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en Q8_0 ocupa 77 MB de pesos, en F16 132 MB y en F32 248 MB, mas el overhead de activaciones (no cuantificado en la informacion disponible).
- GPU recomendadas: no aplica para inferencia obligatoria; se documenta aceleracion Metal (Apple Silicon) y Vulkan (GPU integrada AMD Ryzen 4750U).
- Cabe en cualquier GPU consumer y en CPU sin GPU dedicada; el modelo esta disenado para ejecucion en CPU.
- Opciones de despliegue: transcribe.cpp (unica libreria soportada segun la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 63,92 en CPU M4 Max, 58,61 en Metal M4 Max, 15,04 en CPU Ryzen 4750U y 23,93 en Vulkan Ryzen 4750U. Un RTF de 15 implica transcribir 15 segundos de audio por segundo de computo en ese hardware.
- Conversion de audio previa necesaria: ffmpeg -i input.mp3 -ar 16000 -ac 1 output.wav.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | WER FLEURS vi | Licencia | Formato |
|---|---|---|---|---|---|---|
| moonshine-base-vi-gguf (este) | 62M | no disponible | vi | 9,66-9,96% | Moonshine Community | GGUF |
| UsefulSensors/moonshine-base-vi | 62M | no disponible | vi | no publicado por el autor | Moonshine Community | safetensors |
| Moonshine base (original, ingles) | 62M | no disponible | en | no disponible para vi | MIT | safetensors |
| Whisper base | 74M | 30 s de audio | multilingue | no disponible en la informacion | MIT | safetensors, GGUF |

La comparativa con Whisper base se ofrece como referencia de categoria (ASR ligero), pero no se dispone de su WER en FLEURS vi en la informacion proporcionada. El modelo original de UsefulSensors no publica WER por idioma; la cifra de 9,66% procede de la validacion realizada por el conversor contra Transformers.

## Limitaciones y advertencias

- Modelo mono-idioma: solo transcribe vietnamita; no detecta idioma ni traduce, por lo que audio en otros idiomas producira salidas incorrectas o degeneradas.
- Sin marcas temporales: no apto para subtitulado sincronizado sin un alineador externo.
- Sin streaming: requiere el audio completo (o segmentos pre-cortados) antes de transcribir.
- Riesgo de alucinacion en audio con ruido, musica o silencios largos, comun en modelos encoder-decoder de ASR.
- Sesgos no documentados: la model card de origen es una plantilla autogenerada sin informacion sobre composicion del dataset ni sesgos conocidos.
- Licencia restrictiva: uso comercial limitado a organizaciones con ingresos anuales inferiores a 1 millon de dolares y previo registro con Moonshine AI; no es apta para uso comercial sin cumplir estos requisitos.
- Dependencia de transcribe.cpp: la model card solo documenta esta libreria; no se garantiza compatibilidad con llama.cpp, Ollama u otros runners GGUF.
- Validacion limitada a un unico benchmark (FLEURS vi, 857 enunciados) y a un hardware concreto; el rendimiento en dominios acusticos distintos (llamadas telefonicas, audio con ruido) no esta medido.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion externa practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/ghostwriter-app/moonshine-base-vi-gguf
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-base-vi
- Commit upstream fijado: https://huggingface.co/UsefulSensors/moonshine-base-vi/commit/0ee9ce9
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validacion transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/90bf720
- Documentacion de modelos Moonshine en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/moonshine.md
- Licencia Moonshine AI: https://github.com/moonshine-ai/moonshine/blob/main/LICENSE
- Repositorio Moonshine AI: https://github.com/moonshine-ai/moonshine
- Paper de referencia (arXiv 1910.09700): https://arxiv.org/abs/1910.09700
