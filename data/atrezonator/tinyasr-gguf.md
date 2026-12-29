# atrezonator/TinyASR-GGUF

## Resumen

TinyASR-GGUF es una conversión no oficial a formato GGUF del modelo de reconocimiento automático del habla TinyASR, desarrollado originalmente por TelegramMessenger. La conversión la firma el usuario atrezonator (amx-community) y está pensada para el motor de inferencia audio.cpp. El modelo resuelve transcripción de voz offline con puntuación automática en 23 idiomas, con un tamaño muy reducido: 72,8 millones de parámetros en total y entre 38,9 y 55,0 MB por paquete en cuantización Q4_0.

La relevancia de esta ficha radica en que permite ejecutar ASR de calidad competitiva sin GPU ni conexión a red, con 12 paquetes multilingües de 1 a 4 idiomas cada uno. Su arquitectura es un transducer basado en Zipformer2, e incluye los pesos de VAD de Silero para detección de actividad de voz. Soporte en audio.cpp disponible en la rama `main` desde el 26 de diciembre de 2026 (PR #1886), todavía sin release estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 transducer (encoder Zipformer2 + decoder transducer) con VAD Silero integrado |
| Parametros totales | 72.769.469 (~72,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 (todos los paquetes), Q8_0, F16 y F32 (solo paquete en-ru-uk) |
| Idiomas soportados | 23: ar, az, cs, de, en, es, fa, fr, hi, id, it, km, mr, ms, pl, pt, ru, sk, tr, uk, ur, uz, zh |
| Licencia | GPL-3.0 (pesos Silero VAD: MIT) |
| Formato de pesos | GGUF (audio.cpp, familia `tinyasr`) |

## Arquitectura y entrenamiento

El modelo es un recognition transducer basado en Zipformer2, la arquitectura de encoder eficiente que combina convoluciones y atención con jerarquía de escalas de tiempo. La conversión tomada como origen corresponde a los 12 paquetes Zipformer2 del repositorio TelegramMessenger/TinyASR en la revisión `7a22af6`, donde también están el checkpoint float32 y los ficheros de entrenamiento. La conversión a GGUF cambia únicamente el contenedor y el tipo de almacenamiento de los tensores, no el entrenamiento: los valores de 4 bits del Q4_0 son los publicados por el autor original, reempaquetados sin recuantizar, y los tensores que no encajan en los bloques de ggml se guardan como Q8_0 o F16.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO, ya que la model card de esta conversión no los incluye. Como innovación práctica destacable, cada fichero GGUF integra los pesos de VAD de Silero publicados con TinyASR, de modo que la detección de actividad de voz forma parte del mismo contenedor y del flujo de inferencia.

## Capacidades

- Reconocimiento automático del habla offline con puntuación automática (signos y mayúsculas).
- Transcripción multilingüe en 23 idiomas, agrupados en 12 paquetes de 1 a 4 idiomas.
- Detección de actividad de voz (VAD) integrada mediante pesos Silero incluidos en el GGUF.
- Ejecución en CPU, CUDA, Vulkan y Metal a través de audio.cpp.
- Opción de backend `optimized_v1` en x86-64 con GCC o Clang para mayor velocidad.
- Selección explícita de idioma por paquete (el idioma debe indicarse y pertenecer al paquete).
- Códigos regionales parciales: p. ej. `ar-EG`, `hi-Deva`, `mr-Deva`, `uz-Latn`, `uz-Cyrl`, `zh-Hans`, `zh-Hant`.
- No se documentan capacidades de traducción, diarización, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción offline en dispositivos sin GPU: el modelo corre en CPU con 4 hilos y pesos de 39 a 55 MB, apto para portátiles, Raspberry Pi o dispositivos empotrados.
- Subtitulado de grabaciones largas: la combinación de VAD Silero y transducer permite segmentar voz y transcribir sin depender de servicios en la nube.
- Aplicaciones de privacidad estricta: al ejecutarse localmente, los audios no salen del dispositivo, útil en entornos sanitarios o legales.
- Dictado multilingüe en herramientas de escritorio: el paquete `en-es-it-pt-q4_0.gguf` (41,3 MB) cubre cuatro idiomas europeos con un solo fichero, ideal para editores de texto o notas.
- Procesado por lotes en servidores: con backend CUDA o Vulkan en audio.cpp, el modelo puede transcribir archivos de forma masiva; el Q8_0 es el más rápido en Xeon con AMX y `optimized_v1`.
- Integración en pipelines de audio en producción: la API `audiocpp_cli` y la librería permiten invocar la transcripción con `--task asr --family tinyasr` desde scripts o servicios.
- Transcripción para atención al cliente: con puntuación integrada, el texto resultante es válido para análisis posterior o envío a un LLM.

## Benchmarks y rendimiento

FLEURS test, WER en porcentaje, 4 beams, normalización de texto Whisper con `ё` como `е`:

| | en (647 clips) | ru (775 clips) | uk (750 clips) |
|---|---:|---:|---:|
| TinyASR reconocedor publicado | 7,54 | 5,89 | 6,64 |
| audio.cpp, `q4_0` | 7,46 | 5,97 | 6,69 |

Los intervalos de confianza al 95 % de la diferencia incluyen cero en los tres idiomas; según la documentación, los 20 idiomas restantes se compararon también con el reconocedor publicado (120 a 1015 clips por idioma) sin diferencias significativas.

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K, no aplicables a un modelo ASR) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para CPU; en GPU el modelo cabez en menos de 1 GB con cualquiera de los cuantizados.
- GPU recomendadas: cualquiera compatible con CUDA, Vulkan o Metal; el modelo es lo bastante pequeño para GPUs de gama de entrada.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (incluso integradas) por debajo de 100 MB de pesos.
- Opciones de despliegue: audio.cpp (rama `main`, compilación desde fuente con `-DAUDIOCPP_MODELS=tinyasr`); no está soportado en llama.cpp ni Ollama.
- Backend CPU preferido en x86-64: `optimized_v1` con GCC o Clang.
- Latencia y throughput: no disponibles en la información proporcionada; el autor señala que el Q8_0 es el más rápido en Xeon con AMX y `optimized_v1`.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR-GGUF (esta conversion) | 72,8 M | 23 | no disponible | GPL-3.0 | audio.cpp (rama main) |
| TinyASR original (TelegramMessenger) | no disponible | 23 (38 paquetes, 12 con Zipformer2) | no disponible | GPL-3.0-or-later | Hugging Face, checkpoint float32 y `.tzf.gz` |
| Paquetes Zapformer de TinyASR | no disponible | no soportados en esta conversion | no disponible | GPL-3.0-or-later | no soportado por audio.cpp en esta ficha |

No se dispone de comparativa frente a Whisper, wav2vec2 ni otros ASR en la información proporcionada.

## Limitaciones y advertencias

- La licencia GPL-3.0 es copyleft: cualquier redistribución o producto derivado debe respetar sus obligaciones; conviene revisar compatibilidad antes de uso comercial cerrado.
- Los pesos Silero VAD incluidos son MIT, con obligaciones de atribución.
- Es una conversión no oficial: no está hecha ni avalada por los autores de TinyASR.
- Solo se soportan los 12 paquetes con encoder Zipformer2; los otros 26 paquetes de TinyASR (encoder Zapformer) no funcionan con esta conversión.
- Es necesario indicar el idioma en la invocación y que pertenezca al paquete cargado.
- Limitación conocida en chino: los timestamps de palabras pueden agrupar una frase entera en una sola entrada.
- El soporte en audio.cpp está en `main` desde el 26 de diciembre de 2026 y no en release; v0.9.9 es anterior y no sirve, hay que compilar desde fuente.
- Los ficheros se reemplazaron el 26 de diciembre de 2026 con una nueva spec; la opción de sesión `tinyasr.pipeline` pasó a llamarse `tinyasr.pipeline_overlap`, y los ficheros descargados antes rechazan el nombre nuevo.
- Repositorio recién creado (0 descargas, 0 likes en el momento de la consulta); conviene validar en producción antes de adoptarlo.
- No se documentan sesgos específicos ni tasas de alucinación; no hay información sobre longitudes máximas de audio admitidas ni sobre contextos superiores a una ventana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atrezonator/TinyASR-GGUF
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Revisión del modelo base: https://huggingface.co/TelegramMessenger/TinyASR/tree/7a22af6ecb5b28aab96afb92be6b528b079a4d7d
- Repositorio audio.cpp: https://github.com/0xShug0/audio.cpp
- PR de soporte TinyASR en audio.cpp: https://github.com/0xShug0/audio.cpp/pull/1886
- Documentación del modelo en audio.cpp: https://github.com/0xShug0/audio.cpp/blob/main/docs/models/tinyasr.md
- Script de conversión GGUF: https://github.com/0xShug0/audio.cpp/blob/main/tools/gguf/tinyasr_convert.py
