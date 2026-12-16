# LzByte/cohere-transcribe-2.0-ca-v2

## Resumen

`LzByte/cohere-transcribe-2.0-ca-v2` es un ajuste fino (fine-tune) de reconocimiento automático del habla (ASR) para catalán y castellano, incluido el cambio de idioma dentro de una misma grabación (code-switching). Lo desarrolla el usuario independiente LzByte a partir de `CohereLabs/cohere-transcribe-2.0`, un modelo base que no soporta catalán. No es un lanzamiento oficial de Cohere.

La versión 2 se entrenó durante más tiempo y con más audio que la primera versión (`LzByte/cohere-transcribe-2.0-ca`), con el objetivo de mejorar la precisión en catalán manteniendo el rendimiento en castellano. El modelo transcribe catalán (acentos central, valenciano, balear, noroccidental y septentrional) y castellano, detecta el idioma automáticamente, genera texto con puntuación y mayúsculas, escribe los números como dígitos y proporciona marcas de tiempo a nivel de palabra.

Su relevancia radica en cubrir un caso poco atendido: grabaciones en las que catalán y castellano conviven, ya sea en boca del mismo hablante o de hablantes distintos, sin necesidad de fijar el idioma. En la Catalan ASR Arena del Barcelona Supercomputing Center ocupa el puesto 4 de 45 modelos evaluados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `cohere_asr_v2` (arquitectura del modelo base `CohereLabs/cohere-transcribe-2.0`; detalles internos no disponibles) |
| Parámetros totales | no disponible (el recuento de parámetros de la model card no está verificado) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (repo en safetensors; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | catalán (ca) y castellano (es), incluido cambio de idioma en la misma grabación |
| Licencia | cc-by-nc-4.0 (Creative Commons Atribución-NoComercial 4.0) |
| Formato de pesos | safetensors (librería `transformers`) |
| Tamaño del repo | 4,3 GB |
| Modelo base | CohereLabs/cohere-transcribe-2.0 |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura, el tamaño y el coste de inferencia del modelo base `CohereLabs/cohere-transcribe-2.0` y se carga con el mismo código. El ajuste se realizó mediante LoRA sobre el modelo base; en la versión final el adaptador está fusionado en los pesos y no puede desactivarse, por lo que no es posible recuperar el comportamiento original del modelo base sin volver a cargar `CohereLabs/cohere-transcribe-2.0`.

Los datos de entrenamiento provienen de ocho conjuntos públicos: `fsicoli/common_voice_22_0`, `projecte-aina/parlament_parla`, `projecte-aina/corts_valencianes_asr_a`, `BSC-LT/distilled-catalan-youtube-speech`, `softcatala/catalan-youtube-speech`, `facebook/voxpopuli`, `espnet/yodas` y `google/fleurs`. No se especifica el número total de horas de audio ni si hubo etapas de RLHF o DPO. El autor indica que ningún conjunto de test se usó para entrenar, aunque los datos de entrenamiento sí incluyen otras grabaciones de las mismas fuentes que varios de esos conjuntos de test.

## Capacidades

- Transcripción de voz a texto en catalán y castellano, en grabaciones separadas o mezcladas en la misma grabación.
- Detección automática del idioma (salvo en tres conjuntos de lectura donde se le proporciona el idioma).
- Cobertura de acentos del catalán: central, valenciano, balear, noroccidental y septentrional.
- Salida con puntuación, mayúsculas y números escritos como dígitos.
- Marcas de tiempo a nivel de palabra.
- Manejo de cambio de idioma (code-switching) entre hablantes o dentro del mismo hablante.
- Omission deliberada de muletillas y repeticiones (según el autor, "by design").
- No se documentan capacidades de traducción, diarización de hablantes ni tool calling.

## Casos de uso

- Transcripción de sesiones parlamentarias: el modelo obtiene un WER del 9,5 % en dos conjuntos de discurso parlamentario (2.792 grabaciones), frente al 15,5 % de BSC Whisper y el 27,7 % de AINA Whisper, lo que lo hace adecuado para actas automáticas de plenos y comisiones.
- Subtitulado de vídeo en línea con habla espontánea: con marcas de tiempo a nivel de palabra y salida puntuada, puede alimentar pipelines de subtitulado para contenido en catalán y castellano mezclados.
- Atención al cliente en Cataluña: gestiona llamadas o mensajes de voz donde el usuario alterna catalán y castellano sin fijar idioma, con un WER del 11,0 % en los conjuntos mixtos.
- Archivado y búsqueda de audio histórico: la detección automática de idioma y los timestamps por palabra permiten indexar grabaciones de archivo con acentos diversos (valenciano, balear, noroccidental).
- Evaluación de calidad de audio y datasets: como referencia de ASR para catalán en proyectos de investigación, dado su puesto 4 de 45 en la Catalan ASR Arena.
- Transcripción de contenido educativo y divulgativo: el WER del 3,6 % en habla leída (2.634 grabaciones) lo hace apto para audiolibros, cursos y material formativo en catalán.
- Procesamiento de audio de YouTube en catalán: el WER del 8,1 % en habla espontánea de vídeo en línea (518 grabaciones) lo sitúa como opción para transcripción masiva de vídeo.

## Benchmarks y rendimiento

Word error rate (%), menor es mejor. Todos los sistemas se evalúan de la misma forma: se ignoran mayúsculas y puntuación y los números se normalizan a dígitos.

| Conjuntos de test | Cohere base | Whisper large-v3 | AINA Whisper | BSC Whisper | Primera versión | Este modelo |
|---|---|---|---|---|---|---|
| Catalán, habla leída (3 conjuntos, 2.634 grabaciones) | 72,8 | 9,2 | 8,2 | 4,6 | 4,4 | **3,6** |
| Catalán, habla espontánea de vídeo en línea (518 grabaciones) | 75,6 | 14,4 | **5,9** | 9,3 | 8,6 | 8,1 |
| Catalán, discurso parlamentario (2 conjuntos, 2.792 grabaciones) | 72,5 | 30,5 | 27,7 | 15,5 | 15,4 | **9,5** |
| Catalán y castellano en la misma grabación (2 conjuntos, 575 grabaciones) | 45,5 | 22,9 | 22,9 | 16,7 | 11,7 | **11,0** |
| Castellano (3 conjuntos, 1.758 grabaciones) | **3,9** | 5,7 | 5,9 | 5,6 | 4,4 | 4,5 |

Notas del autor sobre la comparativa: en los conjuntos parlamentarios las voces están anonimizadas y BSC Whisper se entrenó con las grabaciones originales; las transcripciones de referencia del conjunto de vídeo en línea son literales e incluyen muletillas y repeticiones que este modelo omite por diseño (excluyéndolas, el modelo puntúa 6,6 %, AINA Whisper 4,9 % y BSC Whisper 7,8 %). En castellano, el adaptador está fusionado y no puede desactivarse, por lo que la columna "Cohere base" corresponde al resultado sin adaptador.

Catalan ASR Arena (líder público del BSC, WER %, 15 de diciembre de 2026):

| Puesto | Modelo | Media ponderada | Common Voice accents | ParlamentParla v3 | Corts Valencianes | FLEURS | ValBal |
|---|---|---|---|---|---|---|---|
| 1 | projecte-aina/stt_ca-es_conformer_transducer_large | **3,89** | 2,55 | **4,25** | **6,07** | 3,77 | 21,97 |
| 2 | BSC-LT/whisper-bsc-large-v3-cat | 4,54 | 3,41 | 4,58 | 7,38 | 3,59 | 20,79 |
| 3 | BSC-LT/whisper-3cat-balearic | 4,71 | 3,68 | 4,71 | 7,52 | 3,59 | 19,39 |
| 4 | **Este modelo** | 4,75 | **2,47** | 6,24 | 9,86 | **2,95** | **19,31** |
| 5 | BSC-LT/faster-whisper-3cat-balearic | 5,42 | 4,23 | 5,12 | 8,44 | 7,95 | 22,59 |

La arena mide solo precisión en catalán, no castellano ni grabaciones mixtas, y no puntúa puntuación ni mayúsculas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo pesa 4,3 GB en safetensors, pero el autor advierte que el recuento de parámetros no está verificado y no deben inferirse tamaño de pesos ni VRAM a partir de él.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: `transformers` (librería declarada). No se documentan vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors no es directamente compatible con llama.cpp/Ollama.
- Latencia y throughput: no disponible. El autor indica que el coste de inferencia es idéntico al del modelo base.

## Comparativa con modelos similares

| Modelo | Idiomas | Licencia | Contexto | Rendimiento catalán (WER medio ponderado, arena) | Disponibilidad |
|---|---|---|---|---|---|
| **Este modelo** | ca, es (con code-switching) | cc-by-nc-4.0 | no disponible | 4,75 (puesto 4) | Hugging Face, 67 descargas |
| projecte-aina/stt_ca-es_conformer_transducer_large | ca, es | no disponible | no disponible | 3,89 (puesto 1) | Hugging Face |
| BSC-LT/whisper-bsc-large-v3-cat | ca | no disponible | no disponible | 4,54 (puesto 2) | Hugging Face |
| BSC-LT/whisper-3cat-balearic | ca | no disponible | no disponible | 4,71 (puesto 3) | Hugging Face |
| BSC-LT/faster-whisper-3cat-balearic | ca | no disponible | no disponible | 5,42 (puesto 5) | Hugging Face |
| whisper-large-v3 (OpenAI) | multilingüe | no disponible | no disponible | 9,2 en habla leída; 30,5 en parlamentario | Hugging Face |

Frente a los modelos Whisper ajustados al catalán, este modelo destaca en habla parlamentaria (9,5 % frente a 15,5 % de BSC Whisper), en grabaciones mixtas catalán-castellano (11,0 % frente a 16,7 %) y en FLEURS y ValBal según la arena. En habla espontánea de vídeo en línea, AINA Whisper obtiene mejor WER (5,9 % frente a 8,1 %).

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohíbe el uso comercial. No es apta para productos o servicios de pago sin permiso adicional del autor.
- Es un fine-tune independiente, no un lanzamiento de Cohere; no hay garantía de soporte ni mantenimiento.
- El adaptador LoRA está fusionado en los pesos: no puede desactivarse y el modelo no puede comportarse como el base sin recargarlo.
- Sesgos conocidos: no se documentan sesgos específicos, pero los datos de entrenamiento son mayoritariamente catalán parlamentario, Common Voice y YouTube, lo que puede sesgar hacia esos dominios y registros.
- Riesgo de alucinación: no se documenta; en ASR, los modelos pueden insertar texto en silencios o audio ruidoso, aunque no hay datos específicos para este modelo.
- Limitaciones de idioma: el modelo se entrenó para catalán y castellano; no se documenta soporte para otras lenguas.
- Omission de muletillas y repeticiones por diseño: puede penalizar en evaluaciones con transcripciones literales y en aplicaciones forenses o de análisis de discurso que requieran verbatim.
- La comparativa con Whisper favorece a este modelo porque los datos de entrenamiento incluyen grabaciones de las mismas fuentes que varios conjuntos de test.
- El recuento de parámetros de la model card no está verificado; no deben sacarse conclusiones de tamaño o VRAM a partir del peso del repo.
- Solo 67 descargas y 0 likes en Hugging Face; comunidad y validación externa muy limitadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LzByte/cohere-transcribe-2.0-ca-v2
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Primera versión: https://huggingface.co/LzByte/cohere-transcribe-2.0-ca
- AINA Whisper: https://huggingface.co/projecte-aina/whisper-large-v3-ca-3catparla
- BSC Whisper: https://huggingface.co/BSC-LT/whisper-bsc-large-v3-cat
- Catalan ASR Arena: https://huggingface.co/spaces/BSC-LT/CATALAN-ASR-ARENA
- Modelo líder de la arena: https://huggingface.co/projecte-aina/stt_ca-es_conformer_transducer_large
- BSC-LT/whisper-3cat-balearic: https://huggingface.co/BSC-LT/whisper-3cat-balearic
- BSC-LT/faster-whisper-3cat-balearic: https://huggingface.co/BSC-LT/faster-whisper-3cat-balearic
