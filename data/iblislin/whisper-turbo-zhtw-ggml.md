# iblislin/whisper-turbo-zhtw-ggml

## Resumen

whisper-turbo-zhtw es un modelo de reconocimiento automático del habla (ASR) especializado en mandarín de Taiwán (zh-TW) con soporte de code-switching chino-inglés, desarrollado por el usuario iblislin. Se construye sobre `openai/whisper-large-v3-turbo` (un Whisper large-v3 con decodificador reducido a 4 capas) mediante ajuste fino con LoRA de rango 32 y alpha 64, fusionado de vuelta en el modelo base y convertido a los formatos CTranslate2 float16 y GGML para whisper.cpp.

El modelo está pensado para dictado por voz en escritorio: la aplicación WhisperNib (Windows/Linux) lo usa para transcribir fragmentos cortos de habla y pegarlos en la ventana activa, con vocabulario técnico y palabras en inglés intercaladas. La revisión actual es r6, que se entrenó exclusivamente con voz humana real (Common Voice zh-TW, NTUML2021 y grabaciones del mantenedor, unas 69,9 horas de audio único) y sustituye a r4, que incluía voz sintética.

Su relevancia radica en que ofrece una alternativa afinada y ligera (decodificador de 4 capas, ejecutable en CPU con whisper.cpp) para un nicho poco cubierto: dictado en mandarín taiwanés con mezcla de inglés, con métricas de CER publicadas junto a intervalos de confianza bootstrap y comparaciones pareadas frente a r4, al Whisper original y a Breeze-ASR-25.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) con decodificador de 4 capas; ajuste fino con LoRA (rank 32, alpha 64) fusionado en el modelo base |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper) |
| Tipos de cuantizacion | GGML (se distribuye al menos q8_0, `ggml-whisper-turbo-zhtw-r6-q8_0.bin`); CTranslate2 float16 en el repo hermano `whisper-turbo-zhtw-ct2` |
| Idiomas soportados | zh (mandarín de Taiwán) y en (code-switching chino-inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGML (whisper.cpp) y CTranslate2 (faster-whisper) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un Whisper large-v3 cuyo decodificador se reduce de 32 a 4 capas. Sobre esa base se aplicó un ajuste fino con LoRA (rank 32, alpha 64), se fusionaron los adaptadores en los pesos del modelo y se convirtió el resultado a CTranslate2 float16 y a GGML para whisper.cpp. Cada ronda de entrenamiento (r3.2, r4, r6) parte de nuevo del modelo base, no de los pesos de la ronda anterior.

La ronda r6 se entrenó con 76.065 filas (69,9 horas de audio único) procedentes de Common Voice zh-TW, NTUML2021 y 846 grabaciones del mantenedor, sin voz sintética. A esas etiquetas se añadieron 28.601 segmentos de Common Voice 25 cuyo texto se obtuvo por consenso entre dos modelos. La receta incluye pérdida auxiliar CTC, SpecAugment, dropout 0,1, weight decay 0,05, tasa de aprendizaje coseno y selección del checkpoint por rendimiento en dev, durante 3.566 pasos. Se verificó que no hubiera solapamiento de audio, transcripciones ni hablantes entre entrenamiento y evaluación (incluido el test completo de Common Voice zh-TW, 4.982 segmentos de 1.210 hablantes). También se entrenó una variante r6-B con destilación de logits que no mejoró los resultados y no se publicó.

## Capacidades

- Reconocimiento automático del habla en mandarín de Taiwán (zh-TW) para dictado de frases cortas.
- Code-switching chino-inglés: maneja palabras y términos técnicos en inglés intercalados en frases en mandarín.
- Soporte de hotwords (listas de vocabulario personalizadas) para sesgar la decodificación hacia términos concretos; es el modo de uso previsto en la aplicación.
- Decodificación con marcas de tiempo y modo beam search (beam 5 en la evaluación).
- Ejecución offline en CPU mediante whisper.cpp (formato GGML) y en GPU/CPU mediante faster-whisper (CTranslate2 float16).
- No dispone de capacidades de visión, audio general, tool calling ni razonamiento multi-paso: es un modelo exclusivamente ASR.

## Casos de uso

- Dictado por voz en escritorio: integrado en WhisperNib (Windows/Linux), el usuario pulsa un atajo, habla y el texto se pega en la ventana activa; el modelo está optimizado para clips cortos con vocabulario técnico y hotwords.
- Transcripción de reuniones o notas en mandarín taiwanés con términos en inglés: el soporte de code-switching evita tener que cambiar de idioma manualmente en cada frase.
- Subtitulado y transcripción de contenido audiovisual en zh-TW: la salida con marcas de tiempo permite generar subtítulos sincronizados.
- Procesamiento por lotes de grabaciones en servidor: el formato CTranslate2 float16 con faster-whisper permite transcribir archivos en GPU (la evaluación se hizo en una Tesla V100, batch 1).
- Aplicaciones de accesibilidad: entrada de texto por voz para usuarios con dificultades motoras en entornos sin conexión, gracias a la variante GGML ejecutable en CPU.
- Investigación en ASR para lenguas sin recursos: el modelo y sus métricas con intervalos de confianza sirven como punto de partida reproducible para afinar Whisper en variedades regionales del chino.
- Transcripción de clips de hasta 30 segundos en pipelines de voz a texto: es el rango donde el modelo muestra su mejor comportamiento (CER de 5,08 % en Common Voice zh-TW con hotwords).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), CER en % con intervalo de confianza del 95 % bootstrap, decodificación con faster-whisper (CTranslate2 float16), beam 5, idioma zh, sin VAD y con marcas de tiempo. "Con hotwords" corresponde al uso real en la aplicación.

