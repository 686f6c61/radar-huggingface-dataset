# DarlingCat/whisper-tiny-ru-200h

## Resumen

`DarlingCat/whisper-tiny-ru-200h` es un ajuste fino de `openai/whisper-tiny` (39 millones de parámetros) especializado en reconocimiento automático del habla (ASR) en ruso. Lo publica el usuario DarlingCat en Hugging Face con licencia Apache 2.0 y está pensado para transcripción de baja latencia en CPU, dispositivos edge y GPUs ligeras.

El ajuste se realizó sobre aproximadamente 200 horas de audio en ruso (166.000 clips) procedentes de Common Voice 27.0, SOVA RuDevices y Sber Golos. El autor declara una reducción del WER global del 59,06 % del modelo base al 26,11 % en el conjunto de test combinado (3.000 clips), lo que supone una mejora relativa del 55,8 %.

Su relevancia radica en que demuestra que un modelo encoder-decoder de solo 39 millones de parámetros puede ofrecer transcripción en ruso utilizable sin infraestructura pesada, a costa de un WER todavía alto en dominios conversacionales y de dispositivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder seq2seq para speech-to-text) |
| Parametros totales | 37.760.640 (según metadatos del Hub; ~39M según la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por segmento (soporta chunking para audio largo) |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos en safetensors; el autor usa bfloat16 en GPU y float32 en CPU) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-tiny`, un transformer encoder-decoder con aproximadamente 39 millones de parámetros que procesa espectrogramas log-mel de 80 bins a 16 kHz mono y genera texto de forma autorregresiva. El ajuste fino mantiene la arquitectura original y adapta los pesos al ruso.

Los datos de entrenamiento suman unos 166.000 clips (~200,3 horas): 76.448 clips (109,0 horas) de Mozilla Common Voice 27.0 ruso con partición speaker-disjoint, 81.607 clips (~82,4 horas) de SOVA RuDevices (habla conversacional en vivo) y 7.993 clips (~8,95 horas) de Sber Golos (subconjunto crowd de 10 h). Se filtraron clips entre 0,5 s y 30,0 s. El entrenamiento usó AdamW (weight decay 0,01), learning rate 5e-5 en las épocas 1-2 y 1,5e-5 en la época 3, warmup lineal de 0,1, batch size 64 y precisión mixta bfloat16 sobre una NVIDIA L4 durante 3 épocas (7.785 pasos de optimizador). La model card no menciona RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Transcripción de voz a texto en ruso con marcas de tiempo opcionales (`return_timestamps`).
- Procesamiento de audio por segmentos de hasta 30 s y transcripción de audio largo mediante chunking con solapamiento.
- Traducción de voz al inglés mediante la tarea `translate` heredada de Whisper (el autor solo documenta `transcribe`).
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de visión, audio generativo ni modo de razonamiento explícito.
- No es multilingüe fuera del ruso: el ajuste está orientado únicamente a `ru`.

## Casos de uso

- Transcripción de notas de voz y audios de mensajería en ruso: el modelo procesa clips cortos en CPU o GPU ligera con baja latencia, adecuado para servicios de mensajería con volumen alto.
- Subtitulado y transcripción de reuniones en ruso: con chunking de 30 s y solapamiento de 5 s se pueden transcribir grabaciones largas en servidores modestos.
- Análisis de llamadas de atención al cliente en ruso: SOVA RuDevices y Sber Golos aportan habla conversacional y de dispositivos, lo que mejora el ajuste a este dominio frente al modelo base.
- Asistentes de voz embebidos en dispositivos edge: el tamaño de 0,5 GB en el repositorio y los 37,7M de parámetros permiten desplegarlo en hardware con poca memoria.
- Pipelines de investigación en ASR ruso: sirve como línea base ligera y reproducible para comparar con modelos mayores en el benchmark que reporta el autor.
- Indexación de archivos de audio en ruso: transcripción en lote para generar texto buscable a partir de un repositorio de grabaciones.

## Benchmarks y rendimiento

Datos declarados por el autor (decodificación greedy, `num_beams=1`, normalización cirílica con minúsculas, `ё` → `е`, sin puntuación). Los resultados están marcados como no verificados en el model-index.

| Dataset (test) | Muestras | WER base | WER ajustado | Reducción relativa | CER base | CER ajustado |
|---|---:|---:|---:|---:|---:|---:|
| Common Voice 27.0 (ru) | 1.000 | 42,10 % | 19,07 % | −54,7 % | 13,92 % | 5,70 % |
| Sber Golos | 1.000 | 71,16 % | 29,85 % | −58,1 % | 33,39 % | 9,72 % |
| SOVA RuDevices | 1.000 | 70,14 % | 31,54 % | −55,0 % | 40,89 % | 12,75 % |
| Macro promedio | 3.000 | 61,13 % | 26,82 % | −56,1 % | — | — |
| Micro promedio | 3.000 | 59,06 % | 26,11 % | −55,8 % | 27,04 % | 8,87 % |

Validación (1.300 clips): micro WER 26,41 %, macro WER 27,13 %, CER 9,21 %; Common Voice dev 21,45 %, Sber Golos dev 29,53 %, SOVA RuDevices dev 30,40 %.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 75 MB en bfloat16 (37,76M parámetros) más memoria del activación y del procesador; muy por debajo de 1 GB.
- GPU recomendadas: suficiente cualquier GPU con soporte bfloat16 o fp16; el autor entrenó en una NVIDIA L4. No se necesita A100 ni H100.
- Cabe en cualquier GPU de consumo (RTX 4090, series RTX 30/20, etc.) y también en CPU, tal como indica el propio autor.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition` o `AutoModelForSpeechSeq2Seq`), `torchaudio` para carga y remuestreo; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | Idiomas | Licencia | WER ruso reportado |
|---|---|---|---|---|---|
| DarlingCat/whisper-tiny-ru-200h | 37,76M | 30 s por segmento | Ruso | Apache 2.0 | 26,11 % (micro, conjunto propio) |
| openai/whisper-tiny (base) | ~39M | 30 s por segmento | Multilingüe | Apache 2.0 (según el repositorio base) | 59,06 % en el mismo conjunto |
| openai/whisper-small | ~244M | 30 s por segmento | Multilingüe | Apache 2.0 | No disponible en la información proporcionada |
| Modelos ASR rusos de mayor tamaño | No disponible | No disponible | Rüso/multilingüe | No disponible | No disponible |

