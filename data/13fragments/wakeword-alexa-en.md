# 13fragments/wakeword-alexa-en

## Resumen

El modelo `wakeword-alexa-en` (identificador `alexa_v1`) es un detector de palabra de activación (wake word) para el término en inglés "Alexa", desarrollado por el usuario 13fragments y publicado en Hugging Face bajo licencia Apache 2.0. Su propósito es ofrecer una alternativa con licencia permisiva al modelo `alexa` que se distribuye por defecto con openWakeWord, el cual está licenciado bajo CC BY-NC-SA 4.0 y por tanto restringe el uso comercial. Está pensado para integrarse en Home Assistant a través del complemento openWakeWord y del servidor Wyoming, así como en scripts Python que usen la librería openWakeWord.

El modelo no es un transformer generativo, sino un clasificador de audio binario que opera sobre tramas de 1.280 muestras de audio mono a 16 kHz. Se distribuye en formato TFLite y ONNX y se apoya en los modelos de características de openWakeWord v0.5.1 (`melspectrogram.onnx` y `embedding_model.onnx`), que deben descargarse por separado. El repositorio ocupa 0,0 GB y acumula 49 descargas en el momento de la consulta.

Su relevancia actual radica en la licencia: permite desplegar un detector de "Alexa" en productos o servicios comerciales sin las restricciones no comerciales del modelo original de openWakeWord, y además incluye una evaluación reproducible frente a microWakeWord v2, otra alternativa Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de audio sobre embeddings de voz (pipeline openWakeWord: melspectrograma + embedding + cabeza clasificadora) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa tramas de 1.280 muestras (16 kHz, 16 bits, mono) |
| Tipos de cuantizacion | no disponible (se distribuyen TFLite y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (`alexa_v1.tflite`) y ONNX (`alexa_v1.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura en cascada de openWakeWord: un extractor de melspectrogramas (`melspectrogram.onnx`, basado en fórmulas fijas), un modelo de embeddings de voz (`embedding_model.onnx`, cuyas 20 capas equivalen al speech embedding de Google, Apache 2.0, entrenado sobre unos 200 millones de clips de YouTube de dos segundos, arXiv:2002.01322) y una cabeza clasificadora específica para la palabra "Alexa". El autor documenta en `provenance.json` la fuente, revisión y checksum de cada componente de entrada.

El entrenamiento se realizó con datos sintéticos y negativos reales. Como positivos se usaron 20.000 clips sintéticos de "Alexa" y 10.000 clips de palabras similares generados con la voz Piper `en_US-libritts-high` (MIT, entrenada sobre LibriTTS CC BY 4.0). Como negativos se emplearon LibriSpeech `train-clean-100` (CC BY 4.0) y clips de ruido de FSD50K (CC0 1.0 y CC BY 3.0). El umbral calibrado de detección es 0,487, próximo al valor por defecto de 0,5. No se documenta el uso de RLHF ni de DPO, algo esperable en un clasificador de este tipo.

## Capacidades

- Detección de la palabra de activación "Alexa" en audio en inglés a 16 kHz.
- Clasificación binaria por trama con puntuación de confianza continua (umbral recomendado 0,487).
- Integración nativa con Home Assistant mediante el complemento openWakeWord (copia del archivo en `/share/openwakeword`).
- Integración con el servidor Wyoming (`wyoming-openwakeword` 2.1.0 y 2.1.1; en la versión 1.x aparece listado como `alexa_v1`).
- Uso programático en Python con la librería `openwakeword` 0.6.0 y el framework de inferencia ONNX.
- Ejecución en CPU, sin necesidad de GPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la clasificación de audio.

## Casos de uso

- Asistentes de voz domésticos con Home Assistant: el modelo se copia en `/share/openwakeword` y se selecciona como wake word "alexa" en el pipeline de Assist, sustituyendo al modelo no comercial por uno con licencia Apache 2.0.
- Productos comerciales con activación por voz: al ser Apache 2.0, puede embeberse en dispositivos o servicios de pago sin las restricciones CC BY-NC-SA del modelo original de openWakeWord.
- Servidor Wyoming autoalojado: se despliega con `wyoming-openwakeword` y se selecciona la entrada `alexa_v1` en versiones 1.x, sirviendo a clientes que envían audio al servidor.
- Prototipado en Python: scripts que capturan audio del micrófono y llaman a `model.predict(frame)` sobre tramas de 1.280 muestras para disparar acciones cuando la puntuación supera 0,487.
- Evaluación comparativa de detectores: sirve como referencia Apache 2.0 frente a microWakeWord v2 en pruebas de falsos rechazos y falsos positivos por hora.
- Investigación en keyword spotting: el repositorio incluye `eval/RESULTS.md` con todas las puntuaciones y los clips fallados, útil para reproducir y auditar el comportamiento del modelo.

## Benchmarks y rendimiento

Resultados sobre los datos de evaluación indicados por el autor (umbral fijado en audio de desarrollo para un máximo de 0,5 falsos positivos por hora):

| Modelo | Semillas de entrenamiento | Falsos rechazos | Falsos positivos por hora |
|---|---|---|---|
| Este modelo (semilla 0) | 1 | 0,91 % | 0,523 |
| Media de las semillas entrenadas | 4 | 1,69 % | 0,377 |
| microWakeWord v2 `alexa` (Apache 2.0) | modelo publicado | 1,22 % | 0,571 |

El autor advierte que las 4 semillas abarcan de 0,91 % a 2,2 % de falsos rechazos, por lo que estos resultados no demuestran superioridad frente a microWakeWord. La puerta de publicación permitía que la media de semillas quedase hasta 2,0 puntos por detrás de microWakeWord; quedó 0,47 puntos por detrás (intervalo del 95 %: -1,08 a 1,99). La semilla 0 se eligió solo con datos de desarrollo. A 0,1 falsos positivos por hora, microWakeWord falla menos clips: 3,8 % frente a 4,79 %.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no aplica; el autor solo documenta pruebas en CPU.
- Cabe en cualquier equipo capaz de ejecutar Home Assistant o Python, incluidos dispositivos de bajo consumo.
- Despliegue: complemento openWakeWord de Home Assistant, servidor `wyoming-openwakeword` 2.1.0/2.1.1 y librería Python `openwakeword` 0.6.0 con framework ONNX.
- Los dispositivos ESPHome como Voice PE no pueden cargar el modelo; la inferencia ocurre en el servidor de Home Assistant.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Licencia | Formato | Falsos rechazos | Falsos positivos/hora | Disponibilidad |
|---|---|---|---|---|---|
| `alexa_v1` (este modelo) | Apache 2.0 | TFLite, ONNX | 0,91 % (semilla 0) / 1,69 % (media) | 0,523 / 0,377 | Hugging Face |
| microWakeWord v2 `alexa` | Apache 2.0 | no disponible | 1,22 % | 0,571 | publicado por microWakeWord |
| `alexa` de openWakeWord | CC BY-NC-SA 4.0 | TFLite, ONNX | no disponible | no disponible | incluido en openWakeWord |

El modelo original de openWakeWord no permite uso comercial, lo que constituye la diferencia principal frente a este y frente a microWakeWord v2. No se dispone de datos de benchmarks del modelo original de openWakeWord en la información proporcionada.

## Limitaciones y advertencias

- Solo detecta "Alexa" en inglés; no soporta otros idiomas ni otras palabras de activación.
- Todos los clips positivos de entrenamiento son voz sintética de un único modelo de voz, lo que puede limitar la generalización a hablantes reales.
- No se documenta el consentimiento de los hablantes de los datos de prueba.
- A 0,1 falsos positivos por hora, microWakeWord falla menos clips (3,8 % frente a 4,79 %).
- Solo se ha probado en CPU, con `wyoming-openwakeword` 2.1.0 y `openwakeword` 0.6.0.
- En Home Assistant, el complemento elimina el sufijo `_v1`, por lo que el archivo sustituye al modelo `alexa` propio y la lista puede mostrar "alexa" dos veces, ambas apuntando a este archivo.
- Los dispositivos ESPHome como Voice PE no pueden cargar el modelo.
- "Alexa" y las marcas relacionadas son propiedad de Amazon; el modelo no está afiliado ni respaldado por Amazon.
- Licencia Apache 2.0: permite uso comercial, pero requiere conservar `LICENSE`, `NOTICE`, `ATTRIBUTION_FSD50K.tsv` y `SHA256SUMS`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/13fragments/wakeword-alexa-en
- Archivo TFLite: https://huggingface.co/13fragments/wakeword-alexa-en/resolve/v1.0.2/alexa_v1.tflite
- Release de openWakeWord v0.5.1: https://github.com/dscripka/openWakeWord/releases/tag/v0.5.1
- Paper del speech embedding de Google: arXiv:2002.01322
- Modelo de speech embedding de Google: https://www.kaggle.com/models/google/speech-embedding
- Resultados de evaluación: `eval/RESULTS.md` en el repositorio del modelo
