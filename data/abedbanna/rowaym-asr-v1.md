# abedbanna/Rowaym-ASR-v1

## Resumen

Rowaym-ASR-v1 es un modelo de reconocimiento automatico del habla (ASR) para arabe, desarrollado por el usuario abedbanna. Se construye a partir de CohereLabs/cohere-transcribe-2.0, cuyo decodificador se ha ajustado mediante autoentrenamiento (self-training) sobre audio dialectal, manteniendo el codificador congelado e identico al modelo base. El resultado es un unico modelo que se decodifica en una sola pasada greedy, con el mismo tamano y velocidad que su base.

El modelo aborda el problema del reconocimiento de arabe dialectal, donde los sistemas genericos rinden peor que en arabe estandar moderno. Para ello utiliza etiquetas generadas por un sistema profesor (pseudo-labeling) sobre 51,9 horas de audio de dialectos saudies, emiraties, egipcios, marroquies, argelinos y hassaniya, ademas de locucion en arabe estandar. Con 2.147 millones de parametros, se distribuye en formato safetensors bajo licencia Apache-2.0.

Su relevancia radica en una mejora medida sobre el modelo base en la Open Universal Arabic ASR Leaderboard: 19,81 % WER / 7,25 % CER de media frente a 20,21 % del base en el mismo pipeline, con ganancias concentradas en dialecto y locucion (Casablanca, MGB-2, SADA).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (base CohereLabs/cohere-transcribe-2.0), decodificador ajustado |
| Parametros totales | 2.147.268.983 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limite de 12 tokens nuevos por segundo de audio + 20 en la evaluacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar), incluido arabe dialectal |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder-decoder de tipo transformer para reconocimiento del habla. El codificador se mantiene congelado y bit-identico al del modelo base; solo se ajusta el decodificador mediante adaptadores de bajo rango (rank 32, alpha 64, dropout 0,05) aplicados a las capas de self-attention, cross-attention y MLP del decodificador: 88 capas y 7,08 M parametros entrenables. Los adaptadores se fusionan en los pesos finales, de modo que el modelo se carga igual que su base. El entrenamiento usa AdamW con tasa de aprendizaje 2e-4 y unos 240 s de audio por paso; se publica el checkpoint tras una pasada sobre los datos (paso 823), elegido por WER medio en tres conjuntos de desarrollo con transcripciones humanas externos al benchmark (600 clips najdi, 160 clips de MediaSpeech y un conjunto de podcasts saudies).

La innovacion principal es el uso de autoentrenamiento con pseudo-etiquetas: un sistema profesor formado por cohere-transcribe-2.0 (8-best) y cohere-transcribe-2.0-nano (greedy y 8-best) propone candidatos, cada uno puntuado como log-probabilidad del decodificador + 0,5 x log-verosimilitud de una cabeza CTC propia sobre el codificador congelado; el mejor candidato se convierte en objetivo de entrenamiento. Las etiquetas del profesor tienen 36,7 % WER frente a las transcripciones humanas (frente al 39,7 % de la salida greedy del base) y difieren de la salida greedy en el 64 % de los clips. Se usaron 51,9 horas (30.068 clips de 0,5-30 s) de corpus publicos ajenos a los seis conjuntos de test del leaderboard, eliminando clips cuyo texto coincidia con transcripciones de test.

## Capacidades

- Reconocimiento automatico del habla en arabe, con enfasis en dialectos (saudi, emirati, egipcio, marroqui, argelino, hassaniya) y arabe estandar moderno de locucion.
- Decodificacion greedy en una sola pasada, con el mismo coste computacional que el modelo base.
- Transcripcion de audio de 0,5 a 30 s por clip en el regimen de entrenamiento.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.
- Capacidad multilingue limitada al arabe (etiqueta de idioma ar).

## Casos de uso

