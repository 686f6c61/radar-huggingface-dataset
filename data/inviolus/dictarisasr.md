# inviolus/DictarisASR

## Resumen

DictarisASR es un proyecto de reconocimiento automático de voz (ASR) en turco orientado a TinyML, desarrollado por el usuario inviolus y publicado en Hugging Face bajo licencia MIT. El objetivo principal no es la transcripción general de voz, sino la clasificación fiable de un conjunto fijo de 12 comandos cortos en turco (incluyendo etiquetas de activación, acciones de menú y clases negativas como silencio y desconocido) para ejecutarse de forma totalmente desconectada en microcontroladores como el ESP32-P4 o ESP32-C6.

El repositorio incluye dos rutas de entrenamiento: un clasificador de comandos (objetivo de despliegue) y una línea base de investigación con CTC a nivel de carácter sobre Mozilla Common Voice y Google FLEURS. La familia v2.5 de modelos CTC basados en convoluciones 1D varía entre 84,7 KB (Pico) y 272,6 KB (Large), con bloques de cuello de botella, activación ReLU6 y pérdida CTC intermedia. El modelo v2.5 Large alcanza un 24,52% CER en float y un 27,76% en int8 completo sobre el conjunto de prueba FLEURS turco. El modelo v2 Flagship (176,9 KB) se ejecuta en un ESP32-P4 real en 630,46 ms por cada 4 segundos de audio, lo que supone 6,34 veces más rápido que el tiempo real con un arena de 44,9 KB.

La relevancia actual radica en su enfoque extremadamente ligero para ASR en dispositivos con recursos muy limitados, demostrando que es viable ejecutar reconocimiento de voz en microcontroladores con modelos de menos de 300 KB, aunque el proyecto se encuentra en estado de desarrollo temprano y la precisión del clasificador de comandos aún no ha superado la puerta de calidad definida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conv1D + CTC (familia v2.5); BiGRU (línea base v11); clasificador de comandos (train.py) |
| Parametros totales | No disponible (tamaño de archivo entre 84,7 KB y 272,6 KB según variante) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de audio de 1 segundo para clasificador; clips variables para CTC) |
| Tipos de cuantizacion | Float32 y full-int8 (exportación a TFLite) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | TFLite (.tflite) |

## Arquitectura y entrenamiento

El proyecto presenta dos arquitecturas diferenciadas. El clasificador de comandos (ruta de despliegue) procesa clips de 1 segundo a 16 kHz y clasifica entre 12 etiquetas fijas: unknown, silence, wake, menu_open, back, wifi_scan, wifi_monitor, bluetooth_scan, rfid_read, ir_send, errors_show y cancel. La línea base CTC (ruta de investigación) emplea modelos de convoluciones 1D con bloques de cuello de botella, activación ReLU6, pérdida CTC intermedia que no añade bytes al archivo exportado y stride=2. La familia v2.5 incluye cinco variantes desde 84,7 KB (Pico) hasta 272,6 KB (Large). La versión anterior v11 utilizaba una arquitectura BiGRU con un 45,6% CER.

El entrenamiento se realiza con TensorFlow/Keras y se exporta a TFLite con cuantización full-int8. Los datos provienen de Mozilla Common Voice 17.0 y Google FLEURS para la línea base CTC, con splits oficiales de Mozilla preservados. Para el clasificador de comandos, el dataset es propio y personal, con una división speaker-disjoint (ninguna voz aparece en entrenamiento y validación simultáneamente). No se menciona el uso de RLHF, DPO ni datos de entrenamiento adicionales. El proyecto se encuentra en estado temprano: la grabación del dataset de comandos y la superación de la puerta de precisión aún no se han completado.

## Capacidades

- Clasificación de 12 comandos fijos en turco (incluyendo wake word "hey flipper", acciones de menú y clases negativas)
- Reconocimiento de voz offline en microcontroladores (ESP32-P4, ESP32-C6)
- Transcripción abierta a nivel de carácter mediante CTC (línea base de investigación)
- Detección de comandos susurrados a volumen muy bajo (objetivo del clasificador)
- Ejecución en tiempo real: 630,46 ms por cada 4 segundos de audio en ESP32-P4 (6,34x tiempo real)
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (solo turco)
- No dispone de modo de pensamiento, visión ni audio más allá de la entrada de voz

## Casos de uso

