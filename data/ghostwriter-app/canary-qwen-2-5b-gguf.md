# ghostwriter-app/canary-qwen-2.5b-gguf

## Resumen

Canary-Qwen-2.5B es un modelo de reconocimiento automatico del habla (ASR) en ingles desarrollado por NVIDIA, publicado originalmente como `nvidia/canary-qwen-2.5b`. La ficha que nos ocupa, `ghostwriter-app/canary-qwen-2.5b-gguf`, es una conversion a formato GGUF del modelo original, empaquetada para su uso con el runtime `transcribe.cpp` (derivado de llama.cpp especializado en audio). El modelo combina un codificador de audio FastConformer de 32 capas con un LM causal Qwen3-1.7B de 28 capas mediante inyeccion de tokens de audio en una posicion centinela del prompt, siguiendo el paradigma SALM (Speech-Augmented Language Model).

El modelo resuelve el problema de la transcripcion de voz a texto offline en ingles con puntuacion y mayusculas (PnC), alcanzando un WER del 1,63 % en LibriSpeech test-clean, practicamente identico al 1,60 % publicado por NVIDIA. Su relevancia actual radica en que ofrece calidad de estado del arte en un paquete de 2,53 mil millones de parametros que cabe en GPUs de consumo y en CPU, con cuantizaciones que van desde 1,74 GB (Q4_K_M) hasta 5,08 GB (BF16/F16). Es un modelo solo para ingles, sin streaming, sin timestamps y sin deteccion de idioma, lo que acota claramente su nicho de aplicacion.

