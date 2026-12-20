# kartikangiras/cue-turn

## Resumen

Cue-turn es un modelo de detección de fin de turno (end-of-turn detection) para agentes de voz, desarrollado por kartikangiras y publicado en Hugging Face bajo el identificador `kartikangiras/cue-turn`. Su tarea es decidir, a partir de los últimos 8 segundos de audio a 16 kHz, si el hablante ha terminado su turno o está simplemente haciendo una pausa. Resuelve un problema clásico en sistemas de voz conversacionales: responder demasiado pronto interrumpe al usuario, mientras que esperar demasiado hace que la conversación se arrastre.

El modelo es un estudiante destilado de Smart Turn v3.2 de Pipecat (un encoder Whisper-Tiny de 8,7 MB) y se distribuye en tres tamaños: 64 KB, 256 KB y 1 MB de pesos en int8. La implementación está pensada para entornos con recursos muy limitados: C99 sin `malloc`, WebAssembly (módulo de 11 KB) y NumPy puro. Con 62.792 bytes de pesos, la variante de 64 KB alcanza un 79,85 % de precisión sobre los 31.527 clips del conjunto de test de Pipecat, frente al 92,58 % del profesor y el 49,79 % de una regla trivial que responde en cada pausa.

Su relevancia actual radica en que demuestra que una fracción muy pequeña de un modelo de detección de turno puede cubrir el 70 % de la distancia entre una regla trivial y el estado del arte, con 138 veces menos bytes y 13 veces menos latencia (3,7 ms frente a 48,4 ms en un hilo de CPU). No obstante, el propio autor advierte de que no es un reemplazo directo de Smart Turn.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional destilada de Smart Turn v3.2 (encoder Whisper-Tiny); pesos int8 con escala y sesgo float32 por canal de salida (batch-norm plegado) |
| Parametros totales | 62.792 bytes (cue-64kb), 254.335 bytes (cue-256kb), 993.985 bytes (cue-1mb) en pesos int8 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Últimos 8 segundos de audio a 16 kHz (128.000 muestras, con relleno de ceros al inicio) |
| Tipos de cuantizacion | int8 con escala y sesgo float32 por canal de salida |
| Idiomas soportados | No disponible (el conjunto de test cubre 23 idiomas, pero no se detalla el rendimiento por idioma) |
| Licencia | BSD-2-Clause |
| Formato de pesos | Blob binario CUE1 (cabecera de 36 bytes + registros de convolución + pesos int8), troceado en partes de hasta 45.000 bytes con `manifest.json` y SHA-256; también en `.npz` para NumPy y como arrays C en `c_export/cue_model.h` |

## Arquitectura y entrenamiento

Cue-turn es un modelo de clasificación de audio destilado del modelo Smart Turn v3.2 de Pipecat, que a su vez es un encoder Whisper-Tiny de 8,7 MB. El estudiante procesa una ventana de los últimos 8 segundos de audio mono a 16 kHz y produce una probabilidad de que el turno haya terminado. Los pesos se almacenan en int8 con una escala y un sesgo float32 por canal de salida (con la normalización por lotes plegada), y el blob CUE1 incluye la normalización de entrada y la cabeza lineal. El mismo blob alimenta las tres implementaciones: NumPy, WebAssembly y C.

El entrenamiento se realizó mediante destilación usando 10 de los 83 fragmentos (shards) del conjunto de datos abierto de Smart Turn (`pipecat-ai/smart-turn-data-v3.2-train`), con evaluación sobre `pipecat-ai/smart-turn-data-v3.2-test` (31.527 clips en 23 idiomas). Se entrenaron varias semillas y se publica la que obtuvo mejor precisión en held-out: `cue-64kb-seed1`, `cue-256kb-seed1` y `cue-1mb-seed0`. El autor menciona además un bucle de aprendizaje orientado a reducir las interrupciones prematuras mediante una espera extra por persona, aunque no se detallan los resultados completos de ese mecanismo en la información disponible.

## Capacidades

