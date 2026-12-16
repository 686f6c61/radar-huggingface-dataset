# CohereLabs/cohere-transcribe-2.0

## Resumen

Cohere Transcribe 2.0 es un modelo de reconocimiento automatico del habla (ASR) de codigo abierto con 2.147 millones de parametros, desarrollado por Cohere y Cohere Labs. Es el sucesor de `cohere-transcribe-03-2026` y esta disenado para transcribir audio en 14 idiomas, con deteccion automatica del idioma, marcas de tiempo a nivel de palabra y la capacidad de funcionar como alineador forzado (forced aligner).

El modelo emplea una arquitectura encoder-decoder basada en Conformer: un encoder FastConformer con embeddings posicionales rotatorios, normalizacion QK, SwiGLU y RMSNorm extrae representaciones acusticas, y un decoder Transformer ligero con grouped-query attention genera los tokens. Dos cabezas auxiliares sobre el encoder predicen las marcas temporales de las palabras con una resolucion de 10 ms.

Su relevancia actual radica en que combina un tamano moderado (2B parametros, repo de 4.3 GB) con licencia Apache 2.0, soporte nativo en Transformers (v5.27.0+) y caracteristicas poco frecuentes en modelos ASR abiertos de este tamano, como la transcripcion verbatim frente a clean, la deteccion de idioma y el alineamiento forzado. Existe ademas una variante Nano de 450M parametros con las mismas funcionalidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-based encoder-decoder (FastConformer encoder + Transformer decoder con grouped-query attention) |
| Parametros totales | 2.147.302.279 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio >35 s se divide automaticamente en puntos silenciosos y se recompone via `audio_chunk_index`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 14: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita, chino (mandarin) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Otros datos relevantes del modelo: entrada de audio waveform convertida a log-Mel spectrogram, remuestreo a 16 kHz y conversion a mono; salida de texto con marcas de tiempo opcionales a nivel de palabra; objetivo de entrenamiento supervisado con cross-entropy sobre tokens, mas Bayes-risk CTC y binary cross-entropy para las dos cabezas de timestamps.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder de tipo Conformer. El encoder es un FastConformer que incorpora embeddings posicionales rotatorios (RoPE), normalizacion QK, activaciones SwiGLU y RMSNorm para extraer representaciones acusticas del espectrograma log-Mel. El decoder es un Transformer ligero con grouped-query attention que genera los tokens de texto. Sobre el encoder se anaden dos cabezas pequenas que predicen las marcas temporales de las palabras con resolucion de 10 ms, reutilizando la misma pasada del encoder que produce la transcripcion.

El entrenamiento se realiza desde cero (trained from scratch) con un objetivo de cross-entropy supervisado sobre los tokens de salida, complementado con Bayes-risk CTC y binary cross-entropy para las dos cabezas de timestamps. La model card no detalla el numero de tokens de audio ni la composicion exacta del dataset de entrenamiento. El modelo soporta dos modos de transcripcion: verbatim (conserva muletillas y repeticiones) y clean (transcripcion limpia), asi como deteccion automatica del idioma o fijacion manual del mismo.

## Capacidades

- Transcripcion de audio a texto en 14 idiomas (europeos, APAC y MENA).
- Deteccion automatica del idioma hablado, o especificacion manual mediante codigo de idioma.
- Marcas de tiempo a nivel de palabra con resolucion de 10 ms.
- Funcionalidad de alineador forzado (forced alignment) mediante `align_word_timestamps`.
- Dos modos de transcripcion: verbatim (conserva muletillas y repeticiones) y clean.
- Segmentacion automatica de audio largo (>35 s) en puntos silenciosos, con recomposicion mediante `audio_chunk_index`.
- Decodificacion greedy por defecto, con soporte de beam search mediante `num_beams`.
- Entrada flexible: ruta de archivo, URL o array mono a 16 kHz, o lista de ellos.
- Soporte nativo en Transformers a partir de v5.27.0 (requiere Python 3.11+).
- No se mencionan capacidades de vision, audio generativo, tool calling ni agentes.

