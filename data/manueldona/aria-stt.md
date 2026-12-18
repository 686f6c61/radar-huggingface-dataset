# manueldona/aria-stt

## Resumen

Aria-stt es un modelo de reconocimiento automático del habla (ASR) en italiano desarrollado por manueldona, diseñado para funcionar íntegramente en dispositivo. Con solo 11,5 millones de parámetros y un tamaño de 12 MB en formato ONNX int8, el modelo prioriza la eficiencia extrema sobre la precisión máxima, ofreciendo más de 100 veces la velocidad de tiempo real en un único hilo de CPU y una latencia en modo streaming de 0,64 segundos.

El modelo emplea una arquitectura FastConformer de 12 bloques con CTC (Connectionist Temporal Classification) y decodificación asistida por modelos de lenguaje opcionales (n-gramas de 2 y 4 gramos). Su principal innovación es el entrenamiento con CTC intermedio auto-condicionado: el modelo genera borradores en fonemas y en piezas de palabra que se realimentan en bloques posteriores, mejorando la calidad de la transcripción sin aumentar el coste computacional.

Es relevante ahora porque demuestra que es posible obtener una precisión competitiva con Whisper-small (7,3 % de WER en FLEURS con el modelo de lenguaje `light`) en un paquete de 68 MB que cabe en cualquier dispositivo y funciona sin conexión, lo que lo hace adecuado para aplicaciones de dictado, transcripción y asistencia por voz en entornos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer (12 bloques, d_model 192, 4 cabezas, convoluciones causales, posiciones rotatorias) |
| Parámetros totales | 11,5 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio por fragmento: 480 ms + 160 ms de lookahead en streaming) |
| Tipos de cuantización | int8 (ONNX); pesos PyTorch en fp32 (safetensors) |
| Idiomas soportados | Italiano (it) |
| Licencia | MIT |
| Formato de pesos | ONNX (int8), safetensors (fp32) |

## Arquitectura y entrenamiento

El modelo es un FastConformer con 12 bloques de d_model 192 y 4 cabezas de atención, con convoluciones causales y posiciones rotatorias. Los primeros 4 bloques operan cada 40 ms y los 8 restantes cada 80 ms. La innovación principal es el CTC intermedio auto-condicionado: tras el bloque 4 el modelo genera un borrador en fonemas (53 fonemas italianos) y tras el bloque 8 un borrador en piezas de palabra (1.024 piezas BPE), ambos realimentados en los bloques siguientes. El streaming utiliza atención por fragmentos con clonación de contexto derecho al estilo Emformer, entrenado con tamaños de fragmento aleatorios (480, 640 y 960 ms) y memorias de 2 a 6 fragmentos, además de lotes con contexto completo. Los mismos pesos sirven para ambos grafos ONNX (grabación y streaming).

El entrenamiento se realizó desde cero sobre 1.143 horas de italiano con licencias abiertas, incluyendo Mozilla Common Voice 17.0 (250 horas), Multilingual LibriSpeech, VoxPopuli y YODAS-Granary. La decodificación es CTC con búsqueda voraz o búsqueda de prefijos con haz, asistida opcionalmente por tres modelos de lenguaje: `2gram` (180.000 palabras, 220.000 pares), `light` (KenLM 4-gram, 53,6 MB) y `max` (KenLM 4-gram menos podado, 337,8 MB).

## Capacidades

