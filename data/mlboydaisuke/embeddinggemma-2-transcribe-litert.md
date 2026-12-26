# mlboydaisuke/EmbeddingGemma-2-Transcribe-LiteRT

## Resumen

EmbeddingGemma 2 Transcribe LiteRT es una conversión a LiteRT/TFLite del codificador de audio del modelo `google/embeddinggemma-2` junto con un pequeño lector entrenado, orientada a reconocimiento automático de voz (ASR) en inglés directamente en dispositivos Android. El proyecto, publicado por el usuario `mlboydaisuke`, trocea el audio en ventanas de 30 s (o 10 s en la variante para NPU) y transforma cada 40 ms de audio en un vector de 512 dimensiones; un lector de 6 capas y 19,6 M de parámetros convierte cada vector en una de 200 000 palabras inglesas o en un token en blanco.

El interés radica en el despliegue completamente on-device: audio, modelo y transcripción permanecen en el teléfono. En un Galaxy S26 el codificador tarda 156,7 ms por ventana de 30 s en GPU a precisión por defecto, frente a 344,6 ms en fp32, con una tasa de error de palabra del 3,792 % en una grabación de 54 minutos. El repositorio ocupa 2,7 GB y se distribuye bajo licencia Apache 2.0. Es un proyecto independiente no afiliado a Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio transformer (torre de audio de EmbeddingGemma 2) + lector transformer de 6 capas con CTC |
| Parametros totales | No disponible el total conjunto; lector v2: 19,6 M de parametros. Encoder: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas fijas de 30 s (750 tokens) o 10 s (250 tokens); solapamiento de 96 tokens a la izquierda y 1 a la derecha |
| Tipos de cuantizacion | Pesos en float16 en capas fully connected y convolucionales, convertidos a float32 en el grafo; normalizaciones reescaladas para rango float16; lector en float32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite/LiteRT (`.tflite`), vocabulario en `vocab.txt` |

## Arquitectura y entrenamiento

El codificador es la torre de audio más `embed_audio` de `google/embeddinggemma-2` (revisión `914f7f89`), exportado con litert-torch 0.10.0 para LiteRT 2.2.0 `CompiledModel`. Recibe un espectrograma log-mel de 128 bins generado con `Gemma4AudioFeatureExtractor` (audio a 16 kHz, trama de 20 ms cada 10 ms) y produce un vector de 512 dimensiones por cada 40 ms de audio. Las capas fully connected y convolucionales almacenan pesos en float16 y los convierten a float32 dentro del grafo. Existen dos ficheros de codificador: uno para ventanas de 30 s (firma `audio_30s`, usado en CPU y GPU) y otro para 10 s (firma `audio_10s`, usado en NPU).

El lector v2 es un transformer de 6 capas con 19,6 M de parámetros, entrenado con CTC sobre los tres conjuntos de entrenamiento de LibriSpeech (960 h, de las cuales 890 h tras excluir enunciados con palabras fuera del vocabulario). Incluye en el mismo grafo la tabla de palabras (embedding de texto de EmbeddingGemma 2 de cada una de las 200 000 palabras en float16) y un argmax. Un token se asigna a su mejor palabra salvo que el token en blanco puntúe más alto; las repeticiones consecutivas se colapsan y los blancos se descartan. La versión v1 del lector (4 capas, 13,3 M de parámetros, entrenada con LibriSpeech train-clean-100) corresponde a la revisión `54d0e902` del repositorio.

## Capacidades

- Reconocimiento automático de voz en inglés con transcripción palabra a palabra sobre un vocabulario de 200 000 palabras.
- Inferencia completamente on-device en Android, sin envío de audio a servidores.
- Procesamiento por ventanas con solapamiento controlado (96 tokens a la izquierda, 1 a la derecha) para transcripciones de larga duración.
- Ejecución en CPU, GPU (ventana de 30 s) y NPU (ventana de 10 s) mediante LiteRT.
- Salida por token con puntuación (`best`, 216,351 veces el coseno con el embedding de texto de la palabra) y puntuación del token en blanco.
- No soporta tool calling, agentes, visión ni audio multilingüe; el idioma es únicamente inglés.

## Casos de uso

