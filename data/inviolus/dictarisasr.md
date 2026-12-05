# inviolus/DictarisASR

## Resumen

DictarisASR es un modelo de reconocimiento automático de voz (ASR) en turco desarrollado por el usuario inviolus, publicado en Hugging Face bajo licencia MIT. No se trata de un sistema de transcripción general, sino de un clasificador de comandos de voz de vocabulario cerrado diseñado para ejecutarse íntegramente en un microcontrolador, sin conexión a red. El objetivo declarado por el autor es clasificar de forma fiable un conjunto fijo de 12 etiquetas (comandos, palabra de activación, silencio y clase desconocida), incluso cuando se pronuncian susurrando a volumen muy bajo.

El repositorio combina dos rutas de entrenamiento: la ruta de despliegue, un clasificador de etiquetas fijas sobre clips de 1 segundo a 16 kHz, y una ruta de referencia de investigación consistente en un modelo CTC a nivel de carácter sobre Mozilla Common Voice. La variante publicada como "v2 Flagship" es una red convolucional 1D con cuello de botella, cuantizada a int8 completo, de 176,9 KB y 130.499 parámetros, verificada en un ESP32-P4 real a 630,46 ms por cada 4 segundos de audio (6,34× tiempo real) con un arena de 44,9 KB.

La relevancia actual del modelo reside en su enfoque TinyML extremo: demuestra que es posible ejecutar ASR en hardware de microcontrolador con un presupuesto de memoria inferior a 50 KB. Conviene subrayar que, según la propia model card, el pipeline del clasificador de comandos está definido y scriptado, pero la grabación del conjunto de datos real y la superación del umbral de precisión aún no se han completado; lo publicado y medido es la ruta de referencia CTC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conv1D con cuello de botella y CTC (ruta de referencia); clasificador de etiquetas fijas (ruta de despliegue) |
| Parametros totales | 130.499 (v2 Flagship) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 4 s en la variante verificada; clips de 1 s en el clasificador de comandos) |
| Tipos de cuantizacion | Float32 y full-int8 (exportacion a .tflite) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | TFLite (float y full-int8); entrenamiento en Keras/TensorFlow |
| Tamano del modelo | 176,9 KB (v2 Flagship int8); 137,4 KB (v2 Slim); 84,7 KB (Pico) |
| Entrada de audio | WAV mono, 16 bits PCM, 16 kHz |
| Activacion | ReLU6 |
| Stride | 2 |
| Arena de memoria | 44,9 KB (v2 Flagship en ESP32-P4) |

## Arquitectura y entrenamiento

La variante v2 Flagship es una red convolucional 1D con un cuello de botella intermedio y salida CTC a nivel de carácter. Emplea activación ReLU6, stride de 2 y una técnica que el autor denomina "Intermediate CTC de 0 bytes", que introduce supervisión intermedia sin coste adicional de memoria. El grafo de 130.499 parámetros se verificó sobre un ESP32-P4 real, con un tiempo de 630,46 ms por cada 4 segundos de audio y un arena de 44,9 KB. Existen dos variantes adicionales con presupuestos menores: v2 Slim (137,4 KB) y Pico (84,7 KB).

En cuanto a los datos, la ruta de referencia CTC se entrena sobre Mozilla Common Voice 17.0 (tanto Scripted como Spontaneous Speech) y se evalúa además en FLEURS y MediaSpeech TR. El autor menciona también el uso de pares audio-transcripción exportados de Wispr Flow History, de carácter personal. La ruta de despliegue (clasificador de comandos) define un contrato de datos estricto: WAV mono de 16 bits a 16 kHz, una grabación por comando, con unos 150 ms de silencio de relleno al inicio y al final, y partición disjunta por hablante (la misma voz nunca aparece en entrenamiento y validación). No se documenta en la información disponible el uso de RLHF, DPO ni el número total de tokens o horas de audio empleadas en el entrenamiento.

## Capacidades

- Clasificación de comandos de voz de vocabulario cerrado: 12 etiquetas fijas (unknown, silence, wake, menu_open, back, wifi_scan, wifi_monitor, bluetooth_scan, rfid_read, ir_send, errors_show, cancel).
- Detección de palabra de activación ("hey flipper") como etiqueta dedicada.
- Clases negativas obligatorias (unknown y silence) para distinguir "no es un comando" de "comando no reconocido".
- Reconocimiento robusto ante voz susurrada a volumen muy bajo, según el objetivo declarado del autor.
- Transcripción CTC de vocabulario abierto a nivel de carácter (solo en la ruta de referencia de investigación, no destinada a despliegue).
- Ejecución completamente offline en microcontrolador, sin dependencia de red.
- Inferencia en int8 sobre hardware ESP32 / ESP32-P4.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio de entrada libre ni modo de razonamiento extendido.

## Casos de uso

