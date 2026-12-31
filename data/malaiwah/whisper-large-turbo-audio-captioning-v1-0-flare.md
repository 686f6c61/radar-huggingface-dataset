# malaiwah/whisper-large-turbo-audio-captioning-v1.0-FLARE

## Resumen

`malaiwah/whisper-large-turbo-audio-captioning-v1.0-FLARE` es un paquete de núcleos de ejecución CUDA-graph para Hyperflare (`flare v0.8.1`) que sirve el modelo `cahya/whisper-large-turbo-audio-captioning-v1.0`, un `WhisperForConditionalGeneration` de 809 M de parámetros afinado para generar descripciones concisas en inglés de escenas sonoras a partir de audio no verbal. No es un modelo entrenado desde cero: el autor del repositorio aporta artefactos de compilación firmados y optimizados para GPU Blackwell (SM120), con dos ramas de precisión distinta (`gb202` en BF16 y `gb202-compact` en MXFP8 con bloques escalados).

El problema que resuelve es el despliegue de baja latencia de un modelo de audio-captioning sobre GPUs recientes: los núcleos precompilados evitan la compilación JIT en el arranque y reducen la latencia media de generación de subtítulos a entre 45,99 ms y 59,67 ms, con un factor de tiempo real de 100,4x y 131,9x respectivamente sobre clips de 5 a 7 segundos. Se expone a través de un endpoint compatible con `POST /v1/audio/transcriptions`.

Es relevante ahora por dos motivos: primero, porque demuestra la viabilidad de servir modelos de audio en GPUs SM120 (RTX 5090, RTX PRO 6000 Blackwell) con precisión de 8 bits por bloques; segundo, porque la rama compacta cabe en 2.391 MiB de VRAM en servicio, lo que permite coexistencia con otros modelos en una GPU de 32 GB. El coste es una degradación medible de calidad: el Jaccard de palabras frente a Transformers cae de 0,8498 en `gb202` a 0,6655 en `gb202-compact`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (WhisperForConditionalGeneration): 32 capas de encoder, 4 capas de decoder, 128 bins mel Slaney |
| Parametros totales | 809 M |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible explícitamente; los clips de ejemplo son de 5,0 a 6,92 s a 16 kHz y el payload KV de servicio se especifica a 1024 |
| Tipos de cuantizacion | BF16 (rama `gb202`); bloques escalados MXFP8 `b12x` (rama `gb202-compact`) |
| Idiomas soportados | No disponibles en la informacion proporcionada; las descripciones generadas estan en ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | Núcleos de runtime Hyperflare (payload de 1552,36 MiB en `gb202` y 911,74 MiB en `gb202-compact`); safetensors/GGUF no disponibles |
| Pipeline | automatic-speech-recognition |
| Libreria | hyperflare (`flare v0.8.1`) |
| Modelo base | cahya/whisper-large-turbo-audio-captioning-v1.0 (revision 87506c6c32008eea7041a35fe30fefdafb8e65fe) |
| Tamano del repo | 2.6 GB |
| GPU objetivo | NVIDIA RTX PRO 6000 Blackwell (96 GB, SM120) y RTX 5090 (32 GB, SM120) |

## Arquitectura y entrenamiento

El modelo subyacente es un Whisper de la familia *large-turbo* configurado como `WhisperForConditionalGeneration`, con 32 capas de encoder y solo 4 capas de decoder, lo que explica su huella reducida de 809 M de parámetros frente a los 1.550 M de `whisper-large-v3`. La entrada se representa con 128 bins mel Slaney, una resolución mel superior a los 80 bins de las variantes clásicas. El afinamiento se realizó sobre 1 millón de clips de audio ambiental no vocal del conjunto `mitermix/audiosnippets`, con el objetivo de generar descripciones de escena en inglés en lugar de transcripciones literales.