## Casos de uso

- Transcripcion de reuniones y videollamadas: el modelo segmenta automaticamente audio de mas de 35 s en puntos silenciosos y recompone el texto, lo que permite transcribir grabaciones largas sin preprocesado manual.
- Subtitulado y generacion de subtitulos: las marcas de tiempo a nivel de palabra con resolucion de 10 ms permiten construir subtitulos sincronizados (SRT/VTT) directamente desde la salida del modelo.
- Alineamiento forzado para datasets de voz: la funcion `align_word_timestamps` permite alinear transcripciones existentes con el audio, util para construir o depurar corpus de entrenamiento ASR.
- Analisis de llamadas de atencion al cliente: el modo verbatim conserva muletillas y repeticiones, relevante para analisis de calidad y cumplimiento, mientras que el modo clean sirve para resumenes y busqueda.
- Transcripcion multilingue en plataformas de contenido: con 14 idiomas y deteccion automatica, un mismo pipeline puede procesar contenido en espanol, ingles, arabe, chino, japones, etc. sin configurar el idioma por adelantado.
- Indexacion y busqueda de archivos de audio: la transcripcion con timestamps permite indexar podcasts, clases o archivos de audio y saltar al minuto exacto donde se menciona un termino.
- Transcripcion en el borde o en entornos con recursos limitados: con 2B parametros y una variante Nano de 450M, es viable desplegar en GPU de consumo o en servidores modestos, algo relevante para aplicaciones de privacidad donde el audio no debe salir del entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo de pesos ocupa 4.3 GB en safetensors, por lo que en precision completa se requiere aproximadamente esa cifra mas overhead de activaciones y cache, y en cuantizacion de 8 bits o 4 bits se reduce proporcionalmente.
- GPU recomendadas: no disponible en la model card; por tamano (2B parametros), cabe en GPUs de consumo como RTX 4090 (24 GB) y en GPUs de datacenter como A100 o H100 con holgura.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090 y GPUs con 16 GB o mas en cuantizacion; no se confirma en la informacion disponible.
- Opciones de despliegue: Transformers nativo (v5.27.0+, Python 3.11+) para inferencia offline; la model card menciona una seccion de "Serving and high-throughput inference" para servir online e inferencia batch de alto rendimiento, pero no detalla los motores concretos (vLLM, TGI, llama.cpp, Ollama) en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Timestamps | Alineador forzado | Licencia |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 | 2.147M | 14 | Si (10 ms) | Si | Apache 2.0 |
| Cohere Transcribe 2.0 Nano | 450M | 14 | Si | Si | Apache 2.0 (mismo proyecto) |
| cohere-transcribe-03-2026 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos comparativos con otros modelos ASR abiertos (por ejemplo, Whisper o similares) en cuanto a parametros, contexto, rendimiento o benchmarks. La unica comparativa documentada es con el modelo predecesor `cohere-transcribe-03-2026` y con la variante Nano del mismo proyecto, que comparte funcionalidades con 450M parametros.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al estar entrenado en 14 idiomas concretos, el rendimiento fuera de ese conjunto no esta garantizado.
- Riesgo de alucinacion: no se cuantifica en la model card; como todo modelo generativo de ASR, puede producir transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no representados.
- Limitaciones de contexto o idioma: solo cubre 14 idiomas (ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh); el audio de mas de 35 s se divide en puntos silenciosos, lo que puede degradar la coherencia en audio sin pausas claras.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales en la informacion disponible.
- Caveats para produccion: requiere Transformers >=5.27.0 y Python 3.11+; la entrada debe remuestrearse a 16 kHz y convertirse a mono; la decodificacion es greedy por defecto (beam search opcional); no se proporcionan datos de latencia ni throughput para planificacion de capacidad.

## Enlaces

- Hugging Face: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Variante Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo predecesor: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Demo en Spaces: https://huggingface.co/spaces/CohereLabs/cohere-transcribe-2.0
- Cohere: https://cohere.com
- Cohere Labs: https://cohere.com/research
