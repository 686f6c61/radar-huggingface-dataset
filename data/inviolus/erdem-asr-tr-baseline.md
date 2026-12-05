# inviolus/erdem-asr-tr-baseline

## Resumen

DictarisASR (anteriormente Turkish Whisper-Command ASR) es un proyecto de reconocimiento de voz en turco orientado a TinyML, desarrollado por el usuario independiente inviolus. Su objetivo no es la transcripción general de voz, sino la clasificación fiable de un conjunto fijo de 12 comandos cortos en turco (incluyendo "hey flipper" como wake word, acciones de menú, ruido desconocido y silencio) en un dispositivo de clase microcontrolador, totalmente desconectado. El modelo está pensado como entrada de voz para el proyecto de firmware makeshift-flipper.

El repositorio contiene dos rutas de entrenamiento diferenciadas: un clasificador de comandos de etiqueta fija (objetivo de despliegue) y una línea de base de investigación CTC a nivel de carácter sobre Mozilla Common Voice (explícitamente no destinada a producción). La variante publicada como referencia, DictarisASR v2 Flagship, es una red convolucional 1D con cuello de botella y CTC, cuantizada a int8 completo, de 176,9 KB y 130.499 parámetros.

El interés actual del modelo radica en su extrema eficiencia: se ha verificado en un ESP32-P4 real con 630,46 ms por cada 4 segundos de audio (6,34× tiempo real) y un arena de 44,9 KB. Está liberado bajo licencia MIT y solo soporta turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1D con cuello de botella y CTC (conv1d_ctc_turkish_asr_tinyml) |
| Parametros totales | 130.499 (variante v2 Flagship) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa clips de 1 s para comandos; 4 s de audio en la variante CTC) |
| Tipos de cuantizacion | float32 y full-int8 (TFLite) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | TFLite (Keras/TensorFlow) |

## Arquitectura y entrenamiento

La variante de referencia DictarisASR v2 Flagship emplea una arquitectura convolucional 1D con cuello de botella, activación ReLU6 y CTC intermedio de 0 bytes, con stride=2. El grafo de 130.499 parámetros se ha verificado en hardware real (ESP32-P4). Existen además variantes más pequeñas: v2 Slim (137,4 KB), Pico (84,7 KB) y una línea base legacy BiGRU v11 con 45,6% CER.

El entrenamiento del clasificador de comandos utiliza clips de 1 segundo a 16 kHz con 12 etiquetas fijas (unknown, silence, wake, menu_open, back, wifi_scan, wifi_monitor, bluetooth_scan, rfid_read, ir_send, errors_show, cancel), con partición disjunta por hablante entre entrenamiento y validación. La ruta CTC de investigación se entrena sobre Mozilla Common Voice 17.0 y FLEURS en turco, con split oficial de Mozilla preservado. No se especifica en la información disponible el número de tokens de entrenamiento ni el uso de RLHF/DPO.

## Capacidades

- Clasificación de 12 comandos de voz fijos en turco, incluyendo susurros a volumen muy bajo.
- Reconocimiento de wake word ("hey flipper").
- Clases negativas obligatorias: unknown y silence para distinguir "no es un comando" de "comando no reconocido".
- Transcripción CTC a nivel de carácter de vocabulario abierto (solo en la ruta de investigación, no desplegable).
- Ejecución completamente offline en microcontroladores (ESP32-P4 verificado).
- No soporta tool calling, function calling, agentes, visión ni audio más allá de la clasificación/transcripción descrita.
- Capacidad multilingüe limitada exclusivamente al turco.

## Casos de uso

- Control por voz de menús en firmware: el clasificador mapea comandos como menu_open, back o cancel a acciones concretas del menú de makeshift-flipper, funcionando sin conexión en el propio dispositivo.
- Activación por wake word en dispositivos de bajo consumo: la clase wake ("hey flipper") permite despertar el sistema sin mantener un ASR completo activo, reduciendo consumo energético en el ESP32.
- Escaneo de redes y periféricos por voz: comandos wifi_scan, wifi_monitor, bluetooth_scan y rfid_read permiten lanzar operaciones de reconocimiento sin teclado ni pantalla.
- Envío de infrarrojos por voz: el comando ir_send se traduce en la emisión de una señal IR, útil en dispositivos de automatización doméstica portátiles.
- Diagnóstico y visualización de errores: el comando errors_show permite consultar el estado del dispositivo en escenarios sin interfaz gráfica.
- Investigación en ASR de bajos recursos: la ruta CTC sobre Common Voice y FLEURS sirve como referencia reproducible de hasta dónde llega un modelo CTC desde cero en turco con datos públicos, útil para calibrar expectativas antes de confiar en las métricas del clasificador.
- Reconocimiento en entornos ruidosos o con voz susurrada: el diseño contempla explícitamente susurros a volumen muy bajo, adecuado para uso discreto en wearables.