- Transcripción de voz a texto en italiano, tanto de archivos de audio completos como en modo streaming en tiempo real.
- Decodificación CTC con búsqueda voraz o búsqueda de prefijos con haz asistida por modelos de lenguaje n-grama opcionales (`off`, `2gram`, `light`, `max`).
- Funcionamiento completamente en dispositivo (on-device), sin conexión a red tras la descarga inicial.
- Ejecución en CPU de un solo hilo con más de 100 veces la velocidad de tiempo real.
- Exportación a ONNX int8 para inferencia ligera; pesos PyTorch en fp32 para ajuste fino.
- Generación de subtítulos en formatos SRT, VTT, TXT y JSON mediante la herramienta de línea de comandos `aria-stt`.
- Dictado en vivo desde micrófono con latencia de 0,64 segundos.
- Ejecución en navegador web mediante el motor JavaScript incluido (`web/engine.js`).
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Dictado en vivo en aplicaciones de escritorio: el modelo en modo streaming con fragmentos de 480 ms y 160 ms de lookahead permite dictar texto en italiano con una latencia de 0,64 segundos, adecuado para editores de texto o asistentes personales que requieren respuesta inmediata sin conexión.
- Transcripción de llamadas y reuniones: con el modelo `light` (7,3 % de WER en FLEURS) y la herramienta `aria-stt transcribe`, se pueden procesar grabaciones completas y generar subtítulos SRT/VTT automáticamente en un portátil sin GPU.
- Subtitulado de vídeo en italiano: el modo de transcripción por lotes con salida SRT y VTT permite generar subtítulos para contenido audiovisual en italiano ejecutándose en CPU a más de 100 veces tiempo real, lo que reduce el tiempo de procesado de horas de vídeo a minutos.
- Asistentes de voz embebidos en dispositivos con recursos limitados: con 12 MB en ONNX int8 y 11,5 millones de parámetros, el modelo cabe en microcontroladores o dispositivos IoT con CPU de un solo núcleo, habilitando comandos de voz en italiano sin necesidad de conexión.
- Aplicaciones web de transcripción en el navegador: el motor JavaScript (`web/engine.js`) permite ejecutar el modelo directamente en una página web mediante WebAssembly/ONNX Runtime, ofreciendo transcripción privada sin enviar audio a servidores externos.
- Procesamiento de audio telefónico: el modelo `2gram` obtiene un 17,9 % de WER en MInDS-14 (audio telefónico) con solo 15 MB de descarga total, lo que lo hace viable para sistemas de atención al cliente que transcriben llamadas en tiempo real en servidores de baja capacidad.
- Investigación y desarrollo de ASR en italiano: al estar entrenado desde cero con receta completa publicada (código, curvas de entrenamiento, `metrics.jsonl`), sirve como base para experimentos de ajuste fino o para estudiar técnicas de CTC intermedio y streaming en modelos compactos.

## Benchmarks y rendimiento

Los resultados se midieron en conjuntos de test no vistos durante el entrenamiento, con el mismo protocolo para todos los sistemas: minúsculas, sin puntuación y frases con dígitos excluidas (703 de 865 clips de FLEURS, 690 de 696 clips de MInDS-14). La velocidad se midió en un hilo de CPU Apple Silicon.

| Sistema | Descarga | Streaming | FLEURS (WER) | MInDS-14 teléfono (WER) | Velocidad |
|---|---:|---:|---:|---:|---:|
| whisper-tiny | ~40 MB | No | 26,3 % | 43,0 % | 22× |
| whisper-base | ~75 MB | No | 15,3 % | 28,7 % | 13× |
| Vosk small 0.22 | 91 MB | Sí | 9,8 % | 20,7 % | 13× |
| whisper-small | ~245 MB | No | 7,2 % | 19,4 % | 5× |
| Aria-stt sin LM | 12 MB | Sí | 13,0 % | 20,2 % | 167× |
| Aria-stt + `2gram` | 15 MB | Sí | 9,3 % · live 10,8 % | 17,9 % · live 21,5 % | 102–160× |
| Aria-stt + `light` | 68 MB | Sí | 7,3 % · live 8,4 % | 16,2 % · live 19,3 % | 109–168× |
| Aria-stt + `max` | 352 MB | Sí | 6,9 % · live 7,9 % | 16,2 % · live 19,0 % | 103–155× |

