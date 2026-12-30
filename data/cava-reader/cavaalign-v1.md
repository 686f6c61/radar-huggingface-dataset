# cava-reader/cavaalign-v1

## Resumen

CavaAlign v1 es un modelo de alineamiento forzado (forced alignment) desarrollado por cava-reader, publicado en Hugging Face bajo el identificador `cava-reader/cavaalign-v1`. Su tarea es recibir un audio y su transcripcion exacta y devolver las marcas temporales de inicio y fin de cada palabra, sin necesidad de transcribir: el texto se proporciona como entrada. Esta orientado a audiolibros, lectura sincronizada (read-along) y aplicaciones donde el texto y el audio ya se conocen.

El modelo destaca por su tamano reducido: 16 MB en pesos int8, con un unico artefacto ONNX que cubre 35 idiomas y se ejecuta en CPU mediante ONNX Runtime, lo que permite inferencia en dispositivos moviles (incluye una implementacion para Android en Kotlin). Segun la model card, cinco minutos de audio se alinean en 12 s en una CPU de portatil de 4 nucleos con 0,4 GB de memoria maxima.

Es relevante ahora porque propone una alternativa ligera y precisa frente a sistemas de alineamiento basados en wav2vec2, HuBERT o Whisper, que ocupan cientos de megabytes o mas de un gigabyte. En el benchmark publicado por el autor, CavaAlign v1 alcanza un 88,0 % de inicios de palabra dentro de 50 ms, frente al 84,4 % de wav2vec2-base y el 48,3 % de Whisper small.en, con solo un 0,3 % de palabras desviadas mas de 250 ms o sin marca temporal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador acustico CTC con emisiones por fotograma (20 ms); detalles internos de capas y dimensiones no disponibles |
| Parametros totales | No disponible (tamano del artefacto ONNX: 16 MB en int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa audio de cualquier duracion en ventanas solapadas con memoria constante en Python |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | 35: af, be, bs, bg, ca, hr, cs, da, nl, en, et, fi, fr, gl, de, ha, hu, id, it, ky, lv, lt, pl, pt, ro, ru, sr, sk, sl, es, sv, tr, uk, vi, cy |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`cavaalign.onnx`), ejecutado con ONNX Runtime |

Otros datos tecnicos: fotogramas de 20 ms, audio de entrada a 16 kHz mono en float32 (rango aproximado [-1, 1]), operadores ONNX estandar y soporte de CPU sin GPU.

## Arquitectura y entrenamiento

La model card solo describe el modelo a alto nivel: un codificador acustico que emite log-probabilidades CTC por fotograma de 20 ms (`model.logProbs(audio)` devuelve un `FloatArray`). Sobre esas emisiones, el alineador implementado en Python y en Kotlin realiza el forced alignment del texto fornecido, tras romanizar cada palabra (cirilico, dieresis y acentos se convierten a a-z). El pipeline completo es texto + audio → emisiones CTC → marcas temporales por palabra.

No se dispone de informacion sobre el numero de parametros, la profundidad o dimension del codificador, el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en un modelo de alineamiento). La model card menciona que el artefacto usa "standard ONNX ops" y pesos int8, y que la implementacion en Kotlin produce las mismas marcas temporales que la de Python a partir de la misma salida del modelo. Como innovaciones destacables: la romanizacion por palabra permite compartir un unico modelo entre 35 idiomas, y el diseno de ventanas solapadas mantiene la memoria plana en grabaciones largas (en Python). El alineador de Kotlin crece en memoria con la longitud de la grabacion, por lo que se recomienda alinear los audiolibros capitulo a capitulo.

## Capacidades

- Alineamiento forzado de audio y texto con marcas temporales de inicio y fin para cada palabra.
- Emision de una marca temporal para cada palabra del texto, con indicador `measured` que senala si la palabra fue cubierta por el audio (las no cubiertas heredan el tiempo de la palabra anterior).
- Segmentacion de palabras: secuencias de letras y digitos; apostrofes internos cuentan como una sola palabra ("don't" es una palabra, "well-known" son dos).
- 35 idiomas con un unico modelo de 16 MB mediante romanizacion por palabra.
- Manejo de texto que empieza antes del audio (portadas, titulos de capitulo), notas al pie no leidas y anuncios hablados, sin transcribir.
- Ejecucion en CPU con ONNX Runtime; soporte Android mediante `onnxruntime-android` (1.17 o superior) y un wrapper en Kotlin.
- Procesamiento de audio de cualquier duracion en Python mediante ventanas solapadas; `pip install numba` acelera unas 4x las grabaciones largas.
- Lectura de digitos en idiomas distintos del ingles mediante `num2words`.
- No es un modelo de generacion de texto: no tiene tool calling, razonamiento multi-paso ni agentes; tampoco vision ni audio de entrada generativo.