Sobre esa base, el repositorio FLARE no aporta entrenamiento nuevo, sino compilación y firma de núcleos CUDA-graph en dos precisiones. La rama `gb202` mantiene los pesos en BF16 con un payload de 1.552,36 MiB; la rama `gb202-compact` aplica cuantización MXFP8 con bloques escalados `b12x`, reduciendo el payload a 911,74 MiB. No se documenta en la información disponible si hubo RLHF, DPO ni qué composición detallada tenía el dataset de afinamiento más allá del millón de clips citado. Tampoco se describen innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de descripciones de escenas sonoras no verbales (música, agua, alarmas, ruido ambiental) en inglés, con clips de 5 a 7 segundos en los ejemplos publicados.
- Subtitulado de audio con calidad variable según la rama: la versión BF16 reproduce fielmente el texto de referencia en 2 de 5 escenas de ejemplo, mientras que la compacta no acierta ninguna de forma exacta.
- Procesamiento de voz humana: en el ejemplo `female_speech` produce una descripción del contenido y el tono del hablante, no una transcripción palabra por palabra.
- Servicio HTTP compatible con la ruta `POST /v1/audio/transcriptions` con `response_format=json`, lo que facilita la integración con clientes existentes de la API de transcripción.
- Ejecución acelerada con CUDA-graphs sobre GPU SM120 (Blackwell), con arranque sin compilación JIT.
- No se documentan tool calling, function calling, modo agente, razonamiento multi-paso, visión, audio de salida ni capacidades multilingües en la información disponible.

## Casos de uso

- Indexado de archivos de audio: procesar lotes de grabaciones ambientales a 100x de tiempo real (`gb202`) permite etiquetar miles de horas de material de archivo en minutos, generando metadatos textuales buscables sobre el contenido sonoro.
- Moderación y clasificación de contenido en plataformas de audio: descripciones cortas y deterministas (misma entrada, misma salida con CUDA-graphs) facilitan auditar clips subidos por usuarios y detectar alarmas, gritos o música no declarada.
- Accesibilidad para personas con discapacidad auditiva: generar descripciones de escenas sonoras en vídeo o podcast, aprovechando que el modelo distingue entre agua corriente, sirenas, tonos de alarma y voz.
- Monitorización de entornos industriales o urbanos: clasificar sonidos de alarma y maquinaria en flujos continuos con latencias de 46 a 60 ms por clip, aptas para detección casi en tiempo real.
- Producción musical y post-producción: etiquetado automático de bancos de efectos de sonido, generando descripciones legibles en buscadores internos de muestras.
- Despliegue multi-modelo en una sola GPU: la rama `gb202-compact` ocupa 2.391 MiB de VRAM en servicio sobre una RTX 5090 de 32 GB, lo que deja margen para co-alojar un LLM o un modelo de síntesis de voz en la misma tarjeta.
- Evaluación comparativa de runtimes: el paquete publica métricas de Jaccard frente a Transformers, por lo que sirve como banco de pruebas para medir el impacto de MXFP8 en tareas de captioning de audio.

## Benchmarks y rendimiento

| Metrica | `gb202` (BF16) | `gb202-compact` (MXFP8) |
|---|---|---|
| GPU objetivo | RTX PRO 6000 Blackwell (96 GB, SM120) | RTX 5090 (32 GB, SM120) |
| Payload de núcleos | 1552,36 MiB | 911,74 MiB |
| VRAM pico en servicio (1024 KV) | 3021 MiB | 2391 MiB |
| Latencia media de subtitulado | 59,67 ms | 45,99 ms |
| Factor de tiempo real | 100,4x | 131,9x |
| Jaccard de palabras vs. Transformers oficial | 0,8498 | 0,6655 |
| Coincidencias exactas en 5 escenas de ejemplo | 2/5 | 0/5 |

Latencia por escena en `gb202` (BF16): `plucked_guitar` 67,73 ms, `emergency_siren` 57,02 ms, `rain_and_thunder` 61,26 ms, `digital_alarm_beeps` 53,65 ms y `female_speech` 58,71 ms. En `gb202-compact` (MXFP8): 48,85 ms, 46,16 ms, 48,77 ms, 47,42 ms y 38,74 ms respectivamente. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar de audio en la información disponible.

## Requisitos de hardware

