# inviolus/erdem-asr-tr-baseline

## Resumen

`inviolus/erdem-asr-tr-baseline` es un modelo de reconocimiento automático del habla (ASR) en turco, orientado a TinyML y pensado para ejecutarse de forma completamente offline en microcontroladores (ESP32, ESP32-P4). Lo desarrolla el usuario de Hugging Face `inviolus` como parte del proyecto DictarisASR, originalmente concebido como entrada de voz para un dispositivo tipo Flipper. La arquitectura es una red convolucional 1D con pérdida CTC (conv1d_ctc_turkish_asr_tinyml), exportada en formato TFLite con cuantización int8.

El objetivo declarado no es la transcripción general de voz, sino la clasificación fiable de un conjunto fijo de comandos cortos en turco (12 etiquetas: `unknown`, `silence`, `wake`, `menu_open`, `back`, `wifi_scan`, `wifi_monitor`, `bluetooth_scan`, `rfid_read`, `ir_send`, `errors_show`, `cancel`), incluso en susurros de bajo volumen. En el mismo repositorio convive una ruta de línea base de investigación (CTC a nivel de carácter sobre Mozilla Common Voice) que el autor marca explícitamente como no destinada a despliegue.

El modelo es relevante por su enfoque: ASR en menos de 300 KB de pesos, cuantizado a int8 y ejecutable en hardware de microcontrolador con decenas de KB de arena de memoria, una categoría muy poco cubierta para el turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conv1D con CTC (familia v2.5: bloque bottleneck, ReLU6, stride=2, pérdida CTC intermedia); baseline previo BiGRU v11 |
| Parametros totales | No disponible en número de parámetros; tamaños de artefacto: 84,7 KB (Pico) a 272,6 KB (Large) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de audio; clips de 1 s a 16 kHz para el clasificador de comandos; ventanas de 4 s en la medición en ESP32-P4) |
| Tipos de cuantizacion | Float y full-int8 (TFLite) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | TFLite (`.tflite`), float e int8 |

## Arquitectura y entrenamiento

La ruta de despliegue es un clasificador de comandos de 12 etiquetas sobre clips de 1 segundo a 16 kHz, con split disjunto por hablante (la misma voz nunca aparece en entrenamiento y validación). La ruta de línea base es un modelo CTC a nivel de carácter entrenado sobre Mozilla Common Voice 17.0 y Google FLEURS, con el split oficial train/dev de Mozilla preservado tal cual.

La familia v2.5 (cinco modelos de 84,7 KB a 272,6 KB) introduce un bloque bottleneck, activación ReLU6, una pérdida CTC intermedia que no añade bytes al archivo exportado y `stride=2`. El autor reporta que la versión Flagship (176,9 KB) se ejecuta en un ESP32-P4 real en 630,46 ms por cada 4 s de audio (6,34 veces más rápido que tiempo real) con una arena de 44,9 KB. El estado del pipeline de clasificación de comandos es explícitamente incompleto: el contrato de datos y los scripts están definidos, pero la grabación del dataset de comandos y el paso de la puerta de precisión aún no se han completado.

## Capacidades

- Clasificación de comandos de voz en turco sobre un conjunto fijo de 12 etiquetas, incluyendo clases negativas obligatorias (`unknown` y `silence`).
- Detección de palabra de activación ("hey flipper") como etiqueta `wake`.
- Reconocimiento robusto a volumen bajo y susurros (objetivo declarado del proyecto).
- Línea base de transcripción abierta a nivel de carácter con CTC (uso de investigación, no de despliegue).
- Ejecución completamente offline en microcontroladores (ESP32, ESP32-P4) con cuantización int8.
- No soporta tool calling, agentes, visión, audio generativo ni razonamiento multi-paso.

## Casos de uso