- Transcripcion de medios de comunicacion en arabe: el modelo mejora el WER en locucion (MGB-2, 7,96 % frente a 8,54 % del base) y resulta adecuado para subtitular programas de television y radio.
- Subtitulado de contenido dialectal del Golfo y el Magreb: las ganancias en Casablanca (-1,55 puntos de WER) y SADA (-0,33) lo hacen util para plataformas que emiten series y podcasts en dialecto.
- Generacion de transcripciones para mineria de datos de audio: permite convertir archivos de audio en texto para busqueda, indexacion y analisis posterior en corpus arabes.
- Sistemas de atencion al cliente con voz: integrado en un pipeline ASR previo a un LLM, transcribe llamadas en dialecto para su analisis y clasificacion.
- Investigacion en ASR dialectal: sirve como punto de partida y referencia para experimentos de autoentrenamiento y pseudo-etiquetado en arabe.
- Archivado y documentacion de entrevistas o programas de television regionales: su manejo de audio de 0,5-30 s encaja con la segmentacion habitual de emisiones.

## Benchmarks y rendimiento

Resultados sobre los seis conjuntos de test de la Open Universal Arabic ASR Leaderboard (46.757 clips, decodificacion greedy, idioma ar, maximo 12 tokens nuevos por segundo de audio + 20):

| Test set | Clips | Base, nuestra ejecucion (WER) | Rowaym-ASR-v1 WER | Rowaym-ASR-v1 CER |
|---|---|---|---|---|
| SADA | 6.189 | 27,33 | 27,00 | 12,87 |
| Common Voice 18 | 10.471 | 4,38 | 4,49 | 1,36 |
| MASC clean | 8.612 | 14,96 | 15,01 | 3,97 |
| MASC noisy | 9.394 | 22,85 | 22,71 | 6,81 |
| MGB-2 | 5.365 | 8,54 | 7,96 | 3,48 |
| Casablanca | 6.726 | 43,23 | 41,68 | 15,01 |
| **Media** | | 20,21 | **19,81** | 7,25 |

Para referencia, las filas publicadas por el leaderboard (sus propias ejecuciones): AI71ai/Sirocco-ASR-v1 19,34 y CohereLabs/cohere-transcribe-2.0 19,96. El autor advierte que su pipeline no es identico al del leaderboard (puntua el base en 20,21 frente a 19,96 publicado) y recomienda comparar contra la columna "nuestra ejecucion".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 2.147 millones de parametros, en fp16 el peso ronda los 4,3 GB, por lo que en consumer GPU de 8 GB o mas cabria con margen para activaciones.
- GPU recomendadas: no disponibles de forma explicita; por tamano, una RTX 4090 o superior es suficiente, y A100/H100 para mayor throughput.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 8 GB o mas de VRAM (estimacion por tamano, no confirmada por el autor).
- Opciones de despliegue: no documentadas en la informacion disponible; al cargar como su base, deberia funcionar con los mismos runners que CohereLabs/cohere-transcribe-2.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER medio (leaderboard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rowaym-ASR-v1 | 2.147 M | no disponible | 19,81 (nuestra ejecucion) | Apache-2.0 | Hugging Face |
| CohereLabs/cohere-transcribe-2.0 | no disponible | no disponible | 19,96 (publicado) | no disponible | Hugging Face |
| AI71ai/Sirocco-ASR-v1 | no disponible | no disponible | 19,34 (publicado) | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo empeora ligeramente respecto al base en Common Voice 18 (+0,11 WER) y MASC clean (+0,05), por lo que no es una mejora uniforme.
- El pipeline de evaluacion del autor difiere del oficial del leaderboard; las cifras no son directamente comparables con las filas publicadas.
- Las etiquetas de entrenamiento son generadas por maquina (36,7 % WER frente a transcripciones humanas), lo que puede propagar errores del profesor.
- Licencias del audio de entrenamiento: tres corpus usados son de uso no comercial (MIXAT CC BY-NC-SA 4.0, Darija Algerienne CC BY-NC 4.0, hassaniya CC BY-NC 4.0) y tres no declaran licencia en su pagina; los pesos se publican como Apache-2.0, pero usuarios con requisitos estrictos de licencia deben tenerlo en cuenta.
- La cabeza CTC auxiliar del profesor se entreno con podcasts saudies, television emirati y videos de YouTube subtitulados, algunos de canales que tambien aparecen en MASC.
- Solo soporta arabe; no se documentan capacidades multilingues ni de otro tipo.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abedbanna/Rowaym-ASR-v1
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo nano del profesor: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo arabe del profesor: https://huggingface.co/CohereLabs/cohere-transcribe-arabic-07-2026
- Open Universal Arabic ASR Leaderboard: https://huggingface.co/spaces/elmresearchcenter/open_universal_arabic_asr_leaderboard