- Transcripción de reuniones en el móvil: el modelo procesa grabaciones de larga duración con ventanas solapadas de 30 s y mantiene todo el contenido en el dispositivo, útil en entornos con requisitos de privacidad.
- Dictado offline: integrado en una app Android, permite escribir por voz sin conexión con una tasa de error de palabra del 3,792 % en la evaluación publicada.
- Notas de voz en aplicaciones de productividad: convierte grabaciones en texto con el lector incluido en el propio grafo y sin dependencia de servicios en la nube.
- Subtitulado local de contenido en inglés: la latencia de 156,7 ms por ventana de 30 s en GPU permite generar subtítulos con retardo bajo en dispositivos compatibles.
- Accesibilidad: transcripción en tiempo casi real para personas con dificultades auditivas mediante la app `eg2-transcribe`.
- Procesamiento de audio en campo (periodismo, trabajo de campo): la app funciona sin conectividad y conserva los datos en el teléfono.
- Evaluación e investigación de ASR on-device: los ficheros LiteRT y el código del lector permiten reproducir y comparar la conversión frente al modelo PyTorch original.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tasa de error de palabra (WER), grabación de 54 min, lector fp32 | 3,792 % |
| WER en el mismo caso con variante de precisión | 3,812 % (2026-10-31) |
| Latencia del codificador, ventana de 30 s, Galaxy S26 GPU, precision por defecto | 156,7 ms |
| Latencia del codificador, ventana de 30 s, Galaxy S26 GPU, fp32 | 344,6 ms |
| Sobrecoste por solapamiento (750/653) | 1,149× |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- Encoder de 30 s: 589 273 696 bytes; encoder de 10 s: 589 015 376 bytes. Lector: 386 726 384 bytes (30 s) o 386 470 384 bytes (10 s). Repositorio completo: 2,7 GB.
- Recomendado para el flujo objetivo: smartphone Android con LiteRT 2.2.0 `CompiledModel` (probado en Galaxy S26; CPU y GPU para ventanas de 30 s, NPU para ventanas de 10 s).
- No está pensado para GPU de servidor; no hay cifras publicadas de VRAM para A100, H100 o RTX 4090.
- Despliegue en Android vía la app `eg2-transcribe` (los ficheros se colocan en el directorio de la app y en `reader/`).
- Latencia medida: 156,7 ms por ventana de 30 s en GPU a precisión por defecto; throughput no disponible.
- Demo web alternativa en el Space `mlboydaisuke/embeddinggemma-2-transcribe` (ejecuta los modelos PyTorch float32, no los ficheros LiteRT).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmbeddingGemma-2-Transcribe-LiteRT (este) | ASR on-device en LiteRT | Lector 19,6 M (total no disponible) | Ventanas de 30 s / 10 s, solo ingles | Apache 2.0 | Hugging Face + app Android |
| google/embeddinggemma-2 (base) | Modelo de embeddings de audio/texto | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| EmbeddingGemma-2-Transcribe-Reader | Lector de transcripcion (repo hermano) | 19,6 M (v2) | Depende del encoder | No disponible | Hugging Face |
| Alternativas ASR Android comercial (p. ej. servicios de dictado) | ASR en nube/dispositivo | No disponible | No disponible | Propietaria | SDK cerrados |

No hay datos de rendimiento comparativo publicados entre este modelo y alternativas equivalentes.

## Limitaciones y advertencias

- Solo inglés: cualquier audio en otro idioma no está soportado.
- Vocabulario cerrado de 200 000 palabras: nombres propios, siglas, jerga y neologismos fuera de la tabla no pueden transcribirse.
- Los tokens al inicio de cada ventana se degradan porque el encoder no ve audio previo; el esquema de solapamiento (96 tokens a la izquierda) mitiga el problema, pero introduce un 1,149× de cómputo.
- La tabla de palabras depende de los embeddings de texto de EmbeddingGemma 2, con sesgos heredados del modelo base no documentados en la información disponible.
- Riesgo de alucinación en pauses y silencios no cuantificado; el mecanismo de token en blanco reduce inserciones pero no hay evaluación publicada de falsos positivos.
- Los ficheros LiteRT se han probado en un Galaxy S26 con LiteRT 2.2.0; el comportamiento en otros dispositivos, precisiones o versiones de LiteRT no está documentado.
- La demo web no ejecuta estos ficheros LiteRT sino los modelos PyTorch float32 originales.
- Proyecto independiente no afiliado a Google; el mantenimiento depende del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/EmbeddingGemma-2-Transcribe-LiteRT
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Repositorio del lector: https://huggingface.co/mlboydaisuke/EmbeddingGemma-2-Transcribe-Reader
- App Android: https://github.com/john-rocky/eg2-transcribe
- Demo en Space: https://huggingface.co/spaces/mlboydaisuke/embeddinggemma-2-transcribe
- Publicación de inspiración: Shahir (@TslShahir), 2026-10-13 (sin URL directa disponible)