## Benchmarks y rendimiento

Resultados de CER greedy publicados para DictarisASR v2 Flagship:

| Conjunto de evaluacion | FP32 | Full-int8 |
|---|---|---|
| FLEURS Turkish test | 28,42% | 31,03% |
| Common Voice 17.0 (turco) | 33,15% | 34,69% |
| MediaSpeech TR | 34,60% | 37,21% |

Línea base legacy BiGRU v11: 45,6% CER. Rendimiento en hardware: 630,46 ms por 4 s de audio en ESP32-P4 (6,34× tiempo real), arena de 44,9 KB.

## Requisitos de hardware

- VRAM estimada: prácticamente nula; el modelo está diseñado para microcontroladores, no para GPU.
- GPU recomendadas: no aplica para inferencia; el entrenamiento puede realizarse en CPU o en cualquier GPU consumer (RTX 3060 o superior es más que suficiente dado el tamaño del modelo).
- Cabe en consumer GPU: sí, con enorme holgura; también en microcontroladores (ESP32-P4 verificado).
- Opciones de despliegue: TFLite Micro en ESP-IDF (objetivo principal), TensorFlow Lite en cualquier plataforma embebida; no está pensado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 630,46 ms por cada 4 s de audio en ESP32-P4 (6,34× tiempo real); footprint de 176,9 KB (int8) con arena de 44,9 KB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | CER turco | Licencia | Despliegue |
|---|---|---|---|---|---|
| DictarisASR v2 Flagship | 130.499 | clips de 4 s (CTC) | 28,42% FP32 / 31,03% int8 (FLEURS) | MIT | ESP32, TFLite |
| DictarisASR v2 Slim | no disponible | clips de 4 s | no disponible | MIT | ESP32, TFLite |
| DictarisASR Pico | no disponible | clips de 4 s | no disponible | MIT | ESP32, TFLite |
| BiGRU v11 (legacy) | no disponible | no disponible | 45,6% | MIT | TFLite |

No se dispone en la información proporcionada de comparaciones con modelos ASR turcos de terceros (p. ej. Whisper turco o wav2vec2 turco), por lo que la comparativa externa se indica como no disponible.

## Limitaciones y advertencias

- El clasificador de comandos (objetivo de despliegue) aún no tiene dataset grabado ni ha superado la puerta de precisión; el estado del proyecto es pipeline definido pero sin modelo de comandos entrenado.
- La ruta CTC es explícitamente una línea base de investigación, no apta para producción.
- Solo soporta turco; no hay capacidades multilingües.
- El CER es elevado (28-37%), lo que limita su uso como transcripción general; está pensado para comandos cortos y fijos.
- El orden de etiquetas en commands.v1.json es crítico: cambiarlo tras desplegar un modelo rompe la correspondencia de índices de salida.
- Los datos de audio (grabaciones personales, Common Voice importado) no se publican y están gitignored; la reproducibilidad depende de reconstruir el dataset localmente.
- Posible riesgo de confusión entre comandos acústicamente próximos y con las clases unknown/silence si el entrenamiento no cubre suficiente variabilidad de hablante y ruido.
- Licencia MIT permite uso comercial, pero la ausencia de benchmarks del clasificador de comandos impide garantizar precisión en producción.
- La placa objetivo final no está decidida (el dispositivo original perdió el micrófono), lo que puede afectar a la latencia y al footprint reales.

## Enlaces

- Hugging Face: https://huggingface.co/inviolus/erdem-asr-tr-baseline
- DictarisASR (modelo principal): https://huggingface.co/inviolus/DictarisASR
- Repositorio makeshift-flipper: https://github.com/ErdemWilkinson/makeshift-flipper
- Dataset Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