Esta conversion GGUF mantiene la licencia CC-BY-4.0 del modelo base y esta validada contra la referencia NeMo SALM 2.7.3. No obstante, el repositorio tiene cero descargas y cero likes en el momento de la consulta, y los enlaces de descarga del README apuntan a un repositorio distinto (`handy-computer/canary-qwen-2.5b-gguf`), lo que conviene verificar antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SALM (Speech-Augmented Language Model): FastConformer (32 capas, d_model=1024) + Qwen3-1.7B causal LM (28 capas, hidden_size=2048) |
| Parametros totales | 2.533.757.456 (2,53 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (libreria transcribe.cpp) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SALM: un codificador FastConformer de 32 capas con `d_model=1024` procesa el audio de entrada y genera embeddings que se inyectan como tokens de audio en una posicion centinela del prompt de un LM causal Qwen3-1.7B (28 capas, `hidden_size=2048`). La decodificacion es greedy. El modelo opera en dos modos: modo ASR (solo transcribe, sin retener capacidades de razonamiento) y modo LLM (conserva las capacidades del Qwen3 subyacente para postprocesar el transcript, por ejemplo resumirlo o responder preguntas sobre el, aunque en ese modo ya no "entiende" el audio crudo, solo el texto).

La model card de esta conversion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponderia a la model card original de NVIDIA, que no se reproduce completa en la informacion disponible. La innovacion tecnica destacable es la inyeccion de tokens de audio en un LM preentrenado, que permite reutilizar las capacidades linguisticas de Qwen3 para producir transcripciones con puntuacion y mayusculas. La conversion GGUF fue validada contra la referencia NeMo SALM 2.7.3 en el commit `6f6c699` de transcribe.cpp el 2026-05-16, partiendo del commit `b1469e1` del modelo original fijado el 2026-05-15.

## Capacidades

- Transcripcion de voz a texto en ingles con puntuacion y mayusculas (PnC).
- Entrada: audio WAV mono a 16 kHz; salida: transcript mediante decodificacion greedy.
- Modo ASR: transcripcion pura, sin capacidades de razonamiento.
- Modo LLM: conserva las capacidades del Qwen3-1.7B para postprocesar el transcript (resumen, preguntas sobre el texto).
- No soporta streaming (`streaming: false`).
- No soporta traduccion (`translate: false`).
- No soporta deteccion de idioma (`lang_detect: false`).
- No genera timestamps (`timestamps: none`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible en modo ASR.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: modo dual ASR/LLM segun la model card original.

## Casos de uso

- Transcripcion offline de reuniones y entrevistas: el modelo procesa WAV mono a 16 kHz y devuelve texto con puntuacion y mayusculas, adecuado para generar actas en local sin enviar audio a la nube.
- Subtitulado de contenido audiovisual en ingles: aunque no genera timestamps, puede transcribir el audio completo y alinearse posteriormente con herramientas externas de forced alignment.
- Dictado y notas de voz: con cuantizacion Q4_K_M (1,74 GB) cabe en equipos modestos y permite transcripcion en CPU con un RTF de 2,51 en un Ryzen 4750U.
- Postprocesado de transcripts en modo LLM: reutilizando el Qwen3-1.7B subyacente, se puede resumir o consultar el texto transcrito en el mismo modelo.
- Pipelines de accesibilidad: generacion de subtitulos para videos educativos o institucionales en ingles con calidad de estado del arte (WER 1,63 % en LibriSpeech test-clean).
- Procesamiento por lotes en servidor: con GPU Apple M4 y backend Metal alcanza un RTF de 42,43, lo que permite transcribir grandes volumenes de audio en poco tiempo.
- Investigacion en ASR: servir como referencia reproducible para comparar tecnicas de cuantizacion GGUF frente al modelo NeMo original.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| LibriSpeech test-clean (2.620 utterances) | WER BF16 | 1,63 % |
| LibriSpeech test-clean | WER F16 | 1,63 % |
| LibriSpeech test-clean | WER Q8_0 | 1,63 % |
| LibriSpeech test-clean | WER Q6_K | 1,63 % |
| LibriSpeech test-clean | WER Q5_K_M | 1,63 % |
| LibriSpeech test-clean | WER Q4_K_M | 1,63 % |
| FLEURS en | WER Q8_0 | 3,58 % |
| Referencia NeMo SALM 2.7.3 (misma maquina, CPU torch, dither=0.0, greedy) | WER LibriSpeech test-clean | 1,61 % (IC 95 % bootstrap: [1,47 %, 1,75 %]) |
| Publicado por NVIDIA | WER LibriSpeech test-clean | 1,60 % |

Rendimiento (RTF, mayor es mejor):

| Hardware | Backend | RTF |
|---|---|---|
| Apple M4 Max | CPU | 10,03 |
| Apple M4 Max | Metal | 42,43 |
| AMD Ryzen 4750U | CPU | 2,51 |
| AMD Ryzen 4750U | Vulkan | 3,98 |

Las diferencias por utterance frente a la referencia se atribuyen a ruido a nivel de token consistente con la precision de pesos BF16 (homofonos, cambios en fronteras de palabra, sustituciones de palabras funcionales). Reproducible con `scripts/wer/run.py` y `scripts/wer/score.py`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB con Q4_K_M (1,74 GB de pesos), unos 3 GB con Q8_0 (2,80 GB) y en torno a 5,5 GB con BF16/F16 (5,08 GB), mas overhead de contexto y buffers de audio.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones bajas; A100/H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3060 (12 GB), RTX 4060, RTX 4090, y en Apple Silicon con Metal.
- Opciones de despliegue: `transcribe.cpp` (runtime especifico para este GGUF). No se menciona soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: RTF de 42,43 en Metal (M4 Max), 10,03 en CPU (M4 Max), 3,98 en Vulkan y 2,51 en CPU (Ryzen 4750U). El modelo original reporta 418 RTFx segun NVIDIA.
- Requiere audio de entrada WAV mono a 16 kHz; conversion previa con ffmpeg si es necesario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| canary-qwen-2.5b (GGUF, esta ficha) | 2,53 B | no disponible | 1,63 % | CC-BY-4.0 | GGUF para transcribe.cpp |
| nvidia/canary-qwen-2.5b (original) | 2,5 B | no disponible | 1,60 % | CC-BY-4.0 | NeMo, pesos originales |
| Whisper large-v3 | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada; la comparativa con Whisper u otros ASR no puede completarse con cifras verificadas.

## Limitaciones y advertencias

- Solo ingles: no soporta otros idiomas ni deteccion de idioma.
- No soporta streaming: requiere el audio completo antes de transcribir.
- No genera timestamps: inutil para subtitulado sincronizado sin postproceso externo.
- No traduce: solo transcribe en el idioma de entrada.
- En modo ASR no retiene capacidades de razonamiento del LLM; en modo LLM no procesa audio crudo, solo el transcript.
- Riesgo de alucinacion y errores en audio con ruido, acentos no nativos o vocabulario tecnico; el WER de 1,63 % corresponde a LibriSpeech test-clean, un corpus limpio de lectura.
- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo entrenado principalmente con corpus de lectura en ingles, puede degradarse con variedades dialectales.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; conviene revisar los terminos completos en la model card original de NVIDIA.
- El repositorio tiene cero descargas y cero likes, y los enlaces de descarga del README apuntan al repositorio `handy-computer/canary-qwen-2.5b-gguf`, no al de `ghostwriter-app`; verificar la procedencia antes de usar en produccion.
- Requiere compilar transcribe.cpp desde fuente; no hay paquete binario distribuido en la informacion disponible.
- El modelo base esta fijado al commit `b1469e1` (2026-05-15); cambios posteriores en el modelo original no estan reflejados.

## Enlaces

- Repositorio Hugging Face de esta conversion: https://huggingface.co/ghostwriter-app/canary-qwen-2.5b-gguf
- Modelo base original: https://huggingface.co/nvidia/canary-qwen-2.5b
- Commit del modelo base: https://huggingface.co/nvidia/canary-qwen-2.5b/commit/b1469e1
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validacion: https://github.com/handy-computer/transcribe.cpp/tree/6f6c699
- Documentacion del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/canary-qwen-2.5b.md
- Repositorio de descargas referenciado en el README: https://huggingface.co/handy-computer/canary-qwen-2.5b-gguf
- Licencia: https://huggingface.co/handy-computer/canary-qwen-2.5b-gguf/blob/main/LICENSE
- Aviso de derivacion: https://huggingface.co/handy-computer/canary-qwen-2.5b-gguf/blob/main/NOTICE
- Papers referenciados en los tags: arxiv:1706.03762 (Attention Is All You Need), arxiv:2503.05931, arxiv:2505.13404, arxiv:2310.09424, arxiv:2104.02821