Nota del autor: los modelos de lenguaje han leído Wikipedia en italiano y las frases de FLEURS provienen de sitios Wikimedia, por lo que en FLEURS existe una ventaja por familiaridad; en MInDS-14 no ocurre y el orden se mantiene.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo ONNX int8 ocupa 12,3 MB en memoria (modelo de grabación) o 12,1 MB (modelo streaming), más 679 KiB de caché fija en streaming. Con el modelo de lenguaje `light` se añaden 53,6 MB; con `max`, 337,8 MB.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU. Puede ejecutarse en GPU mediante ONNX Runtime, pero no es su escenario objetivo.
- Cabe en cualquier GPU consumer y en CPU de un solo núcleo; no necesita GPU dedicada.
- Opciones de despliegue: `aria-stt` (CLI y paquete Python con `uv tool install "aria-stt[lm]"`), ONNX Runtime, motor JavaScript para navegador (`web/engine.js`), y los archivos ONNX directamente con cualquier runtime compatible con ONNX.
- Latencia y throughput: 0,64 segundos de latencia en modo live; velocidad de 102 a 168 veces tiempo real en un hilo de CPU Apple Silicon según el modelo de lenguaje; 167 veces sin modelo de lenguaje.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | FLEURS (WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aria-stt + `light` | 11,5 M | Streaming 480 ms + 160 ms lookahead | 7,3 % | MIT | Hugging Face, GitHub |
| whisper-small | ~244 M | 30 s (no streaming) | 7,2 % | MIT | OpenAI, Hugging Face |
| Vosk small 0.22 | No disponible | Streaming | 9,8 % | Apache 2.0 | Alphacephei |
| whisper-base | ~74 M | 30 s (no streaming) | 15,3 % | MIT | OpenAI, Hugging Face |

Aria-stt + `light` iguala prácticamente la precisión de whisper-small (7,3 % frente a 7,2 %) con un tamaño 3,6 veces menor (68 MB frente a ~245 MB), soporte de streaming nativo y una velocidad 20 a 30 veces superior en CPU. Frente a Vosk small 0.22, Aria-stt + `2gram` mejora el WER (9,3 % frente a 9,8 %) con un paquete 6 veces más pequeño (15 MB frente a 91 MB) y una velocidad 8 a 12 veces mayor.

## Limitaciones y advertencias

- Solo soporta italiano; no está entrenado para otros idiomas.
- El WER en FLEURS puede estar favorecido por el hecho de que los modelos de lenguaje han visto Wikipedia en italiano y FLEURS proviene de sitios Wikimedia; el autor reconoce esta ventaja.
- El modelo sin modelo de lenguaje tiene un WER de 13,0 % en FLEURS, notablemente peor que con `light` (7,3 %); en producción se recomienda usar al menos `2gram`.
- La decodificación CTC con búsqueda voraz puede producir errores en palabras poco frecuentes o nombres propios; la búsqueda con haz y modelo de lenguaje mitiga este problema a coste de velocidad.
- No dispone de puntuación ni capitalización en la salida; el protocolo de evaluación excluye dígitos y puntuación, por lo que la calidad en texto con números o signos no está caracterizada.
- No soporta tool calling, agentes, visión ni otras modalidades más allá de ASR.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo se distribuye sin garantías; el autor no ofrece soporte empresarial.
- El modo streaming utiliza una caché fija de 679 KiB y fragmentos de 480 ms; audios con cambios bruscos de contexto o silencios largos pueden degradar la precisión en live.
- Los modelos de lenguaje `light` y `max` requieren la dependencia opcional `aria-stt[lm]` (KenLM); sin ella solo está disponible `2gram`.

## Enlaces

- Hugging Face: https://huggingface.co/manueldona/aria-stt
- Repositorio GitHub: https://github.com/manuel-ds/aria-stt
- Demo en navegador: https://huggingface.co/spaces/manueldona/aria-stt
- Proyecto Aria TTS (fonemizador italiano): https://github.com/manuel-ds/aria-tts
