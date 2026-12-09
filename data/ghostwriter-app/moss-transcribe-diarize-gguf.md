# ghostwriter-app/moss-transcribe-diarize-gguf

## Resumen

MOSS-Transcribe-Diarize es un modelo de reconocimiento automatico del habla (ASR) con diarizacion de hablantes integrada, desarrollado originalmente por OpenMOSS-Team. La version aqui descrita es una conversion a formato GGUF realizada por ghostwriter-app para su uso con el runtime transcribe.cpp. Se trata de un audio-LLM de aproximadamente 900 millones de parametros que combina un encoder estilo Whisper-Medium con un decodificador Qwen3-0.6B, lo que le permite transcribir audio y atribuir cada fragmento a un hablante en una sola pasada.

El modelo resuelve el problema de la transcripcion con identificacion de interlocutores sin necesidad de encadenar dos sistemas independientes (un ASR y un motor de diarizacion). El decodificador genera marcadores estructurados de la forma `[start][Sxx]texto[end]` que el runtime interpreta para separar el texto limpio de los identificadores de hablante. Soporta ingles y chino, funciona de forma offline y no es un modelo de streaming.

Su relevancia actual radica en que ofrece diarizacion con un modelo de menos de 1000 millones de parametros y cuantizaciones que caben en menos de 1 GB, lo que permite desplegarlo en CPU y en GPUs de consumo. La licencia Apache-2.0 facilita su integracion en productos comerciales. Esta ficha se centra en la conversion GGUF, que anade metadatos de validacion (WER, RTF) y presets de cuantizacion optimizados para transcribe.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio-LLM: encoder Whisper-Medium (24 capas, d_model=1024) + fusion temporal 4x + puente VQAdaptor + decodificador Qwen3-0.6B (28 capas) con inyeccion de tokens de audio |
| Parametros totales | 908.529.760 (segun safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para transcribe.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura es un audio-LLM hibrido. Un encoder Whisper-Medium de 24 capas con dimension de modelo 1024 procesa el audio de entrada; a continuacion una fusion temporal de factor 4 reduce la secuencia y un puente VQAdaptor proyecta las representaciones hacia el espacio del decodificador. El decodificador es un Qwen3-0.6B de 28 capas que recibe los tokens de audio mediante inyeccion en la secuencia y genera la transcripcion con marcadores de hablante. El modelo emite el formato `[start][Sxx]texto[end]`, y el runtime de transcribe.cpp parsea esos marcadores para producir texto limpio y filas de segmento con identificador de hablante.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que la conversion se realizo desde el commit upstream d7231bb (fijado el 2026-07-12) y se valido contra el repositorio de referencia de OpenMOSS en el commit 3f5e15c de transcribe.cpp. Entre las innovaciones destacables estan la diarizacion integrada en la propia generacion (opt-in mediante `--diarize`), la deteccion automatica de idioma (`lang_detect: true`), timestamps a nivel de segmento y la ausencia de seleccion explicita de idioma. No soporta streaming ni traduccion.

## Capacidades

- Transcripcion de voz a texto offline en ingles y chino.
- Diarizacion de hablantes integrada, activable con `--diarize`, que devuelve identificadores y turnos de hablante estructurados.
- Deteccion automatica de idioma entre los dos idiomas soportados.
- Generacion de timestamps a nivel de segmento.
- Salida estructurada con marcadores `[start][Sxx]texto[end]` que el runtime convierte en texto limpio y filas de segmento.
- No soporta streaming: procesa el audio completo por lotes.
- No soporta traduccion entre idiomas.
- No permite seleccion explicita de idioma; la deteccion es automatica.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo genera texto con atribucion de hablante en una sola pasada, lo que permite producir actas con turnos identificados sin encadenar un ASR y un motor de diarizacion separados. Adecuado para reuniones en ingles o chino.
- Subtitulado de contenido audiovisual: los timestamps a nivel de segmento permiten alinear los subtitulos con el audio; el formato GGUF y su tamano reducido facilitan el procesamiento por lotes en servidores sin GPU dedicada.
- Analisis de entrevistas y research cualitativa: la diarizacion estructurada permite separar entrevistador y entrevistado, agilizando el etiquetado posterior de fragmentos por participante.
- Atencion al cliente y centros de contacto: con cuantizacion Q4_K_M (617 MB) el modelo puede ejecutarse en CPU (RTF 1,57 en Ryzen 4750U) para transcribir grabaciones de llamadas con identificacion de agente y cliente.
- Documentacion clinica o legal dictada: la ejecucion totalmente offline evita enviar audio sensible a servicios en la nube; el modelo cabe en equipos de sobremesa con cuantizaciones de menos de 1 GB.
- Procesamiento en dispositivos Apple: con backend Metal alcanza RTF 9,42 (hasta 26,58 en configuracion maxima) en un chip M4, lo que permite transcripcion con diarizacion en portatiles sin GPU dedicada.
- Pipelines de accesibilidad: generacion de transcripciones con hablantes para videos o podcasts en ingles y chino, integrable mediante la CLI de transcribe.cpp en flujos automatizados.

## Benchmarks y rendimiento

| Benchmark | BF16 | F16 | Q8_0 | Q6_K | Q5_K_M | Q4_K_M |
|---|---:|---:|---:|---:|---:|---:|
| WER LibriSpeech test-clean (%) | 2,08 | 2,07 | 1,93 | 1,96 | 1,99 | 2,59 |
| WER FLEURS en (%) | no disponible | no disponible | 5,13 | no disponible | no disponible | no disponible |
| CER FLEURS zh (%) | no disponible | no disponible | 9,23 | no disponible | no disponible | no disponible |

El WER de LibriSpeech se calculo sobre las 2.620 utterances del split test-clean, con batch size 1 y sin timestamps, usando el normalizador de texto estilo Whisper y jiwer 3.x. La referencia del repositorio del autor en bf16 con decodificacion greedy obtiene 2,07% con intervalo de confianza bootstrap del 95% de [1,82%, 2,40%]; la conversion BF16 queda en 2,08%, dentro del margen. El exceso de Q4_K_M (2,59%) se atribuye a fallos puntuales de cola en 4 bits (6 salidas vacias, 5 utterances con deriva de idioma ingles a chino y 1 bucle de repeticion de token de timestamp) mas que a una degradacion general.

Rendimiento (RTF, mayor es mejor):

| Hardware | Backend | RTF | RTF maximo |
|---|---|---:|---:|
| Apple M4 | CPU | 3,66 | 5,89 |
| Apple M4 | Metal | 9,42 | 26,58 |
| Ryzen 4750U | CPU | 1,57 | no disponible |
| Ryzen 4750U | Vulkan | 3,07 | no disponible |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 617 MB (Q4_K_M) y 1,83 GB (BF16/F16), segun el fichero GGUF elegido.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; el modelo esta validado en CPU (x86 y Apple) y en backends Metal y Vulkan.
- Cabe en GPU de consumo: si, con cuantizaciones Q5_K_M o inferiores por debajo de 1 GB; incluso BF16 ocupa 1,83 GB.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli`), compilado desde fuente con CMake. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: RTF de 1,57 (CPU Ryzen 4750U) a 9,42 (Metal en M4); en configuracion maxima, 26,58 en Metal. El RTF superior a 1 indica procesamiento mas rapido que tiempo real.
- Requisito de entrada: audio WAV mono a 16 kHz; para otros formatos hay que convertir previamente con ffmpeg.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Diarizacion | Licencia | Formato |
|---|---:|---|---|---|---|
| MOSS-Transcribe-Diarize (GGUF) | ~0,9B | en, zh | Si, integrada | Apache-2.0 | GGUF |
| Whisper-Medium | ~0,77B | multilingue | No (requiere motor externo) | MIT | safetensors, GGUF, etc. |
| Whisper-Large-v3 | ~1,55B | multilingue | No (requiere motor externo) | MIT | safetensors, GGUF, etc. |

La comparativa se limita a Whisper porque no se dispone de datos de otros modelos con diarizacion integrada en la informacion proporcionada. Frente a Whisper, MOSS-Transcribe-Diarize aporta diarizacion nativa en una sola pasada, aunque cubre solo ingles y chino frente al soporte multilingue amplio de Whisper. No se dispone de resultados de benchmarks comparativos directos entre ambos modelos en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay soporte multilingue amplio ni traduccion.
- No es un modelo de streaming: requiere el audio completo y procesa por lotes.
- No permite seleccionar el idioma de forma explicita; la deteccion es automatica y puede producir deriva de idioma en casos limite (documentada en Q4_K_M).
- La cuantizacion Q4_K_M muestra fallos de cola (salidas vacias, deriva de idioma, bucles de repeticion); se recomienda Q5_K_M o superior si esos casos importan.
- Riesgo de alucinacion inherente a los modelos generativos: el decodificador puede emitir texto no presente en el audio, especialmente en segmentos ruidosos o silencios.
- Los valores de WER corresponden a LibriSpeech test-clean y FLEURS; no constituyen un ranking general de calidad y pueden no reflejar el rendimiento en dominios reales (ruido, acentos, audio telefonico).
- La model card no documenta sesgos especificos; al ser un modelo entrenado principalmente en ingles y chino, el rendimiento en variedades dialectales o acentos marcados puede degradarse.
- Licencia Apache-2.0, que permite uso comercial; debe conservarse el texto de licencia y el NOTICE que documenta la derivacion del modelo original.
- La version GGUF esta vinculada a un commit concreto del modelo base (d7231bb) y a una version concreta de transcribe.cpp (3f5e15c); cambios posteriores en el upstream pueden no estar reflejados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/ghostwriter-app/moss-transcribe-diarize-gguf
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize
- Commit del modelo base usado: https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize/commit/d7231bb
- Repositorio del modelo original en GitHub: https://github.com/OpenMOSS/MOSS-Transcribe-Diarize
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de transcribe.cpp usado para validacion: https://github.com/handy-computer/transcribe.cpp/tree/3f5e15c
- Documentacion del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/moss-transcribe-diarize.md
- Paper (referencia arXiv de los tags): arxiv:2601.01554
