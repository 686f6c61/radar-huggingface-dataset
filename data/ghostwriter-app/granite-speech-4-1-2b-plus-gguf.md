# ghostwriter-app/granite-speech-4.1-2b-plus-gguf

## Resumen

Granite Speech 4.1-2b-plus es un modelo de reconocimiento automático del habla (ASR) desarrollado por IBM Research, publicado originalmente en Hugging Face bajo el identificador `ibm-granite/granite-speech-4.1-2b-plus`. Esta ficha concreta corresponde a la conversión a formato GGUF realizada por el usuario `ghostwriter-app`, pensada para su uso con el runtime `transcribe.cpp` (una implementación en C++ derivada del ecosistema llama.cpp orientada a modelos de audio). El modelo resuelve la transcripción offline multilingüe de audio de 16 kHz en mono, con soporte para marcas de tiempo a nivel de palabra y diarización de hablantes.

La arquitectura combina un encoder Conformer, un proyector BLIP-2 Q-Former y un decodificador autorregresivo basado en Granite-4.0-1b. Esta variante "plus" se diferencia de la base 4.1-2b en dos cambios: el encoder concatena los estados ocultos de la capa intermedia (índice 3) y de la capa final (`cat_hidden_layers=[3]`, duplicando la entrada K/V del proyector de 1024 a 2048), y los embeddings de tokens del LM están atados con el `lm_head`. El resultado es un modelo de 2.111.899.452 parámetros (unos 2,11 mil millones) que ocupa 4,23 GB en BF16/F16 y baja hasta 1,49 GB en Q4_K_M.

