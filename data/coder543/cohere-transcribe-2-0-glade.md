# coder543/cohere-transcribe-2.0-glade

## Resumen

Cohere Transcribe 2.0 for Glade es una conversión optimizada del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 de CohereLabs, empaquetada por el usuario coder543 para su ejecución on-device mediante el runtime Glade sobre Apple Silicon (Neural Engine y GPU integrada). El bundle incluye el encoder Conformer de 48 capas y el decoder autorregresivo de 8 capas, cuantizados en W8A16 para el encoder y FP16 para el decoder, con 15 puntos de entrada colocados en la ANE.

El modelo resuelve el problema de la transcripción de audio en local sin depender de la nube, manteniendo modos de transcripción verbatim y clean, detección automática de idioma o pistas de idioma, y marcas de tiempo a nivel de palabra de forma nativa. Procesa audio mono a 16 kHz en fragmentos de hasta 35 segundos y utiliza decodificación greedy con batching por relleno de slots (hasta 16 carriles en Macs con 16 GiB o más).

Es relevante porque demuestra que un modelo ASR de tamaño considerable puede ejecutarse íntegramente en hardware de consumo Apple con factores de tiempo real superiores a 100x en un MacBook Pro M5 Max y superiores a 60x en un iPhone 15 Pro Max, manteniendo una tasa de error de palabra del 1,98% y cobertura de 14 idiomas con coincidencia bit-exacta frente a la referencia FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder de 48 capas) + decoder autorregresivo de 8 capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | fragmentos de audio de hasta 35 segundos por chunk |
| Tipos de cuantizacion | W8A16 (encoder), FP16 (decoder, cabeza de refinamiento y pesos CTC) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Core AI / Glade bundle (grafos ANE), `word-timestamp.f16`, tokenizers upstream |
| Tamano del repo | 10,5 GB |
| Entrada de audio | mono, 16 kHz |
| Puntos de entrada | 15 (todos colocados en ANE) |
| Base model | CohereLabs/cohere-transcribe-2.0 |

## Arquitectura y entrenamiento

La arquitectura combina un encoder Conformer de 48 capas con un decoder autorregresivo de 8 capas, un esquema habitual en ASR moderno que captura dependencias locales y globales del audio mediante atención y convoluciones. La conversión a Glade divide el encoder en tres etapas de 16 capas con reescalado exacto de potencias de dos en SwiGLU para evitar desbordamientos del acumulador FP16 en la Neural Engine, y añade una cabeza de refinamiento de fronteras de palabra en FP16 pura sobre ANE.

El bundle incluye además pesos de proyección CTC de marcas de tiempo (`word-timestamp.f16`) mapeados en memoria y evaluados en el host solo sobre las clases decodificadas activas por chunk, lo que permite alineación forzada y timestamps de palabra sin coste adicional significativo. La decodificación es greedy con batching por relleno continuo de slots y compactación de carriles 16 → 4 → 1 durante el drenaje final. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático del habla en 14 idiomas con detección automática de idioma o pistas explícitas.
- Modos de transcripción verbatim (literal, incluyendo muletillas) y clean (texto limpio).
- Marcas de tiempo a nivel de palabra nativas mediante proyección CTC.
- Alineación forzada independiente (standalone forced alignment).
- Procesamiento por chunks de hasta 35 segundos con batching multi-carril.
- Ejecución on-device completa en Apple Silicon (ANE + GPU), sin conexión a red.
- Salida determinista: todos los dispositivos y anchos de batch producen los mismos token IDs.

## Casos de uso

- Transcripción de reuniones y entrevistas en local: el modelo procesa audio en fragmentos de 35 segundos con batching de hasta 16 carriles, lo que permite transcribir una hora de audio en menos de un minuto en un MacBook Pro M5 Max manteniendo los datos en el dispositivo.
- Subtitulado con marcas de tiempo: la proyección CTC nativa proporciona timestamps por palabra, adecuados para generar subtítulos SRT/VTT sincronizados sin un paso de alineación posterior.
- Dictado y notas de voz en iPhone: con factores de tiempo real de 65x en un iPhone 15 Pro Max y 145x en un iPhone Duo, la transcripción se percibe como instantánea en grabaciones cortas.
- Atención al cliente y análisis de llamadas: los modos verbatim y clean permiten obtener tanto la transcripción literal para auditoría como una versión limpia para análisis de sentimiento o resumen, con soporte multilingüe en 14 idiomas.
- Investigación lingüística y corpus: la alineación forzada independiente y la cobertura de idiomas como árabe, griego, japonés o coreano facilitan la creación de corpus anotados a nivel de palabra.
- Aplicaciones de accesibilidad: transcripción en tiempo real de conversaciones presenciales en dispositivos Apple sin enviar audio a servidores externos, con memoria pico de 2,4-3,6 GB según el número de carriles.
- Pipelines de archivado de audio: el modelo puede procesar lotes largos en segundo plano en Macs con 16 GiB o más aprovechando los 16 carriles por defecto.

## Benchmarks y rendimiento

Mediana de tres ejecuciones en caliente sobre el discurso JFK Rice de 18 minutos y su clip inicial de 20 segundos. El WER global es del 1,98% (whisper-normalizer 0.1.15, jiwer 4.0.0).