- Clasificación binaria de fin de turno a partir de audio: devuelve una probabilidad `p` donde `p > 0.5` (umbral de Pipecat) indica que el hablante ha terminado.
- Procesamiento de los últimos 8 segundos de audio a 16 kHz, con relleno de ceros al inicio si la ventana es más corta.
- Inferencia en tres entornos: NumPy puro (un solo archivo `cue_infer.py`), WebAssembly (módulo `cue.wasm` de 11 KB) y C99 sin `malloc`.
- Integración con Pipecat: pensado para invocarse cuando el detector de actividad de voz (VAD) reporta una pausa (Pipecat usa 200 ms de silencio).
- Verificación de integridad de pesos mediante SHA-256 por parte y por blob completo.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un clasificador de audio.

## Casos de uso

- Agentes de voz en tiempo real: el modelo se invoca tras cada pausa detectada por el VAD para decidir si el asistente debe responder o seguir escuchando. Su latencia de 3,7 ms en un hilo de CPU permite tomar la decisión sin añadir retardo perceptible a la conversación.
- Despliegue en microcontroladores y dispositivos embebidos: los 62.792 bytes de pesos int8 y la implementación en C99 sin `malloc` permiten ejecutar la detección de turno en hardware con memoria muy limitada, donde Smart Turn (8,7 MB) no cabría.
- Aplicaciones web en el navegador: el módulo WebAssembly de 11 KB y el cargador `js/cue-engine.js` permiten ejecutar la detección de turno en el cliente, sin enviar audio a un servidor, lo que reduce latencia y costes de infraestructura.
- Pipelines de voz con presupuesto de cómputo ajustado: cuando el coste por decisión de Smart Turn (48,4 ms) es prohibitivo en un servidor con muchas sesiones concurrentes, cue-turn reduce el coste 13 veces a cambio de una pérdida de precisión conocida (11,2 a 12,7 puntos).
- Prototipado rápido de agentes conversacionales: con `pip install numpy` y un único archivo Python se puede integrar la detección de turno en un prototipo sin dependencias pesadas ni GPU.
- Evaluación comparativa de estrategias de turn-taking: el modelo sirve como línea base ligera para medir el impacto de distintas políticas de espera (por ejemplo, la espera extra por persona que menciona el autor) frente a Smart Turn o a una regla trivial.
- Filtrado previo en sistemas de transcripción: antes de lanzar un modelo ASR más costoso, cue-turn puede descartar pausas que no corresponden a fin de turno y evitar transcripciones fragmentadas.

## Benchmarks y rendimiento

Resultados sobre los 31.527 clips del conjunto de test de Pipecat (`smart-turn-data-v3.2-test`, 23 idiomas), con umbral P > 0,5. Los intervalos son intervalos de confianza bootstrap al 95 %; la latencia es una decisión (incluidas características) en un hilo de Intel Xeon a 2,1 GHz.

| Modelo | Pesos | Precisión global (IC 95 %) | Cambio vs Smart Turn (IC 95 %) | Voz humana | Voz sintética | Dice "fin" demasiado pronto | Omite un fin | Una decisión |
|---|---|---|---|---|---|---|---|---|
| Smart Turn v3.2 (profesor) | 8.679.182 B (ONNX) | 92,58 % [92,29; 92,86] | — | 94,01 % | 92,25 % | 4,83 % | 2,59 % | 48,4 ms |
| cue-1mb | 993.985 B | 81,40 % [81,01; 81,76] | -11,18 [-11,56; -10,81] | 79,01 % | 81,95 % | 9,77 % | 8,83 % | 6,9 ms |
| cue-256kb | 254.335 B | 80,55 % [80,16; 80,94] | -12,04 [-12,44; -11,63] | 76,93 % | 81,37 % | 11,26 % | 8,20 % | 4,2 ms |
| cue-64kb | 62.792 B | 79,85 % [79,45; 80,24] | -12,73 [-13,14; -12,34] | 76,58 % | 80,60 % | 12,88 % | 7,27 % | 3,7 ms |
| Responder en cada pausa | 0 | 49,79 % [49,24; 50,33] | -42,79 [-43,39; -42,16] | 49,38 % | 49,89 % | 50,21 % | 0,00 % | — |

