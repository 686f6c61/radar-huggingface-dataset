# GAIK-project/whisper-large-v3-fi-dialects

## Resumen

`whisper-large-v3-fi-dialects` es un ajuste fino (LoRA) de `openai/whisper-large-v3` orientado al reconocimiento automático de habla (ASR) en finlandés, con énfasis en variantes dialectales. Lo desarrolla el proyecto GAIK (Generative AI-enhanced Knowledge Management in Business), liderado por la Haaga-Helia University of Applied Sciences junto con la Universidad de Helsinki y la Universidad de Tampere, y está financiado por la Unión Europea (FEDER). El modelo transcribe habla dialectal finlandesa y la normaliza a finlandés estándar con puntuación.

La relevancia del modelo radica en que la mayoría de sistemas ASR entrenados en finlandés estándar degradan notablemente su precisión ante habla dialectal: Whisper large-v3 sin ajuste obtiene un 40,4 % de WER en el conjunto de entrevistas dialectales SKN, mientras que esta versión baja al 19,4 %. Además, mejora la transcripción de nombres propios, siglas y terminología técnica, con un 75 % de escritura exacta en el subconjunto de siglas, palabras en inglés y nombres de persona, frente al 66 % del modelo base.

El modelo se publica bajo licencia Apache 2.0, con pesos en safetensors y compatibilidad con la librería `transformers`. Es la versión principal desde el 21 de octubre de 2026, con variantes adicionales disponibles mediante revisiones (`v1.0`, `la-murre`, `timestamps`, `all-skn`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) con ajuste fino LoRA sobre openai/whisper-large-v3 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en float16 según el ejemplo de uso) |
| Idiomas soportados | finlandés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3`, un transformer encoder-decoder diseñado para ASR, y se ajusta mediante LoRA (Low-Rank Adaptation). El entrenamiento combina entrevistas dialectales, frases leídas y 72 horas de discurso parlamentario finlandés, además de los conjuntos de datos `GAIK-project/skn-finnish-dialects-asr`, `google/fleurs` (configuración `fi_fi`) y `facebook/voxpopuli` (configuración `fi`).

El objetivo del ajuste es doble: por un lado, mejorar la robustez ante variantes dialectales del finlandés; por otro, mejorar la transcripción de nombres propios, siglas y terminología técnica. La model card indica que el modelo se entrenó en el proyecto GAIK y que la variante principal incorpora datos de otras sesiones y hablantes del mismo corpus parlamentario (Aalto corpus), por lo que dos de las pruebas reportadas están dentro del dominio del modelo. No se detallan en la información disponible el número total de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático de habla en finlandés, incluyendo habla dialectal, con normalización a finlandés estándar.
- Generación de transcripciones con puntuación.
- Mejora en la escritura de nombres propios, siglas, palabras en inglés y terminología técnica.
- Procesamiento de audio largo mediante segmentación en fragmentos de 15–25 segundos (según recomendación de la model card).
- Soporte de la tarea `transcribe` mediante el pipeline de `transformers` con `language="fi"`.
- Variantes específicas: `timestamps` (con tokens de marca temporal de Whisper para tiempos por frase y audio largo), `la-murre`, `all-skn` y `v1.0`.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de entrevistas dialectales: el modelo convierte habla dialectal finlandesa en finlandés estándar con puntuación, con un 19,4 % de WER en el conjunto SKN de entrevistas dialectales, muy por debajo del 40,4 % del modelo base.
- Actas y subtitulado de sesiones parlamentarias: con 72 horas de discurso parlamentario en el entrenamiento y un WER del 8,5 % en hablantes no vistos del Aalto corpus, es adecuado para transcripción de plenos y comisiones.
- Documentación jurídica o administrativa con terminología técnica: el modelo alcanza un 75 % de escritura exacta en siglas, palabras en inglés y nombres de persona, lo que reduce la corrección manual posterior.
- Archivado y preservación de patrimonio oral dialectal: permite digitalizar grabaciones de habla dialectal y normalizarlas a finlandés estándar para su consulta y búsqueda.
- Sistemas de accesibilidad y subtitulado en tiempo diferido: la variante `timestamps` facilita la generación de subtítulos con marcas temporales por frase.
- Investigación lingüística y sociolingüística: la transcripción normalizada de habla dialectal facilita el análisis de corpus orales y la comparación entre variedades.
- Integración en pipelines de atención al ciudadano: para servicios públicos en Finlandia que reciben llamadas o grabaciones en dialectos regionales, el modelo reduce la tasa de error frente a soluciones genéricas.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (WER % tras pasar a minúsculas y eliminar puntuación; misma decodificación greedy con el pipeline de `transformers` para todos los modelos):

| Test | Whisper large-v3 | v1.0 | la-murre | Este modelo |
|---|---:|---:|---:|---:|
| SKN dialect interviews, 10 municipios no vistos (600 segmentos) | 40,4 | 21,1 | 19,7 | **19,4** |
| LA-murre dialect interviews, 10 localidades reservadas, contra ortografía dialectal (583) | 62,5 | 58,1 | 57,4 | **57,4** |
| LA-murre dialect interviews: puntos de error de significado por 100 palabras (juez LLM ciego, ronda 5, 583 segmentos) | 24,4 | 14,0 | 12,1 | **11,7** |
| FLEURS Finnish, frases leídas (918) | **7,4** | 7,6 | 7,8 | 7,6 |
| VoxPopuli Finnish, discurso parlamentario (478) | 12,7 | **10,8** | 11,4 | 11,1 |
| Parlamento, hablantes reservados (Aalto corpus 2016-test, 962) | 9,3 | 11,4 | 9,2 | **8,5** |
| Segmentos parlamentarios con nombres, siglas o términos (1 525) | 14,5 | 13,7 | 13,7 | **12,4** |
| De esos, siglas, palabras en inglés y nombres de persona escritos exactamente | 66 % | 72 % | 71 % | **75 %** |

Resultados declarados en el model-index oficial:

| Dataset | Métrica | Valor |
|---|---|---:|
| FLEURS Finnish (fi_fi, test) | WER | 7,6 |
| VoxPopuli Finnish (fi, test) | WER | 11,1 |

Notas de la model card: las dos pruebas marcadas con ¹ están dentro del dominio del modelo, ya que se entrenó con otros hablantes y sesiones del mismo corpus. En comparación pareada por segmentos frente a `la-murre`, la diferencia en el conjunto de nombres y términos es de −1,35 puntos (intervalo del 95 %: −2,04 a −0,80) y en SKN de −0,35 (−0,73 a +0,04); FLEURS y LA-murre quedan a la par. VoxPopuli varía más de un punto entre dos semillas de la misma receta, por lo que no permite separar estos modelos. Los nombres y términos fueron etiquetados por un LLM (Claude Opus 5.5) y las etiquetas se comprobaron en una muestra.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. El ejemplo de uso emplea `dtype="float16"` en CUDA; el tamaño del repositorio es de 18,5 GB.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: pipeline de `transformers` (ejemplo oficial con `dtype="float16"` y `device="cuda"`). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible en la información proporcionada.
- Recomendación de la model card: dividir audio largo en fragmentos de 15–25 segundos en puntos de silencio.

## Comparativa con modelos similares

La model card incluye una comparación frente a otros sistemas evaluados en el conjunto dialectal SKN (14 de diciembre de 2026):

| Modelo | WER en SKN dialect interviews |
|---|---:|
| Gemini 4 Hydrogen (API de pago, pidiendo finlandés estándar) | 19,0 % |
| Este modelo | 19,4 % |
| v1.0 (primera versión publicada) | 21,1 % |
| Gemini 3.5 Flash | 34,7 % |
| Whisper large-v3 (modelo base) | 40,4 % |
| OpenAI gpt-transcribe | 41,4 % |
| NVIDIA Nemotron 3.5 Transcribe | 47,6 % |

Según la model card, este es el mejor modelo abierto probado en dialectos; Gemini 4 Hydrogen queda ligeramente por delante en un segundo corpus dialectal (11,6 frente a 13,4 puntos de error de significado por 100 palabras según un juez ciego, con un segundo juez de acuerdo). El resto de servicios y modelos abiertos obtienen un 34 % o más de WER.

Comparativa de parámetros, contexto y licencia frente a alternativas: no disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado únicamente en finlandés; no se documenta soporte para otros idiomas.
- Riesgo de alucinación y errores de transcripción en habla muy dialectal: en el conjunto LA-murre contra ortografía dialectal el WER es del 57,4 %, y los puntos de error de significado por 100 palabras son 11,7.
- Dos de las pruebas reportadas (Aalto corpus y segmentos con nombres y términos) están dentro del dominio del modelo, por lo que sus cifras no deben extrapolarse a datos completamente externos.
- La variación en VoxPopuli entre semillas de la misma receta supera un punto de WER, por lo que las diferencias pequeñas en ese conjunto no son concluyentes.
- El etiquetado de nombres y términos se realizó con un LLM (Claude Opus 5.5), con comprobación en una muestra, lo que introduce una fuente de error en la evaluación.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones derivadas del modelo base `openai/whisper-large-v3`.
- Para audio largo se recomienda segmentar en fragmentos de 15–25 segundos; no se garantiza el rendimiento en audio de mayor duración sin la variante `timestamps`.
- No se documentan sesgos específicos ni limitaciones de contexto en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GAIK-project/whisper-large-v3-fi-dialects
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Revisión v1.0 (model card): https://huggingface.co/GAIK-project/whisper-large-v3-fi-dialects/blob/v1.0/README.md
- Dataset SKN: https://huggingface.co/datasets/GAIK-project/skn-finnish-dialects-asr
- Código, método y resultados: https://github.com/GAIK-project/finnish-asr
- Resultados de modelos más recientes (diciembre de 2026): https://github.com/GAIK-project/finnish-asr#newer-models-december-2026
- Toolkit GAIK: https://github.com/GAIK-project/gaik-toolkit
- Proyecto GAIK: https://gaik.ai/
- Haaga-Helia University of Applied Sciences: https://www.haaga-helia.fi/en
- Historia del proyecto (en finlandés): https://gaik-project.github.io/finnish-asr/story/story.fi.html
- Historia del proyecto (en inglés): https://gaik-project.github.io/finnish-asr/story/story.en.html
- Escuchar y comparar modelos: https://gaik-project.github.io/finnish-asr/listen.html
- Perfil del desarrollador: https://github.com/laguagu