- Control por voz de dispositivos portátiles de seguridad: el clasificador de 12 etiquetas mapea directamente a acciones de menú del dispositivo makeshift-flipper (escaneo WiFi, lectura RFID, envío IR), con inferencia local sin conexión.
- Asistentes de voz para microcontroladores: la familia v2.5 (84,7–272,6 KB) cabe en flash de ESP32 y permite activación por palabra clave con latencia de cientos de milisegundos.
- Interfaces manos libres en entornos sin red: el modelo funciona íntegramente offline, adecuado para campo, instalaciones industriales o dispositivos aislados.
- Prototipado de ASR turco de bajo coste: la línea base CTC sobre Common Voice y FLEURS sirve como referencia para medir cuánto rinde un modelo desde cero con datos públicos antes de invertir en datos propios.
- Investigación en TinyML y ASR: los scripts de importación de Common Voice (scripted y spontaneous), construcción de subconjuntos validados por metadatos y exportación a int8 son reutilizables para experimentos reproducibles.
- Evaluación comparativa de cuantización: el autor publica CER en float y full-int8 sobre tres corpus (FLEURS, Common Voice, MediaSpeech TR), útil para estudiar la degradación por cuantización en modelos diminutos.

## Benchmarks y rendimiento

Resultados publicados por el autor para la familia v2.5 (CER, menor es mejor):

| Modelo | Tamaño | FLEURS (float / int8) | Common Voice (float / int8) | MediaSpeech TR (float / int8) |
|---|---|---|---|---|
| v2.5 Large | 272,6 KB | 24,52% / 27,76% | 29,58% / 31,68% | 30,68% / 33,85% |
| v2.5 Mid | 221,9 KB | no disponible / 29,69% | no disponible | no disponible |
| BiGRU v11 (baseline anterior) | no disponible | 45,6% CER (global reportado) | no disponible | no disponible |

Rendimiento en hardware: v2 Flagship (176,9 KB) en ESP32-P4, 630,46 ms por 4 s de audio (6,34x tiempo real), arena de 44,9 KB.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para microcontroladores. En CPU/GPU convencional el consumo es despreciable.
- GPU recomendadas: no aplica para inferencia; el entrenamiento se realiza con TensorFlow/Keras (GPU opcional).
- Cabe en consumer GPU y en microcontroladores: sí, en ESP32 y ESP32-P4; el artefacto más grande es de 272,6 KB.
- Opciones de despliegue: TFLite (formato nativo) y TensorFlow Lite Micro en ESP-IDF; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 630,46 ms por 4 s de audio en ESP32-P4 (6,34x tiempo real) para v2 Flagship.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inviolus/erdem-asr-tr-baseline (DictarisASR v2.5) | 84,7–272,6 KB | Clips de 1 s (clasificador) / ventanas de 4 s (medición) | 24,52–33,85% CER según corpus y cuantización | MIT | Hugging Face, TFLite |
| Whisper (OpenAI) | 39M–1,55B parámetros | 30 s | No disponible en la información proporcionada | MIT | Hugging Face, múltiples formatos |
| wav2vec2 / XLS-R (Meta) | 95M–1B parámetros | Variable | No disponible en la información proporcionada | MIT / CC-BY-NC (según variante) | Hugging Face |

No se dispone de comparativas publicadas por el autor frente a estos modelos; la diferencia fundamental es el orden de magnitud en tamaño (kilobytes frente a decenas o cientos de millones de parámetros) y el objetivo restringido (comandos fijos frente a transcripción abierta).

## Limitaciones y advertencias

- El pipeline del clasificador de comandos (el objetivo de despliegue) no está completado: falta grabar el dataset real y superar la puerta de precisión.
- La línea base CTC es de investigación y el propio autor advierte que no debe usarse como modelo de producción.
- Vocabulario cerrado: el clasificador solo reconoce 12 etiquetas; no transcribe voz arbitraria.
- Solo turco; no hay soporte multilingüe.
- El CER de la línea base (24–34%) es alto para aplicaciones de transcripción general.
- La cuantización int8 degrada el CER entre 2 y 3,5 puntos porcentuales según el corpus.
- El repositorio no incluye los datos de audio (grabaciones personales, gitignored); hay que reconstruirlos localmente con los scripts.
- No hay información sobre sesgos demográficos ni sobre el equilibrio de hablantes del dataset de comandos.
- La placa objetivo final no está decidida (el ESP32-C6 previsto no tiene micrófono).

## Enlaces

- Hugging Face: https://huggingface.co/inviolus/erdem-asr-tr-baseline
- Repositorio DictarisASR en Hugging Face: https://huggingface.co/inviolus/DictarisASR
- Proyecto makeshift-flipper: https://github.com/ErdemWilkinson/makeshift-flipper
- Dataset Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