La comparación con `whisper-small` y otras alternativas rusas no puede cuantificarse porque la información proporcionada no incluye resultados de esos modelos en el mismo benchmark.

## Limitaciones y advertencias

- Sesgos: no se documenta análisis de sesgo demográfico ni de acento; los datos provienen mayoritariamente de Common Voice y muestras de dispositivos, lo que puede sesgar hacia ciertos registros y acentos.
- Alucinación: como todo modelo Whisper, puede inventar texto en segmentos con silencio o ruido; no se documentan mecanismos de mitigación más allá de la decodificación greedy.
- Calidad: el WER de referencia ronda el 19-32 % según el corpus, lo que limita su uso en producción sin revisión humana en dominios conversacionales o de dispositivos.
- Idioma: únicamente ruso; no es fiable fuera de este idioma.
- Datos de benchmark no verificados: la model card marca todos los resultados como `verified: false` y provienen del propio autor; falta validación independiente en el leaderboard.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de origen (Common Voice, SOVA RuDevices, Sber Golos), que no se detallan en la ficha.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: poca comunidad y soporte limitado.

## Enlaces

- Hugging Face: https://huggingface.co/DarlingCat/whisper-tiny-ru-200h
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Common Voice 17.0 en Hugging Face (dataset citado): https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- SOVA RuDevices: https://huggingface.co/datasets/bond005/sova_rudevices
- Sber Golos 10h crowd: https://huggingface.co/datasets/bond005/sberdevices_golos_10h_crowd
