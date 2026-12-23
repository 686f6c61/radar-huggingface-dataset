# inviolus/DictarisASR

## Resumen
DictarisASR (anteriormente Turkish Whisper-Command ASR) es un proyecto de reconocimiento de voz en turco desarrollado por el usuario inviolus, orientado a ejecución completamente offline en microcontroladores (TinyML). El repositorio contiene dos rutas de entrenamiento: un clasificador de comandos de 12 etiquetas fijas (objetivo de despliegue real en dispositivo) y una línea base de investigación de transcripción abierta con CTC a nivel de carácter sobre Mozilla Common Voice y Google FLEURS.

La familia v2.5 del modelo CTC está formada por cinco modelos de convolución 1D con bloques bottleneck, activación ReLU6, pérdida CTC intermedia y stride=2, con tamaños que van de 84,7 KB (Pico) a 272,6 KB (Large). El modelo v2 Flagship (176,9 KB) se ha ejecutado en un ESP32-P4 real procesando 4 s de audio en 630,46 ms (6,34 veces más rápido que tiempo real) con un arena de 44,9 KB.

El proyecto es relevante por su enfoque en ASR ultracompacto en int8 para hardware sin conexión, un nicho poco cubierto donde la mayoría de soluciones dependen de servidores o GPUs. La licencia MIT facilita su uso comercial y su integración en firmware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conv1D + CTC (familia v2.5); BiGRU v11 en la línea base antigua |
| Parametros totales | No disponible en número de parámetros; tamaños de archivo: 84,7 KB (Pico) a 272,6 KB (Large) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (audio de entrada; clips de 1 s para clasificador, ventanas de 4 s en pruebas en dispositivo) |
| Tipos de cuantizacion | float y full-int8 (exportación a .tflite) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | TFLite (.tflite); repo con librería tflite/keras |

## Arquitectura y entrenamiento
La familia v2.5 emplea redes convolucionales 1D con bloques bottleneck, activación ReLU6, stride=2 y una pérdida CTC intermedia que no añade bytes al archivo exportado. La línea base previa (BiGRU v11) usaba una arquitectura recurrente con CTC a nivel de carácter. El clasificador de comandos (ruta de despliegue) es un modelo de clasificación de etiquetas fijas sobre clips de 1 s a 16 kHz.

Los datos de entrenamiento provienen de Mozilla Common Voice 17.0 y Google FLEURS, además de grabaciones personales para el clasificador de comandos. La línea base CTC se entrena desde cero sobre Common Voice con el split oficial train/dev preservado. No se menciona uso de RLHF ni DPO. El conjunto de comandos tiene 12 etiquetas fijas: unknown, silence, wake, menu_open, back, wifi_scan, wifi_monitor, bluetooth_scan, rfid_read, ir_send, errors_show y cancel.

## Capacidades
- Reconocimiento de voz en turco con transcripción abierta a nivel de carácter (línea base CTC).
- Clasificación de comandos fijos de voz (12 etiquetas) con clases negativas obligatorias (unknown y silence).
- Ejecución completamente offline en microcontroladores (TinyML), incluyendo ESP32-P4.
- Cuantización full-int8 para reducir huella de memoria y latencia.
- Detección de comandos susurrados a volumen muy bajo (objetivo declarado del clasificador).
- No soporta tool calling, agentes, visión ni audio más allá de ASR.

## Casos de uso
- Control por voz de dispositivos de bolsillo: el clasificador de 12 comandos permite activar funciones de menú (wifi_scan, bluetooth_scan, rfid_read, ir_send) en hardware tipo Flipper sin conexión, con latencia inferior a 1 s por clip de 1 s.
- Firmware de domótica con ESP32: el modelo v2 Flagship cabe en un arena de 44,9 KB y procesa 4 s de audio en 630 ms en ESP32-P4, adecuado para comandos locales en dispositivos de bajo consumo.
- Interfaces de voz para wearables sin micrófono permanente: la detección de susurros a bajo volumen permite activación discreta en entornos silenciosos.
- Investigación en ASR de bajos recursos: la línea base CTC sobre Common Voice turco sirve para medir el rendimiento de modelos desde cero con datos públicos antes de invertir en modelos mayores.
- Prototipado de pipelines TinyML: los scripts prepare_dataset.py, train.py y export_tflite.py documentan un flujo reproducible de datos a modelo int8 desplegable.
- Evaluación comparativa de cuantización: la disponibilidad de métricas float frente a full-int8 en FLEURS, Common Voice y MediaSpeech TR permite medir la degradación por cuantización en modelos de menos de 300 KB.

