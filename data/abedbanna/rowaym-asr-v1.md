# abedbanna/Rowaym-ASR-v1

## Resumen

Rowaym-ASR-v1 es un modelo de reconocimiento automático del habla (ASR) para árabe, desarrollado por el usuario abedbanna. Se trata de un fine-tune del decodificador de CohereLabs/cohere-transcribe-2.0, entrenado mediante self-training con pseudo-etiquetas generadas por un sistema maestro sobre audio dialectal. El objetivo es mejorar el rendimiento en variedades dialectales del árabe (saudí, emiratí, egipcio, marroquí, argelino y hassaniya) sin degradar el rendimiento en árabe estándar moderno.

El modelo mantiene la misma arquitectura, tamaño (aproximadamente 2.147 millones de parámetros) y velocidad que su modelo base: es un único modelo que se decodifica en una pasada greedy. El encoder está congelado y es idéntico bit a bit al del modelo base; solo se ha fine-tuneado el decodificador mediante adaptadores de bajo rango (LoRA) que se han fusionado en los pesos finales. La licencia es Apache-2.0 y el idioma soportado es únicamente árabe (`ar`).

Su relevancia radica en que aborda una carencia conocida de los modelos ASR multilingües: el bajo rendimiento en dialectos árabes poco representados. Según la model card, el modelo obtiene una media de 19.81% WER y 7.25% CER en los seis conjuntos de test del Open Universal Arabic ASR Leaderboard, frente al 20.21% del modelo base evaluado en el mismo pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cohere ASR v2 (encoder-decoder transformer, base CohereLabs/cohere-transcribe-2.0) |
| Parametros totales | 2.147.268.983 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | árabe (`ar`), incluyendo dialectos (saudí, emiratí, egipcio, marroquí, argelino, hassaniya) y árabe estándar moderno |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del decodificador de CohereLabs/cohere-transcribe-2.0, un modelo ASR encoder-decoder. El encoder permanece congelado e idéntico bit a bit al del modelo base. El fine-tune se realizó únicamente sobre el decodificador mediante adaptadores de bajo rango (LoRA) con rango 32, α 64 y dropout 0.05, aplicados a las capas de self-attention, cross-attention y MLP del decodificador (88 capas, 7.08 millones de parámetros entrenables). Los adaptadores se fusionaron en los pesos finales, de modo que el modelo se carga igual que su base. El entrenamiento usó AdamW con learning rate 2e-4 y aproximadamente 240 segundos de audio por paso; los pesos publicados corresponden al checkpoint tras una pasada sobre los datos (paso 823), seleccionado por WER medio en tres conjuntos de desarrollo con transcripciones humanas fuera del benchmark.

El entrenamiento siguió un esquema de self-training con pseudo-etiquetas. Se recopilaron 51.9 horas de audio (30,068 clips de 0.5 a 30 s) de habla saudí, emiratí, egipcia, marroquí, argelina y hassaniya, además de emisión en árabe estándar moderno, procedentes de corpus públicos ajenos a los seis corpus del leaderboard. Un sistema maestro generó las etiquetas: cohere-transcribe-2.0 (8-best) y cohere-transcribe-2.0-nano (greedy y 8-best) propusieron candidatos, y cada uno se puntuó como log-probabilidad del decodificador más 0.5 veces la log-verosimilitud de un cabezal CTC propio sobre el encoder congelado. El mejor candidato se convirtió en el objetivo de entrenamiento. Frente a las transcripciones humanas de los corpus, las etiquetas del maestro tienen un 36.7% WER y la salida greedy del modelo base un 39.7%; la etiqueta difiere de la salida greedy en el 64% de los clips.

## Capacidades

- Reconocimiento automático del habla en árabe, con énfasis en variedades dialectales (saudí, emiratí, egipcio, marroquí, argelino, hassaniya) y árabe estándar moderno.
- Decodificación greedy en una sola pasada, con la misma velocidad y tamaño que el modelo base.
- Procesamiento de clips de audio de 0.5 a 30 segundos.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al árabe (`ar`).

## Casos de uso

