# Asbestoss/gemma-4-26B-A4B-tri-modal-mmproj

## Resumen

`Asbestoss/gemma-4-26B-A4B-tri-modal-mmproj` es un proyecto de la comunidad que amplía las capacidades multimodales de `google/gemma-4-26B-A4B-it` añadiendo entrada de audio nativa. El modelo base solo incluye visión y vídeo, mientras que la variante `google/gemma-4-E4B-it` sí incorpora un codificador de audio Conformer de 12 capas. Este repositorio combina ambos proyectores en un único archivo `mmproj.gguf` de 1,69 GiB compatible con `llama.cpp` sin modificar el código C++.

El trabajo, parte del proyecto "The Pantheon of Mind", injerta el codificador de audio de E4B sobre el modelo congelado 26B-A4B mediante un puente lineal de 1536 a 2816 dimensiones, entrenado en ocho fases desde Stage 0 hasta Stage 4c. El resultado es un modelo que procesa simultáneamente visión, vídeo y audio (reconocimiento de voz en inglés y checo, preguntas habladas y análisis de música). Es relevante porque demuestra que es posible extender un modelo multimodal cerrado con capacidades de audio sin reentrenar el modelo de lenguaje y con recursos modestos (una RTX 5090 portátil de 24 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer de 12 capas (audio) + proyector de visión Gemma 4 sobre un transformer MoE base |
| Parametros totales | 26B (modelo base, según ID); parámetros del mmproj no disponibles |
| Parametros activos | 4B (según convención A4B del modelo base); no verificado |
| Longitud de contexto | No disponible en la información; en el ejemplo de despliegue se usa `-c 16384` |
| Tipos de cuantizacion | El mmproj usa `--audio-dtype f16`; el modelo base se distribuye en `Q4_K_M` |
| Idiomas soportados | Inglés y checo para audio; el modelo base soporta múltiples idiomas (no detallados) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`mmproj.gguf`); el modelo base en GGUF cuantizado |

## Arquitectura y entrenamiento

El componente clave es un Conformer de audio de 12 capas tomado de `gemma-4-E4B-it`, conectado al modelo 26B-A4B congelado mediante el puente lineal de `gemma4a.cpp`: una RMSNorm seguida de una proyección `mm_soft_emb_norm_w` y `mm_input_proj_w` (1536 → 2816). El proyector de visión original de 26B-A4B se mantiene sin cambios. El modelo de lenguaje no se entrena en ninguna fase.

El entrenamiento progresó por ocho etapas. Las primeras (Stage 0 y 1) entrenaron solo el puente lineal, diagnosticando un límite de capacidad. En la fase Overfit-8 y Stage 2 se descongeló el codificador Conformer (capas 6–11), logrando el aprendizaje real de la voz. Stage 3, sobre A100 en INT8 con 9.600 fragmentos (17,2 horas), alcanzó un 3,05 % de WER en inglés cotidiano, pero el modelo era ciego a la música. Stage 4a y 4b v2 (gemma 4 en BF16) ajustaron el EOS con el token `<turn|>` y descongelaron todas las 12 capas del Conformer, logrando 0,0 % de WER en checo (2/2). Stage 4c, la versión final incluida aquí, se entrenó localmente con cuantización INT4 sobre RTX 5090 (300 pasos, 1.200 fragmentos): congeló las capas 0–5 y entrenó el puente y las capas 6–11. La distribución de datos fue 45 % EN limpio, 15 % ruido mecánico de 10–15 dB, 15 % checo, 15 % preguntas habladas y 10 % replay universal.

## Capacidades

- Reconocimiento de voz en inglés (limpio y con ruido mecánico de 10–15 dB) y en checo.
- Comprensión de preguntas habladas (audio→pregunta→respuesta).
- Análisis de características de música (estado de ánimo y tempo).
- Visión y vídeo, gracias al proyector original de 26B-A4B fusionado.
- Razonamiento cognitivo y respuestas de calidad (test de 24 y 50 preguntas).
- Terminación limpia de turno mediante el token especial `<turn|>` (sin fugas del literal `<end_of_turn>`).
- Compatibilidad con el endpoint `/v1/chat/completions` de formato OpenAI para entrada de audio en WAV base64.
- Modo thinking configurable (`enable_thinking`).
- Funcionamiento con herramientas de cuantización de `llama.cpp` y KV unificado para paralelismo.

## Casos de uso

- Asistentes de voz local: utilizar `llama-server` con el archivo mmproj y enviar WAV en base64 al endpoint de chat. El WER bajo (1,67 %–5 %) en inglés lo hace adecuado para interfaces habladas fiables.
- Transcripción con soporte de checo: la fase 4b alcanzó 0,0 % de WER en 2/2 muestras, útil para flujos de dictado o transcripción en checo sin modelos adicionales.
- Análisis de música: el entrenamiento sobre conjuntos como MusicCaps, AudioCaps y ClothoAQA permite clasificar estado de ánimo y tempo de audio, aplicable a recomendadores o etiquetado automático.
- Q&A hablado multirronda: la ventana de 16384 tokens del despliegue de referencia admite conversaciones de voz con historial de contexto.
- Aplicaciones on-device o portátiles: con 19,4 GiB de VRAM en una RTX 5090 portátil (24 GB) y tiempos de arranque de ~20 s, es viable en un portátil de gama alta para prototipos o asistentes personales.
- Análisis de vídeo con audio: la fusión de visión y audio permite revisar grabaciones donde importan tanto imágenes como sonido (por ejemplo, verificación de contenido).
- Pipelines de investigación sobre gemma 4: el mmproj como archivo GGUF se puede sustituir en despliegues existentes de llama.cpp sin recodificar, facilitando la evaluación comparada de etapas.

