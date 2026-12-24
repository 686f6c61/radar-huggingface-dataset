# mobilint/whisper-medium-aries-rb

## Resumen

`mobilint/whisper-medium-aries-rb` es una compilación cuantizada del modelo Whisper medium de OpenAI para la NPU aries-rb de Mobilint. El repositorio no contiene un modelo entrenado desde cero, sino los artefactos resultantes de compilar el checkpoint `openai/whisper-medium` (commit `abdf7c39`) para el acelerador aries-rb, junto con el runtime de Mobilint (`transformers-mblt`) necesario para cargarlo. El modelo resuelve la tarea de reconocimiento automático de voz (ASR) y decodificación de audio, manteniendo la licencia Apache 2.0 del modelo upstream.

Según los metadatos del Hub, el checkpoint tiene 53.568.512 parámetros en los pesos completos y el repositorio ocupa 4,5 GB, incluyendo los ficheros compilados `encoder.mxq` y `decoder.mxq` (de 318 MB y 493 MB respectivamente) junto con un `model.safetensors` de 214 MB. La variant compilada se identifica como `m3-hqsym-bcoff-head-floor` y las operaciones se ejecutan en 8 bits con activaciones de 8 u 16 bits según la proyección, en un modo de inferencia con longitud máxima de secuencia y caché de 512 tokens. La evaluación publicada muestra una retención del 98,62% en el error macro de FLEURS y un WER del 4,63% en inglés americano, métricas que lo sitúan muy cerca del modelo en punto flotante. Es relevante ahora porque permite desplegar Whisper medium en hardware hardware específico de Mobilint sin perder la atribución ni la licencia originales, aunque la utilidad práctica queda estrechamente ligada a dicho acelerador.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) compilado para NPU aries-rb |
| Parámetros totales | 53.568.512 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens en decoder (maxSequenceLength / maxCacheLength) |
| Tipos de cuantización | 8 bits en pesos; activaciones de 8 y 16 bits según proyección |
| Idiomas soportados | no disponible (el modelo downstream hereda la cobertura multilingüe del Whisper upstream, pero no se detalla en la información disponible) |
| Licencia | apache-2.0 |
| Formato de pesos | `model.safetensors`, `encoder.mxq`, `decoder.mxq` (artefactos propietarios para el runtime de Mobilint) |
| Target device | aries-rb |
| Batch size de runtime | 1 |
| Modelo base | `openai/whisper-medium` |
| Librería | transformers / transformers-mblt 0.1.0 |
| Tamaño del repositorio | 4,5 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper medium, un transformer encoder-decoder con espectrograma log-mel como entrada y decodificación autoregresiva de tokens de texto. En este repositorio, el encoder y el decoder han sido compilados por separado para el NPU aries-rb: `encoder.mxq` se ejecuta en el core `["0:0:0"]` y `decoder.mxq` en el core `["0:1:0"]`, ambos en modo `single` y con esquema de inferencia `all`. Las matrices de proyección (query, key, value, output, head, router, ffn.up, ffn.gate y ffn.down) se cuantizan mayoritariamente a 8 bits, con activaciones de 8 bits en atención y de 16 bits en las salidas y en las capas FFN. No hay overrides de bit-width por capa.

No se ha entrenado un modelo nuevo: la model card indica que se compila el checkpoint `openai/whisper-medium@abdf7c39` con el dataset de calibración `mobilint/whisper-medium_CalibrationDataset` (commit `04a84461`) y la variant `m3-hqsym-bcoff-head-floor`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset original, el uso de RLHF/DPO ni innovaciones técnicas propias más allá de la cuantización y compilación para NPU. El único dato adicional de entrenamiento/calibración es el dataset de calibración enlazado por el autor.

## Capacidades

- Reconocimiento automático de voz (ASR) en formato seq2seq con Whisper medium como base.
- Decodificación de audio a texto con ventana de contexto de 512 tokens en el decoder.
- Procesamiento de audio con preprocesador y normalizer incluidos en el repositorio (`preprocessor_config.json`, `normalizer.json`).
- Compatible con el pipeline `automatic-speech-recognition` de `transformers`.
- Ejecución en el NPU aries-rb de Mobilint mediante el paquete `transformers-mblt` y `trust_remote_code=True`.
- No se documenta en la información disponible soporte específico de tool calling, agentes, visión, audio generativo, thinking mode ni capacidades multilingües explícitas (más allá de las heredadas del upstream, no verificables aquí).

## Casos de uso