## Casos de uso

- Audiolibros y lectura sincronizada: dado el audio del capitulo y el texto del ebook, el modelo devuelve el inicio y fin de cada palabra, lo que permite resaltar la palabra que se esta leyendo en una app de lectura. Su tamano de 16 MB y su ejecucion en CPU lo hacen viable en moviles sin red.
- Aplicaciones Android de read-along offline: integrando el ONNX y el wrapper de Kotlin (`CavaAligner.fromText(text).align(emissions)`), la app puede alinear capitulos localmente y almacenar los tiempos por palabra en el dispositivo.
- Control de calidad de locuciones: comparar las marcas temporales del modelo con las de una locucion de referencia para detectar pausas, omisiones o palabras mal leidas en produccion de audio (audiolibros, doblaje, podcasts).
- Generacion de subtitulos a nivel de palabra: a partir de una transcripcion revisada y del audio, obtener tiempos precisos por palabra para subtitulos karaoke o para sincronizar transcripciones en repositorios de audio.
- Investigacion en fonetica y analisis prosodico: obtener segmentaciones por palabra en 35 idiomas para medir duraciones, ritmo y pausas en corpus de habla, con un modelo pequeno que se puede ejecutar en un portatil.
- Alineamiento de corpus paralelos de audio en varios idiomas: un unico modelo cubre las 35 lenguas, por lo que se puede procesar un corpus multilingue con el mismo pipeline y la misma huella de memoria.
- Indexacion y busqueda en audio: generar tiempos por palabra para permitir busqueda dentro de grabaciones (conferencias, clases, entrevistas) con salto directo a la ocurrencia de un termino, siempre que se disponga de la transcripcion.

## Benchmarks y rendimiento

La model card publica un benchmark en ingles sobre 70 hablantes de LibriSpeech test-clean / test-other (unos 60 s cada uno, 12.195 palabras). La referencia es el inicio de palabra del Montreal Forced Aligner (MFA). Las palabras sin marca temporal cuentan como fallos y los sistemas con retardo constante se puntuan con ese retardo eliminado.

| Modelo | Tamano | Palabras dentro de 50 ms | Desviadas > 250 ms o sin marca |
|---|---:|---:|---:|
| **CavaAlign v1** | 16 MB | **88,0 %** | **0,3 %** |
| wav2vec2-base (WhisperX) | 378 MB | 84,4 % | 0,4 % |
| wav2vec2-large | 1,26 GB | 83,9 % | 0,3 % |
| HuBERT-large | 1,26 GB | 83,9 % | 0,3 % |
| data2vec-audio-base | 373 MB | 83,8 % | 0,4 % |
| PocketSphinx | 10 MB | 83,8 % | 8,6 % |
| Vosk en lgraph | 214 MB | 81,4 % | 9,7 % |
| Vosk small-en | 71 MB | 80,4 % | 12,7 % |
| MMS-300m aligner | 1,26 GB | 77,0 % | 7,2 % |
| NeMo Conformer-CTC S | 46 MB | 67,3 % | 5,7 % |
| NeMo Conformer-CTC M | 68 MB | 60,5 % | 4,8 % |
| Zipformer-CTC | 70 MB | 55,2 % | 3,9 % |
| Whisper small.en | 967 MB | 48,3 % | 10,8 % |
| Whisper tiny.en | 151 MB | 45,5 % | 13,2 % |
| NeMo Citrinet-512 | 38 MB | 44,0 % | 7,0 % |
| Whisper base.en | 290 MB | 42,4 % | 19,9 % |

