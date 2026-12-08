# ghostwriter-app/granite-4.0-1b-speech-gguf

## Resumen

Granite-4.0-1b-speech es un modelo de reconocimiento automático del habla (ASR) y traducción automática del habla (AST) desarrollado por IBM Research. Se trata de un audio-LLM que combina un encoder Conformer con atención Shaw de bloque local, un proyector Q-Former de BLIP-2 y el modelo de lenguaje Granite-4.0-1b-base como decodificador autoregresivo. El modelo acepta audio WAV mono a 16 kHz y produce transcripciones o traducciones en seis idiomas.

La ficha que nos ocupa, `ghostwriter-app/granite-4.0-1b-speech-gguf`, es una conversión a formato GGUF del modelo original de IBM, publicada por el usuario ghostwriter-app y pensada para su uso con la librería transcribe.cpp. Incluye cuantizaciones desde BF16 hasta Q4_K_M, con tamaños que van de 4,63 GB a 1,60 GB, lo que permite desplegar el modelo en hardware modesto, incluyendo CPU y GPUs de consumo.

El modelo resulta relevante porque ofrece ASR multilingüe y traducción bidireccional (siempre vía inglés) en un paquete compacto de aproximadamente 2.300 millones de parámetros, con licencia Apache-2.0, lo que facilita su integración en productos comerciales y flujos offline sin dependencia de servicios en la nube.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio-LLM: encoder Conformer con atención Shaw de bloque local + proyector Q-Former (BLIP-2) + decodificador LLM Granite-4.0-1b-base |
| Parametros totales | 2.313.228.092 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en, fr, de, es, pt, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de audio-LLM en tres etapas. El encoder es un Conformer con atención Shaw de bloque local, encargado de procesar la señal de audio. Un proyector Q-Former, inspirado en BLIP-2, alinea las representaciones acústicas con el espacio del modelo de lenguaje. Finalmente, el decodificador es Granite-4.0-1b-base, que genera el texto de forma autoregresiva. El modelo base fue entrenado por IBM mediante alineación de modalidad: se partió de granite-4.0-1b-base y se alineó con audio sobre corpus públicos de ASR y AST, complementados con datasets sintéticos para ASR en japonés, ASR con sesgo de palabras clave y traducción del habla.

La conversión GGUF fue realizada por ghostwriter-app a partir del commit `bd87ab8` del modelo original (fijado el 2026-05-17) y validada contra la referencia de Transformers en el commit `275332d` de transcribe.cpp. La decodificación es greedy. El normalizador de texto empleado en la evaluación es el `EnglishTextNormalizer` de Whisper, el mismo que usa el Open ASR Leaderboard. No se dispone de información sobre el número exacto de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Transcripción de voz a texto en inglés, francés, alemán, español, portugués y japonés.
- Traducción automática del habla bidireccional entre inglés y cada uno de los otros cinco idiomas (en ↔ fr, en ↔ de, en ↔ es, en ↔ pt, en ↔ ja), siempre a través del inglés; no se soportan traducciones directas entre idiomas no ingleses (por ejemplo, fr ↔ de).
- Detección automática de idioma (`lang_detect: true`).
- Traducción habilitada (`translate: true`).
- Entrada de audio: WAV mono a 16 kHz.
- No soporta streaming (`streaming: false`).
- No soporta timestamps (`timestamps: none`).
- No soporta selección explícita de idioma (`explicit_language_selection: false`).
- Capacidad de ASR con sesgo de palabras clave, según el entrenamiento del modelo original.

## Casos de uso

- Transcripción de reuniones y actas: el modelo puede convertir grabaciones de audio de reuniones en texto en cualquiera de los seis idiomas soportados, con la ventaja de funcionar de forma offline y con un consumo de recursos reducido (a partir de 1,60 GB en Q4_K_M).
- Subtitulado multilingüe de vídeo: integrado en un pipeline con ffmpeg para convertir pistas de audio a WAV mono 16 kHz, el modelo genera subtítulos en el idioma original o traducidos al inglés, adecuado para creadores de contenido que necesitan cobertura en varios idiomas.
- Atención al cliente por voz: el modelo puede transcribir llamadas o mensajes de voz de clientes en español, inglés, francés, alemán, portugués o japonés para su posterior procesamiento por un sistema de tickets o un chatbot, gracias a su licencia Apache-2.0 que permite uso comercial.
- Traducción de entrevistas y contenido periodístico: permite transcribir una entrevista en japonés y obtener su traducción al inglés (o viceversa) en una sola pasada, útil para medios de comunicación y equipos de investigación.
- Accesibilidad: generación de transcripciones en tiempo no real para personas con discapacidad auditiva en aplicaciones de escritorio o móviles, aprovechando que el modelo cabe en CPU (RTF de 2,75 en Ryzen 4750U con Vulkan y 6,64 en CPU de M4).
- Documentación clínica o legal dictada: transcripción de notas de voz en entornos donde no se permite enviar datos a la nube, ya que el modelo funciona completamente offline con transcribe.cpp.
- Procesamiento por lotes de archivos de audio: gracias a su reducido tamaño y a las cuantizaciones disponibles, se pueden procesar grandes volúmenes de grabaciones en servidores sin GPU dedicada, usando la versión Q4_K_M o Q5_K_M.

## Benchmarks y rendimiento