Es relevante ahora porque ofrece una alternativa ligera y con licencia Apache-2.0 para transcripción multilingüe (inglés, francés, alemán, español y portugués) con marcas de tiempo y diarización en el mismo paquete, ejecutable en CPU y GPU de consumo mediante `transcribe.cpp`. No es un modelo de traducción: esta variante es exclusivamente de transcripción, a diferencia de la base 4.1-2b.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer encoder + BLIP-2 Q-Former projector + Granite-4.0-1b decoder autorregresivo; `cat_hidden_layers=[3]` en el encoder; LM embeddings atados con `lm_head` |
| Parámetros totales | 2.111.899.452 (2,11 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en, fr, de, es, pt (no japonés en esta variante) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (runtime `transcribe.cpp`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia Granite-Speech: un encoder Conformer que procesa audio de 16 kHz en mono, un proyector BLIP-2 Q-Former que alinea las representaciones acústicas con el espacio del decodificador, y un LLM autorregresivo Granite-4.0-1b que genera el texto. La variante "plus" introduce dos modificaciones respecto al 4.1-2b base: la concatenación de estados ocultos de la capa 3 y de la capa final del encoder (`cat_hidden_layers=[3]`), lo que duplica la dimensión de entrada K/V del proyector de 1024 a 2048, y el atado de los embeddings de tokens del LM con el `lm_head`. Estas modificaciones están orientadas a mejorar la calidad de las marcas de tiempo y la diarización.

El modelo se distribuye en GGUF como conversión directa del checkpoint original de IBM (commit `edd3bf5`, fijado el 2026-05-17), validado contra la referencia de Transformers en el commit `275332d` de `transcribe.cpp`. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO. La model card menciona varios papers en los tags (`arxiv:2604.11269`, `arxiv:2604.22817`, `arxiv:2604.12398`, `arxiv:2505.08699`, `arxiv:2603.11243`, `arxiv:2603.08397`), pero no se detalla su contenido.

## Capacidades

- Transcripción de voz a texto offline en inglés, francés, alemán, español y portugués.
- Marcas de tiempo a nivel de palabra mediante `--timestamps word`, parseadas de los marcadores `[T:N]` en centisegundos que emite el modelo.
- Diarización de hablantes mediante `--diarize`, que devuelve turnos estructurados atribuidos a hablantes a partir de un prompt SAA separado.
- Detección de idioma (`lang_detect: true`).
- Las tareas de marcas de tiempo y diarización no se pueden combinar en una misma pasada.
- No soporta streaming (`streaming: false`).
- No soporta traducción de voz (`translate: false`).
- No soporta selección explícita de idioma (`explicit_language_selection: false`).
- Entrada: WAV de 16 kHz en mono.

## Casos de uso

- Transcripción de reuniones y actas: el modelo genera marcas de tiempo por palabra y, en una pasada separada, diarización de hablantes, lo que permite producir actas con "quién dijo qué y cuándo" en inglés, francés, alemán, español o portugués.
- Subtitulado de vídeo: las marcas de tiempo a nivel de palabra facilitan la generación de subtítulos SRT/VTT con sincronización fina, ejecutable en local con `transcribe.cpp` sin depender de servicios en la nube.
- Atención al cliente y análisis de llamadas: la diarización permite separar agente y cliente en grabaciones, y el tamaño reducido (1,49 GB en Q4_K_M) permite desplegarlo en servidores modestos para procesar lotes de llamadas.
- Investigación cualitativa y entrevistas: transcripción por lotes de entrevistas multilingües con marcas de tiempo para análisis posterior, con licencia Apache-2.0 que facilita su uso en proyectos académicos y comerciales.
- Accesibilidad: generación de transcripciones para contenido audiovisual en cinco idiomas, con despliegue en CPU (RTF 6,13 en M4 CPU, 2,6 en Ryzen 4750U) para entornos sin GPU.
- Archivado y búsqueda de audio: transcripción de archivos históricos o podcasts para indexación y búsqueda textual, aprovechando la detección de idioma y el soporte multilingüe.
- Procesamiento en el borde: al caber en 1,49 GB (Q4_K_M) y ejecutarse con Vulkan (RTF 4,64 en Ryzen 4750U) o Metal (RTF 23,45 en M4), es viable en portátiles y equipos de consumo para transcripción local sin conexión.

## Benchmarks y rendimiento

WER en LibriSpeech test-clean (2.620 enunciados, batch size 1, sin marcas de tiempo):

| Cuantización | WER LibriSpeech test-clean |
|---|---:|
| BF16 | 1,49 % |
| F16 | 1,48 % |
| Q8_0 | 1,50 % |
| Q6_K | 1,46 % |
| Q5_K_M | 1,48 % |
| Q4_K_M | 1,56 % |

WER en FLEURS con Q8_0:

| Idioma | WER FLEURS (Q8_0) |
|---|---:|
| Alemán (de) | 8,06 % |
| Inglés (en) | 4,46 % |
| Español (es) | 6,53 % |
| Francés (fr) | 8,82 % |
| Portugués (pt) | 10,61 % |

Rendimiento (RTF, menor es mejor):

| Plataforma | Backend | RTF | RTF máx. |
|---|---|---:|---:|
| Apple M4 | CPU | 6,13 | 8,32 |
| Apple M4 | Metal | 23,45 | 91,62 |
| AMD Ryzen 4750U | CPU | 2,60 | no disponible |
| AMD Ryzen 4750U | Vulkan | 4,64 | no disponible |

Nota: la model card indica que el BF16 de referencia re-ejecutado localmente da 1,48 %, un 0,04 pp por encima del 1,44 % publicado por el autor original, diferencia atribuida a la plantilla de chat o a la normalización. El normalizador usado es `EnglishTextNormalizer` de Whisper, el mismo del Open ASR Leaderboard. El `add_generation_prompt=True` es crítico: sin él el modelo emite 25-27 hipótesis vacías en clips cortos de test-clean y el WER sube a ~26 %.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 4,23 GB en BF16/F16, 2,35 GB en Q8_0, 1,86 GB en Q6_K, 1,69 GB en Q5_K_M, 1,49 GB en Q4_K_M.
- GPU recomendadas: no se especifican modelos concretos en la información; el modelo está validado en Apple M4 (Metal) y AMD Ryzen 4750U (Vulkan). Por tamaño, cabe en GPUs de consumo con al menos 2-4 GB de VRAM libre.
- Cabe en GPU de consumo: sí, en Q4_K_M (1,49 GB) y Q8_0 (2,35 GB) en tarjetas con 4 GB o más; en BF16 requiere ~4,5 GB.
- Opciones de despliegue: `transcribe.cpp` (runtime principal, CLI `transcribe-cli`); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: RTF 6,13 (CPU M4), 23,45 (Metal M4), 2,60 (CPU Ryzen 4750U), 4,64 (Vulkan Ryzen 4750U). RTF máx. 8,32 (CPU M4) y 91,62 (Metal M4).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| granite-speech-4.1-2b-plus (esta ficha) | 2,11 B | no disponible | en, fr, de, es, pt | Apache-2.0 | GGUF |
| granite-speech-4.1-2b (base) | no disponible | no disponible | en, fr, de, es, pt (y otros según la base) | Apache-2.0 | safetensors (original) |
| Whisper large-v3 | no disponible en la información | no disponible | multilingüe | MIT (según el proyecto original) | no disponible |

No se dispone en la información proporcionada de datos de benchmarks de los modelos alternativos para una comparación cuantitativa rigurosa. La comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Esta variante es exclusivamente de transcripción; no realiza traducción de voz (a diferencia de la base 4.1-2b).
- No soporta streaming: solo procesa audio completo.
- No permite selección explícita de idioma; la detección es automática.
- Las tareas de marcas de tiempo y diarización no se pueden combinar en una misma pasada.
- No soporta japonés en esta variante.
- Requiere audio de entrada en WAV de 16 kHz en mono; es necesario convertir con ffmpeg si el formato es distinto.
- El WER en portugués (10,61 % en FLEURS Q8_0) es notablemente superior al de inglés (4,46 %), lo que debe tenerse en cuenta en producción para ese idioma.
- Riesgo de alucinación y de hipótesis vacías si no se usa la plantilla de chat correcta (el `add_generation_prompt=True` es crítico; sin él el WER se dispara a ~26 % en clips cortos).
- No se han publicado en la información disponible datos sobre sesgos del modelo.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el `NOTICE` y el `LICENSE` del repositorio para conocer la derivación de los ficheros.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es una conversión reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/ghostwriter-app/granite-speech-4.1-2b-plus-gguf
- Modelo base original: https://huggingface.co/ibm-granite/granite-speech-4.1-2b-plus
- Commit del modelo base usado: https://huggingface.co/ibm-granite/granite-speech-4.1-2b-plus/commit/edd3bf5
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/275332d
- Documentación del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/granite-speech-4.1-2b-plus.md
- Licencia del repositorio: https://huggingface.co/handy-computer/granite-speech-4.1-2b-plus-gguf/blob/main/LICENSE
- NOTICE del repositorio: https://huggingface.co/handy-computer/granite-speech-4.1-2b-plus-gguf/blob/main/NOTICE
- Pesos GGUF (ejemplo Q8_0): https://huggingface.co/handy-computer/granite-speech-4.1-2b-plus-gguf/resolve/main/granite-speech-4.1-2b-plus-Q8_0.gguf
