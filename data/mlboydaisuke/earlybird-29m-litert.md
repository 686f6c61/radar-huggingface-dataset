# mlboydaisuke/Earlybird-29M-LiteRT

## Resumen
Earlybird-29M LiteRT es una conversión a LiteRT (`.tflite`) del modelo de reconocimiento automático del habla `sahilmahendrakar/Earlybird-29M`, realizada por el usuario `mlboydaisuke`. El modelo original es un sistema de transcripción en streaming para inglés com de 29 millones de parámetros, diseñado para emitir palabras mientras se siguen pronunciando y para anticipar hasta dos palabras siguientes. Esta versión empaqueta los pesos en ficheros LiteRT optimizados para ejecutarse en la CPU de teléfonos Android y en CPU Linux x86-64.

La relevancia de esta ficha radica en que demuestra un caso real de despliegue de ASR en el dispositivo (on-device): sin GPU, sin servidor y con un consumo de memoria inferior a 60 MB en la variante int8. El paquete incluye el vocabulario tokenizado (19.007 entradas) y un `runner.cc` de referencia en C++ que muestra la gestión de estado de streaming, las cachés de atención y el protocolo de bloques de 1.280 muestras (80 ms). El modelo base pertenece a la familia Earlybird, orientada a ASR de baja latencia y transcripción predictiva temprana.

La conversión está compartida bajo licencia MIT y se publicó el 20 de diciembre de 2026, con una actualización el 24 de diciembre de 2026. El repositorio ocupa aproximadamente 0,2 GB y no se ha validado todavía de forma extensiva: solo se han probado 12 clips de LibriSpeech y un único dispositivo de teléfono (Pixel 8a).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder con atención cruzada y atención propia (transformer), con dos convoluciones en el encoder; pesos LiteRT con estado en caché |
| Parametros totales | 29 M (nombre del modelo base, `Earlybird-29M`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 320 posiciones de audio (una cada 20 ms, aproximadamente 6,4 s; las tres últimas son provisionales, por lo que el límite práctico es ~6,32 s / 79 bloques de 80 ms) |
| Tipos de cuantizacion | int8 (pesos; activaciones en float32) en la variante «phone pair»; float32 en la variante fp32 |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | LiteRT / TFLite (`.tflite`), con ficheros separados de encoder y decoder |

## Arquitectura y entrenamiento
La arquitectura es una pila transformer encoder-decoder característica del modelo base Earlybird-29M. El encoder procesa audio de 16 kHz mono en float32, en bloques fijos de 1.280 muestras (80 ms), y produce claves y valores de atención cruzada para una ventana de 19 posiciones por paso, además de actualizar dos buffers de convolución (`[1,320,4]` y `[1,640,4]`) y un historial `[6,18,320]`. El decoder expone dos firmas: `prefill` (48 tokens de contexto: BOS y transcripción previa paddeada) y `decode` (token a token), ambas con caché de atención propia (`[6,2,8,48,40]` y `[6,2,8,56,40]`) y máscaras aditivas (`0` para posiciones abiertas, `−32.768` en float32 o `−10⁹` en int8 para las cerradas).

No hay información en la model card sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF o DPO. La innovación técnica clave es la gestión de estado incremental: cada paso del encoder revisa las últimas posiciones de la ventana y solo se conservan los tokens del transcript anterior que siguen siendo coincidentes, reanudando la decodificación greedy desde ahí hasta la etiqueta de fin (id 2) o hasta un tope de 6,5 tokens por segundo de audio más 4; tras el fin se generan hasta dos palabras adicionales en un máximo de diez pasos de `decode`. La decodificación es greedy.

## Capacidades
- Reconocimiento automático del habla en inglés en modo streaming, con emisión de palabras antes de que el hablante termine de pronunciarlas.
- Predicción temprana: el modelo especula hasta dos palabras siguientes tras el token de fin de cada segmento.
- Procesamiento de audio de 16 kHz mono float32 en bloques de 80 ms con estado persistente entre bloques.
- Extracción de logits por token (19.007 tokens), de los que podrían derivarse puntuaciones de confianza, aunque el `runner.cc` de referencia no lo implementa.
- Ejecución en CPU de teléfono Android (API 28 o superior, arm64) y en CPU Linux x86-64.
- No se documentan capacidades de tool calling, agentes, visión, audio bidireccional ni multilingüismo más allá del inglés.

## Casos de uso
- Dictado en aplicaciones móviles Android: el modelo se integra como módulo LiteRT en la app y procesa bloques de 80 ms desde el micrófono, aprovechando la emisión anticipada para mostrar texto en pantalla con latencia inferior a la reproducción completa del enunciado.
- Subtitulado en vivo en el dispositivo: para conferencias o videollamadas de corta duración (<6,3 s por segmento), el modelo transcribe en la CPU sin enviar audio a un servidor, lo que es útil en entornos con privacidad estricta.
- Asistentes de voz offline: la transcripción en streaming se encadena a un intérprete de comandos o a un reconocedor de intenciones local, reduciendo la dependencia de red en dispositivos IoT o vehículos.
- Indexación de notas de voz: en una aplicación de notas íntegramente local, el modelo produce transcripciones en inglés que se indexan para búsqueda semántica sin salir del dispositivo.
- Prototipado de modelos de ASR en edge: investigadores que necesitan evaluar variantes stream-ASR en Android pueden usar el `runner.cc` como plantilla para medir precisión y latencia antes de portar a otros motores.
- Verificación de conformidad de audios cortos en primer plano: por ejemplo, transcripción de avisos de menos de 6 s en un dispositivo de punto de venta o un panel industrial, en modo batch sobre CPU.
- Desarrollo de sistemas de accesibilidad: transcripción continua de frases cortas en tiempo real para apps de subtitulado de conversación cara a cara, con la limitación de segmentar el audio manualmente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (WER, MMLU, etc.) completos en la información disponible. La model card solo menciona una prueba parcial: sobre 12 clips de LibriSpeech test-clean en el Pixel 8a (CPU), la variante «phone pair» obtuvo 549 de 5 (cifra truncada en el material proporcionado) de coincidencia con el modelo original en PyTorch; la card también indica que en la comprobación Linux se usaron 12 clips cortos adicionales de LibriSpeech, sin detallar WER. No hay cifras publicadas de velocidad, throughput ni consumo.

## Requisitos de hardware
- Variante «phone pair» (`encoder_small.tflite` 18,6 MB + `decoder_int8.tflite` 32,4 MB): alrededor de 51 MB en disco, apta para teléfonos Android de gama media; activaciones en float32 pero pesos en int8.
- Variante float32 (`encoder_fp32.tflite` 48,1 MB + `decoder_fp32.tflite` 122,8 MB): aproximadamente 171 MB en disco; requiere más memoria RAM que la variante cuantizada.
- GPU: no recomendada. En el Pixel 8a, con solo 42 de las 2.119 operaciones en GPU, las transcripciones salieron incorrectas; se debe usar CPU.
- CPU Android: probado en Pixel 8a con 4 hilos (XNNPACK), Android NDK r29, arm64, API 28+.
- CPU Linux x86-64: validada la variante fp32 y la variante int8 sobre clips de LibriSpeech.
- Entornos de despliegue: LiteRT 2.4.1 C API (vía `runner.cc`) o LiteRT para Android; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplica, es ASR).
- Latencia y throughput: no disponibles; la card indica que la velocidad «sigue ajustándose».

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Idiomas | Licencia | Comentario |
|---|---|---|---|---|---|
| Earlybird-29M LiteRT | 29 M | ~6,3 s (320 posiciones de 20 ms) | inglés | MIT | On-device Android/Linux, streaming; solo CPU |
| Earlybird-29M (original) | 29 M | ~6,3 s | inglés | según el repo base (no disponible) | Implementación PyTorch/transformers; referencia de precisión |
| Whisper large-v3-turbo (referencia) | ~0,8 B | 30 s | 99 idiomas | MIT | Offline, no streaming nativo; mayor coste de memoria |
| Moonshine / Moonshine base (referencia) | ~27-58 M | ~30 s | inglés | MIT (según versión) | ASR on-device con ventana más larga; requiere motor propio |