Resultados de WER (word error rate) y CER (character error rate) publicados en la model card:

| Benchmark | Cuantización | Resultado |
|---|---|---|
| LibriSpeech test-clean (WER) | BF16 | 1,42 % |
| LibriSpeech test-clean (WER) | F16 | 1,42 % |
| LibriSpeech test-clean (WER) | Q8_0 | 1,44 % |
| LibriSpeech test-clean (WER) | Q6_K | 1,41 % |
| LibriSpeech test-clean (WER) | Q5_K_M | 1,42 % |
| LibriSpeech test-clean (WER) | Q4_K_M | 1,48 % |
| FLEURS en (WER) | Q8_0 | 4,66 % |
| FLEURS de (WER) | Q8_0 | 7,29 % |
| FLEURS es (WER) | Q8_0 | 5,91 % |
| FLEURS fr (WER) | Q8_0 | 8,44 % |
| FLEURS pt (WER) | Q8_0 | 9,60 % |
| FLEURS ja (CER) | Q8_0 | 6,44 % |

Rendimiento en tiempo real (RTF, menor es mejor):

| Plataforma | Backend | RTF |
|---|---|---|
| Apple M4 | CPU | 6,64 |
| Apple M4 | Metal | 24,62 |
| Apple M4 Max | CPU | 8,36 |
| Apple M4 Max | Metal | 75,48 |
| Ryzen 4750U | CPU | 2,75 |
| Ryzen 4750U | Vulkan | 4,63 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,60 GB (Q4_K_M), 1,83 GB (Q5_K_M), 2,02 GB (Q6_K), 2,56 GB (Q8_0) y 4,63 GB (BF16/F16).
- Cabe en GPUs de consumo: sí, cualquier GPU con al menos 2-3 GB de memoria libre puede ejecutar las cuantizaciones más pequeñas; una RTX 4090 o similar ejecuta sin problemas la versión BF16.
- Funciona en CPU: sí, con RTF de 2,75 en Ryzen 4750U y 6,64 en CPU de Apple M4.
- Aceleración por GPU: Metal en Apple Silicon y Vulkan en GPUs AMD/Intel/NVIDIA.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: los RTF indican que el procesamiento es más lento que tiempo real en CPU (RTF > 1 significa que tarda más que la duración del audio). En Metal sobre M4 Max el RTF es de 75,48, lo que sugiere un procesamiento mucho más lento que tiempo real en esa configuración concreta, según los datos publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| granite-4.0-1b-speech (este, GGUF) | ~2,31 B | en, fr, de, es, pt, ja | Apache-2.0 | GGUF | ASR + traducción vía inglés |
| granite-speech-3.3-2b | ~2 B (no confirmado) | no disponible | no disponible | no disponible | Modelo anterior de IBM, sin las mejoras multilingües de la versión 4.0 |
| granite-speech-3.3-8b | ~8 B (no confirmado) | no disponible | no disponible | no disponible | Modelo anterior de mayor tamaño de IBM |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada. Las versiones 3.3 se mencionan en la model card original como predecesoras, pero no se detallan sus especificaciones completas.

## Limitaciones y advertencias

- El modelo solo traduce entre inglés y los otros cinco idiomas; no soporta traducción directa entre pares no ingleses (por ejemplo, francés a alemán).
- No soporta streaming, lo que limita su uso en aplicaciones de transcripción en tiempo real.
- No genera timestamps, por lo que no se pueden alinear las transcripciones con marcas temporales del audio.
- No permite selección explícita de idioma; la detección es automática.
- El rendimiento en RTF es superior a 1 en todas las plataformas medidas, lo que indica que el procesamiento es más lento que tiempo real en las configuraciones probadas.
- Riesgo de alucinación inherente a los modelos de lenguaje que componen el decodificador, especialmente en audio con ruido o acentos no representados en el entrenamiento.
- Sesgos potenciales derivados de los corpus públicos de entrenamiento; no se detallan en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el NOTICE y la licencia del modelo base para cumplir con los términos de atribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversión reciente y poco validada por la comunidad.
- La fecha de creación del repositorio (2026-12-08) es posterior a la fecha de validación indicada en la model card (2026-05-17), lo que podría indicar una discrepancia en las fechas que conviene verificar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghostwriter-app/granite-4.0-1b-speech-gguf
- Modelo base en Hugging Face: https://huggingface.co/ibm-granite/granite-4.0-1b-speech
- Commit del modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b-speech/commit/bd87ab8
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/275332d
- Documentación del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/granite-4.0-1b-speech.md
- Modelo Granite-4.0-1b-base: https://huggingface.co/ibm-granite/granite-4.0-1b-base
- Modelo granite-speech-3.3-2b: https://huggingface.co/ibm-granite/granite-speech-3.3-2b
- Modelo granite-speech-3.3-8b: https://huggingface.co/ibm-granite/granite-speech-3.3-8b
- Licencia en el repositorio: https://huggingface.co/handy-computer/granite-4.0-1b-speech-gguf/blob/main/LICENSE
- NOTICE en el repositorio: https://huggingface.co/handy-computer/granite-4.0-1b-speech-gguf/blob/main/NOTICE
- Paper de referencia (arXiv 2505.08699): https://arxiv.org/abs/2505.08699
- Paper de referencia (arXiv 2603.11243): https://arxiv.org/abs/2603.11243
