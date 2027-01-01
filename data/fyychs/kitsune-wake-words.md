# fyychs/kitsune-wake-words

## Resumen

Kitsune wake word models es un conjunto de dos clasificadores de palabra de activacion ("Hey Kitsune" y "Hey Computer") desarrollados por fyychs para Kitsune, un asistente de voz para Android orientado a un agente autoalojado. Los modelos siguen el patron "dnn" de openWakeWord sobre los embeddings de voz de 96 dimensiones que genera ese framework, y se distribuyen en dos formatos: `.owwc`, propio de la aplicacion (cabecera JSON con la frase y los valores ajustados, seguida de pesos en float32), y `.onnx` para su uso directo con openWakeWord.

Son modelos muy pequenos, disenados para ejecutarse en el propio dispositivo movil y para activar el asistente solo cuando se pronuncia la frase clave, minimizando falsos positivos en conversacion cotidiana. Su relevancia actual radica en que estan entrenados exclusivamente con voces sinteticas y en que el propio flujo permite reentrenarlos con grabaciones del usuario final, algo poco habitual en este tipo de utilidades.

La model card reporta una tasa de deteccion del 70 % en 16.488 llamadas sinteticas con voces no vistas para "Hey Kitsune", y del 45 % en el mismo tipo de prueba para "Hey Computer", con muy pocos falsos disparos en horas de audio negativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador DNN estilo openWakeWord sobre embeddings de voz de 96 dimensiones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de audio por ventana, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en float32 |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `.owwc` (cabecera JSON + float32) y `.onnx` |

## Arquitectura y entrenamiento

Cada modelo es un clasificador binario pequeno que consume los embeddings de voz de 96 dimensiones producidos por openWakeWord (release v0.5.1, componentes `melspectrogram` y `embedding_model`, no incluidos en el repositorio) y decide si la ventana de audio contiene la frase de activacion. Los archivos `.owwc` anaden una cabecera JSON con la frase, el umbral y las comprobaciones auxiliares que aplica la aplicacion.

El entrenamiento emplea exclusivamente voces sinteticas: voces Piper entrenadas con datos CC0, CC BY 4.0 y dominio publico (Thorsten, Kerstin, LibriTTS, LJ Speech, Hi-Fi TTS 92, Cori, Alba) y, para "Hey Kitsune", voces alemanas clonadas con Chatterbox Multilingual (MIT) a partir de hablantes de Multilingual LibriSpeech (CC BY 4.0). Los negativos y fondos proceden de Multilingual LibriSpeech y LibriSpeech (CC BY 4.0), clips de FSD50K bajo CC0 o CC BY, pistas de Free Music Archive bajo CC BY, CC BY-SA, CC0 o dominio publico, y respuestas de impulso de sala de OpenSLR 28 (Apache 2.0). No se ha utilizado ninguna grabacion de persona real en el entrenamiento base.

## Capacidades

- Deteccion de las frases "Hey Kitsune" y "Hey Computer" con variantes alemanas e inglesas ("Hallo", "Okay", "Hi" segun el archivo).
- Umbral configurable: 0.9 por defecto, con activacion directa a partir de 0.995 en "Hey Kitsune".
- Comprobacion auxiliar de voz: entre 0.9 y 0.995 en "Hey Kitsune", el reconocimiento de voz de la aplicacion confirma la palabra.
- Ejecucion con openWakeWord mediante los archivos `.onnx`.
- Integracion con la aplicacion Kitsune mediante los archivos `.owwc` (cabecera JSON con ajustes).
- Soporte de reentrenamiento con grabaciones del usuario mediante la herramienta `wake-model` de Kitsune, para mejorar la deteccion con la voz propia.
- Operacion en audio negativo (habla, ruido, musica) con muy baja tasa de falsos disparos.

## Casos de uso

