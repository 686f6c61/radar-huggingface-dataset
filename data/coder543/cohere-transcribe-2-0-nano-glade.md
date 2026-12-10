# coder543/cohere-transcribe-2.0-nano-glade

## Resumen

Cohere Transcribe 2.0 Nano for Glade es una conversión del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, empaquetada por el usuario coder543 para el runtime Glade sobre Core AI de Apple. No es un modelo entrenado desde cero, sino una cuantización y recompilación de los grafos del modelo original para ejecución on-device en Apple Silicon (ANE), con pesos W8A16 para encoder y decoder y una cabeza de refinamiento de fronteras de palabra en FP16 puro sobre ANE.

El modelo resuelve transcripción de audio a texto en 14 idiomas con marcas de tiempo a nivel de palabra de forma nativa, sin depender de la nube. La arquitectura subyacente combina un encoder Conformer de 24 capas con un decoder autorregresivo de cuatro capas, lo que da un modelo compacto (repo de 1,5 GB) orientado a latencia baja y consumo reducido en dispositivos Apple.

Su relevancia actual radica en que demuestra que la transcripción de alta calidad (WER del 2,12% en la muestra de referencia) puede ejecutarse íntegramente en un iPhone o un MacBook, con factores de tiempo real superiores a 200× en modo de una sola lane y superiores a 400× con el batching por defecto de 16 lanes, manteniendo identificadores de token y timings idénticos entre anchos de lote.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Conformer de 24 capas + decoder autorregresivo de 4 capas (seq2seq) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | chunks de audio de hasta 35 segundos por procesamiento (16 kHz mono) |
| Tipos de cuantizacion | W8A16 en encoder y decoder; FP16 en cabeza de refinamiento de fronteras de palabra y proyección CTC de timestamps |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos Core AI (Core ML/ANE), ficheros FP16 (`word-timestamp.f16`), tokenizers upstream; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un encoder Conformer de 24 capas seguido de un decoder autorregresivo de cuatro capas, un diseño habitual en ASR moderno que combina convoluciones locales con autoatención para capturar dependencias acústicas y de largo plazo. El paquete Glade no reentrena el modelo: convierte los grafos originales a Core AI con 13 entry points, todos ubicados en la Neural Engine (ANE), y añade componentes propios: una cabeza de refinamiento de fronteras de palabra en FP16 sobre ANE y pesos de proyección CTC de timestamps en FP16 mapeados en memoria (`word-timestamp.f16`) que se evalúan en el host únicamente sobre las clases decodificadas activas de cada chunk.

El runtime on-device usa decodificación greedy con batching continuo de relleno de slots sobre hasta 16 chunks por defecto, tanto en macOS como en dispositivos móviles, compactando de 16 a 4 a 1 lanes durante el drenaje final. El modelo acepta audio mono a 16 kHz y procesa grabaciones en chunks de hasta 35 segundos. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base; esa información no está disponible en la documentación proporcionada.

## Capacidades

- Transcripción de voz a texto en 14 idiomas con detección automática de idioma o pistas de idioma explícitas.
- Modos verbatim y clean: el primero preserva el habla literal y el segundo produce una salida más limpia.
- Marcas de tiempo a nivel de palabra nativas, sin post-procesado externo.
- Alineación forzada independiente (standalone forced alignment) validada en la cualificación.
- Procesamiento de audio mono a 16 kHz en chunks de hasta 35 segundos.
- Batching continuo con hasta 16 chunks en paralelo por defecto.
- Ejecución on-device en Apple Silicon (ANE) en macOS e iOS, sin llamadas a servicios externos.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo exclusivamente de ASR.

## Casos de uso

- Transcripción de reuniones en local: el modelo procesa grabaciones en chunks de 35 segundos con batching de 16 lanes, lo que permite transcribir una reunión de una hora en un MacBook en pocos minutos sin enviar audio a la nube y con marcas de tiempo por palabra para generar actas navegables.
- Subtitulado automático en dispositivos móviles: con latencia de 112,8 ms para un clip de 20 segundos en iPhone Duo, el modelo puede generar subtítulos casi en tiempo real en una app iOS que use `STTRecordingTranscriber`, manteniendo el audio en el dispositivo.
- Dictado y notas de voz en aplicaciones de productividad: la ejecución on-device con 654-749 MB de memoria pico en modo single lane encaja en apps de iPhone y Mac que necesitan dictado sin conexión y sin coste por minuto de API.
- Indexación y búsqueda de archivos de audio: las marcas de tiempo por palabra permiten construir índices de búsqueda alineados con el audio, útiles en archivos de podcasts, entrevistas o grabaciones de investigación.
- Cumplimiento y privacidad en sectores regulados: al ejecutarse íntegramente en el dispositivo con licencia Apache 2.0, es apto para transcripción de consultas médicas o llamadas legales donde el audio no puede salir del terminal.
- Investigación lingüística multilingüe: el soporte de 14 idiomas con detección automática y modos verbatim/clean permite comparar transcripciones literales frente a normalizadas en corpus multilingües.
- Generación de datos de entrenamiento para ASR: la alineación forzada independiente y los timings por palabra facilitan la creación de corpus etiquetados a partir de audio sin transcripción previa.

## Benchmarks y rendimiento

Resultados publicados en la model card (medianas de tres ejecuciones en caliente sobre el discurso JFK Rice de 18 minutos y su clip inicial de 20 segundos):

