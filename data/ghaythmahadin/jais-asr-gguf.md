# GhaythMahadin/Jais-ASR-GGUF

## Resumen

Jais-ASR es un modelo de reconocimiento automatico del habla (ASR) especializado en arabe, desarrollado por el Instituto de Inteligencia Artificial de la Universidad Mohamed bin Zayed (IFM, MBZUAI). Resuelve el problema de transcribir arabe tal como se habla en la realidad: arabe estandar moderno y dialectos de 19 paises arabes, con cambio de codigo natural hacia ingles, frances, espanol e italiano. Esta construido sobre Jais-3-4B y anade diacritizacion opcional, identificacion integrada de idioma y dialecto, y una senal explicita cuando no hay habla que transcribir.

El repositorio que nos ocupa, GhaythMahadin/Jais-ASR-GGUF, no es el modelo original sino una conversion a formato GGUF del modelo base IFM/Jais-ASR, con 5.058 millones de parametros totales en el decodificador de texto mas un codificador de audio separado. Incluye varias configuraciones cuantizadas (4, 5 y 8 bits) que reducen el peso de descarga desde 11,44 GB en BF16 hasta 3,29 GB en la configuracion mas agresiva, con un coste de precision muy contenido (WER de 23,69 % frente a 22,85 % del original).