- Interfaz de voz para dispositivos portátiles de seguridad: el clasificador mapea comandos como wifi_scan, bluetooth_scan o rfid_read a acciones de menú del dispositivo makeshift-flipper, ejecutándose en el propio ESP32 sin conexión.
- Control por susurro en entornos discretos: el modelo está diseñado para reconocer comandos pronunciados a volumen muy bajo, lo que lo hace adecuado para operaciones silenciosas donde no se puede hablar en voz alta.
- Activación por palabra clave en dispositivos de bajo consumo: la etiqueta wake ("hey flipper") permite despertar el dispositivo con un consumo mínimo, ya que el modelo de 176,9 KB cabe en la memoria del microcontrolador.
- Prototipado de ASR TinyML en turco: la ruta de referencia CTC sirve como base reproducible para investigar hasta dónde llega un modelo entrenado desde cero con datos públicos y personales antes de confiar en las métricas del clasificador.
- Evaluación comparativa de arquitecturas convolucionales ligeras: las variantes Flagship, Slim y Pico permiten medir el compromiso entre tamaño, CER y latencia en el mismo hardware.
- Menús por voz en dispositivos con pantalla pequeña o sin pantalla: comandos como menu_open, back o cancel sustituyen la navegación física en equipos embebidos.
- Investigación académica sobre cuantización int8 en microcontroladores: el modelo documenta el coste en precisión de la cuantización completa (de 28,42 % a 31,03 % de CER en FLEURS), útil como referencia metodológica.

## Benchmarks y rendimiento

Resultados de CER voraz (greedy) reportados por el autor para DictarisASR v2 Flagship:

| Conjunto de evaluacion | FP32 | Full-int8 |
|---|---|---|
| FLEURS Turkish test | 28,42 % | 31,03 % |
| Common Voice 17.0 (turco) | 33,15 % | 34,69 % |
| MediaSpeech TR | 34,60 % | 37,21 % |

| Metrica de despliegue | Valor |
|---|---|
| Parametros (v2 Flagship) | 130.499 |
| Tamano int8 | 176,9 KB |
| Latencia (ESP32-P4, 4 s de audio) | 630,46 ms |
| Factor de tiempo real | 6,34× |
| Arena de memoria | 44,9 KB |
| CER de la linea base legacy BiGRU v11 | 45,6 % |

No se han publicado resultados de benchmarks para el clasificador de comandos de 12 etiquetas, ya que, según la model card, la grabación del conjunto de datos y la superación del umbral de precisión aún no se han producido.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en microcontroladores, no en GPU.
- Memoria del dispositivo: arena de 44,9 KB y pesos de 176,9 KB (v2 Flagship int8); variantes Slim y Pico con presupuestos menores.
- Hardware objetivo: ESP32-P4 (verificado); el autor indica que la placa objetivo final aún no está decidida. El proyecto original usaba un ESP32-C6 sin micrófono.
- Cabe en GPU de consumo: sí, con enorme holgura, aunque el despliegue previsto no es en GPU.
- Opciones de despliegue: TFLite (intérprete para microcontrolador), con exportación desde Keras mediante export_tflite.py. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 630,46 ms por cada 4 s de audio en ESP32-P4, equivalente a 6,34× tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | CER (turco) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DictarisASR v2 Flagship | 130.499 | 4 s de audio | 28,42 % FP32 / 31,03 % int8 (FLEURS) | MIT | Hugging Face (TFLite) |
| DictarisASR v2 Slim | No disponible | No disponible | No disponible | MIT | Hugging Face (TFLite) |
| DictarisASR Pico | No disponible | No disponible | No disponible | MIT | Hugging Face (TFLite) |
| DictarisASR v11 (BiGRU legacy) | No disponible | No disponible | 45,6 % | MIT | Hugging Face |

No se dispone en la información proporcionada de datos de modelos comparables de terceros (por ejemplo, Whisper tiny o wav2vec2 en turco) que permitan una comparación rigurosa de parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- El clasificador de comandos (objetivo real de despliegue) no está entrenado ni validado: la model card indica explícitamente que la grabación del dataset y la superación del umbral de precisión no se han producido.
- El modelo solo soporta turco; no hay capacidades multilingües.
- El CER de la ruta CTC es elevado (entre 28 % y 37 % según conjunto y cuantización), lo que limita su uso como transcriptor general.
- La cuantización full-int8 degrada la precisión de forma medible (por ejemplo, de 28,42 % a 31,03 % en FLEURS).
- El vocabulario cerrado de 12 etiquetas implica que cualquier entrada fuera de ese conjunto se clasifica como unknown o silence; no hay generalización a comandos nuevos sin reentrenamiento.
- El orden de las etiquetas está fijado por el índice de salida del modelo: alterarlo tras el despliegue invalida el modelo entrenado.
- Parte de los datos de entrenamiento son grabaciones de voz personales y no se publican; la reproducibilidad completa depende de datos privados.
- La placa objetivo final no está decidida, por lo que las cifras de latencia y memoria corresponden a la verificación en ESP32-P4 y pueden variar en otro hardware.
- Riesgo de alucinación y sesgos: no documentados por el autor en la información disponible.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones de los datasets de origen (Common Voice y FLEURS) para usos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inviolus/DictarisASR
- Repositorio del dispositivo makeshift-flipper: https://github.com/ErdemWilkinson/makeshift-flipper
- Mozilla Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Google FLEURS: https://huggingface.co/datasets/google/fleurs
