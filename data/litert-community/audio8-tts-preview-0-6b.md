# litert-community/Audio8-TTS-Preview-0.6b

## Resumen

Audio8-TTS-Preview-0.6b es un modelo de síntesis de voz (text-to-speech) con clonación de voz zero-shot, desarrollado por Edge0 y convertido por la comunidad litert-community a formato LiteRT (`.tflite`) para inferencia completamente en dispositivo. El modelo base es un DualAR speech LM de la estirpe de Fish Audio S2 Pro: un transformer "lento" de 24 capas predice un token semántico por cada trama de 46 ms, un transformer "rápido" de 4 capas predice los diez codebooks del códec trama a trama, y un códec neural (RVQ, transformer con ventana de 8 capas y ConvNet de sobremuestreo causal) transforma las tramas en audio a 44,1 kHz nativos.

Con aproximadamente 0,6 mil millones de parámetros, el modelo cubre 11 idiomas (inglés, chino, cantonés, japonés, coreano, alemán, francés, español, italiano, neerlandés y polaco) y soporta clonación de voz a partir de un clip de 0,5 a 10 segundos con su transcripción exacta. Su relevancia radica en que demuestra TTS de calidad con clonación de voz ejecutándose íntegramente en un móvil: en un Galaxy S26 con LiteRT 2.2.0 y el decodificador de códec en GPU, una frase inglesa de 18 tokens generó 5,99 s de audio con un factor de tiempo real (RTF) de 0,857 (mediana de 6 ejecuciones).