Las cifras de Whisper y Moonshine se ofrecen solo como referencia cualitativa de categoría; no se han publicado en la información proporcionada y no deben tomarse como datos verificados de este repo.

## Limitaciones y advertencias
- Límite de duración: falla en enunciados por encima de ~6,3 s (320 posiciones de audio); la aplicación debe segmentar en bloques de 80 ms hasta 79 bloques (6,32 s).
- GPU no soportada: en Pixel 8a las transcripciones fueron incorrectas con uso parcial de GPU; es obligatorio usar CPU.
- Confianza no implementada: el decoder devuelve los logits necesarios para puntuar cada palabra, pero el `runner.cc` no calcula las puntuaciones de confianza.
- Validación muy limitada: solo 12 clips de LibriSpeech en el Pixel 8a y 12 clips cortos adicionales en Linux; otros acentos, ruido, hablantes no nativos y streams largos no se han probado.
- Hardware probado único: solo Pixel 8a; en otros dispositivos Android arm64 el rendimiento y la compatibilidad de operadores no están verificados.
- Riesgo de alucinación en ASR: como todo decoder autoregresivo greedy, puede insertar palabras en silencios o en audio fuera de dominio; la longitud máxima de 6,5 tokens por segundo más 4 acota parcialmente la expansión.
- Licencia MIT declarada en el repo de conversión; debe revisarse la licencia del modelo base `sahilmahendrakar/Earlybird-29M` antes de uso comercial, ya que no figura en la información disponible.
- Solo inglés: no se reporta soporte de otros idiomas.
- El repositorio no incluye los clips de audio usados en las pruebas; las verificaciones no son reproducibles sin aportarlos.
- La velocidad no está optimizada (la card indica que se sigue ajustando); no hay cifras de latencia ni throughput.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/Earlybird-29M-LiteRT
- Modelo base: https://huggingface.co/sahilmahendrakar/Earlybird-29M
- Ficheros LiteRT (encoder y decoder int8/fp32): https://huggingface.co/mlboydaisuke/Earlybird-29M-LiteRT/tree/main
- `vocab.txt`: https://huggingface.co/mlboydaisuke/Earlybird-29M-LiteRT/blob/main/vocab.txt
- `runner.cc`: https://huggingface.co/mlboydaisuke/Earlybird-29M-LiteRT/blob/main/runner.cc
- Licencia MIT: https://huggingface.co/mlboydaisuke/Earlybird-29M-LiteRT/blob/main/LICENSE
