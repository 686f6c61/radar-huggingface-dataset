# ghostwriter-app/granite-speech-4.1-2b-gguf

## Resumen

Granite Speech 4.1 2B es un modelo de voz-a-texto (ASR) y traduccion automatica de voz (AST) desarrollado por IBM Research, publicado bajo licencia Apache-2.0. Se trata de un modelo multimodal audio-LLM que combina un codificador Conformer con atencion Shaw de bloques locales, un proyector Q-Former (estilo BLIP-2) y un decodificador autoregresivo basado en granite-4.0-1b-base. El resultado es un sistema compacto de 2.313 millones de parametros capaz de transcribir y traducir habla en seis idiomas.

La ficha que nos ocupa documenta la conversion a formato GGUF realizada por el usuario ghostwriter-app (con pesos originalmente publicados por handy-computer) para su uso con transcribe.cpp, una implementacion en C++ orientada a inferencia offline. Esta conversion es relevante porque permite ejecutar el modelo en CPU de forma local y sin dependencias de Python, con cuantizaciones que van desde BF16 (4,63 GB) hasta Q4_K_M (1,60 GB), manteniendo una tasa de error de palabra (WER) muy estable en LibriSpeech test-clean (1,31% en BF16 frente a 1,37% en Q4_K_M).

El modelo mejora sobre su predecesor granite-4.0-1b-speech en puntuacion y uso de mayusculas, y anade soporte para japones tanto en ASR como en traduccion. Su ventana de contexto y su naturaleza no streaming lo orientan a transcripcion por lotes de ficheros de audio, no a reconocimiento en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio-LLM: Conformer (atencion Shaw de bloques locales) + proyector Q-Former (BLIP-2) + decodificador autoregresivo granite-4.0-1b-base |
| Parametros totales | 2.313.228.092 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en, fr, de, es, pt, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Entrada de audio | WAV mono a 16 kHz |
| Modo streaming | no (streaming: false) |
| Timestamps | no disponibles |
| Deteccion de idioma | si (lang_detect: true) |
| Traduccion | si (translate: true) |
| Seleccion explicita de idioma | no (explicit_language_selection: false) |

## Arquitectura y entrenamiento

El modelo sigue la misma arquitectura que granite-4.0-1b-speech: un codificador Conformer con atencion Shaw de bloques locales que procesa el audio, un proyector Q-Former que alinea las representaciones acusticas con el espacio del LLM, y un decodificador autoregresivo derivado de granite-4.0-1b-base. El entrenamiento consistio en alinear modalidades partiendo de un checkpoint intermedio de granite-4.0-1b-base sobre corpus publicos de audio con transcripciones y traducciones, empleando un total de 174.000 horas de audio.

El conjunto de datos combina corpus publicos para ASR y AST con datasets sinteticos disenados especificamente para soportar ASR de japones, ASR con sesgo de palabras clave (keyword-biased ASR) y traduccion de voz. La model card no detalla si se aplicaron etapas de RLHF o DPO, ni el numero exacto de tokens de texto utilizados en el alineamiento. La innovacion principal respecto a la version 4.0-1b es la mejora en puntuacion y mayusculas, ademas de la incorporacion del japones.

## Capacidades

- Transcripcion de voz a texto (ASR) en ingles, frances, aleman, espanol, portugues y japones.
- Traduccion automatica de voz (AST) bidireccional entre ingles y cada uno de los otros cinco idiomas (en ↔ fr, en ↔ de, en ↔ es, en ↔ pt, en ↔ ja). La traduccion siempre se realiza a traves del ingles; no hay traduccion directa fr↔de ni combinaciones equivalentes.
- Deteccion automatica de idioma en el audio de entrada.
- Soporte de ASR con sesgo de palabras clave (keyword-biased ASR) segun los datos de entrenamiento declarados por IBM.
- Mejora de puntuacion y uso de mayusculas respecto a granite-4.0-1b-speech.
- No soporta streaming: procesa el audio de forma offline una vez completada la entrada.
- No genera timestamps.
- No permite seleccion explicita de idioma de salida; la deteccion es automatica.

## Casos de uso

- Transcripcion por lotes de reuniones y entrevistas: el modelo toma ficheros WAV mono a 16 kHz y devuelve transcripciones con puntuacion y mayusculas, adecuado para pipelines que procesan grabaciones ya finalizadas y no requieren tiempo real.
- Generacion de subtitulos en seis idiomas: a partir de un audio en ingles se puede transcribir y traducir a fr, de, es, pt o ja, lo que simplifica la localizacion de contenido audiovisual sin pasar por un servicio en la nube.
- Traduccion de voz para soporte multilingue: un audio en espanol puede transcribirse y traducirse al ingles en una sola pasada, util para centralizar tickets de soporte en un idioma comun.
- Despliegue en CPU sin GPU: la cuantizacion Q4_K_M (1,60 GB) permite ejecutar el modelo en portatiles y equipos de escritorio sin acelerador, con un factor de tiempo real (RTF) de 2,78 en un Ryzen 4750U por CPU y 4,62 por Vulkan, segun los datos de transcribe.cpp.
- Transcripcion en dispositivos Apple Silicon: con Metal el RTF alcanza 24,62 (y hasta 77,62 en la variante max), lo que permite procesar audio de forma local en un Mac sin conexion.
- Analisis de llamadas y compliance: la transcripcion offline con licencia Apache-2.0 facilita el procesamiento de grabaciones sensibles dentro de la propia infraestructura, sin enviar audio a terceros.
- Investigacion en ASR multilingue: al ser un modelo abierto con pesos GGUF y validacion numerica publicada frente a la referencia de Transformers, sirve como base reproducible para experimentos de reconocimiento de voz.