- Transcripción de contenido audiovisual dialectal: el modelo puede transcribir podcasts, programas de televisión y vídeos de YouTube en dialectos saudí, emiratí, egipcio, marroquí o argelino, aprovechando que el fine-tune se centró en audio dialectal y de emisión.
- Subtitulado automático de medios de comunicación en árabe: con un WER medio de 19.81% y CER de 7.25% en los seis conjuntos del leaderboard, es adecuado para generar subtítulos preliminares que luego se revisan, especialmente en emisión en árabe estándar (MGB-2 con 7.96% WER).
- Análisis de llamadas o entrevistas en árabe dialectal: permite transcribir audio de atención al cliente o investigación cualitativa en variedades habladas, donde los modelos multilingües genéricos suelen degradarse.
- Indexación y búsqueda de archivos de audio: la transcripción de clips de hasta 30 segundos facilita la creación de índices de texto para búsqueda sobre archivos de audio en árabe.
- Sistemas de accesibilidad para hablantes de dialectos árabes: transcripción en tiempo casi real de voz a texto en aplicaciones de accesibilidad, dado que el modelo mantiene el tamaño y la velocidad del base.
- Evaluación comparativa de ASR dialectal: sirve como referencia o punto de partida para investigadores que trabajan en reconocimiento de habla árabe dialectal, ya que publica resultados detallados por conjunto de test en el Open Universal Arabic ASR Leaderboard.

## Benchmarks y rendimiento

Resultados publicados en la model card. El pipeline propio del autor usa los seis manifiestos de test del leaderboard completos (46,757 clips), `normalize_arabic_text`, WER a nivel de corpus (`eval.py`), decodificación greedy, idioma `ar` y como máximo 12 tokens nuevos por segundo de audio más 20.

| Test set | Clips | Modelo base (our run) | Rowaym-ASR-v1 WER | Rowaym-ASR-v1 CER | Con selección de candidatos |
|---|---|---|---|---|---|
| SADA | 6,189 | 27.33 | 27.00 | 12.87 | 25.97 |
| Common Voice 18 | 10,471 | 4.38 | 4.49 | 1.36 | 4.34 |
| MASC clean | 8,612 | 14.96 | 15.01 | 3.97 | 14.97 |
| MASC noisy | 9,394 | 22.85 | 22.71 | 6.81 | 22.60 |
| MGB-2 | 5,365 | 8.54 | 7.96 | 3.48 | 7.72 |
| Casablanca | 6,726 | 43.23 | 41.68 | 15.01 | 41.11 |
| **Media** | | 20.21 | **19.81** | 7.25 | 19.45 |

Referencias publicadas en el leaderboard (runs propios del leaderboard): AI71ai/Sirocco-ASR-v1 con 19.34 y CohereLabs/cohere-transcribe-2.0 con 19.96. La columna "con selección de candidatos" corresponde a un sistema multimodelo, no a este modelo por sí solo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 2.147 millones de parámetros y un repo de 4.3 GB en safetensors, la inferencia en fp16 requeriría del orden de 4-5 GB de VRAM, pero este dato no está confirmado en la model card.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo usa la librería `transformers` y está marcado como `endpoints_compatible` en el Hub. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: no disponible. La model card indica que mantiene "el mismo tamaño y velocidad que su base" y que se decodifica en una pasada greedy, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER medio (leaderboard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rowaym-ASR-v1 | 2.147.268.983 | no disponible | 19.81 (our run) | Apache-2.0 | Hugging Face |
| AI71ai/Sirocco-ASR-v1 | no disponible | no disponible | 19.34 (publicado) | no disponible | Hugging Face |
| CohereLabs/cohere-transcribe-2.0 | no disponible | no disponible | 19.96 (publicado); 20.21 (our run) | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la model card. No se dispone de datos de parámetros, contexto ni licencia de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El pipeline de evaluación del autor no es idéntico al del leaderboard: puntúa el modelo base en 20.21 frente al 19.96 publicado, con la mayor parte de la diferencia en Casablanca y SADA. La causa no se pudo determinar. Las comparaciones deben hacerse contra la columna "our run", no contra la fila publicada.
- La mejora se concentra en habla dialectal y de emisión: Casablanca −1.55, MGB-2 −0.58, SADA −0.33. Common Voice (+0.11) y MASC clean (+0.05) son ligeramente peores que el modelo base.
- Licencias del audio de entrenamiento: tres de los corpus usados tienen licencia no comercial y tres no declaran licencia en su página de dataset. El autor usó su audio para fine-tune pero no redistribuyó transcripciones ni audio. Los pesos se publican bajo Apache-2.0; los usuarios con requisitos estrictos de licencia deben tenerlo en cuenta.
- El cabezal CTC del maestro se entrenó con podcasts saudíes, televisión emiratí y vídeos de YouTube con subtítulos; la model card se interrumpe en este punto, por lo que no se dispone de la advertencia completa.
- El modelo solo soporta árabe (`ar`); no hay soporte multilingüe.
- No se documentan sesgos conocidos ni tasas de alucinación específicas.
- No se dispone de información sobre cuantizaciones, longitud de contexto ni requisitos de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abedbanna/Rowaym-ASR-v1
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Open Universal Arabic ASR Leaderboard: https://huggingface.co/spaces/elmresearchcenter/open_universal_arabic_asr_leaderboard
