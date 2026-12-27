# FeanorLabs/Kirinki-Global

## Resumen

Kirinki-Global es un modelo de reconocimiento automático del habla (ASR) multilingüe desarrollado por Feanor Labs para su producto Auri, ajustado a partir de CohereLabs/cohere-transcribe-2.0-nano (442.536.960 parámetros). Cubre 12 idiomas (inglés, español, francés, alemán, italiano, portugués, polaco, chino, japonés, coreano, árabe y vietnamita) con detección automática de idioma y elimina muletillas y tartamudeos en una sola pasada.

Su interés principal es la eficiencia: el paquete Core ML ocupa 135 MB (142 MB descomprimido) y el de Android 133 MB, frente a los 887 MB de los safetensors FP16 para `transformers`. El autor declara una media de 5,39 % de WER en FLEURS entre los 12 idiomas y 4,96 % de WER en inglés en el conjunto Open ASR con LibriSpeech, con una velocidad de 104× tiempo real en iPhone 15 Pro y 128× en Mac con M3 Pro, y un pico de 56 MB de RAM en una extensión de teclado de iOS.

El modelo se distribuye con licencia Apache-2.0, lo que permite uso comercial, y se acompaña de SDK nativos en Swift, Android (librería C++20 de 525 KB) y Python.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (la model card solo indica que deriva de CohereLabs/cohere-transcribe-2.0-nano; no detalla la arquitectura interna) |
| Parámetros totales | 442.536.960 (metadatos del Hub) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP16 (safetensors, 887 MB); paquetes optimizados para Core ML (135 MB comprimido, 142 MB descomprimido) y Android/portátil (133 MB comprimido, 139 MB descomprimido) |
| Idiomas soportados | 12: inglés, español, francés, alemán, italiano, portugués, polaco, chino, japonés, coreano, árabe y vietnamita (detección automática) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`transformers`), Core ML (.mlmodelc/paquete ZIP), formato portátil para Android |

## Arquitectura y entrenamiento

No se han publicado detalles de la arquitectura interna en la información disponible. El modelo es un ajuste fino (finetune) del modelo base CohereLabs/cohere-transcribe-2.0-nano, con pipeline `automatic-speech-recognition` y librería `transformers`. Los 442.536.960 parámetros de los metadatos del Hub corresponden al estado del modelo en formato safetensors; los paquetes Core ML y Android son versiones optimizadas y cuantizadas del mismo modelo.

El ajuste fino se realizó sobre los conjuntos de datos declarados `google/fleurs`, `hf-audio/open-asr-leaderboard`, `amaai-lab/DisfluencySpeech`, `VoiceArena/Dictation_Dataset` y `VoiceArena/Entity_ASR_Dataset`. La innovación técnica más destacada es la eliminación de disfluencias en una sola pasada: según el autor, el modelo elimina el 93 % de las muletillas ("um", "uh" y tartamudeos de palabras) sin necesidad de un editor separado ni de un LLM adicional. También se menciona el entrenamiento/mantenimiento de modos específicos como el "Clean mode" para dictado limpio y el soporte de un formateador de números en la evaluación de dictado. No se informa del número de tokens de audio vistos, de la composición del dataset ni de si se empleó RLHF o DPO.

## Capacidades

- Transcripción de voz en 12 idiomas con detección automática de idioma: inglés, español, francés, alemán, italiano, portugués, polaco, chino, japonés, coreano, árabe y vietnamita.
- Eliminación de disfluencias en una sola pasada: muletillas ("um", "uh") y tartamudeos de palabras, con un modo "Clean mode" para dictado limpio.
- Formateo de números en la transcripción de dictado (evaluado con un formateador de números en VoiceArena Dictation).
- Reconocimiento de entidades en la transcripción (evaluado en VoiceArena Entity ASR).
- Inferencia en dispositivos: Core ML con Neural Engine en Apple Silicon (iOS, macOS), Android con librería C++20 de 525 KB, y Python con `transformers`.
- Ejecución como extensión de teclado (keyboard extension) en iOS y como IME en Android.
- No se menciona soporte de tool calling, function calling, agentes, visión, audio de salida ni modo de razonamiento; el modelo es exclusivamente de voz a texto.