- Activacion manos libres en Android: integrar el `.owwc` en Kitsune para lanzar el asistente al decir "Hey Kitsune", aprovechando el umbral de 0.9 y la comprobacion de voz entre 0.9 y 0.995.
- Activacion por palabra "Hey Computer" en asistentes de escritorio: usar la variante `.onnx` con openWakeWord para despertar un agente autoalojado en una maquina local.
- Deteccion en entornos con ruido y musica: el modelo tiene como negativos clips de FSD50K y Free Music Archive, lo que le permite operar en salas con sonido de fondo sin dispararse con frecuencia.
- Despliegue en dispositivo con recursos limitados: al ser clasificadores pequenos sobre embeddings de 96 dimensiones, caben en telefonos y placas de bajo consumo sin GPU.
- Personalizacion por usuario: reentrenar el modelo con la herramienta `wake-model` usando grabaciones hechas en la propia aplicacion para mejorar la tasa de deteccion con la voz del usuario.
- Filtro de activacion en pipelines de reconocimiento de voz: usar el clasificador como primera etapa para no enviar audio al STT completo hasta que se detecte la frase clave.
- Evaluacion de sistemas de keyword spotting en investigacion: usar el par de modelos y sus umbrales como referencia reproducible en castellano-aleman-ingles.

## Benchmarks y rendimiento

| Metrica | Hey Kitsune (dic. 2026, tal como se distribuye) | Hey Computer (0.9, nov. 2026) |
|---|---|---|
| Deteccion en llamadas sinteticas con voces no vistas | 70 % de 16.488 llamadas | 45 % de 16.502 llamadas en la prueba dura; 782/800 en la prueba estandar |
| Deteccion en llamadas reales de dos personas no vistas | 58 % | no disponible (solo sintetico) |
| Falsos disparos en frases de sonido similar | 0,8 % | no disponible |
| Falsos disparos en audio negativo | 0 en 8,5 horas de habla alemana e inglesa, ruido y musica | 0 en los negativos de la evaluacion |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los clasificadores son muy pequenos y se ejecutan sobre embeddings de 96 dimensiones, por lo que no requieren GPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU de telefonos Android y ordenadores de escritorio.
- Cabe en GPU consumer: si, aunque no es necesario; el cuello de botella es el coste de `melspectrogram` y `embedding_model` de openWakeWord, no el clasificador.
- Opciones de despliegue: openWakeWord (v0.5.1) para los `.onnx`; aplicacion Kitsune para los `.owwc`; ONNX Runtime en entornos propios.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kitsune wake words (este) | DNN estilo openWakeWord sobre embeddings de 96D | no disponible | de, en | CC BY-SA 4.0 | `.owwc` y `.onnx` en Hugging Face |
| openWakeWord (modelos preentrenados) | DNN sobre embeddings | no disponible | en principalmente | openWakeWord README lista preentrenados bajo CC BY-NC-SA 4.0 y licencia del embedding sin resolver | Repositorio openWakeWord |
| Modelos de keyword spotting personalizados | variable | no disponible | variable | variable | variable |

La informacion disponible no incluye comparativas numericas con openWakeWord ni con otros detectores; los datos de rendimiento del modelo solo se refieren a sus propias evaluaciones.

## Limitaciones y advertencias

- Entrenamiento solo con voces sinteticas: la deteccion con voces reales es notablemente inferior (58 % en dos personas no vistas para "Hey Kitsune").
- Tasa de deteccion modesta: 70 % en sintetico y 58 % en real para "Hey Kitsune"; 45 % en la prueba dura de "Hey Computer".
- El repositorio no incluye `melspectrogram` ni `embedding_model` de openWakeWord, que son obligatorios en tiempo de ejecucion; ademas su licencia no esta resuelta aguas arriba (issues #338, #348 y #357), lo que puede afectar al uso en produccion.
- La licencia CC BY-SA 4.0 obliga a atribuir ("Kitsune wake word models (https://huggingface.co/fyychs/kitsune-wake-words)") y a conservar los archivos de atribucion del modelo; las obras derivadas deben publicarse bajo la misma licencia.
- Idiomas limitados a aleman e ingles; no hay soporte para castellano ni otras lenguas.
- Falsos disparos por similitud de sonido: 0,8 % en frases parecidas en "Hey Kitsune".
- El modelo "Hey Computer" solo ha sido evaluado con voces sinteticas.
- El tamano del repositorio (0,0 GB) no permite verificar la composicion exacta de los archivos publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fyychs/kitsune-wake-words
- Repositorio openWakeWord: https://github.com/dscripka/openWakeWord
- Issues de licencia de openWakeWord citados en la model card: #338, #348 y #357 en el repositorio de openWakeWord
- Chatterbox Multilingual (MIT): no disponible en la informacion proporcionada como enlace directo
- FSD50K: no disponible en la informacion proporcionada como enlace directo
- Free Music Archive: no disponible en la informacion proporcionada como enlace directo
- OpenSLR 28 (respuestas de impulso de sala): https://www.openslr.org/28
