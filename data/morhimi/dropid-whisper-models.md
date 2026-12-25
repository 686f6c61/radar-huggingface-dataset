# morhimi/dropid-whisper-models

## Resumen

DropID Whisper Models es un repositorio de pesos cuantizados en formato GGML para `whisper.cpp`, derivados del modelo de reconocimiento automático del habla openai/whisper-large-v3. Lo mantiene el usuario morhimi y su propósito declarado es el reconocimiento de letras de canciones en local y sin conexión dentro de la aplicación DropID.

El repositorio empaqueta dos variantes: una versión large-v3 cuantizada en Q4_K de aproximadamente 848 MB y una versión medium cuantizada también en Q4_K de unos 424 MB. Ambas se obtuvieron aplicando `whisper-quantize` (v1.9.6) del toolchain de whisper.cpp sobre los ficheros GGML oficiales de ggml-org, lo que permite ejecutar ASR en CPU con un consumo de memoria reducido frente a los pesos originales.

Es relevante ahora porque demuestra la cadena de conversión estándar de Whisper a GGML cuantizado para despliegue en dispositivos de bajos recursos, aunque el repositorio no aporta entrenamiento adicional, evaluación ni datos propios de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer codificador-decodificador (Whisper), convertido a GGML para whisper.cpp |
| Parametros totales | No disponible en el repositorio; el modelo base whisper-large-v3 tiene del orden de 1550 M y whisper-medium del orden de 769 M (datos del modelo base, no confirmados en esta ficha) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible; Whisper procesa ventanas de audio de 30 segundos |
| Tipos de cuantizacion | Q4_K (`ftype = 12`) en ambas variantes |
| Idiomas soportados | No disponibles en el repositorio; el modelo base Whisper large-v3 es multilingue |
| Licencia | MIT |
| Formato de pesos | GGML binario (`ggml-large-v3-q4_k.bin`, `ggml-medium-q4_k.bin`) |

## Arquitectura y entrenamiento

El repositorio no incluye entrenamiento propio ni ajuste fino: los pesos proceden de `openai/whisper-large-v3` y de `ggerganov/whisper.cpp` (`ggml-large-v3.bin` y `ggml-medium.bin`), que se convirtieron y cuantizaron con `whisper-quantize` v1.9.6 aplicando el tipo `ftype = 12` (Q4_K). Por tanto, la arquitectura subyacente es la de Whisper: un transformer de tipo secuencia-a-secuencia diseñado para transcripción y traducción de audio.

No se proporcionan datos sobre el conjunto de entrenamiento, volumen de tokens de audio, composición del corpus ni técnicas de refuerzo o preferencias, ya que corresponden al modelo original de OpenAI y no se documentan en esta model card. La única transformación documentada es la cuantización a 4 bits con bloque K-quant, orientada a reducir el tamaño a ~848 MB (large-v3) y ~424 MB (medium) manteniendo la compatibilidad con whisper.cpp.

## Capacidades

- Reconocimiento automático del habla (ASR) en modo offline mediante whisper.cpp.
- Inferencia en local sin dependencia de servicios en la nube.
- Ejecución sobre cópula en CPU gracias a la cuantización Q4_K.
- Transcripción de audio orientada al caso de uso de reconocimiento de letras de canciones de la aplicación DropID.
- Número de idiomas y capacidades multilingües exactas: no disponibles en el repositorio; dependen del modelo base Whisper large-v3.
- Soporte de traducción, marcas de tiempo y otras funciones de Whisper: no documentado de forma explícita en este repositorio.
- Tool calling, uso de agentes, modo de razonamiento, visión y audio-LLM: no aplica (es un modelo ASR clásico).

## Casos de uso