Su relevancia actual radica en que ofrece el mejor rendimiento medio en el Open Universal Arabic ASR Leaderboard (22,85 % WER y 8,37 % CER en el modelo original), por delante de modelos abiertos como Qwen3-ASR, Voxtral o omniASR, y de APIs comerciales como Speechmatics y ElevenLabs. La publicacion en GGUF permite ejecutarlo con llama.cpp en hardware de consumo, algo poco habitual en modelos ASR de esta calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal audio-texto basado en Jais-3-4B (decodificador de texto) con codificador de audio acoplado; requiere fork de llama.cpp con soporte Jais-ASR |
| Parametros totales | 5.058.255.360 (decodificador de texto, dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_S (GPTQ), Q4_K_M, Q5_K_M, Q8_0 para el decodificador; Q4_K, Q6_K, F16 para el codificador de audio; BF16 en el modelo original |
| Idiomas soportados | ar, arb, arz, apd, ary, arq, aeb, ayl, mey, apc, acm, afb, ars, acw, acx, ayn, en, fr, es, it |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (original en safetensors/BF16) |

## Arquitectura y entrenamiento

Jais-ASR es un modelo multimodal que combina un codificador de audio con un decodificador de texto derivado de Jais-3-4B. En el repositorio GGUF cada configuracion se distribuye en dos ficheros: el decodificador de texto (`Jais-ASR-*.gguf`) y el codificador de audio (`mmproj-Jais-ASR-*.gguf`). La inferencia requiere el fork de llama.cpp de MBZUAI-IFM (rama `model/K2Horizon`) con el parche `llama.cpp-jais-asr.patch`, lo que indica que la arquitectura no es un transformer estandar de llama.cpp y necesita codigo personalizado para el pipeline audio-texto.

La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si se aplico RLHF o DPO. Si se documenta que el modelo esta disenado para transcribir habla real con ruido, cambio de codigo y dialectos, con transcripciones que evitan muletillas memorizadas, bucles de repeticion y traduccion en lugar de transcripcion. Tambien incorpora una senal explicita de ausencia de habla, lo que sugiere un entrenamiento especifico para deteccion de actividad vocal y robustez frente a silencios.

## Capacidades

- Transcripcion de voz a texto en arabe estandar moderno y 16 variantes dialectales que cubren 19 paises arabes (egipcio, sudanes, marroqui, argelino, tunecino, libio, hassaniya, levantino, iraqui, golfo, najdi, hijazi, omani, yemeni, entre otros).
- Cambio de codigo natural hacia ingles, frances, espanol e italiano dentro de una misma locucion.
- Diacritizacion opcional de la salida (vocales cortas del arabe).
- Identificacion integrada de idioma y dialecto en la propia transcripcion.
- Deteccion de ausencia de habla: el modelo indica explicitamente que no hay voz en lugar de inventar texto.
- Robustez en grabaciones ruidosas del mundo real.
- Despliegue como servicio compatible con el endpoint OpenAI `/v1/audio/transcriptions` mediante llama-server o el plugin de vLLM.
- Fijacion manual de idioma o dialecto mediante el parametro `language` (por ejemplo `-F language=EG`).

## Casos de uso

- Subtitulado y transcripcion de medios arabes: el modelo cubre MSA y dialectos de 19 paises, por lo que una plataforma de subtitulado puede procesar series, entrevistas y podcasts egipcios, levantinos o del golfo sin cambiar de motor.
- Atencion al cliente en centros de llamada: transcripcion de conversaciones telefonicas con ruido de fondo y cambio de codigo hacia ingles o frances, con identificacion de dialecto para enrutar o analizar por region.
- Actas y minutas de reuniones multilingues: escenarios donde se mezcla arabe con terminos tecnicos en ingles o frances; la diacritizacion opcional mejora la legibilidad del texto resultante.
- Investigacion linguistica y sociolinguistica: la identificacion de dialecto integrada permite clasificar corpus de audio por variante regional de forma automatica.
- Archivado y busqueda de audio historico: transcripcion de grabaciones con calidad variable y deteccion de silencios para segmentar y etiquetar contenido sin generar texto espurio.
- Despliegue en hardware de consumo: la configuracion 4-bit Tiny ocupa 3,29 GB y 4,69 GiB de VRAM, lo que permite transcribir en una GPU de gama media o incluso en CPU con llama.cpp.
- Integracion en pipelines de accesibilidad: generacion de transcripciones en tiempo casi real para aplicaciones de subtitulado en directo con el endpoint OpenAI-compatible.

## Benchmarks y rendimiento

Resultados del repositorio GGUF evaluados con llama.cpp (decodificacion greedy, `code_switch=False`, maximo 256 tokens generados), promedio sobre seis conjuntos de prueba:

| Configuracion | Tamano descarga (GB) | WER % | CER % | VRAM pico (GiB) |
|---|---:|---:|---:|---:|
| Original BF16 | 11,44 | 22,85 | 8,37 | 12,42 |
| 4-bit Tiny (IQ4_XS + Q4_K) | 3,29 | 23,69 | 8,74 | 4,69 |
| 4-bit Small (IQ4_XS + Q6_K) | 3,46 | 23,19 | 8,47 | 4,84 |
| 4-bit GPTQ (Q4_K_S + Q6_K) | 3,41 | 23,12 | 8,44 | 4,92 |
| 4-bit Medium (Q4_K_M + Q6_K) | 3,71 | 22,99 | 8,38 | 5,03 |
| 5-bit (Q5_K_M + F16) | 4,97 | 22,94 | 8,39 | 6,12 |
| 8-bit (Q8_0 + F16) | 6,71 | 22,83 | 8,35 | 7,55 |

La configuracion de 8 bits iguala practicamente la precision del original (22,83 % frente a 22,85 % WER) usando un 39 % menos de memoria GPU. En el Open Universal Arabic ASR Leaderboard, el modelo original supera a Audar-ASR-V1-Turbo, Speechmatics Melia 1, ElevenLabs Scribe v2, cohere-transcribe-arabic-07-2026, omniASR-LLM-7B, Qwen3-Omni-30B-A3B, Qwen3-ASR-1.7B y Voxtral-Small-24B. No se han publicado en la informacion disponible los resultados desglosados por conjunto de prueba ni por dialecto.

## Requisitos de hardware

- VRAM estimada: 4,69 GiB (4-bit Tiny) hasta 12,42 GiB (BF16 original); la configuracion 8-bit requiere 7,55 GiB.
- GPU recomendadas: cualquier GPU con al menos 5 GiB para la configuracion 4-bit Medium; RTX 3060/4060 o superiores para cuantizaciones de 4-5 bits; A100/H100 para BF16 o para mayor throughput por lotes.
- Cabe en GPU de consumo: si, las configuraciones de 4 y 5 bits caben en tarjetas de 6-8 GiB; la de 8 bits en tarjetas de 8-12 GiB.
- Opciones de despliegue: llama.cpp (fork de MBZUAI-IFM con el parche `llama.cpp-jais-asr.patch`), llama-server con endpoint OpenAI-compatible, plugin de vLLM para el modelo original, Transformers para el modelo base.
- Compilacion: soporte CUDA (`-DGGML_CUDA=ON`), HIP para AMD (`-DGGML_HIP=ON`) o CPU sin flag adicional.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER medio (leaderboard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jais-ASR (original) | 5,06 B (decodificador) | no disponible | 22,85 % | Apache 2.0 | Hugging Face, vLLM, Transformers |
| Jais-ASR-GGUF (este repo) | 5,06 B (decodificador) | no disponible | 22,83-23,69 % segun cuantizacion | Apache 2.0 | Hugging Face, llama.cpp |
| Qwen3-ASR-1.7B | 1,7 B | no disponible | superior a Jais-ASR segun leaderboard | no disponible en la informacion | Hugging Face |
| Voxtral-Small-24B | 24 B | no disponible | superior a Jais-ASR segun leaderboard | no disponible en la informacion | Hugging Face |
| omniASR-LLM-7B | 7 B | no disponible | superior a Jais-ASR segun leaderboard | no disponible en la informacion | Hugging Face |

Los modelos comparados quedan por detras de Jais-ASR en el leaderboard citado, pero la informacion disponible no incluye sus cifras exactas de WER/CER ni sus especificaciones completas. Las APIs comerciales Speechmatics Melia 1 y ElevenLabs Scribe v2 tambien aparecen por detras segun la model card.

## Limitaciones y advertencias

- El repositorio GGUF requiere un fork especifico de llama.cpp y la aplicacion de un parche; no funciona con llama.cpp upstream ni con Ollama sin adaptaciones.
- La evaluacion se realizo con decodificacion greedy y `code_switch=False`; el rendimiento con cambio de codigo activado puede diferir y no se documenta.
- El WER medio del 22,85 % sigue siendo alto en terminos absolutos: en produccion conviene validar por dialecto y dominio, ya que el promedio puede ocultar diferencias grandes entre variantes.
- No se detalla la composicion del dataset de entrenamiento ni los sesgos conocidos; al ser un modelo entrenado sobre habla arabe, puede presentar sesgos regionales o de genero no documentados.
- La longitud de contexto no esta publicada, lo que dificulta planificar transcripciones de audio largo sin segmentacion previa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el codigo del fork deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia; no hay historial de validacion por parte de la comunidad.
- El autor del repositorio (GhaythMahadin) no es el desarrollador original (IFM/MBZUAI); la responsabilidad sobre la calidad de la conversion GGUF recae en el autor del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/GhaythMahadin/Jais-ASR-GGUF
- Modelo base: https://huggingface.co/IFM/Jais-ASR
- Coleccion Jais Speech: https://huggingface.co/collections/IFM/jais-speech
- Fork de llama.cpp con soporte Jais-ASR: https://github.com/MBZUAI-IFM/llama.cpp/tree/model/K2Horizon
- Open Universal Arabic ASR Leaderboard: https://github.com/Natural-Language-Processing-Elm/open_universal_arabic_asr_leaderboard