La conversión incluye cuatro grafos TFLite cuantizados en int8 e int4, un codificador de códec para registrar voces y un bucle anfitrión en Python que reproduce el muestreador y el formato de prompt originales del proveedor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DualAR speech LM (transformer lento de 24 capas + transformer rápido de 4 capas + códec neural RVQ con transformer de 8 capas y ConvNet de sobremuestreo causal) |
| Parametros totales | Aproximadamente 0,6 mil millones (según el nombre del modelo; reparto exacto por componente no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (max_seq_len de la caché KV del AR lento); ventana de decodificación de códec de 128 o 192 tramas (5,9 s u 8,9 s por llamada) |
| Tipos de cuantizacion | int8 dinámico por canal (proyecciones) con tablas de embedding int8; int4 OCTAV por bloques de 32 en el AR lento; fp16 en el decodificador de códec; int8 completo (PT2E en exportación, codebooks fp32) en el decodificador para CPU |
| Idiomas soportados | en, zh, yue, ja, ko, de, fr, es, it, nl, pl |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT (`.tflite`), con tokenizer `tokenizer.json` (BPE estilo Qwen2) |

Tamaño de los artefactos: `slow_ar_int8.tflite` 552 MB, `slow_ar_int4.tflite` 386 MB, `fast_ar_int8.tflite` 68 MB, `codec_decoder_fp16_T128.tflite` 262 MB, `codec_decoder_fp16_T192.tflite` 262 MB, `codec_decoder_int8_T128.tflite` 132 MB, `codec_encoder_fp16_10s.tflite` 419 MB, `tokenizer.json` 12 MB. Tamaño total del repositorio: 2,6 GB.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura autorregresiva dual (DualAR) heredada de Fish Audio S2 Pro. El AR "lento" (24 capas) procesa el prompt y predice un token semántico por trama de 46 ms; sus firmas TFLite son `prefill_256` y `decode`, con la caché KV de 2048 elementos como entrada/salida del grafo, y emite 4097 logits (4096 tokens semánticos más el token de fin de habla) junto con el estado oculto normalizado que condiciona al AR rápido. Este AR "rápido" (4 capas, caché KV de 10 posiciones) se invoca 10 veces por trama: la posición 0 recibe el estado oculto del lento y las posiciones 1 a 9 el token de codebook anterior. Finalmente, el códec neural convierte las tramas en audio a 44,1 kHz mediante RVQ y un ConvNet de sobremuestreo causal operando en ventanas de 128 o 192 tramas.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF o DPO. El bucle anfitrión reproduce el muestreador del proveedor (temperatura 0,7, top-p 0,9, top-k 50, máximo 512 tramas por defecto) y el formato de prompt, incluyendo etiquetas semánticas del tokenizador y tokens de rol. La clonación de voz se realiza registrando un clip de 0,5 a 10 segundos con su transcripción exacta mediante el codificador de códec (`codec_encoder_fp16_10s.tflite`, que procesa 10,03 s a 44,1 kHz en 10 x 216 códigos).

## Capacidades

- Síntesis de voz (text-to-speech) en 11 idiomas: inglés, chino, cantonés, japonés, coreano, alemán, francés, español, italiano, neerlandés y polaco.
- Clonación de voz zero-shot a partir de un clip de referencia de 0,5 a 10 segundos y su transcripción exacta.
- Generación sin voz de referencia (modo sin prompt de hablante).
- Audio de salida a 44,1 kHz nativos.
- Inferencia completamente en dispositivo (on-device) mediante LiteRT, con grafos ejecutables en CPU y decodificador de códec en GPU móvil.
- Dos voces de referencia incluidas: una hablante inglesa de LibriSpeech dev-clean (CC BY 4.0) y el ejemplo japonés de FunAudioLLM/Fun-ASR-Nano-2512 (Apache-2.0).
- Control de generación mediante parámetros del muestreador del proveedor: temperatura, top-p, top-k, número máximo de tramas y redibujado sensible a repeticiones.
- Soporte de prefill por fragmentos (chunked prefill) y decodificación de códec por ventanas para textos largos.

## Casos de uso

- Lectura de textos en aplicaciones móviles: el modelo se integra como motor TTS en Android (hay una app de ejemplo en `android/`) y sintetiza frases directamente en el dispositivo con un RTF cercano a 1 en un Galaxy S26, sin depender de la nube ni de la conectividad.
- Asistentes de voz sin conexión: con 0,6 mil millones de parámetros y grafos de 386-552 MB, cabe en el almacenamiento de un teléfono y permite respuestas habladas en inglés, japonés y otros ocho idiomas cuando no hay red.
- Clonación de voz personalizada en dispositivos: el usuario graba 10 segundos de su voz y el codificador de códec registra sus códigos para que el modelo hable con ese timbre en cualquier texto posterior, útil en accesibilidad y comunicación aumentativa.
- Contenido localizado multilingüe: un mismo pipeline puede generar locuciones en español, neerlandés, polaco o cantonés desde el mismo texto, lo que simplifica la producción de audiolibros, podcasts o avisos para mercados distintos.
- Prototipado rápido en escritorio: el script `audio8_tts_litert.py` permite probar la síntesis y el registro de voces desde línea de comandos en Linux, macOS o Windows, con `--slow` para elegir el AR lento en int4 (386 MB) en máquinas con poca memoria.
- Evaluación e integración en aplicaciones LiteRT: los cuatro grafos con entradas y salidas bien definidas (caché KV, logits, estado oculto, tramas del códec) permiten portar la síntesis a otros entornos LiteRT, como escritorio o Python en Linux, reutilizando el bucle de referencia.
- Investigación sobre TTS en dispositivo: el repositorio expone la arquitectura dual completa, el muestreador y las voces de referencia, lo que facilita estudios sobre latencia, cuantización (int8 frente a int4) y rendimiento en GPU móvil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento aportados son mediciones de la app de ejemplo en Android con LiteRT 2.2.0:

| Medicion | Valor |
|---|---|
| Galaxy S26, decodificador en GPU, frase inglesa de 18 tokens | 5,99 s de habla, RTF 0,857 (mediana de 6 ejecuciones en dos procesos: 0,828 a 1,229) |
| Galaxy S26, decodificador en GPU, frase japonesa de 14 tokens | 3,44 s de habla, RTF 0,900 (0,880 a 0,904) |
| Tiempo de carga en Galaxy S26 | 10,9 a 12,4 s (de los cuales, la comprobación del decodificador: 7,8 a 8,2 s) |
| Llamada de 128 tramas del decodificador, CPU | 2,84 a 2,85 s |
| Llamada de 128 tramas del decodificador, GPU | 0,91 a 0,96 s |
| Pixel 11 Pro, decodificador en CPU (lanzamiento con fallo recordado) | 18,7 s de carga, de los cuales 13,5 s fue la primera llamada del decodificador |

## Requisitos de hardware

- Inferencia en escritorio: el bucle anfitrión usa por defecto 4 hilos de CPU; la memoria de trabajo depende del grafo escogido (de 386 MB en int4 a 552 MB en int8 para el AR lento, más 68 MB del AR rápido y 132-262 MB del decodificador de códec).
- Dispositivos móviles: validado en Galaxy S26 (Android, LiteRT 2.2.0) y Pixel 11 Pro; los dos grafos autorregresivos corren en CPU con 4 hilos y el decodificador de códec en GPU móvil cuando supera una comprobación de salida frente a CPU.
- GPU de escritorio: no se especifican modelos recomendados (A100, H100, RTX 4090, etc.); no disponible.
- Opciones de despliegue: LiteRT (`ai-edge-litert` en Python, LiteRT 2.2.0 en Android) con el bucle `audio8_tts_litert.py`; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de aproximadamente 0,86-0,90 en Galaxy S26 con decodificador en GPU; la primera llamada del decodificador en CPU domina el tiempo de carga (13,5 s en Pixel 11 Pro).
- Carga en memoria: la comprobación del decodificador en GPU consume 7,8 a 8,2 s del tiempo de carga; si falla, el decodificador pasa a CPU y el tiempo de carga puede superar los 18 s.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada; por tanto, la comparativa no está disponible. El propio repositorio sitúa al modelo en la estirpe de Fish Audio S2 Pro (mismo diseño DualAR y mismo muestreador), pero no se aportan parámetros, contexto, licencia ni rendimiento de ese modelo base ni de alternativas TTS comparables.

## Limitaciones y advertencias

- Es una versión "Preview": la conversión a LiteRT puede no estar exenta de cambios; el 2 de noviembre de 2026 los decodificadores fp16 se reemplazaron bajo los mismos nombres, lo que afecta a integraciones existentes.
- La clonación de voz exige la transcripción exacta del clip de referencia; transcripciones imprecisas degradan la calidad.
- El modelo está entrenado para 11 idiomas, pero no se han publicado métricas de calidad por idioma ni de robustez ante ruido; la expresión en español no está validada específicamente en la información disponible.
- Riesgo de alucinación o de artefactos acústicos: no se documenta evaluación de inteligibilidad ni de fidelidad de la clonación.
- Restricciones de licencia: Apache-2.0, que permite uso comercial; las voces incluidas tienen licencias propias (LibriSpeech dev-clean CC BY 4.0, FunAudioLLM/Fun-ASR-Nano-2512 Apache-2.0) y deben respetarse.
- La generación de audio no está determinista en sentido estricto: el muestreador top-k/top-p/temperatura con redibujado por repeticiones condiciona la variabilidad de la salida.
- El decodificador de códec en GPU puede fallar la comprobación de salida y caer a CPU, lo que degrada la latencia de forma significativa (de 0,91-0,96 s a 2,84-2,85 s por llamada de 128 tramas).
- El tiempo de carga del modelo en Android es de 10,9 a 12,4 s en el Galaxy S26, una consideración relevante para aplicaciones con inicio instantáneo.
- No se documentan medidas de seguridad sobre clonación de voz (consentimiento, detección de deepfakes); en producción conviene añadir controles propios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/Audio8-TTS-Preview-0.6b
- Modelo base: https://huggingface.co/Edge0/Audio8-TTS-Preview-0.6b
- Aplicación de ejemplo Android: https://huggingface.co/litert-community/Audio8-TTS-Preview-0.6b/tree/main/android
- Commit de decodificadores originales: https://huggingface.co/litert-community/Audio8-TTS-Preview-0.6b/tree/56fcb491ebf03eb3a1a66615fedf6744015dd4c7
- FunAudioLLM/Fun-ASR-Nano-2512 (voz japonesa de ejemplo): https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Documentación de LiteRT: no disponible en la información proporcionada.
