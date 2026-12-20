# mlboydaisuke/Earlybird-29M-LiteRT

## Resumen

Earlybird-29M LiteRT es una conversión a formato LiteRT (`.tflite`) del modelo de reconocimiento automático del habla (ASR) en streaming `sahilmahendrakar/Earlybird-29M`, publicada por el usuario `mlboydaisuke`. El modelo original es un sistema de transcripción de voz en inglés diseñado para escribir cada palabra mientras el hablante aún la está pronunciando y para anticipar hasta dos palabras siguientes, con una latencia típica inferior a la duración de la propia palabra. Esta versión empaqueta el modelo en ficheros `.tflite` ejecutables en la CPU de teléfonos Android (probado en un Pixel 8a) y en CPU Linux x86-64, con un programa de referencia en C++ (`runner.cc`) que implementa el bucle de streaming.

La relevancia de esta ficha radica en que ofrece un ASR en streaming de solo 29 millones de parámetros, cuantizado a int8 en su variante para móvil (18,6 MB de encoder más 32,4 MB de decoder), con licencia MIT y sin dependencia de GPU. El contexto máximo por emisión está limitado a unos 6,32 segundos, lo que condiciona su integración en aplicaciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder con atención cruzada y auto-atención por bloques (detalles exactos de capas no disponibles; se observan 6 cabezas, dimensión de cabeza 40 y 8 capas en las cachés de atención) |
| Parametros totales | 29M (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 320 posiciones de audio (una cada 20 ms), equivalentes a unos 6,3-6,4 s por emisión; ventana de atención cruzada de 19 posiciones por paso del encoder |
| Tipos de cuantizacion | int8 (pesos int8 con activaciones float32; las dos convoluciones del encoder en float32) y float32 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | LiteRT / TFLite (`.tflite`), con vocabulario en `vocab.txt` (19.007 líneas) |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder de tipo transformer con atención cruzada entre audio y texto. El encoder procesa bloques de 1.280 muestras de audio a 16 kHz (80 ms) con un estado recurrente compuesto por dos búferes de convolución (`[1,320,4]` y `[1,640,4]`) y un historial `[6,18,320]`, y devuelve claves y valores de atención cruzada para una ventana de 19 posiciones con forma `[6,2,8,19,40]`. El decoder dispone de dos firmas: `prefill`, que procesa hasta 48 tokens (BOS más transcripción previa rellenada con ceros) y devuelve logits `[48,19007]`, y `decode`, que genera un token por paso con caché de auto-atención `[6,2,8,56,40]` y máscara causal de 57 posiciones. Las máscaras de audio son aditivas: 0 para posiciones abiertas y −32.768 (float32) o −10⁹ (int8) para cerradas.

El bucle de streaming, descrito en `runner.cc`, ejecuta `prefill` sobre BOS y la transcripción anterior a partir de 240 ms de audio, conserva los tokens que siguen coincidiendo, continúa con `decode` de forma voraz hasta el token de fin (id 2) o hasta un límite de 6,5 tokens por segundo de audio más 4, y tras el token de fin genera hasta dos palabras adicionales de anticipación en un máximo de diez pasos de `decode`. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni si se aplicó RLHF o DPO; la model card de esta conversión no los detalla.

## Capacidades

- Reconocimiento automático del habla en streaming en inglés, con salida incremental palabra a palabra mientras el hablante sigue hablando.
- Anticipación de hasta dos palabras siguientes tras el final de una emisión (predicción de continuación).
- Procesamiento de audio a 16 kHz mono float32 en bloques fijos de 80 ms (1.280 muestras), con soporte para un último bloque incompleto rellenado con ceros.
- Ejecución en CPU (Android arm64 desde API 28 y Linux x86-64) mediante LiteRT 2.4.1 con XNNPACK y 4 hilos.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de salida ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Dictado en aplicaciones Android: el par int8 (18,6 MB + 32,4 MB) cabe en el almacenamiento y la memoria de un teléfono de gama media y se ejecuta en CPU con latencia por paso compatible con la escritura en tiempo real, siempre que las emisiones se segmenten en tramos de hasta 6,32 s.
- Subtitulado en directo de audio en inglés: el modelo escribe cada palabra antes de que termine de pronunciarse y anticipa hasta dos palabras, lo que reduce la latencia percibida en transcripciones en vivo de videollamadas o retransmisiones.
- Asistentes de voz con autocompletado: la predicción de las dos palabras siguientes permite mostrar sugerencias de continuación en interfaces de dictado o en campos de búsqueda por voz.
- Transcripción de notas de voz cortas: clips de menos de 6,3 s (mensajes de mensajería, comandos de voz, consultas puntuales) se procesan íntegramente en el dispositivo sin enviar audio a la nube, con la variante float32 (48,1 MB + 122,8 MB) si se prioriza fidelidad sobre tamaño.
- Integración en pipelines de audio en servidores Linux: la variante float32 con `runner.cc` como referencia permite montar un servicio de transcripción por CPU para cargas moderadas en inglés, sustituyendo la lectura de clips por la entrada de audio real.
- Evaluación y prototipado de ASR en streaming: el código de referencia (`Stream::step` y `Stream::decode`) documenta el manejo de cachés de atención cruzada y auto-atención, útil como base para experimentos con modelos encoder-decoder en LiteRT.
- Segmentación y preprocesado en sistemas de voz embebidos: al ser un modelo de 29M parámetros con formas fijas, puede incrustarse en dispositivos con recursos limitados para tareas de activación por voz o transcripción de comandos cortos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el par int8 conservó las transcripciones finales del modelo original en 12 clips de LibriSpeech y en 12 clips adicionales de la comprobación en Linux, pero no se aportan cifras de WER, MMLU ni otros conjuntos. Tampoco se publican tiempos de paso numéricos, salvo la observación de que en GPU el paso mediano tardó unos 2,2 s y las transcripciones resultaron incorrectas en el Pixel 8a.

## Requisitos de hardware

- VRAM: no aplica; la inferencia se ejecuta en CPU. El par int8 ocupa 51 MB en disco (18,6 MB de encoder y 32,4 MB de decoder) y el par float32 ocupa 170,9 MB (48,1 MB y 122,8 MB).
- GPU: no recomendada. En el Pixel 8a, con solo 42 de las 2.119 operaciones en GPU, las transcripciones fueron erróneas y el paso mediano tardó unos 2,2 s; la model card indica explícitamente usar la CPU.
- CPU: probado en la CPU de un Pixel 8a (Android arm64, API 28 o superior, NDK r29, 4 hilos con XNNPACK) y en CPU Linux x86-64.
- Cabe en cualquier teléfono Android moderno y en equipos de escritorio sin GPU dedicada.
- Despliegue: LiteRT 2.4.1 con la API C; el repositorio incluye `runner.cc` como programa de referencia, no como biblioteca. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras concretas; la model card indica que la velocidad sigue en ajuste y que las actualizaciones se publicarán.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos ASR en streaming, por lo que no es posible establecer una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Emisiones de más de unos 6,3 segundos: los ficheros solo admiten 320 posiciones de audio (una cada 20 ms), de las cuales las tres últimas son provisionales y se siguen revisando; la aplicación debe segmentar el habla en tramos de como máximo 6,32 s (79 bloques de 80 ms).
- GPU no soportada en la práctica: en el Pixel 8a la ejecución parcial en GPU produjo transcripciones incorrectas y pasos de unos 2,2 s; debe usarse la CPU.
- Confianza por palabra no calculada: el decoder devuelve los logits de los que se derivaría la confianza, pero `runner.cc` no la computa.
- Validación limitada: solo se comprobaron 12 clips en el teléfono y 12 clips cortos de LibriSpeech en Linux; no se probaron otros tipos de habla, ruido ni streams más largos.
- Dispositivos probados: únicamente el Pixel 8a; no hay datos de otros teléfonos.
- Idioma único: solo inglés; no hay soporte multilingüe.
- Licencia MIT: permite uso comercial, pero el modelo base y esta conversión no ofrecen garantías ni datos de sesgo; el riesgo de alucinación en ASR se manifiesta como transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no vistos.
- `runner.cc` es un programa de verificación con rutas fijas y comprobaciones de 598 actualizaciones, no una biblioteca lista para producción; para usarlo con micrófono hay que conservar el manejo de estado de `Stream` y sustituir la lectura de clips.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Earlybird-29M-LiteRT
- Modelo base: https://huggingface.co/sahilmahendrakar/Earlybird-29M
- Ficheros: `encoder_small.tflite`, `decoder_int8.tflite`, `encoder_fp32.tflite`, `decoder_fp32.tflite`, `vocab.txt` y `runner.cc` en el repositorio de Hugging Face.