## Benchmarks y rendimiento

Resultados verificados por el autor sobre Gemma 4 26B-A4B con RTX 5090 portátil (24 GB) y sin LoRAs:

| Métrica | Stage 3 | Stage 4b v2 | Stage 4c (este archivo) |
|---|---|---|---|
| Arranque y VRAM estable (`llama-server`) | 18,95 s · 19.394 MiB | 20,42 s · 19.394 MiB | 19,86 s · 19.394 MiB |
| Test cognitivo de 24 preguntas | 24/24 (2,4 s) | 24/24 (2,4 s) | 24/24 (100 %, 2,5 s) |
| Batería de 50 preguntas | 46/50 | 46/50 | 46/50 (92 %, Δ 0,0 %) |
| ASR EN cotidiano (6 frases) | 3,05 % WER | 6,11 % WER | 1,67 % WER (5/6 perfectas) |
| ASR EN limpio (4 frases) | 14,58 % WER | 16,67 % WER | 5,00 % WER |

Otros datos del entrenamiento: Stage 3 con 9.600 clips y 17,2 h en A100 INT8; Stage 4b v2 con 0,0 % de WER en checo (2/2); Stage 4c con 300 pasos, 1.200 clips y 116,8 min locales en RTX 5090 INT4. Loss EMA en Stage 4c: 0,566 → 0,842, con valores por dominio EN 0,509, ruido 0,522, checo 0,546 y Q&A 0,776. No se publican resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estable medida en el despliegue de referencia: 19.394 MiB (~19,4 GiB) con `-c 16384 --parallel 2 --kv-unified --flash-attn on`.
- GPU utilizada por el autor: RTX 5090 portátil de 24 GB; también cuantizaciones INT4 e INT8 en Colab L4 y A100 durante el entrenamiento.
- Con cuantizaciones INT4 del base, cabe en GPUs consumer de 24 GB (RTX 4090, RTX 5090).
- Despliegue con `llama-server` de `llama.cpp` build b13683+; opciones de `--audio-dtype f16` y `12/12 conv_dw F32`.
- Latencia de arranque ~20 s; test de 24 preguntas en 2,5 s y de 50 en 5,3 s.
- No se dispone de estimaciones de throughput en tokens por segundo ni datos para GPUs de menos de 24 GB.

## Comparativa con modelos similares

| Modelo | Modalidades | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `google/gemma-4-26B-A4B-it` | Visión, vídeo | 26B (4B activos) | No disponible | Apache-2.0 | Hugging Face |
| `google/gemma-4-E4B-it` | Visión, audio (Conformer 12 capas) | E4B (no disponible) | No disponible | Apache-2.0 | Hugging Face |
| `Asbestoss/gemma-4-26B-A4B-tri-modal-mmproj` | Visión, vídeo, audio | 26B (4B activos) + mmproj | Uso en 16384 | Apache-2.0 | Hugging Face |

La ventaja diferencial de este proyecto es la triple modalidad con el tamaño y rendimiento cognitivo del 26B-A4B, sin ediciones de código en `llama.cpp`. No se dispone de datos de rendimiento comparativo de los modelos base en estos benchmarks.

## Limitaciones y advertencias

- El modelo de lenguaje 26B-A4B permanece congelado; el rendimiento en tareas nuevas depende del proyector y del Conformer, que fueron entrenados con pocos datos (Stage 4c con 300 pasos).
- El ASR en checo solo se verificó con 2 muestras (0,0 % WER), lo que no permite generalizar.
- La cuantización INT4 usada en Stage 4c puede afectar negativamente a la calidad de audio en comparación con BF16.
- No se han publicado evaluaciones estándar (MMLU, HumanEval, etc.); el test cognitivo de 24/50 preguntas es propio del autor.
- Riesgo de alucinación no evaluado o documentado en la información disponible.
- Existe un leve drift en inglés en la fase 4b (6,11 %) y no se garantiza una latencia mínima más allá de los datos de arranque.
- Para usarlo hay que disponer de la cuantización GGUF del base y el archivo mmproj; no se incluye el modelo base completo en este repo (1,8 GB).
- Licencia Apache-2.0 permite uso comercial, pero es responsabilidad del usuario verificar cookies, sesgos y atribuciones de los datasets empleados.
- No se especifican límites de contexto del modelo original, por lo que la ventana de 16384 es solo un ejemplo de configuración del despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Asbestoss/gemma-4-26B-A4B-tri-modal-mmproj
- Proyecto The Pantheon of Mind: https://github.com/luco-ship-it/pantheon-of-mind
- Modelo base principal: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo base secundario (audio Conformer): https://huggingface.co/google/gemma-4-E4B-it
- Datasets citados: `MLCommons/peoples_speech`, `openslr/librispeech_asr`, `parler-tts/mls_eng_10k`, `PolyAI/minds14`, `agkphysics/AudioSet`, `CLAPv2/MusicCaps`, `OpenSound/AudioCaps`, `CLAPv2/ClothoAQA`
- No se encontraron papers, demos ni blogs adicionales en la información disponible.