## Benchmarks y rendimiento

| Modelo | Conjunto | CER float | CER full-int8 |
|---|---|---|---|
| v2.5 Large (272,6 KB) | FLEURS TR test | 24,52 % | 27,76 % |
| v2.5 Large | Common Voice | 29,58 % | 31,68 % |
| v2.5 Large | MediaSpeech TR | 30,68 % | 33,85 % |
| v2.5 Mid (221,9 KB) | FLEURS TR test | no disponible | 29,69 % |
| BiGRU v11 (línea base antigua) | no especificado | 45,6 % | no disponible |

Rendimiento en dispositivo: v2 Flagship (176,9 KB) en ESP32-P4 procesa 4 s de audio en 630,46 ms (6,34x tiempo real) con arena de 44,9 KB.

## Requisitos de hardware
- VRAM: no aplica; el modelo está diseñado para ejecutarse en microcontroladores sin GPU.
- Memoria en dispositivo: arena de 44,9 KB para el v2 Flagship en ESP32-P4; modelos de 84,7 KB a 272,6 KB en almacenamiento.
- GPU recomendadas: no aplica para inferencia; el entrenamiento se realiza en Python/TensorFlow (GPU opcional, no especificada).
- Cabe en consumer GPU: sí, pero el objetivo es hardware embebido (ESP32, ESP32-P4, ESP32-C6).
- Opciones de despliegue: TFLite Micro en ESP-IDF; exportación mediante export_tflite.py a .tflite full-int8.
- Latencia y throughput: 630,46 ms por 4 s de audio en ESP32-P4 (6,34x tiempo real).

## Comparativa con modelos similares

| Modelo | Tamaño | Idioma | Licencia | Despliegue | CER |
|---|---|---|---|---|---|
| DictarisASR v2.5 Large | 272,6 KB | Turco | MIT | TFLite Micro / ESP32 | 24,52 % (FLEURS, float) |
| Whisper tiny | ~39 M parámetros | Multilingüe | MIT | GPU/CPU, no microcontrolador | no disponible en la información |
| Vosk small (turco) | ~40 MB | Turco | Apache 2.0 | CPU | no disponible en la información |
| Wav2Letter pequeños | variable | varios | varias | CPU/embebido | no disponible en la información |

No se han publicado resultados de benchmarks comparativos directos en la información disponible; la comparativa anterior es orientativa por categoría.

## Limitaciones y advertencias
- El clasificador de comandos (objetivo de despliegue) no ha completado la grabación del conjunto de datos ni superado la puerta de precisión declarada; su estado es de pipeline definido, no de modelo listo para producción.
- La línea base CTC es explícitamente de investigación y no el objetivo de despliegue.
- CER elevado (24,52 % a 33,85 % según conjunto) incluso en el modelo más grande; no es adecuado para transcripción general de alta precisión.
- Solo soporta turco; no hay capacidades multilingües.
- El orden de etiquetas del clasificador está fijado por commands.v1.json y no debe alterarse tras el despliegue.
- Los datos de audio personal no se publican en el repositorio; la reproducibilidad depende de reconstruir localmente los datasets.
- Riesgo de alucinación en transcripción abierta por ser CTC a nivel de carácter con modelos muy pequeños.
- La placa objetivo del clasificador no está decidida (el dispositivo original, un ESP32-C6, carece de micrófono).

## Enlaces
- Hugging Face: https://huggingface.co/inviolus/DictarisASR
- Repositorio makeshift-flipper: https://github.com/ErdemWilkinson/makeshift-flipper
- Mozilla Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Google FLEURS: https://huggingface.co/datasets/google/fleurs