El autor también reporta un experimento de reducción del conjunto de entrenamiento para el estudiante de 64 KB (semilla 0), con una fila visible al 25 % del muestreo (7 clips) y el resto de la tabla truncado en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos en todos los tamaños; el consumo real de memoria depende del runtime (NumPy, WebAssembly o C) y del búfer de audio de 128.000 muestras float32 (aproximadamente 512 KB).
- GPU recomendadas: no requiere GPU. El modelo está diseñado para ejecutarse en CPU y en microcontroladores.
- Cabe en cualquier GPU consumer y en hardware embebido; no necesita aceleración por GPU.
- Opciones de despliegue: NumPy puro (`cue_infer.py`), WebAssembly (`cue.wasm` + `js/cue-engine.js`), C99 (`c_export/cue.c` y `c_export/cue.h`, compilado con `gcc -std=c99 -O2 ... -lm`), e integración con Pipecat.
- Latencia y throughput: una decisión en 3,7 ms (cue-64kb), 4,2 ms (cue-256kb) y 6,9 ms (cue-1mb) en un hilo de Intel Xeon a 2,1 GHz; en NumPy, unos 5 ms por decisión en un hilo de CPU.

## Comparativa con modelos similares

| Modelo | Pesos | Precisión (test Pipecat) | Latencia por decisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smart Turn v3.2 (Pipecat) | 8.679.182 B (ONNX) | 92,58 % | 48,4 ms | No disponible en la información proporcionada | Hugging Face (`pipecat-ai/smart-turn-v3`) |
| cue-1mb | 993.985 B | 81,40 % | 6,9 ms | BSD-2-Clause | Hugging Face (`kartikangiras/cue-turn`) |
| cue-256kb | 254.335 B | 80,55 % | 4,2 ms | BSD-2-Clause | Hugging Face (`kartikangiras/cue-turn`) |
| cue-64kb | 62.792 B | 79,85 % | 3,7 ms | BSD-2-Clause | Hugging Face (`kartikangiras/cue-turn`) |
| Responder en cada pausa (regla trivial) | 0 | 49,79 % | — | — | — |

## Limitaciones y advertencias

- No es un reemplazo directo de Smart Turn: pierde entre 11,2 y 12,7 puntos de precisión global y más en voz humana (76,58 % frente a 94,01 % en el caso de 64 KB).
- Sesgo de error hacia interrupciones prematuras: el estudiante de 64 KB dice "fin" mientras el hablante sigue a mitad de turno en el 12,88 % de los clips (frente al 4,83 % de Smart Turn), lo que provoca interrupciones. El de 1 MB reparte mejor los errores (9,77 % y 8,83 %).
- Rendimiento por idioma no disponible: aunque el conjunto de test cubre 23 idiomas, no se publican métricas desglosadas por idioma.
- Entrenado con solo 10 de los 83 fragmentos del conjunto de datos de Smart Turn, lo que puede limitar la cobertura de acentos, ruidos y condiciones de grabación.
- Requiere invocarse tras una pausa detectada por un VAD (Pipecat usa 200 ms de silencio); no está pensado para funcionar de forma continua sobre el flujo de audio.
- Ventana fija de 8 segundos: los turnos más largos se truncan a los últimos 8 segundos.
- Licencia BSD-2-Clause: permisiva para uso comercial, pero conviene revisar las obligaciones de atribución y la licencia del modelo profesor (no disponible en la información proporcionada) si se redistribuye.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kartikangiras/cue-turn
- Demo en el Space de Hugging Face: https://huggingface.co/spaces/kartikangiras/cue-turn
- Archivos del Space: https://huggingface.co/spaces/kartikangiras/cue-turn/tree/main
- Modelo profesor Smart Turn v3.2: https://huggingface.co/pipecat-ai/smart-turn-v3
- Conjunto de entrenamiento: https://huggingface.co/datasets/pipecat-ai/smart-turn-data-v3.2-train
- Conjunto de test: https://huggingface.co/datasets/pipecat-ai/smart-turn-data-v3.2-test