- VRAM en servicio: 3.021 MiB para la rama `gb202` (BF16) y 2.391 MiB para `gb202-compact` (MXFP8), medidas con 1024 en el payload KV.
- GPU objetivo declaradas: NVIDIA RTX PRO 6000 Blackwell de 96 GB (`gb202`) y NVIDIA GeForce RTX 5090 de 32 GB (`gb202-compact`), ambas SM120.
- Coexistencia en GPU de consumo: la rama compacta cabe holgadamente en una RTX 5090 de 32 GB y deja espacio para otros modelos; no se documenta soporte para GPUs anteriores a SM120.
- Despliegue: runtime `flare v0.8.1` con `flare run hf://malaiwah/whisper-large-turbo-audio-captioning-v1.0-FLARE@gb202` (o `@gb202-compact`), sirviendo en `http://127.0.0.1:8000`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: 59,67 ms (100,4x tiempo real) en `gb202` y 45,99 ms (131,9x) en `gb202-compact` como medias sobre los clips de ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Precisión | Rendimiento documentado | Licencia |
|---|---|---|---|---|---|
| malaiwah/whisper-large-turbo-audio-captioning-v1.0-FLARE (`gb202`) | 809 M | Clips de 5 a 7 s en ejemplos | BF16 | 59,67 ms, 100,4x tiempo real, Jaccard 0,8498 | Apache-2.0 |
| malaiwah/whisper-large-turbo-audio-captioning-v1.0-FLARE (`gb202-compact`) | 809 M | Clips de 5 a 7 s en ejemplos | MXFP8 | 45,99 ms, 131,9x tiempo real, Jaccard 0,6655 | Apache-2.0 |
| cahya/whisper-large-turbo-audio-captioning-v1.0 | 809 M | No disponible | BF16 eager (referencia) | Usado como línea base de calidad en las comparativas publicadas (2/5 coincidencias exactas) | Apache-2.0 |
| whisper-large-v3 | 1550 M | No disponible | BF16 | No comparado en la información disponible | Apache-2.0 |

La única comparación directa publicada es contra el modelo base servido con Transformers en BF16 eager. Las variantes largas de Whisper (`whisper-large-v3`) aparecen como referencia de tamaño, pero no hay datos de rendimiento comparativos en la información disponible.

## Limitaciones y advertencias

- La rama `gb202-compact` sacrifica calidad de forma sustancial: 0/5 coincidencias exactas frente a las 2/5 de la BF16 y un Jaccard de palabras de 0,6655 frente a 0,8498. Los textos compactos muestran repeticiones ("intense and intense", "consistent and consistent") y sustituciones de contenido ("laion adjectives" en lugar de "playful vocalizations").
- Riesgo de alucinación descriptiva: el modelo tiende a inventar detalles técnicos o de calidad de grabación no presentes en el audio, como "the recording is clear" o "a slight echo", y en `female_speech` menciona palabras que no aparecen en la referencia oficial de Transformers.
- Las salidas analizadas son descripciones en inglés; no hay evidencia en la información disponible de soporte multilingüe ni de español.
- La licencia Apache-2.0 permite uso comercial, pero el repositorio solo declara herencia del modelo base `cahya/...`; no se detallan condiciones adicionales de los datos de afinamiento `mitermix/audiosnippets`.
- Dependencia fuerte de hardware: los núcleos están compilados y firmados para SM120 (Blackwell). No se documenta compatibilidad con GPU SM86, SM89 o SM90, lo que restringe el despliegue a RTX 5090 y RTX PRO 6000 Blackwell.
- Repositorio sin tracción pública en el momento de la consulta (0 descargas, 0 likes) y creado el 2026-12-31; no hay evidencia de validación por terceros.
- Entrada acotada a clips cortos: los ejemplos publicados oscilan entre 5,0 y 6,92 s; no se documenta comportamiento con audio largo ni segmentación automática.
- La API expuesta se anuncia como transcripción (`/v1/audio/transcriptions`), lo que puede inducir a error a clientes que esperen texto literal y reciban una descripción de escena.

## Enlaces

- Hugging Face: https://huggingface.co/malaiwah/whisper-large-turbo-audio-captioning-v1.0-FLARE
- Modelo base: https://huggingface.co/cahya/whisper-large-turbo-audio-captioning-v1.0
- Dataset citado: `mitermix/audiosnippets` (sin URL directa en la información disponible)
- Imagen comparativa referenciada en la model card: `examples/captioning_comparison.png` dentro del repositorio
- Runtime Hyperflare (`flare v0.8.1`): no se proporciona URL en la información disponible