## Casos de uso

- Dictado por voz en aplicaciones móviles: integración como extensión de teclado en iOS o IME en Android con 56 MB de pico de RAM en iOS y 33 MB de RAM sucia en Android, lo que permite dictado en tiempo real en dispositivos de 4 GB (por ejemplo, iPhone 11 Pro con A13).
- Transcripción en apps de notas y productividad: el modelo elimina muletillas y tartamudeos en una sola pasada (93 % de muletillas eliminadas), de modo que el texto generado requiere menos edición posterior que una transcripción literal.
- Subtitulado y transcripción de reuniones multilingües: detección automática de idioma en 12 idiomas y velocidad de 128× tiempo real en Mac con M3 Pro permiten transcripción casi instantánea de grabaciones sin seleccionar el idioma manualmente.
- Asistentes de voz en aplicaciones iOS y macOS: el paquete Core ML de 135 MB se despliega con SwiftPM y aprovecha el Neural Engine; encaja en presupuestos de tamaño de app por debajo de 150 MB.
- Transcripción offline y privada en el dispositivo: el procesamiento local evita enviar audio a servidores; la licencia Apache-2.0 permite distribución comercial de la app.
- Procesamiento de audio en pipelines de Python: los safetensors FP16 (887 MB) permiten usar `transformers` en servidores o entornos de investigación donde no se requiere la optimización para móvil.
- Aplicaciones de accesibilidad: entrada de texto por voz para usuarios con dificultades motoras, con eliminación de disfluencias que reduce el ruido en la entrada.

## Benchmarks y rendimiento

Los siguientes resultados son los declarados por el autor en el model-index de la model card; ninguno figura como verificado (`verified: false`).

| Prueba | Dataset | Métrica | Valor |
|---|---|---|---|
| Media de 12 idiomas | FLEURS (test) | WER | 5,39 % |
| Inglés con LibriSpeech | Open ASR Leaderboard | WER | 4,96 % |
| Inglés v1.18 | Open ASR Leaderboard (v1.18) | WER | 6,27 % |
| Eliminación de disfluencias (Clean mode) | DisfluencySpeech (test) | WER | 9,10 % |
| Dictado con formateador de números | VoiceArena Dictation (test) | WER | 8,50 % |
| Reconocimiento de entidades | VoiceArena Entity ASR (test) | WER | 14,56 % |

Comparaciones citadas por el autor en la model card (no verificadas): en Open ASR con LibriSpeech, Kirinki-Global (4,96 %) iguala a Parakeet v3 (4,94 %, 2,51 GB) y supera a Whisper large-v3 (6,04 %, 3,09 GB); en Open ASR v1.18, Kirinki-Global (6,27 %) supera a Parakeet v3 (6,38 %) y a Whisper large-v3 (7,84 %). En FLEURS, el autor indica 0 transcripciones vacías en 8.897 clips. Métricas de velocidad y memoria declaradas: 128× tiempo real en Mac con M3 Pro, 104× en iPhone 15 Pro, 29× en Pixel 11; 56 MB de pico de RAM en teclado de iOS y 33 MB de RAM sucia en teclado de Android. No se han publicado resultados de benchmarks en la información disponible para CER ni para pruebas por idioma individuales.

## Requisitos de hardware