## Benchmarks y rendimiento

Datos publicados en la model card de la conversion GGUF (WER sobre LibriSpeech test-clean, 2.620 enunciados, batch size 1, decodificacion greedy, normalizador Whisper EnglishTextNormalizer):

| Cuantizacion | Tamano | WER LibriSpeech test-clean |
|---|---:|---:|
| BF16 | 4,63 GB | 1,31% |
| F16 | 4,63 GB | 1,32% |
| Q8_0 | 2,56 GB | 1,32% |
| Q6_K | 2,02 GB | 1,29% |
| Q5_K_M | 1,83 GB | 1,33% |
| Q4_K_M | 1,60 GB | 1,37% |

WER por idioma en FLEURS con cuantizacion Q8_0:

| Idioma | Metrica | Valor |
|---|---|---:|
| Aleman | WER | 6,25% |
| Ingles | WER | 4,14% |
| Espanol | WER | 5,48% |
| Frances | WER | 7,61% |
| Portugues | WER | 9,80% |
| Japones | CER | 6,30% |

Rendimiento medido en transcribe.cpp (factor de tiempo real, RTF):

| Plataforma | Backend | RTF |
|---|---|---:|
| Apple M4 | CPU | 6,62 |
| Apple M4 | Metal | 24,62 |
| Apple M4 (max) | CPU | 8,43 |
| Apple M4 (max) | Metal | 77,62 |
| Ryzen 4750U | CPU | 2,78 |
| Ryzen 4750U | Vulkan | 4,62 |

La referencia BF16 re-ejecutada localmente dio 1,31%, frente al 1,33% publicado por el autor original, una diferencia de 0,02 puntos porcentuales atribuida a normalizacion. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 1,6 GB (Q4_K_M) y 4,63 GB (BF16/F16) para los pesos; el consumo real depende del backend y del buffer de audio.
- Cabe en GPU de consumo: si, practicamente cualquier GPU con 4-6 GB de VRAM puede ejecutar las cuantizaciones Q4_K_M a Q8_0; BF16 requiere al menos 5-6 GB.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; los datos publicados cubren CPU y Metal (Apple M4) y CPU/Vulkan (Ryzen 4750U).
- Despliegue: transcribe.cpp (libreria y CLI `transcribe-cli`), compilado con CMake. No se mencionan otros runtimes (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: RTF de 2,78 (CPU Ryzen 4750U) a 77,62 (Metal en M4 max). Un RTF superior a 1 indica procesamiento mas rapido que el tiempo real; un RTF de 2,78 implica aproximadamente 2,78 segundos de audio procesados por segundo de computo.
- Conversion de audio previa: se requiere WAV mono a 16 kHz; el ejemplo de la model card usa ffmpeg para remuestrear.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Granite Speech 4.1 2B (esta ficha, GGUF) | 2,31 B | en, fr, de, es, pt, ja | GGUF | Apache-2.0 | ASR + AST via ingles, sin streaming, sin timestamps |
| Granite Speech 4.0 1B | 1 B (aprox.) | no disponible | safetensors | Apache-2.0 | Predecesor; misma arquitectura, sin japones, peor puntuacion y mayusculas |
| Whisper (familia OpenAI) | 0,039 B a 1,55 B | multilingue | multiples | MIT | Referencia ASR; no incluido en la informacion disponible para comparacion directa de WER |

No se dispone de datos de benchmarks comparativos directos con Whisper u otros modelos en la informacion proporcionada; la comparacion se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- No soporta streaming: no es adecuado para reconocimiento en tiempo real ni para dictado interactivo.
- No genera timestamps, lo que limita su uso en tareas de alineacion o subtitulado con marcas temporales.
- No permite seleccion explicita de idioma; la deteccion es automatica y puede fallar en audios con cambio de idioma o ruido.
- La traduccion solo se realiza a traves del ingles: no hay traduccion directa entre fr, de, es, pt y ja.
- El WER en portugues (9,80%) y frances (7,61%) es notablemente superior al de ingles (4,14%) y aleman (6,25%), lo que debe tenerse en cuenta en despliegues en esos idiomas.
- Riesgo de alucinacion: al ser un modelo generativo, puede producir texto no presente en el audio, especialmente con ruido o silencios largos.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al entrenarse con corpus publicos y sinteticos, puede heredar sesgos de esos datos.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el NOTICE y la model card original de IBM para condiciones de atribucion.
- La conversion GGUF esta fijada al commit 8f4bb5f del modelo base (17 de mayo de 2026); cambios posteriores en el modelo original no estan reflejados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ghostwriter-app/granite-speech-4.1-2b-gguf
- Modelo base en Hugging Face: https://huggingface.co/ibm-granite/granite-speech-4.1-2b
- Commit del modelo base referenciado: https://huggingface.co/ibm-granite/granite-speech-4.1-2b/commit/8f4bb5f
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Pagina del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/granite-speech-4.1-2b.md
- Commit de validacion en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/275332d
- Repositorio de pesos originales de la conversion: https://huggingface.co/handy-computer/granite-speech-4.1-2b-gguf
- Modelo predecesor: https://huggingface.co/ibm-granite/granite-4.0-1b-speech
- Modelo de lenguaje base: https://huggingface.co/ibm-granite/granite-4.0-1b-base
- Papers referenciados en los tags (arXiv): 2310.02943, 2505.08699, 2603.11243, 2604.12398, 2604.22817, 2604.11269, 2603.08397