| Dispositivo | Modo | Factor tiempo real | Palabras/min | Clip 20 s | Memoria pico | Preparación en frío |
|---|---|---:|---:|---:|---:|---:|
| MacBook Pro M5 Max (64 GB) | 1 carril | 96,7x | 11.658 | 255,3 ms (78,3x) | 2.477 MB | 87,1 s (0,05 s en caché) |
| MacBook Pro M5 Max (64 GB) | 16 carriles | 144,3x | 17.401 | 255,3 ms (78,3x) | 3.567 MB | 87,1 s (0,05 s en caché) |
| iPhone Duo (12 GB) | 1 carril | 84,4x | 10.172 | 234,2 ms (85,4x) | 2.549 MB | 160,9 s (0,14 s en caché) |
| iPhone Duo (12 GB) | 4 carriles | 145,0x | 17.481 | 234,2 ms (85,4x) | 3.309 MB | 160,9 s (0,14 s en caché) |
| iPhone 15 Pro Max (8 GB) | 1 carril | 49,1x | 5.914 | 500,4 ms (40,0x) | 2.405 MB | 165,1 s (0,17 s en caché) |
| iPhone 15 Pro Max (8 GB) | 4 carriles | 65,4x | 7.889 | 500,4 ms (40,0x) | 3.070 MB | 165,1 s (0,17 s en caché) |

Las ejecuciones de 16 carriles también completaron dentro de los límites de memoria: 135,3x / 3.616 MB en iPhone Duo y 70,3x / 3.359 MB en iPhone 15 Pro Max. La validación cubrió 14 idiomas con coincidencia bit-exacta 18/18 frente a la referencia FP16 del encoder, modo clean en árabe, inglés y francés, detección automática de idioma en japonés y alineación forzada independiente.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con Neural Engine (Macs M-series, iPhone). No se menciona soporte para GPU NVIDIA ni CPU x86.
- Memoria pico en inferencia: 2,4-3,6 GB según dispositivo y número de carriles.
- Macs con 16 GiB o más: hasta 16 carriles de batching (modo por defecto en M5 Max).
- Macs con menos memoria y dispositivos móviles: hasta 4 carriles.
- iPhone 15 Pro Max (8 GB): 49,1x en un carril y 65,4x con 4 carriles.
- Preparación en frío: entre 87 y 165 segundos la primera vez; posteriormente 0,05-0,17 segundos desde caché.
- Despliegue: runtime Glade con Core AI; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Glade (este) | Conformer 48 capas + decoder 8 capas, W8A16/FP16 | 14 | Apache 2.0 | On-device Apple Silicon (Glade/Core AI) | 1,98% WER, timestamps de palabra, 144x RTR en M5 Max |
| Cohere Transcribe 2.0 (base) | Conformer + decoder autorregresivo | 14 | Apache 2.0 | Servidor / GPU | Referencia FP16 del bundle; sin cifras de rendimiento en la información disponible |
| Cohere Transcribe 2.0 Nano Glade | Variante reducida del mismo modelo | 14 | Apache 2.0 | On-device Apple Silicon | Mismos modos de transcripción; sin cifras de rendimiento en la información disponible |
| Whisper (familia OpenAI) | Transformer encoder-decoder | ~99 | MIT | Múltiple (GPU, CPU, on-device) | Usado como normalizador de referencia en la evaluación; sin comparación directa de WER en la información disponible |

## Limitaciones y advertencias

- Solo funciona en el ecosistema Apple Silicon mediante el runtime Glade; no hay pesos en safetensors, GGUF ni compatibilidad con frameworks de servidor convencionales.
- Los fragmentos de audio están limitados a 35 segundos; audios más largos requieren troceado y gestión de solapamientos.
- La preparación en frío tarda entre 87 y 165 segundos, lo que penaliza el primer arranque en producción.
- El rendimiento depende del estado térmico: las pruebas en iPhone se realizaron en estado térmico fair/serious.
- No se dispone de datos sobre sesgos del modelo base ni sobre tasas de alucinación en condiciones de audio ruidoso.
- El WER del 1,98% corresponde a un único conjunto de evaluación en inglés; no hay cifras por idioma en la información disponible.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Cohere Transcribe 2.0 para uso comercial.
- El repositorio tiene 0 likes y 861 descargas, por lo que la validación comunitaria es aún limitada.

## Enlaces

- Hugging Face: https://huggingface.co/coder543/cohere-transcribe-2.0-glade
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Revisión del modelo base usada en la conversión: https://huggingface.co/CohereLabs/cohere-transcribe-2.0/tree/2562dea0dd1c526a942d5e5c2b53a2af53d8b401
- Bundle Nano: https://huggingface.co/coder543/cohere-transcribe-2.0-nano-glade
- Repositorio de benchmarks: https://github.com/coder543/stt-bench-matrix
- Audio de evaluación JFK Rice: https://github.com/coder543/stt-bench-matrix/blob/454f8edb6bf69b9c6630bafadda1da0c0a919614/samples/jfk_rice_16k.wav
- Clip de 20 segundos: https://github.com/coder543/stt-bench-matrix/blob/454f8edb6bf69b9c6630bafadda1da0c0a919614/samples/jfk_rice_16k_20s.wav
- Transcripción de referencia: https://github.com/coder543/stt-bench-matrix/blob/454f8edb6bf69b9c6630bafadda1da0c0a919614/samples/jfk_rice_16k.txt