Notas del benchmark segun el autor: dos alineamientos MFA independientes del mismo audio coinciden en el 89,5 % de las palabras dentro de 50 ms, por lo que el benchmark no puede separar sistemas por encima de aproximadamente el 90 %. En las palabras en que las dos referencias coinciden entre si, CavaAlign v1 esta dentro de 50 ms en el 95,1 %. No se publican resultados para idiomas distintos del ingles ni benchmarks de latencia o throughput detallados.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU mediante ONNX Runtime. Memoria maxima reportada: 0,4 GB con el script Python para cinco minutos de audio.
- GPU: no se menciona soporte GPU en la model card; el pipeline indicado es CPU (ONNX Runtime CPU). No hay GPUs recomendadas documentadas.
- Compatibilidad consumer: si, ejecutable en CPU de portatil (benchmark con CPU de 4 nucleos) y en Android con `onnxruntime-android` 1.17 o superior.
- Despliegue: ONNX Runtime (Python y Android). Se mencionan dependencias `onnxruntime`, `numpy`, `soundfile`, `regex` y `num2words`; `numba` es opcional y acelera aproximadamente 4x las grabaciones largas en Python. No se indican integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: cinco minutos de audio se alinean en 12 s en una CPU de portatil de 4 nucleos (en Python, con las condiciones del benchmark del autor). No se publican cifras detalladas por hardware.
- Memoria en longitudes largas: en Python el uso de memoria se mantiene plano con ventanas solapadas; en Kotlin crece con la duracion, por lo que se recomienda procesar capitulo a capitulo.

## Comparativa con modelos similares

| Modelo | Tamano | Palabras dentro de 50 ms (benchmark del autor) | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| CavaAlign v1 | 16 MB | 88,0 % | AGPL-3.0 | ONNX, Python y Android |
| wav2vec2-base (WhisperX) | 378 MB | 84,4 % | No disponible | Hugging Face |
| MMS-300m aligner | 1,26 GB | 77,0 % | No disponible | Hugging Face |
| Whisper small.en | 967 MB | 48,3 % | No disponible | Hugging Face |
| NeMo Conformer-CTC S (46 MB) / Zipformer-CTC (70 MB) | 46 / 70 MB | 67,3 % / 55,2 % | No disponible | Hugging Face / NeMo |

La comparacion se limita al benchmark en ingles publicado por el autor; no hay datos de rendimiento en los otros 34 idiomas ni comparaciones independientes verificadas.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft en red; el uso en productos propietarios o SaaS requiere revision legal o una licencia alternativa del autor.
- Requiere el texto exacto como entrada: no transcribe audio; el alineamiento depende de que la transcripcion coincida con lo hablado. Palabras no cubiertas por el audio se marcan con `measured = false` y heredan el tiempo de la palabra anterior.
- Los resultados publicados son solo en ingles (LibriSpeech); el rendimiento en los otros 34 idiomas no esta documentado. La romanizacion puede perder informacion en idiomas con ortografia no latina compleja (cirilico, diacriticos).
- Techo de medicion: con un 88,0 % y una referencia de concordancia entre referencias del 89,5 %, el benchmark no permite distinguir mejoras por encima del 90 %; no hay evaluacion frente a MFA en otros idiomas.
- En Android, la memoria del alineador crece con la duracion del audio; alinear audiolibros completos de una vez puede agotar memoria. Procesar por capitulos.
- La documentacion no detalla sesgos, composicion de datos de entrenamiento ni limitaciones por acento o ruido; esto debe tratarse como riesgo no cuantificado en produccion.
- Dependencias externas para el pipeline Python (`soundfile`, `num2words`, `regex`); los digitos en idiomas distintos del ingles requieren `num2words`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado en noviembre de 2026: ecosistema, mantenimiento y soporte comunitario no verificados.

## Enlaces

- Hugging Face: https://huggingface.co/cava-reader/cavaalign-v1
- Artefacto del modelo: https://huggingface.co/cava-reader/cavaalign-v1/resolve/main/cavaalign.onnx
- Script de alineamiento (`align.py`) y directorio `kotlin/`: incluidos en el repositorio de Hugging Face
- Imagenes del benchmark: https://huggingface.co/cava-reader/cavaalign-v1/resolve/main/assets/compare.png y https://huggingface.co/cava-reader/cavaalign-v1/resolve/main/assets/compare_dark.png