- Inferencia en Apple: Core ML con Neural Engine, paquete de 135 MB comprimido (142 MB descomprimido). Rendimiento declarado de 128× tiempo real en Mac con M3 Pro y 104× en iPhone 15 Pro.
- Inferencia en Android: paquete portátil de 133 MB comprimido (139 MB descomprimido) con librería C++20 de 525 KB; 29× tiempo real en Pixel 11.
- Memoria: 56 MB de pico de RAM en extensión de teclado de iOS, 77 MB en iPhone A13 de 4 GB, y 33 MB de RAM sucia en teclado de Android (80 MB en app).
- Inferencia en Python: safetensors FP16 de 887 MB en disco; la VRAM exacta no está disponible, pero el modelo de 442 millones de parámetros en FP16 requiere aproximadamente 0,9 GB de pesos más memoria de activaciones.
- GPU recomendadas: no disponibles de forma específica; en Apple Silicon se recomienda Neural Engine y en Android cualquier dispositivo con soporte de los SDK proporcionados. Para Python con `transformers` no se indican GPUs concretas.
- Opciones de despliegue: SwiftPM (iOS/macOS), Android (Kotlin con librería C++20) y `transformers` en Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: los factores de tiempo real indicados (104× en iPhone 15 Pro, 128× en M3 Pro, 29× en Pixel 11) son los únicos datos disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño declarado | Idiomas | WER Open ASR (con LibriSpeech) | Licencia | Notas |
|---|---|---|---|---|---|
| Kirinki-Global | 135 MB Core ML / 133 MB Android / 887 MB FP16 | 12 | 4,96 % (autor) | Apache-2.0 | Eliminación de disfluencias en una pasada; SDK móviles |
| Parakeet v3 | 2,51 GB | No disponible en la información | 4,94 % (autor) | No disponible en la información | 18× mayor que Kirinki-Global según el autor |
| Whisper large-v3 | 3,09 GB | No disponible en la información | 6,04 % (autor) | No disponible en la información | 23× mayor que Kirinki-Global según el autor |
| Qwen3-ASR-0.6B | No disponible en la información | No disponible en la información | No disponible | No disponible en la información | 14× mayor que Kirinki-Global según el autor |

Los datos de Parakeet v3, Whisper large-v3 y Qwen3-ASR-0.6B proceden únicamente de las afirmaciones comparativas de la model card de Kirinki-Global, no de fuentes independientes; el resto de campos de esos modelos no está disponible en la información.

## Limitaciones y advertencias

- Los benchmarks declarados en el model-index figuran como no verificados (`verified: false`); deben tratarse como cifras del autor hasta su reproducción independiente.
- El autor declara 14,56 % de WER en VoiceArena Entity ASR, la métrica más alta del conjunto; los nombres propios y entidades son un punto débil relativo.
- En DisfluencySpeech el WER es del 9,10 % en modo Clean, superior a las métricas de inglés general, lo que indica que el procesado de disfluencias introduce más errores que la transcripción estándar.
- No hay datos por idioma individuales: la media de 5,39 % en FLEURS puede ocultar diferencias grandes entre idiomas, especialmente en CJK, árabe y vietnamita.
- El conjunto evaluado en FLEURS abarca 8.897 clips; no se informa de dominios acústicos, ruido de fondo ni audio lejano de micrófono.
- No se describe la arquitectura interna, la ventana de contexto de audio ni el comportamiento ante audios muy largos; en producción conviene trocear el audio.
- Riesgo de sesgo de dominio: el ajuste se basa en datasets de dictado y lectura (FLEURS, DisfluencySpeech, VoiceArena); no se informa de cobertura de acentos, habla espontánea ni hablantes atípicos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base CohereLabs/cohere-transcribe-2.0-nano debe cumplir su propia licencia, no especificada en la información disponible.
- Los perfiles de rendimiento declarados (104× en iPhone 15 Pro, 29× en Pixel 11) son específicos de esos dispositivos; no hay datos para hardware más antiguo salvo el consumo de 77 MB en iPhone A13.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FeanorLabs/Kirinki-Global
- Perfil del autor en Hugging Face: https://huggingface.co/FeanorLabs
- Repositorio del SDK (Swift, Android, Python): https://github.com/Feanor-Labs/kirinki
- Producto Auri: https://auri.ai
- Modelo base: CohereLabs/cohere-transcribe-2.0-nano (referenciado en los metadatos del modelo)
- Datasets declarados: google/fleurs, hf-audio/open-asr-leaderboard, amaai-lab/DisfluencySpeech, VoiceArena/Dictation_Dataset, VoiceArena/Entity_ASR_Dataset (identificados en los tags y metadatos del modelo)
