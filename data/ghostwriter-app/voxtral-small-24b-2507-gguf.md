# ghostwriter-app/Voxtral-Small-24B-2507-gguf

## Resumen

Voxtral-Small-24B-2507 es un modelo de audio-lenguaje desarrollado por Mistral AI que combina un codificador de audio bidireccional basado en Whisper-large-v3 con un decodificador causal Mistral-Small-24B. Resuelve tareas de transcripcion automatica del habla (ASR), traduccion de voz y comprension de audio, manteniendo a la vez un rendimiento de texto de referencia en su clase. Esta publicacion concreta es una conversion a formato GGUF realizada por el usuario ghostwriter-app (repositorio handy-computer) para su uso con la libreria transcribe.cpp, lo que permite ejecutar inferencia offline sin depender de PyTorch ni de Transformers.

El modelo cuenta con 24.261.827.088 parametros totales y una ventana de contexto de 32.000 tokens, suficiente para transcribir audios de hasta 30 minutos o comprender audios de hasta 40 minutos. La arquitectura inyecta tokens de audio (375 tokens por fragmento de 30 segundos, generados por un proyector de 4 grupos de frames) en el flujo del decodificador causal, que consta de 40 capas con GQA 32/8, RoPE NEOX y activaciones SwiGLU.

Es relevante ahora porque ofrece una alternativa Apache-2.0, multilingue en ocho idiomas y ejecutable en hardware de consumo mediante cuantizacion GGUF, con tasas de error de palabra (WER) competitivas en LibriSpeech y FLEURS. Su hermano menor, Voxtral Mini 3B, comparte codificador, proyector y tokenizador, lo que facilita escalar segun los requisitos de precision y recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio-LLM: codificador Whisper-large-v3 + proyector + decodificador causal Mistral-Small-24B (40 capas, GQA 32/8, RoPE NEOX, SwiGLU) |
| Parametros totales | 24.261.827.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.000 tokens (hasta 30 min de audio para transcripcion, 40 min para comprension) |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en, fr, de, es, it, pt, nl, hi |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para transcribe.cpp); el modelo base ofrece safetensors |

## Arquitectura y entrenamiento

El modelo sigue un diseno de audio-LLM con inyeccion de tokens. Un codificador de audio bidireccional derivado de Whisper-large-v3 procesa fragmentos de 30 segundos de audio a 16 kHz mono y produce representaciones que un proyector de 4 grupos de frames comprime en 375 tokens de audio. Estos tokens se insertan en el flujo de entrada de un decodificador causal Mistral-Small-24B de 40 capas, con atencion de consultas agrupadas (32 cabezas de consulta y 8 de clave/valor), embeddings rotatorios NEOX y SwiGLU. La decodificacion es voraz (greedy) en la implementacion de transcribe.cpp, sin decodificacion especulativa ni muestreo.

El modelo base se construye sobre Mistral Small 3, al que se anaden capacidades de audio mediante entrenamiento multimodal. La model card upstream no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset, aunque menciona que el modelo conserva el rendimiento de texto de Mistral Small 3. La conversion GGUF se realizo desde el commit da5b424 del repositorio original (fijado el 2026-06-05) y se valido contra la referencia de Transformers en el commit dac22fa de transcribe.cpp. La validacion de esta variante es end-to-end por WER; la paridad numerica a nivel de tensor se establece con el hermano Voxtral Mini 3B, de arquitectura identica.

## Capacidades

- Transcripcion automatica del habla (ASR) en modo dedicado, con prediccion automatica del idioma de origen.
- Traduccion de voz a texto entre los ocho idiomas soportados.
- Comprension de audio: respuesta a preguntas y resumen directamente sobre el audio.
- Deteccion de idioma integrada.
- Manejo de audio de formato largo: hasta 30 minutos para transcripcion y 40 minutos para comprension con la ventana de 32k tokens.
- Capacidades de texto heredadas de Mistral Small 3 (generacion, razonamiento y codigo), aunque la interfaz de transcribe.cpp se centra en ASR.
- Soporte multilingue en ingles, frances, aleman, espanol, italiano, portugues, neerlandes e hindi.
- No soporta streaming segun los metadatos de transcribe.cpp (`streaming: false`).
- No genera marcas de tiempo (`timestamps: none`).

## Casos de uso

- Transcripcion de reuniones y actas: el modelo procesa audios de hasta 30 minutos en una sola pasada gracias a su contexto de 32k tokens, produciendo transcripciones en el idioma detectado automaticamente sin segmentacion manual.
- Subtitulado y traduccion de contenido audiovisual: permite generar subtitulos en ingles, frances, aleman, espanol, italiano, portugues, neerlandes o hindi a partir de audio original, usando el modo de traduccion de voz.
- Analisis de llamadas de atencion al cliente: la comprension de audio permite formular preguntas directas sobre la grabacion (por ejemplo, resumen de motivos de llamada) sin transcribir primero a texto y procesar despues.
- Investigacion cualitativa y entrevistas: transcripcion offline de entrevistas en ciencias sociales o periodismo, ejecutable en estaciones de trabajo locales sin enviar audio a servicios en la nube.
- Accesibilidad y documentacion clinica: conversion de notas de voz o consultas medicas en texto estructurado, con la ventaja de que el modelo es Apache-2.0 y puede desplegarse en infraestructura propia.
- Procesamiento por lotes en pipelines de datos: integracion en flujos ETL que convierten archivos de audio a texto usando transcribe.cpp, con cuantizacion Q4_K_M que reduce el peso a 14,30 GB y mantiene un WER de 2,11 % en LibriSpeech test-clean.
- Traduccion de podcasts y webinars multilingues: combinacion de deteccion de idioma y traduccion para publicar versiones en distintos idiomas sin herramientas adicionales.