- Control por voz de dispositivos portátiles: el clasificador de comandos permite activar funciones de menú (wifi_scan, bluetooth_scan, rfid_read, ir_send) mediante comandos cortos en turco, ejecutándose completamente offline en un ESP32 sin conexión a red.
- Wake word en dispositivos de bajo consumo: la etiqueta "wake" ("hey flipper") permite activar un dispositivo con un modelo de menos de 300 KB, adecuado para wearables y dispositivos IoT con batería limitada.
- Reconocimiento de comandos en entornos ruidosos o con voz susurrada: el objetivo declarado del clasificador es clasificar comandos incluso cuando se susurran a volumen muy bajo, útil en dispositivos que deben operarse discretamente.
- Prototipado de interfaces de voz en microcontroladores: la línea base CTC permite evaluar la viabilidad de transcripción abierta en turco sobre hardware con recursos muy limitados, sirviendo como referencia antes de confiar en los números del clasificador.
- Integración en firmware ESP-IDF: el modelo exportado a TFLite int8 se integra en firmware C (ESP-IDF) para aplicaciones de control por voz en dispositivos como el makeshift-flipper, aunque el objetivo de hardware final aún no está decidido.
- Investigación en ASR TinyML: la familia v2.5 de modelos CTC (84,7 KB a 272,6 KB) proporciona puntos de referencia para estudiar el compromiso entre tamaño, cuantización y precisión (CER) en turco sobre Common Voice, FLEURS y MediaSpeech TR.
- Evaluación de cuantización int8 en ASR: el proyecto publica resultados comparativos float vs full-int8 (por ejemplo, 24,52% vs 27,76% CER en FLEURS para v2.5 Large), útil para investigar la degradación por cuantización en modelos de voz ultraligeros.

## Benchmarks y rendimiento

| Modelo | Dataset | Float CER | Full-int8 CER |
|---|---|---|---|
| v2.5 Large (272,6 KB) | FLEURS Turkish test | 24,52% | 27,76% |
| v2.5 Large (272,6 KB) | Common Voice | 29,58% | 31,68% |
| v2.5 Large (272,6 KB) | MediaSpeech TR | 30,68% | 33,85% |
| v2.5 Mid (221,9 KB) | FLEURS | No disponible | 29,69% |
| v11 BiGRU (línea base) | No especificado | 45,6% | No disponible |

Rendimiento en hardware: v2 Flagship (176,9 KB) en ESP32-P4 real: 630,46 ms por 4 s de audio (6,34x tiempo real), arena de 44,9 KB.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (modelos de 84,7 KB a 272,6 KB, diseñados para microcontroladores)
- GPU recomendadas: no aplica; el objetivo es ESP32-P4 y ESP32-C6
- Cabe en consumer GPU: sí, con enorme margen, pero el diseño está orientado a microcontroladores
- Opciones de despliegue: TFLite (formato principal), firmware ESP-IDF en C; no se mencionan vLLM, llama.cpp, Ollama ni TGI
- Latencia y throughput: 630,46 ms por 4 s de audio en ESP32-P4 (6,34x tiempo real); arena de 44,9 KB para v2 Flagship

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DictarisASR v2.5 Large | ~272,6 KB | No disponible | 24,52% CER float / 27,76% int8 (FLEURS TR) | MIT | Hugging Face |
| DictarisASR v11 BiGRU | No disponible | No disponible | 45,6% CER | MIT | Hugging Face |
| Whisper (small/medium) | 244M / 769M | 30 s | No comparable (no es TinyML) | MIT | Hugging Face |
| Modelos ASR TinyML turcos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría (ASR TinyML en turco) en la información proporcionada. Whisper se incluye como referencia de categoría superior, pero no es un competidor directo por tamaño y objetivo de despliegue.

## Limitaciones y advertencias

- El clasificador de comandos (objetivo de despliegue) aún no ha completado la grabación del dataset ni superado la puerta de precisión definida; su estado es de desarrollo temprano.
- La línea base CTC es explícitamente de investigación y no es el objetivo de despliegue, según los propios docstrings de los scripts.
- Solo soporta turco; no hay capacidades multilingües.
- El CER del 24,52% (float) en FLEURS indica una precisión moderada para transcripción abierta; no es adecuado para transcripción general de alta calidad.
- La cuantización full-int8 degrada el CER entre 2 y 3 puntos porcentuales respecto a float (por ejemplo, 24,52% a 27,76% en FLEURS).
- Los datos de audio del proyecto son personales y no se publican; el repositorio solo incluye código y configuración, lo que limita la reproducibilidad completa.
- El hardware objetivo final no está decidido (el dispositivo makeshift-flipper ya no tiene micrófono).
- No se han publicado resultados de benchmarks del clasificador de comandos (solo de la línea base CTC).
- La licencia MIT permite uso comercial, pero el estado inmaduro del proyecto y la ausencia de validación del clasificador desaconsejan su uso en producción sin evaluación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/inviolus/DictarisASR
- Repositorio makeshift-flipper: https://github.com/ErdemWilkinson/makeshift-flipper
- Mozilla Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Google FLEURS: https://huggingface.co/datasets/google/fleurs
