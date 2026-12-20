# inviolus/DictarisASR

## Resumen

DictarisASR es un proyecto de reconocimiento automático de voz (ASR) en turco desarrollado por el usuario inviolus, orientado a ejecución completamente offline en microcontroladores. El repositorio contiene dos rutas de entrenamiento: un clasificador de comandos de voz de etiqueta fija (12 clases) pensado para despliegue en dispositivo, y una línea base de investigación de CTC a nivel de carácter sobre Mozilla Common Voice y Google FLEURS.

La familia de modelos v2.5 son cinco redes convolucionales 1D con CTC, desde 84,7 KB (Pico) hasta 272,6 KB (Large), con bloque de cuello de botella, activación ReLU6, pérdida CTC intermedia que no añade bytes al archivo exportado y `stride=2`. El modelo Large alcanza un 24,52 % de CER en float y un 27,76 % en int8 completo sobre el conjunto de test de FLEURS turco. La versión v2 Flagship (176,9 KB) se ejecuta en un ESP32-P4 real en 630,46 ms por cada 4 s de audio (6,34 veces más rápido que tiempo real) con un arena de 44,9 KB.

El estado del pipeline de clasificador de comandos está definido y scripteado, pero la grabación del conjunto de comandos y la superación del umbral de precisión aún no se han completado. El modelo se distribuye en formato TFLite con cuantización int8 y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1D con CTC (familia v2.5, bloque de cuello de botella, ReLU6, stride=2); línea base BiGRU v11 |
| Parametros totales | No disponible (tamaño de archivo: 84,7 KB Pico a 272,6 KB Large) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de ASR; ventana de audio de 1 s para clasificador, 4 s para CTC) |
| Tipos de cuantizacion | Float32 e int8 completo (full-int8) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | TFLite (.tflite) |
| Libreria | TFLite / Keras |
| Pipeline | automatic-speech-recognition |
| Tamaño del repo | 0,0 GB |

## Arquitectura y entrenamiento

La familia v2.5 está formada por cinco modelos convolucionales 1D con CTC, desde 84,7 KB (Pico) hasta 272,6 KB (Large). Incorporan un bloque de cuello de botella, activación ReLU6, una pérdida CTC intermedia que no añade bytes al archivo exportado y `stride=2`. La línea base previa es una BiGRU v11 con un 45,6 % de CER. El modelo v2 Flagship (176,9 KB) se ha validado en hardware real (ESP32-P4) con un arena de 44,9 KB.

Los datos de entrenamiento provienen de Mozilla Common Voice 17.0 y Google FLEURS, con split oficial de Mozilla train/dev preservado. Existe también una ruta de clasificador de comandos con 12 etiquetas fijas (`unknown`, `silence`, `wake`, `menu_open`, `back`, `wifi_scan`, `wifi_monitor`, `bluetooth_scan`, `rfid_read`, `ir_send`, `errors_show`, `cancel`) y split disjunto por hablante. No se especifica el número exacto de tokens ni la composición detallada del dataset en la información disponible.

## Capacidades

- Reconocimiento de voz offline en turco a nivel de carácter (CTC).
- Clasificación de comandos de voz de etiqueta fija (12 clases, incluyendo `unknown` y `silence` como clases negativas obligatorias).
- Ejecución en microcontroladores (ESP32, ESP32-P4) con cuantización int8 completa.
- Inferencia 6,34 veces más rápida que tiempo real en ESP32-P4 (630,46 ms por 4 s de audio).
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo ASR puro).
- No soporta visión ni audio más allá de la transcripción de voz.

## Casos de uso

- Comandos de voz en dispositivo wearable o portátil: el clasificador de 12 etiquetas permite controlar menús y acciones (abrir menú, escanear Wi-Fi, leer RFID) sin conexión, con ventanas de 1 s a 16 kHz.
- Reconocimiento de voz en microcontroladores con recursos limitados: la familia v2.5 (84,7 KB a 272,6 KB) cabe en flash y RAM de un ESP32, con arena de 44,9 KB en el Flagship.
- Transcripción offline de audio corto en turco: la línea base CTC permite transcribir clips de Common Voice o FLEURS localmente sin depender de servicios en la nube.
- Investigación en ASR de bajos recursos: sirve como referencia reproducible de hasta dónde llega un modelo CTC desde cero con datos públicos y personales en turco.
- Integración en firmware ESP-IDF: el formato TFLite int8 se integra en pipelines C de ESP-IDF para aplicaciones de voz embebida.
- Evaluación de cuantización int8 en ASR: permite comparar CER float frente a int8 completo (24,52 % vs 27,76 % en FLEURS para Large) en un caso real de TinyML.
- Detección de palabra de activación ("hey flipper"): la etiqueta `wake` permite implementar activación por voz en dispositivos sin micrófono dedicado.

## Benchmarks y rendimiento

| Modelo | Tamaño | FLEURS (float / int8) | Common Voice (float / int8) | MediaSpeech TR (float / int8) |
|---|---|---|---|---|
| v2.5 Large | 272,6 KB | 24,52 % / 27,76 % CER | 29,58 % / 31,68 % CER | 30,68 % / 33,85 % CER |
| v2.5 Mid | 221,9 KB | No disponible / 29,69 % CER | No disponible | No disponible |
| BiGRU v11 (línea base) | No disponible | 45,6 % CER | No disponible | No disponible |
| v2 Flagship | 176,9 KB | No disponible (630,46 ms por 4 s en ESP32-P4, 6,34x tiempo real, arena 44,9 KB) | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada: no aplica (modelos de 84,7 KB a 272,6 KB; cabe en RAM de microcontrolador).
- GPU recomendadas: no aplica para inferencia; el entrenamiento puede hacerse en CPU o GPU convencional.
- Cabe en consumer GPU y en microcontroladores: ESP32-P4 validado con v2 Flagship (arena de 44,9 KB).
- Opciones de despliegue: TFLite (formato nativo), integración en firmware ESP-IDF (C).
- Latencia y throughput: 630,46 ms por 4 s de audio en ESP32-P4 (6,34 veces más rápido que tiempo real) para v2 Flagship.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DictarisASR v2.5 Large | 272,6 KB | Audio 4 s | 24,52 % CER FLEURS (float) | MIT | Hugging Face |
| DictarisASR BiGRU v11 | No disponible | No disponible | 45,6 % CER | MIT | Hugging Face |
| Whisper (small/base) | Millones de parámetros | 30 s | No comparable (modelo generalista multilingüe) | MIT | Hugging Face / OpenAI |
| Wav2Vec2 turco (fine-tuned) | ~95 M parámetros | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada más allá de los del propio repositorio.

## Limitaciones y advertencias

- El pipeline del clasificador de comandos no ha completado la grabación del dataset ni superado el umbral de precisión; no está listo para producción.
- El modelo CTC abierto es una línea base de investigación, no el objetivo de despliegue según la model card.
- El CER es elevado (24,52 % en FLEURS para el mejor modelo), lo que limita su uso en transcripción general.
- Solo soporta turco; no hay capacidades multilingües.
- Riesgo de alucinación y errores en audio con ruido o volumen muy bajo (aunque el objetivo declarado incluye susurros).
- Los datos personales de grabación no se publican; el repositorio solo incluye código y configuración.
- La licencia MIT permite uso comercial, pero el estado experimental del modelo desaconseja su uso en producción sin validación adicional.
- No hay soporte de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/inviolus/DictarisASR
- Repositorio makeshift-flipper: https://github.com/ErdemWilkinson/makeshift-flipper
- Dataset Mozilla Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Dataset Google FLEURS: https://huggingface.co/datasets/google/fleurs
