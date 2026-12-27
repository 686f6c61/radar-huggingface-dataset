# amx-community/TinyASR-GGUF

## Resumen

TinyASR-GGUF es la conversión a formato GGUF para el motor audio.cpp de los 12 paquetes Zipformer2 que componen el modelo de reconocimiento automático de voz TinyASR, publicado originalmente por TelegramMessenger. El modelo base resuelve transcripción offline de audio con puntuación automática en 23 idiomas, con un tamaño de aproximadamente 63 millones de parámetros por paquete (el repositorio en el Hub reporta 72.769.469 parámetros totales de pesos), lo que permite ejecutarlo en CPU y en GPU de gama doméstica con huellas de memoria de entre 38 y 55 MB en cuantización Q4_0.

La relevancia de esta conversión radica en que expone el modelo a un stack de inferencia ligero y portable (audio.cpp), con soporte para backends CPU, CUDA, Vulkan y Metal, integrando además los pesos de Silero VAD publicados junto a TinyASR para detección de actividad de voz. Los paquetes cubren idiomas como inglés, ruso y ucraniano (el paquete por defecto), además de árabe, persa, jemer, hindi, maratí, urdu, indonesio, malayo, polaco, checo, eslovaco, turco, azerí, uzbeko, chino y un paquete multilingüe con español, italiano y portugués.

La conversión es no oficial, realizada por amx-community el 26 de diciembre de 2026 sobre la revisión `7a22af6` del repositorio original, y mantiene la licencia GPL-3.0 del proyecto TinyASR.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer2 (transducer ASR), más Silero VAD embebido |
| Parámetros totales | 72.769.469 (repositorio); ~63M por paquete según la model card |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de voz por segmentos de audio) |
| Tipos de cuantización | Q4_0 (por defecto), Q8_0, F16 y F32 en el paquete en-ru-uk; Q4_0 en el resto |
| Idiomas soportados | 23 en total repartidos en 12 paquetes: ar, az, cs, de, en, es, fa, fr, hi, id, it, km, mr, ms, pl, pt, ru, sk, tr, uk, ur, uz, zh |
| Licencia | GPL-3.0 (los pesos Silero VAD embebidos son MIT) |
| Formato de pesos | GGUF (audio.cpp) |
| Librería | audio.cpp |
| Pipeline | automatic-speech-recognition |
| Modelo base | TelegramMessenger/TinyASR (revisión 7a22af6) |
| Tamaño del repositorio | 3.0 GB |
| Descargas | 4386 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transducer con encoder Zipformer2, típica de los sistemas de reconocimiento automático de voz end-to-end. Cada uno de los 12 paquetes agrupa entre uno y cuatro idiomas y se ha entrenado y publicado de forma independiente, lo que da una huella de parámetros de aproximadamente 63 millones por paquete. La salida incluye puntuación automática, sin necesidad de un modelo de puntuación externo.

No se dispone de información detallada en la fuente sobre volumen de tokens de entrenamiento, composición del dataset, ni sobre si se aplicó RLHF o DPO; esos datos no están en la información proporcionada. La conversión realizada por amx-community se limita al contenedor GGUF y al tipo de almacenamiento de los tensores (empaquetado de los valores 4-bit publicados, con Q8_0 o F16 para los tensores que no encajan en los bloques de ggml), sin reentrenamiento ni cambios en los pesos. Los 26 paquetes restantes del repositorio original emplean una arquitectura de encoder distinta (Zapformer) y no están cubiertos por esta conversión.

## Capacidades

- Transcripción de voz offline (ASR) con puntuación automática en 23 idiomas.
- Reconocimiento de actividad de voz integrado mediante los pesos de Silero VAD embebidos en cada archivo GGUF.
- Soporte de variantes regionales y de escritura: `ar-EG`, `hi-Deva`, `mr-Deva`, `uz-Latn`, `uz-Cyrl`, `zh-Hans` y `zh-Hant`.
- Ejecución multiplataforma vía audio.cpp en backends CPU, CUDA, Vulkan y Metal.
- Selección de idioma obligatoria: el modelo no detecta el idioma automáticamente; hay que indicar uno de los códigos soportados por el paquete cargado.
- Backend optimizado `optimized_v1` en x86-64 con GCC o Clang, que según la model card mejora la velocidad con mínima variación de WER.
- No dispone de tool calling, capacidades de agente, visión ni modo de razonamiento; es un modelo puramente de reconocimiento de voz.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: el modelo procesa audio en CPU con 42,7 MB de huella (Q4_0 del paquete en-ru-uk), ideal para aplicaciones de escritorio donde no se quiere enviar audio a la nube.
- Subtitulado y generación de actas multilingües para organizaciones con plantillas en ruso, ucraniano y otros idiomas cubiertos, aprovechando la puntuación automática para reducir postprocesado.
- Procesamiento de audios largos en entornos con poca memoria: el pipeline de VAD embebido permite segmentar y procesar flujos sin mantener todo el audio cargado.
- Aplicaciones móviles o dispositivos empotrados con Metal o Vulkan: el tamaño de los GGUF Q4_0 (aproximadamente 38-55 MB) permite integrar ASR en entornos sin GPU dedicada.
- Pipelines de archivado y búsqueda sobre grabaciones históricas: conversión masiva de audio a texto en batch en servidores CPU con el backend `optimized_v1` y múltiples hilos.
- Reconocimiento en entornos sin conectividad o con requisitos de privacidad estrictos (sanidad, legal, administración), donde los datos de audio no pueden salir del perímetro.
- Sistemas de transcripción para centros de atención con idiomas cubiertos como español, italiano y portugués mediante el paquete `en-es-it-pt`.
- Detección y transcripción en tiempo real de llamadas o mensajes de voz en aplicaciones chat, usando el VAD Silero integrado para activar el modelo solo cuando hay voz.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre los conjuntos de test de FLEURS, WER en porcentaje, 4 beams, normalización de texto de Whisper con `ё` contado como `е`:

| Idioma | Reconocedor TinyASR publicado | audio.cpp, Q4_0 |
|---|---:|---:|
| en (647 clips) | 7,54 | 7,46 |
| ru (775 clips) | 5,89 | 5,97 |
| uk (750 clips) | 6,64 | 6,69 |

La model card indica que los intervalos de confianza al 95 % de la diferencia incluyen cero en los tres idiomas, y que en los otros 20 idiomas tampoco se observaron diferencias significativas sobre entre 120 y 1015 clips cada uno. La tabla completa está en la documentación del repositorio de audio.cpp.

## Requisitos de hardware

- VRAM estimada: prácticamente nula en CPU; en GPU, menos de 200 MB en Q4_0 y alrededor de 300 MB en F16 (según tamaño de archivo de 38,9-55 MB en Q4_0 y 129,8 MB en F16 para el paquete en-ru-uk).
- GPU recomendadas: cualquiera compatible con CUDA, Vulkan o Metal; no requiere GPU de gama alta. Funciona en CPU sin GPU.
- Cabe en cualquier GPU de consumo, incluidas integradas, y en Raspberry Pi o equipos ARM con 512 MB de RAM libre.
- Opciones de despliegue: exclusivamente audio.cpp, compilando desde `main` (el soporte tinyasr está en la rama principal desde el 2026-12-26 en el PR #1886 y no en la release v0.9.9). Los backends disponibles son CPU, CUDA, Vulkan y Metal.
- Latencia y throughput: no se han publicado valores concretos; la model card indica que la variante Q8_0 es la más rápida en Xeon con AMX y `optimized_v1`.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| TinyASR-GGUF (este) | ~72,8M totales, ~63M por paquete | 23 | GPL-3.0 | GGUF (audio.cpp) | ASR offline con puntuación y VAD embebido |
| Whisper (small/base) | 39M-244M | 99 | MIT | múltiples (GGUF, safetensors, ONNX) | Más idiomas, ecosistema amplio, detección de idioma automática |
| Parakeet / conformer ASR | 110M-600M | variable (típicamente en) | variable | safetensors, ONNX | Muy optimizados para inglés, menor cobertura multilingüe |
| Moonshine | 27M-61M | en | MIT | ONNX, GGUF (llama.cpp variantes) | Enfoque en transcripción corta, sin multilingüe amplio |

La comparación cuantitativa de WER con estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia GPL-3.0: cualquier producto derivado o distribución debe cumplir con las obligaciones copyleft de GPL-3.0, lo que puede ser incompatible con productos propietarios.
- El idioma debe indicarse explícitamente; el modelo no autodetecta idioma y rechaza códigos fuera del paquete cargado.
- El soporte de audio.cpp para tinyasr está en la rama `main` y no en la release v0.9.9; es necesario compilar desde fuente para usar los GGUF.
- Los archivos se reemplazaron el 2026-12-26 con una nueva especificación de modelo; la opción `tinyasr.pipeline` pasa a llamarse `tinyasr.pipeline_overlap`, y los archivos descargados antes rechazan el nombre nuevo sin esa opción.
- Limitación conocida con timestamps en chino: una frase entera puede quedar agrupada en una sola entrada.
- Es una conversión no oficial: no está respaldada por los autores de TinyASR (TelegramMessenger).
- Riesgo de alucinación en segmentos con ruido o música, habitual en modelos ASR pequeños.
- Los 26 paquetes del repositorio original basados en Zapformer no están soportados por esta conversión.
- Los pesos Silero VAD embebidos tienen licencia MIT separada; hay que respetar ambas licencias.
- No hay datos publicados de latencia, throughput ni sesgos específicos por idioma en la documentación disponible.

## Enlaces

- Hugging Face: https://huggingface.co/amx-community/TinyASR-GGUF
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Revisión de origen: https://huggingface.co/TelegramMessenger/TinyASR/tree/7a22af6ecb5b28aab96afb92be6b528b079a4d7d
- Repositorio audio.cpp: https://github.com/0xShug0/audio.cpp
- PR de soporte tinyasr: https://github.com/0xShug0/audio.cpp/pull/1886
- Documentación del modelo en audio.cpp: https://github.com/0xShug0/audio.cpp/blob/main/docs/models/tinyasr.md
- Script de conversión: https://github.com/0xShug0/audio.cpp/blob/main/tools/gguf/tinyasr_convert.py