- Reconocimiento de letras en local dentro de DropID: el modelo transcribe fragmentos de audio de canciones en el dispositivo sin conexión, usando los ficheros GGML Q4_K empaquetados.
- Transcripción en aplicaciones de escritorio offline: integración vía whisper.cpp en herramientas que deban funcionar sin red y con una huella de memoria reducida (~848 MB para large-v3 y ~424 MB para medium).
- Aplicaciones móviles o embebidas con restricciones de tamaño: la variante medium Q4_K de ~424 MB encaja mejor en dispositivos con memoria limitada, mientras que large-v3 se reserva para equipos con más margen.
- Servicios backend de bajo coste en CPU: procesar audio en máquinas sin GPU utilizando whisper.cpp y los binarios cuantizados, reduciendo el coste frente a mantener pesos fp16.
- Prototipos de transcripción multilingüe: gracias a heredar el modelo base Whisper large-v3, sirve para pruebas de reconocimiento de voz en varios idiomas sin necesidad de reentrenar.
- Pipelines de privacidad: al ejecutarse en local, evita enviar audio sensible a APIs externas, útil en casos de dictado o transcripción de reuniones con requisitos de confidencialidad.
- Benchmarking de cuantización: comparar la calidad de transcripción entre Q4_K y los pesos fp16 originales de Whisper en tareas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye mediciones de WER, precision ni comparaciones cuantitativas frente a Whisper large-v3 original u otras cuantizaciones.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~848 MB de pesos para `ggml-large-v3-q4_k.bin` y ~424 MB para `ggml-medium-q4_k.bin`, más el overhead de whisper.cpp (buffers de audio, estado del decoder, KV cache); el pico real depende del backend y del número de hilos.
- GPU recomendadas: no especificadas por el autor; al ser GGML es ejecutable en CPU, y en GPU puede usarse con los backends de whisper.cpp (CUDA, Metal, Vulkan) según compilación.
- Cabe en GPU de consumo: sí, por tamaño de pesos cabría en GPUs con al menos ~2 GB de VRAM efectiva para large-v3 Q4_K y ~1 GB para medium, aunque las cifras exactas de pico no están documentadas.
- Opciones de despliegue: whisper.cpp (formato nativo del repositorio), con builds para CPU, CUDA, Metal y Vulkan. No se documenta compatibilidad con vLLM, TGI ni Ollama en este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| morhimi/dropid-whisper-models (este repo) | No especificado (deriva de large-v3 y medium) | Ventanas de audio de 30 s (Whisper) | MIT | GGML Q4_K | Dos variantes: ~848 MB y ~424 MB |
| openai/whisper-large-v3 | Del orden de 1550 M (dato externo, no en esta ficha) | Ventanas de audio de 30 s | MIT | Safetensors / PyTorch | Modelo base original, pesos sin cuantizar |
| openai/whisper-medium | Del orden de 769 M (dato externo, no en esta ficha) | Ventanas de audio de 30 s | MIT | Safetensors / PyTorch | Modelo base original del que deriva la variante medium |
| ggerganov/whisper.cpp | No aplica (conversor y runtime) | No aplica | MIT | GGML | Origen de los ficheros convertidos antes de cuantizar |

Los datos de parámetros de los modelos base no aparecen en el repositorio y deben verificarse en sus respectivas model cards. No se dispone de comparaciones de rendimiento (WER) entre estas variantes en la información disponible.

## Limitaciones y advertencias

- El repositorio no documenta evaluación de calidad de la cuantización Q4_K frente a los pesos originales; la degradación en WER es desconocida.
- No se indica la lista de idiomas soportados ni si se mantienen todas las capacidades de Whisper large-v3 tras la cuantización.
- Es un modelo ASR clásico: no tiene tool calling, modo de razonamiento, visión ni capacidades de agente.
- La arquitectura Whisper impone ventanas de procesamiento de audio de 30 segundos, lo que condiciona la transcripción de audios largos.
- Licencia MIT heredada del modelo base y del toolchain; conviene revisar los términos de uso de Whisper de OpenAI por si aplican consideraciones adicionales.
- Repositorio con 0 descargas y 0 likes en la fecha consultada; sin evidencia de uso en producción ni mantenimiento continuado.
- La model card no detalla el pipeline de conversión paso a paso (comandos exactos, opciones de `whisper-quantize` distintas de `ftype = 12`), lo que dificulta reproducir la cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/morhimi/dropid-whisper-models
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Toolchain whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Repositorio de ficheros GGML de referencia: `ggerganov/whisper.cpp` (mencionado en la model card)