| Evaluacion (segmentos) | r6 con hotwords | r6 sin hotwords |
|---|---|---|
| Common Voice 17.0 zh-TW test, muestra de 300 clips | 5,08 [3,88-6,33] | 5,12 [3,92-6,31] |
| formosaspeech, clips de hasta 30 s (99) | 12,28 [10,37-14,31] | 12,26 [10,41-14,26] |
| Conjunto de dictado del mantenedor, 50 clips privados | 3,34 [2,28-4,74] | 3,82 [2,50-5,72] |

Comparación sin hotwords (no pareada) frente a otros modelos:

| Evaluacion | r6 | Whisper large-v3-turbo original | Breeze-ASR-25 |
|---|---|---|---|
| Dictado del mantenedor (50) | 3,82 [2,50-5,72] | 4,90 [3,62-6,48] | 3,82 [2,38-5,56] |
| Common Voice zh-TW test (300) | 5,12 [3,92-6,31] | 9,87 [7,90-11,93] | 7,75 [5,81-9,85] |
| formosaspeech, hasta 30 s (99) | 12,26 [10,41-14,26] | 9,47 [7,78-11,35] | 8,73 [7,14-10,43] |

Notas del autor: en formosaspeech (hasta 30 s) r6 es peor que el Whisper original en 2,79 puntos (diferencia pareada [1,61-4,02]), una regresión que ya existía en r4. Frente a r4, r6 mejora en Common Voice (1,83 puntos con hotwords, 1,62 sin) y en el dictado del mantenedor con hotwords (1,15 puntos), pero no muestra mejora en formosaspeech de hasta 30 s. En formosaspeech completo (300 clips, sin hotwords) r6 obtiene 25,00 frente a 27,91 de r4.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El tamaño del repositorio es de 7,5 GB (incluye varias revisiones y formatos); el archivo GGML q8_0 concreto debe consultarse en el repo.
- GPU recomendadas: la evaluación se realizó en una Tesla V100 con faster-whisper (CTranslate2 float16), batch 1. No se publican datos para otras GPU.
- GPU de consumo: no disponible; al ser un modelo Whisper large-v3-turbo con decodificador de 4 capas, la variante GGML está pensada para ejecutarse en CPU con whisper.cpp, aunque no se detallan requisitos concretos.
- Opciones de despliegue: whisper.cpp (formato GGML, descarga con `hf download iblislin/whisper-turbo-zhtw-ggml ggml-whisper-turbo-zhtw-r6-q8_0.bin --revision r6`) y faster-whisper/CTranslate2 (repositorio hermano `iblislin/whisper-turbo-zhtw-ct2`).
- Latencia y throughput: el autor indica que la tasa de tiempo real (RTF) de r6 y r4 es prácticamente idéntica en V100 con batch 1, pero no se incluyen cifras concretas en la información disponible.

## Comparativa con modelos similares

| Modelo | Base | Decodificador | Contexto de audio | CER Common Voice zh-TW (300) | CER formosaspeech ≤30 s (99) | Licencia |
|---|---|---|---|---|---|---|
| whisper-turbo-zhtw r6 | Whisper large-v3-turbo + LoRA | 4 capas | 30 s por segmento | 5,12 (sin hotwords) | 12,26 | Apache 2.0 |
| Whisper large-v3-turbo original | OpenAI | 4 capas | 30 s por segmento | 9,87 | 9,47 | MIT (según OpenAI) |
| Breeze-ASR-25 | no disponible en la información | no disponible | no disponible | 7,75 | 8,73 | no disponible en la información |

r6 supera claramente al Whisper original y a Breeze-ASR-25 en Common Voice zh-TW, pero queda por detrás de ambos en formosaspeech con clips de hasta 30 segundos. En el conjunto de dictado privado del mantenedor, los tres modelos presentan intervalos solapados y no se distinguen.

## Limitaciones y advertencias

- El modelo está especializado en mandarín de Taiwán y code-switching con inglés; no se declara soporte para otras variedades del chino ni para otros idiomas.
- En formosaspeech (clips de hasta 30 s) rinde peor que el Whisper large-v3-turbo original (12,26 frente a 9,47), una regresión heredada de la ronda r4.
- En grabaciones largas de más de 30 segundos, el uso directo con faster-whisper sin limitar el contexto produjo 39,3 de CER y texto corrupto en 26 de 80 clips; el autor recomienda limitar hotwords y texto previo a unos 223 tokens, como hace la aplicación.
- La mejora de r6 sobre r4 en el dictado del mantenedor solo se demuestra con hotwords activados; sin hotwords la diferencia no es significativa.
- Los resultados son de un único entrenamiento con una sola semilla; no se ha medido la variabilidad entre semillas.
- Los benchmarks son declarados por el autor y no están verificados (`verified: false`).
- La lista de hotwords usada en la evaluación es privada y no se publica, por lo que la reproducibilidad de esas cifras es limitada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base de OpenAI.
- No se dispone de datos sobre sesgos, tasas de alucinación en dominios no evaluados ni rendimiento fuera del mandarín taiwanés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iblislin/whisper-turbo-zhtw-ggml
- Versión CTranslate2: https://huggingface.co/iblislin/whisper-turbo-zhtw-ct2
- Aplicación WhisperNib: https://github.com/iblislin/whisper-nib
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Dataset formosaspeech: https://huggingface.co/datasets/MediaTek-Research/formosaspeech