## Benchmarks y rendimiento

Resultados de WER publicados en la model card de la conversion GGUF:

| Benchmark | BF16 | F16 | Q8_0 | Q6_K | Q5_K_M | Q4_K_M |
|---|---:|---:|---:|---:|---:|---:|
| LibriSpeech test-clean (WER %) | 1,56 | 1,57 | 1,56 | 1,58 | 1,60 | 2,11 |

WER por idioma en FLEURS con cuantizacion Q8_0:

| Idioma | WER Q8_0 (%) |
|---|---:|
| Italiano | 2,69 |
| Espanol | 2,86 |
| Aleman | 3,29 |
| Ingles | 3,55 |
| Portugues | 3,74 |
| Frances | 3,86 |
| Neerlandes | 5,12 |
| Hindi | 7,40 |

Referencia de Transformers en la misma maquina (VoxtralForConditionalGeneration, BF16, greedy): 1,57 % en LibriSpeech test-clean. El GGUF BF16 iguala con 1,56 %. La validacion se realizo con el normalizador de texto ingles de Whisper sobre una NVIDIA A100 de 80 GB, tamano de lote 8 y sin marcas de tiempo. El rendimiento en tiempo real medido en un Apple M4 Max con Metal es de RTF 2,44 (factor de tiempo real), es decir, procesa audio mas rapido que tiempo real.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 48,5 GB en BF16/F16, 25,8 GB en Q8_0, 19,9 GB en Q6_K, 17,1 GB en Q5_K_M y 14,3 GB en Q4_K_M (tamanos de archivo; la VRAM real depende del runtime y del buffer de audio).
- GPU recomendadas: A100 80 GB o H100 para BF16/F16 y Q8_0; RTX 4090 (24 GB) para Q6_K y Q5_K_M; GPUs con 16 GB o mas para Q4_K_M.
- Cabe en GPU de consumo: si, en RTX 4090 con Q5_K_M o Q4_K_M, y en GPUs de 16 GB con Q4_K_M.
- Opciones de despliegue: transcribe.cpp (libreria nativa con soporte Metal y CLI `transcribe-cli`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para esta conversion.
- Latencia y throughput: RTF 2,44 en Apple M4 Max con backend Metal; no se publican cifras de throughput en GPU en la informacion disponible.
- El audio de entrada debe ser WAV mono a 16 kHz; la model card recomienda convertir con ffmpeg antes de la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Voxtral-Small-24B-2507 (esta ficha) | 24,26 B | 32k tokens | 8 | Apache-2.0 | GGUF, safetensors |
| Voxtral Mini 3B | no disponible | no disponible | no disponible | Apache-2.0 (heredada) | safetensors, GGUF |
| Whisper-large-v3 | no disponible | no disponible | multilingue (amplio) | MIT (habitual) | safetensors, GGUF |

La model card indica que Voxtral Mini 3B comparte codificador, proyector, frontend y tokenizador con este modelo, diferenciandose unicamente en la escala del decodificador. No se han publicado en la informacion disponible datos comparativos de WER frente a Whisper-large-v3 ni frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- No soporta streaming: la inferencia es offline por fragmentos completos de audio.
- No genera marcas de tiempo; para subtitulado con sincronizacion seria necesario un componente adicional.
- El WER en hindi (7,40 %) y neerlandes (5,12 %) es notablemente superior al de las lenguas romanicas, lo que limita su uso en produccion para esos idiomas.
- La cuantizacion Q4_K_M degrada el WER de 1,56 % a 2,11 % en LibriSpeech test-clean; para aplicaciones sensibles a la precision conviene Q8_0 o superior.
- La validacion de esta variante GGUF es end-to-end por WER; la paridad numerica a nivel de tensor se infiere del hermano Voxtral Mini 3B, no se verifica directamente en este repositorio.
- La model card no detalla sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de robustez frente a acentos o ruido; se recomienda validacion propia antes de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion (2026-12-06) es posterior a la de validacion indicada (2026-06-05); conviene verificar la procedencia de los archivos antes de un despliegue critico.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el archivo NOTICE incluidos en el repositorio.
- Requiere audio WAV mono a 16 kHz; no acepta directamente MP3, stereo ni otras frecuencias sin preprocesado.

## Enlaces

- Repositorio Hugging Face de esta conversion: https://huggingface.co/ghostwriter-app/Voxtral-Small-24B-2507-gguf
- Modelo base en Hugging Face: https://huggingface.co/mistralai/Voxtral-Small-24B-2507
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Pagina del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/voxtral-small-24b-2507.md
- Blog de Mistral AI sobre Voxtral: https://mistral.ai/news/voxtral
- Paper de investigacion (arXiv:2507.13264): https://arxiv.org/abs/2507.13264
- Mistral Small 3 (modelo de texto base): https://huggingface.co/mistralai/Mistral-Small-24B-Base-2501
