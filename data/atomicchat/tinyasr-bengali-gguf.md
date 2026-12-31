# AtomicChat/TinyASR-Bengali-GGUF

## Resumen

TinyASR-Bengali-GGUF es un modelo de reconocimiento automático del habla (ASR) para bengalí, publicado por AtomicChat como una cuantización GGUF de un fine-tune propio sobre TelegramMessenger/TinyASR. El modelo original lo desarrolla Telegram y AtomicChat lo ha ajustado con datos de Common Voice 22 y FLEURS, exportando los pesos desde el checkpoint final en FP32. Con 63.656.866 parámetros, es un modelo pequeño pensado para inferencia local y offline mediante audio.cpp, una librería de inferencia de audio con soporte para pesos GGUF.

La relevancia del modelo reside en que cubre un idioma poco representado en los sistemas ASR comerciales y lo hace con un tamaño de repositorio de 0,1 GB. Las dos cuantizaciones disponibles, Q8_0 (73,02 MB) y Q4_0 (43,40 MB), incluyen Silero VAD y están optimizadas para ejecutarse en CPU. El modelo está liberado bajo licencia Apache 2.0.

El modelo se compara directamente con la versión original de Telegram en los mismos benchmarks (Common Voice 22 y FLEURS), con diferencias de WER y CER de décimas de punto porcentual. No es un modelo de propósito general: su pipeline es exclusivamente `automatic-speech-recognition` y su único idioma soportado es el bengalí (`bn`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyASR (arquitectura base de TelegramMessenger/TinyASR, con parche Zapformer para audio.cpp); no se detalla el tipo exacto de bloque (transformer/SSM) en la informacion disponible |
| Parametros totales | 63.656.866 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_0 (Q4_0 mantiene seleccionadas matrices en 8 bits; parametros pequenos y filas no alineadas conservan mayor precision); INT4 mencionado solo como referencia comparativa del modelo original de Telegram |
| Idiomas soportados | bengali (`bn`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible para esta publicacion) |

## Arquitectura y entrenamiento

El modelo parte de los pesos bengalíes originales de TelegramMessenger/TinyASR (checkpoint FP32) y conserva los IDs de token del modelo base. AtomicChat realizó un fine-tune con cómputo en BF16 y pesos maestros en FP32, manteniendo el vocabulario original. El conjunto de entrenamiento principal contiene 11.920 clips aceptados de Common Voice 22 (18,95 horas), con pesos de muestreo por clip de 75% Common Voice 22 y 25% FLEURS. Se comparó el checkpoint final fijo tras 300 actualizaciones.

La evaluación se realizó sobre una muestra de 300 clips de test de Common Voice 22 (seleccionados ordenando nombres de fichero elegibles por SHA-256) y 100 clips de test de FLEURS con referencias brutas distintas en orden de origen. Se verificó el SHA-256 del PCM decodificado a 16 kHz en float32 para cada variante. El decodificador en CPU usó 4 haces de búsqueda y un hilo por proceso. La selección de variantes se hizo con una media de igual peso entre los dos conjuntos. Para la inferencia local se emplea una revisión concreta de audio.cpp junto con un parche Zapformer.

## Capacidades

- Reconocimiento automático del habla en bengalí a partir de audio mono de 16 kHz.
- Detección de actividad de voz (VAD) integrada mediante Silero VAD en cada descarga.
- Inferencia offline y local en CPU con audio.cpp, sin dependencia de servicios en la nube.
- Decodificación con búsqueda por haces configurable (se evaluó con `num_beams=4`).
- Soporte de cuantización Q8_0 y Q4_0 para reducir huella en disco y memoria.
- Salida de transcripción a fichero de texto (`--text-out`).
- No dispone de tool calling, razonamiento multi-paso, visión, audio de salida ni capacidades de agente segun la informacion disponible.

## Casos de uso

- Subtitulado y transcripción offline de grabaciones en bengalí: el modelo cabe en 43-73 MB y puede procesarse en CPU con audio.cpp, lo que permite transcribir ficheros de audio sin conexión en portátiles o dispositivos de borde.
- Investigación lingüística y creación de corpus: al ser un modelo pequeño con licencia Apache 2.0, sirve para experimentar con normalización (NFC, case folding) y métricas WER/CER sobre datasets públicos como Common Voice y FLEURS.
- Integración en aplicaciones de chat local: AtomicChat lo emplea como componente de entrada de voz en aplicaciones que ejecutan modelos abiertos en local, transcribiendo dictado en bengalí sin enviar audio a servidores.
- Atención al cliente en bengalí con VAD: la integración de Silero VAD permite segmentar llamadas y transcribir solo los fragmentos con voz, reduciendo costes de proceso en centros de contacto.
- Indexación y búsqueda de contenido audiovisual: transcripción de archivos de audio para generar índices de búsqueda textual en bengalí, con el modelo desplegado en un servidor de CPU sin GPU.
- Pipelines de evaluación automática de ASR: como línea base cuantizada para comparar modelos o cuantizaciones con el mismo decodificador y parámetros de haz.
- Prototipado de asistentes de voz embebidos: con 63,6 M de parámetros y pesos Q4_0 de 43,4 MB, encaja en dispositivos con poca memoria para pruebas de ASR en bengalí.

## Benchmarks y rendimiento

| Modelo | CV22 WER | CV22 CER | FLEURS WER | FLEURS CER |
|---|---:|---:|---:|---:|
| Telegram FP32 | 10,68% | 2,42% | 13,78% | 4,25% |
| Telegram INT4 | 10,43% | 2,35% | 13,78% | 4,18% |
| Fine-tuned FP32 | 10,35% | 2,47% | 13,94% | 3,78% |
| Original Q8_0 | 10,71% | 2,42% | 13,73% | 4,03% |
| Fine-tuned Q8_0 | 10,32% | 2,43% | 13,99% | 3,76% |
| Original Q4_0 | 10,46% | 2,51% | 13,94% | 4,16% |
| Fine-tuned Q4_0 | 10,53% | 2,42% | 13,47% | 3,42% |

Menor es mejor. Q8_0 obtuvo el menor WER de Common Voice en esta muestra; Q4_0 obtuvo el menor WER y CER de FLEURS. Las diferencias de WER son pequeñas y varían según el dataset. Las métricas se calculan como tasas de edición a nivel de corpus tras normalización NFC, conversión a minúsculas y sustitución de puntuación y símbolos por espacios; WER usa palabras separadas por espacios y CER omite los espacios.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 63,6 M de parámetros y pesos Q8_0 de 73,02 MB o Q4_0 de 43,40 MB, la huella de pesos es inferior a 100 MB y puede ejecutarse en CPU.
- GPU recomendadas: no se especifican GPU en la documentación; el ejemplo oficial usa backend CPU (`--backend cpu`) con un hilo.
- Cabe en GPU de consumo: sí, con cualquier GPU con más de 100 MB de memoria libre; no se enumeran modelos concretos en la información disponible.
- Opciones de despliegue: audio.cpp (con parche Zapformer y revisión concreta `b0d6e74d6584f420277f7e675af9cf4d7fede331`); vLLM, llama.cpp, Ollama y TGI no están mencionados para este modelo.
- Latencia y throughput: no disponible; la evaluación empleó CPU, un hilo por proceso y `num_beams=4`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CV22 WER | FLEURS WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AtomicChat TinyASR-Bengali-GGUF (Q8_0) | 63.656.866 | no disponible | 10,32% | 13,99% | Apache 2.0 | GGUF en Hugging Face |
| TelegramMessenger/TinyASR (FP32 bn) | no disponible | no disponible | 10,68% | 13,78% | no disponible en la informacion | Pesos originales en Hugging Face |
| TelegramMessenger/TinyASR (INT4 bn) | no disponible | no disponible | 10,43% | 13,78% | no disponible en la informacion | Tensores de runtime publicados |

No se dispone de datos de otros modelos ASR en bengalí en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta bengalí (`bn`); no hay capacidades multilingües.
- Las puntuaciones se midieron sobre muestras de habla leída y pueden no transferirse a conversación natural.
- El solapamiento con datos de preentrenamiento es desconocido.
- Riesgo de alucinación en transcripciones: no se han publicado evaluaciones de inserciones o errores fuera del vocabulario de los datasets de test.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base de Telegram debe verificarse por separado; su licencia no se detalla en la información disponible.
- Para reproducir resultados hay que usar una revisión concreta de audio.cpp y aplicar el parche Zapformer; no se indica compatibilidad con otras revisiones.
- El audio de entrada debe ser mono a 16 kHz y el ejemplo espera un fichero llamado `speech.wav`.
- El modelo no dispone de tool calling ni de capacidades de agente.

## Enlaces

- Hugging Face: https://huggingface.co/AtomicChat/TinyASR-Bengali-GGUF
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint FP32 bengalí de Telegram: https://huggingface.co/TelegramMessenger/TinyASR/tree/0b8ad96c026b90e3d47e20fa2b3d7b0c87a68239/checkpoints/float32/bn
- audio.cpp: https://github.com/0xShug0/audio.cpp
- Parche Zapformer: https://huggingface.co/vs4vijay/TinyASR-GGUF/blob/fa1eb814490f6183ea41e210bdd72fefa31a3165/source/tinyasr-zapformer.patch
- Dataset Common Voice 22: https://huggingface.co/datasets/fsicoli/common_voice_22_0
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Atomic Chat: https://atomic.chat/
- Repositorio Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
