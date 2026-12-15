# gpuprog/trafit-voxlock-fast

## Resumen

Trafit VoxLock Fast es una variante optimizada en ONNX del modelo VoxLock de arbazsiddiqui, orientada a la mejora de voz (speech enhancement) y a la extraccion de hablante objetivo (target-speaker extraction). Lo publica el usuario gpuprog como reemplazo directo de `voxlock_chunk_int8.onnx` dentro del ecosistema sherpa-onnx, manteniendo los mismos pesos, entradas, salidas y metadatos que el modelo original.

El cambio principal es una reorganizacion del grafo computacional: se eliminan transposiciones redundantes en los 6 bloques BSRNN (de 74 transposiciones a 34), lo que reduce el coste de inferencia en CPU. La cuantizacion es int8 dinamica aplicada a las capas LSTM mediante `onnxruntime.quantization.quantize_dynamic`.

Su relevancia radica en que ofrece una mejora medible de rendimiento (hasta un 38 % mas rapido con 4 hilos en CPU x86 con VNNI) sin cambiar la matematica del modelo ni requerir modificaciones en sherpa-onnx, lo que lo hace util para despliegues en produccion con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BSRNN (Band-Split Recurrent Neural Network) con bloques LSTM; exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por chunks de 30 s segun las mediciones) |
| Tipos de cuantizacion | int8 dinamica en pesos LSTM (QInt8, `onnxruntime.quantization.quantize_dynamic`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (repo de 0.1 GB) |

## Arquitectura y entrenamiento

El modelo se basa en VoxLock (arbazsiddiqui/voxlock), una arquitectura BSRNN compuesta por 6 bloques que combinan una LSTM temporal y una LSTM de bandas de frecuencia, con normalizaciones y proyecciones sobre el eje de caracteristicas de 128 dimensiones. El tensor interno se mantiene con forma (frames, bands, 128) para evitar transposiciones costosas; la LSTM temporal lo consume tal cual y la LSTM de bandas solo intercambia los dos primeros ejes.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens o proceso de ajuste del modelo base en la informacion proporcionada. La variante publicada no reentrena pesos: reutiliza el checkpoint original de VoxLock y solo reescribe el grafo de exportacion ONNX mediante una subclase del modulo `Chunk` del `export_onnx.py` del autor. La cuantizacion int8 dinamica se aplica exclusivamente a las capas LSTM, igual que en el archivo int8 original.

## Capacidades

- Mejora de voz (speech enhancement): reduccion de ruido y artefactos en senales de audio.
- Extraccion de hablante objetivo (target-speaker extraction): aislamiento de una voz concreta a partir de una grabacion con multiples hablantes.
- Compatibilidad con sherpa-onnx: se carga como reemplazo directo de `voxlock_chunk_int8.onnx` junto con `voxlock_enroll.onnx` de la release sherpa-onnx-models-v2.
- Procesamiento por chunks de audio (mediciones realizadas sobre 30 s de habla).
- Inferencia en CPU x86 con soporte VNNI mediante ONNX Runtime.
- No se documentan capacidades de generacion de texto, codigo, vision ni tool calling; el modelo es exclusivamente de audio.

## Casos de uso

- **Llamadas y videoconferencias con ruido de fondo**: el modelo puede aplicarse en tiempo real sobre el flujo de audio para suprimir ruido ambiental antes de enviar la senal al codificador de voz, aprovechando su bajo coste en CPU (0.08 s por segundo de audio con 4 hilos).
- **Extraccion de voz de un participante concreto**: en grabaciones de reuniones multiparticipante, se combina con `voxlock_enroll.onnx` para enrolar al hablante objetivo y aislar su voz del resto.
- **Preprocesado para ASR**: como etapa previa a un sistema de reconocimiento automatico del habla, la mejora de voz reduce la tasa de error en entornos ruidosos sin anadir latencia significativa.
- **Transcripcion de entrevistas y podcasts**: separar la voz del entrevistador o del entrevistado en grabaciones con solapamiento usando la extraccion de hablante objetivo.
- **Despliegue en dispositivos sin GPU**: al ejecutarse en ONNX Runtime sobre CPU, es adecuado para servidores modestos, Raspberry Pi o entornos embebidos donde no hay acelerador disponible.
- **Pipelines de sherpa-onnx en produccion**: al ser un reemplazo directo del archivo original, se puede sustituir sin cambios de codigo para reducir el consumo de CPU en un 30-38 % segun el numero de hilos.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en CPU x86 con VNNI, ONNX Runtime, 30 s de habla, tiempo por segundo de audio:

| Grafo | 1 hilo | 2 hilos | 4 hilos |
|---|---|---|---|
| `voxlock_chunk_int8.onnx` original | 0.267 | 0.17 | 0.12-0.13 |
| Este archivo | 0.258 | 0.14 | 0.08 |

Diferencia de salida respecto al modelo fp32: -28.8 dB (el int8 original: -28.6 dB); respecto al archivo int8 original: -44 dB. No se han publicado resultados de benchmarks de calidad (PESQ, SI-SDR, WER) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en despliegue CPU; el repo ocupa 0.1 GB en disco.
- GPU recomendadas: no disponible; el modelo esta pensado para CPU x86 con VNNI.
- Cabe en cualquier equipo con CPU moderna; no requiere GPU de consumo.
- Opciones de despliegue: ONNX Runtime y sherpa-onnx (integracion nativa con `voxlock_enroll.onnx`).
- Latencia y throughput: 0.258 s por segundo de audio con 1 hilo, 0.14 s con 2 hilos y 0.08 s con 4 hilos en CPU x86 con VNNI, lo que permite procesamiento en tiempo real (factor de tiempo real inferior a 1) incluso con un solo hilo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trafit VoxLock Fast (este) | no disponible | chunks de audio | 0.08 s/s audio (4 hilos) | Apache-2.0 | ONNX en Hugging Face |
| VoxLock `voxlock_chunk_int8.onnx` original | no disponible | chunks de audio | 0.12-0.13 s/s audio (4 hilos) | Apache-2.0 | Release sherpa-onnx-models-v2 |
| VoxLock fp32 | no disponible | chunks de audio | no disponible | Apache-2.0 | Hugging Face (arbazsiddiqui/voxlock) |

La unica diferencia medible entre este modelo y el int8 original es el rendimiento en CPU (hasta un 38 % mas rapido con 4 hilos) y una diferencia de salida de -44 dB respecto al original int8, practicamente indistinguible. No se dispone de comparativas con otros modelos de mejora de voz o extraccion de hablante objetivo en la informacion proporcionada.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos del modelo ni sobre su comportamiento con acentos, idiomas o tipos de ruido concretos.
- El modelo no genera texto ni tiene modo de razonamiento; cualquier expectativa de ese tipo es erronea.
- La cuantizacion int8 dinamica introduce una pequena degradacion respecto al fp32 (-28.8 dB de diferencia de salida), aceptable en la mayoria de aplicaciones pero a considerar en usos de alta fidelidad.
- Requiere emparejarse con `voxlock_enroll.onnx` de la misma release para la extraccion de hablante objetivo; no es autonomo para esa tarea.
- No se documentan restricciones adicionales de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias.
- El autor del repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/gpuprog/trafit-voxlock-fast
- Modelo base: https://huggingface.co/arbazsiddiqui/voxlock
- Release sherpa-onnx-models-v2: https://github.com/arbazsiddiqui/voxlock/releases/tag/sherpa-onnx-models-v2