- Transcripción de audio en el dispositivo: el modelo ejecuta encoder y decoder en el NPU aries-rb con batch size 1, lo que encaja en dispositivos edge que necesitan transcribir voz localmente sin depender de la nube.
- Dictado y toma de notas en tiempo real: la ventana de 512 tokens del decoder permite transcribir segmentos de audio de Whisper medium con baja latencia, adecuado para aplicaciones de escritorio o embebido en dispositivos con aries-rb.
- Subtitulado y post-producción de audio: el modelo puede generar transcripciones de clips de audio, aprovechando la cuantización a 8 bits para reducir el consumo energético en el NPU respecto a una ejecución en GPU.
- Evaluación de pipelines ASR en entornos de hardware específico: sirve para validar el runtime `transformers-mblt` y la fidelidad de la cuantización frente al modelo float, con métricas publicadas (98,62% de retención en FLEURS macro error rate).
- Integración en asistentes de voz embebidos que requieren combinar ASR con modelos de lenguaje posteriores, donde la salida de Whisper medium se pasa como texto a un pipeline de NLU.
- Procesamiento por lotes en despliegue edge-industrial: transcripción de audios de campo, entrevistas o registros de llamadas con un objetivo de throughput estable y sin necesidad de GPU, usando el NPU aries-rb como acelerador dedicado.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto de evaluación | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| fleurs | fleurs/fleurs-whisper-macro@1 | fleurs/test/first20-per-config-339 | 339 | Macro Error Rate | 0.1570 | 0.1548 | 98.62% |
| fleurs | fleurs/fleurs-whisper-macro@1 | fleurs/test/en_us-all-647 | 647 | WER | 0.0463 | 0.0476 | 102.82% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y otros) en la información disponible. Las dos métricas anteriores comparan el modelo compilado para NPU frente al modelo en punto flotante sobre los mismos conjuntos de evaluación.

## Requisitos de hardware

- Acelerador requerido: NPU Mobilint aries-rb. El runtime está pensado para `aries-rb` y el batch size de inferencia es 1; no se documenta ejecución directa en GPU sin adaptación.
- El repositorio ocupa 4,5 GB, con `decoder.mxq` de 493 MB y `encoder.mxq` de 318 MB. No se publica una estimación de VRAM/RAM por cuantización en la información disponible.
- No cabe en GPU consumer de forma nativa: `encoder.mxq` y `decoder.mxq` son artefactos específicos del NPU, y el flujo documentado requiere `transformers-mblt==0.1.0` y `trust_remote_code=True`.
- Opciones de despliegue documentadas: `transformers` con `AutoModelForSpeechSeq2Seq` y `AutoProcessor` desde el repositorio, cargando `mobilint/whisper-medium-aries-rb`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada. El único rendimiento cuantitativo publicado es la retención de precisión frente al modelo float.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto decoder | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `mobilint/whisper-medium-aries-rb` | 53.568.512 | 512 tokens | Apache 2.0 | Hub, runtime transformers-mblt | Compilado para NPU aries-rb; batch size 1 |
| `openai/whisper-medium` | ~769M (modelo upstream, no confirmado en la información) | ~448 tokens (no confirmado) | Apache 2.0 | Hub, transformers estándar | Modelo de referencia en punto flotante; no requiere hardware NPU |
| `mobilint/whisper-medium-aries-rb` (variant `m3-hqsym-bcoff-head-floor`) | 53.568.512 (metadato) | 512 | Apache 2.0 | Hub | Variante evaluada; retención 98,62% en FLEURS macro error rate |

No se dispone en la información proporcionada de otros modelos cuantizados para aries-rb ni de alternativas de Mobilint, por lo que la comparativa con modelos de la misma categoría (ASR medium en NPU) es "no disponible".

## Limitaciones y advertencias

- Es un modelo dependiente de hardware específico: los pesos `encoder.mxq` y `decoder.mxq` solo son utilizables en la NPU aries-rb con `transformers-mblt`; fuera de ese entorno no hay una ruta de ejecución documentada.
- El batch size es 1 en runtime, lo que limita el throughput para cargas que requieran procesar muchos audios en paralelo en una sola llamada.
- La longitud máxima de secuencia y de caché del decoder es 512 tokens, lo que restringe audios o transcripciones largas sin segmentación adicional.
- No se documentan idiomas soportados de forma explícita; aunque Whisper medium upstream es multilingüe, este repositorio no detalla qué idiomas se validaron tras la cuantización.
- Los datos de evaluación se limitan a FLEURS: 339 muestras multilingües y 647 muestras en inglés americano. No hay cobertura publicada en otros conjuntos, dominios (ruido, acentos, habla espontánea) ni idiomas adicionales.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible; la cuantización a 8 bits puede ampliar errores en segmentos de audio difíciles respecto al modelo float.
- Licencia: Apache 2.0 heredada del upstream; el repositorio no concede derechos adicionales y exige mantener la atribución a `openai/whisper-medium`.
- Requiere `trust_remote_code=True` para cargar el modelo, con la implicación de ejecutar código del autor en el entorno de inferencia.
- No se documentan garantías de precisión en dominios médicos, legales o de seguridad; no debe usarse en aplicaciones críticas sin validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/whisper-medium-aries-rb
- Modelo base: https://huggingface.co/openai/whisper-medium
- Commit del checkpoint base: https://huggingface.co/openai/whisper-medium/commit/abdf7c39ab9d0397620ccaea8974cc764cd0953e
- Dataset de calibración: https://huggingface.co/datasets/mobilint/whisper-medium_CalibrationDataset/tree/04a84461e025a258903b0d21f50b29045c764799
- Conjunto de evaluación FLEURS multilingüe (339 muestras): https://huggingface.co/datasets/mobilint/fleurs-test-first20-per-config-339_EvaluationDataset/tree/f7031db705290814ac1af9bb53d505bd0c0813de
- Conjunto de evaluación FLEURS en inglés americano (647 muestras): https://huggingface.co/datasets/mobilint/fleurs-test-en_us-all-647_EvaluationDataset/tree/bda7a15d997515ab549eab5a153a036f3e944a50
- Runtime Python: `transformers-mblt==0.1.0` en PyPI (no se proporciona URL específica en la información disponible)