| Dispositivo | Modo | Factor tiempo real (18 min) | Palabras por minuto | Clip 20 s | Memoria pico | Preparación en frío |
|---|---|---:|---:|---:|---:|---:|
| MacBook Pro M5 Max (64 GB) | Single lane | 227,1× | 27.379 | 99,5 ms (201,0×) | 749 MB | 34,8 s (0,04 s en caché) |
| MacBook Pro M5 Max (64 GB) | 16 lanes (por defecto) | 448,8× | 54.115 | 99,5 ms (201,0×) | 1.358 MB | 34,8 s (0,04 s en caché) |
| iPhone Duo (12 GB) | Single lane | 195,3× | 23.547 | 112,8 ms (177,4×) | 747 MB | 64,4 s (0,10 s en caché) |
| iPhone Duo (12 GB) | 16 lanes (por defecto) | 493,7× | 59.523 | 112,8 ms (177,4×) | 1.413 MB | 64,4 s (0,10 s en caché) |
| iPhone 15 Pro Max (8 GB) | Single lane | 115,5× | 13.922 | 186,9 ms (107,0×) | 654 MB | 47,8 s (0,48 s en caché) |
| iPhone 15 Pro Max (8 GB) | 16 lanes (por defecto) | 234,4× | 28.261 | 186,9 ms (107,0×) | 1.137 MB | 47,8 s (0,48 s en caché) |

Word error rate de 2,12% medido con whisper-normalizer 0.1.15 y jiwer 4.0.0 sobre la transcripción de referencia de 2.201 palabras. Todos los dispositivos y anchos de lote produjeron identificadores de token y timings de palabra idénticos. La cualificación cubrió 14 idiomas, modo clean en árabe, inglés y francés, detección automática de idioma en japonés y alineación forzada independiente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo es exclusivamente de ASR.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 654-749 MB en modo single lane y 1.137-1.413 MB con 16 lanes, según dispositivo.
- GPU/SoC recomendados: Apple Silicon con Neural Engine. Validado en M5 Max, iPhone Duo (12 GB) e iPhone 15 Pro Max (8 GB).
- Cabe en dispositivos de consumo Apple: sí, en iPhone 15 Pro Max con 8 GB y en cualquier Mac con Apple Silicon; no está pensado para GPUs NVIDIA ni AMD.
- Opciones de despliegue: runtime Glade sobre Core AI (Core ML/ANE). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de texto generativo estándar.
- Latencia y throughput: 99,5 ms para un clip de 20 segundos en M5 Max y 186,9 ms en iPhone 15 Pro Max; factores de tiempo real de 115× a 494× según dispositivo y ancho de lote.
- Preparación en frío: entre 34,8 s (M5 Max) y 64,4 s (iPhone Duo) la primera vez; posteriormente 0,04-0,48 s con caché.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano for Glade | no disponible (repo 1,5 GB) | 35 s por chunk | 14 | Apache 2.0 | On-device Apple (Core AI/ANE) |
| Cohere Transcribe 2.0 (bundle completo) | no disponible | no disponible | no disponible | Apache 2.0 | On-device Apple (Core AI/ANE) |
| Whisper large-v3 (OpenAI) | 1.550 M | 30 s por ventana | ~99 | MIT | GPU/CPU, múltiples runtimes |
| Whisper small (OpenAI) | 244 M | 30 s por ventana | ~99 | MIT | GPU/CPU, múltiples runtimes |

La comparación con Whisper es orientativa: la model card no publica una comparativa directa de WER frente a Whisper en los mismos conjuntos, por lo que no se dispone de datos homogéneos de rendimiento entre ambos. El bundle completo de Cohere Transcribe 2.0 se distribuye en un repositorio separado del mismo autor.

## Limitaciones y advertencias

- Solo procesa audio mono a 16 kHz; no admite otros formatos o frecuencias sin remuestreo previo.
- Procesa en chunks de hasta 35 segundos, lo que puede afectar a la coherencia en grabaciones con cambios de hablante dentro del chunk.
- El WER de 2,12% se midió sobre una única muestra en inglés (discurso JFK Rice); no hay datos de WER por idioma publicados.
- La model card no detalla sesgos conocidos, composición del dataset de entrenamiento ni evaluación de alucinaciones en ASR.
- Depende del runtime Glade y de Core AI en Apple Silicon; no es portable a otras plataformas sin reconversión.
- La preparación en frío puede tardar hasta 64,4 s en móvil, lo que exige gestión de caché en producción.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base CohereLabs/cohere-transcribe-2.0-nano antes de uso comercial.
- No se documentan capacidades de texto generativo, razonamiento ni tool calling; no debe emplearse fuera de tareas de ASR y alineación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/coder543/cohere-transcribe-2.0-nano-glade
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Revisión concreta del modelo base usada en la conversión: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/tree/f99c59783033a47d6258fc658ed64b6e5be9c2de
- Bundle del modelo completo: https://huggingface.co/coder543/cohere-transcribe-2.0-glade
- Repositorio de benchmarks STT: https://github.com/coder543/stt-bench-matrix
- Muestra de audio JFK Rice: https://github.com/coder543/stt-bench-matrix/blob/454f8edb6bf69b9c6630bafadda1da0c0a919614/samples/jfk_rice_16k.wav
- Clip de 20 segundos: https://github.com/coder543/stt-bench-matrix/blob/454f8edb6bf69b9c6630bafadda1da0c0a919614/samples/jfk_rice_16k_20s.wav
- Transcripción de referencia: https://github.com/coder543/stt-bench-matrix/blob/454f8edb6bf69b9c6630bafadda1da0c0a919614/samples/jfk_rice_16k.txt
