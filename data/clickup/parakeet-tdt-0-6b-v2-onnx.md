# clickup/parakeet-tdt-0.6b-v2-onnx

## Resumen

`clickup/parakeet-tdt-0.6b-v2-onnx` es una réplica byte a byte del export ONNX en int8 que el proyecto [onnx-asr](https://github.com/istupakov/onnx-asr) realizó del modelo de reconocimiento automático del habla (ASR) [NVIDIA Parakeet TDT 0.6B v2](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2). No se trata de un modelo nuevo ni de un fine-tuning: el autor (ClickUp) lo publica para que las subtitulaciones en navegador de su producto Creative Studio (plugin `@time-loop/scene-studio-plugin-transcribe-parakeet`) no dependan de un repositorio de terceros. Los ficheros son idénticos a los del repositorio original `istupakov/parakeet-tdt-0.6b-v2-onnx` en el commit `0bbb45a3`.

El modelo subyacente es un NeMo Conformer con decodificación TDT (Token-and-Duration Transducer) de aproximadamente 0,6 mil millones de parámetros, especializado en transcripción de inglés con timestamps a nivel de palabra. El export ONNX incluye el encoder FastConformer y el decoder joint con red de predicción LSTM, lo que permite ejecución en CPU y en navegador mediante ONNX Runtime.

Su relevancia práctica es doble: por un lado, ofrece una vía de despliegue de ASR de calidad sin GPU ni infraestructura pesada (el encoder int8 ocupa unos 652 MB); por otro, sirve como ejemplo de empaquetado reproducible de un modelo ASR para aplicaciones web. La licencia CC-BY-4.0 de NVIDIA se mantiene, con atribución obligatoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer (FastConformer) con decodificador TDT (Token-and-Duration Transducer) y red de predicción LSTM |
| Parametros totales | ~0,6 mil millones (modelo base `nvidia/parakeet-tdt-0.6b-v2`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR por segmentos de audio; no se especifica límite en la model card) |
| Tipos de cuantizacion | int8 (único formato publicado en este repositorio) |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`encoder-model.int8.onnx`, `decoder_joint-model.int8.onnx`) + `vocab.txt` (SentencePiece) + `config.json` |

Detalle de ficheros publicados:

| Fichero | Bytes | SHA-256 |
|---|---:|---|
| `encoder-model.int8.onnx` | 652.184.014 | `3e0581fd...5286aa155` |
| `decoder_joint-model.int8.onnx` | 8.998.286 | `a449f49a...54edbf7d3` |
| `vocab.txt` | 9.384 | `ec182b70...d497d` |
| `config.json` | 97 | `666903c7...2148ac466` |

## Arquitectura y entrenamiento

La arquitectura es la del modelo original de NVIDIA: un encoder FastConformer que recibe características log-mel (`audio_signal` y `length` como entradas, `outputs` y `encoded_lengths` como salidas) y un decodificador TDT que combina una red de predicción LSTM con un joint que produce simultáneamente puntuaciones de token y de duración. Esta formulación TDT permite emitir directamente timestamps por palabra sin un post-proceso de alineamiento forzado, algo que la model card destaca explícitamente ("a time for every word").

El vocabulario es SentencePiece (`vocab.txt`, un piece y su id por línea, con `<blk>` como token blank). El export ONNX sigue el layout que consume la librería onnx-asr: encoder por un lado y decoder joint por otro, con los estados LSTM como entradas y salidas recurrentes.

No se dispone en la información proporcionada de detalles sobre el corpus de entrenamiento (número de tokens, horas de audio, composición del dataset) ni sobre si hubo RLHF, DPO u otras fases de ajuste. Tampoco se documentan innovaciones adicionales más allá de la propia decodificación TDT y el uso de FastConformer, que son características heredadas del modelo base de NVIDIA.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés, con transcripción de audio a texto.
- Emisión de timestamps a nivel de palabra gracias al decodificador TDT.
- Ejecución en CPU y en navegador mediante ONNX Runtime (formato int8, sin dependencia de CUDA).
- Integración con la librería onnx-asr para pipelines de inferencia en Python.
- Uso como modelo de subtitulado en aplicaciones web (caso de uso declarado por ClickUp Creative Studio).
- No se documentan capacidades de traducción, diarización de hablantes, detección de idioma, tool calling ni razonamiento multi-paso; es un modelo puramente ASR.

## Casos de uso

- Subtitulado en navegador: el formato ONNX int8 permite ejecutar el modelo con ONNX Runtime Web dentro de una página, generando subtítulos con timestamps por palabra sin enviar el audio a un servidor. Es el escenario para el que ClickUp publicó esta réplica.
- Transcripción por lotes en CPU: el encoder int8 de 652 MB cabe en memoria de servidores sin GPU; útil para procesar archivos de audio en pipelines de backend con coste de infraestructura bajo.
- Generación de subtítulos para vídeo bajo demanda: los timestamps por palabra permiten crear ficheros SRT/VTT con sincronización fina, adecuados para plataformas de contenido.
- Búsqueda y indexación de audio: transcribir reuniones, pódcast o grabaciones para alimentar índices de búsqueda textual, aprovechando que el modelo es determinista y ligero.
- Accesibilidad: transcripción en tiempo real o diferida de contenido audiovisual para personas con discapacidad auditiva, desplegable en entornos sin GPU.
- Prototipado y demos de ASR: al ser un export ONNX reproducible con hashes verificables, sirve para validar pipelines de voz antes de invertir en infraestructura GPU.
- Integración en herramientas de productividad: transcripción de notas de voz o reuniones dentro de suites colaborativas, como el propio caso de ClickUp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER, latencia ni throughput, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no aplica estrictamente; el modelo está pensado para CPU. El encoder int8 ocupa ~652 MB en disco y una cantidad similar en memoria al cargarse; el decoder joint añade ~9 MB.
- GPU recomendadas: no se especifican. Al ser ONNX int8, puede ejecutarse en GPU con ONNX Runtime, pero no hay datos de rendimiento publicados.
- Cabe en cualquier equipo consumer: el tamaño total del repositorio es de ~0,7 GB, por lo que es viable en portátiles y en navegador.
- Opciones de despliegue: ONNX Runtime (Python, C++, Web), librería onnx-asr; no se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo ASR).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas en la información proporcionada para establecer una comparativa rigurosa con alternativas. Como referencia estructural, el modelo base `nvidia/parakeet-tdt-0.6b-v2` es el original en formato NeMo; esta réplica es un export ONNX int8 del mismo, por lo que su calidad de transcripción debería ser equivalente salvo la pérdida por cuantización, que no está medida en la documentación disponible.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| `clickup/parakeet-tdt-0.6b-v2-onnx` | ~0,6 B | no disponible | CC-BY-4.0 | ONNX int8 |
| `nvidia/parakeet-tdt-0.6b-v2` (base) | ~0,6 B | no disponible | CC-BY-4.0 | NeMo |
| `istupakov/parakeet-tdt-0.6b-v2-onnx` (origen) | ~0,6 B | no disponible | CC-BY-4.0 | ONNX int8 |

## Limitaciones y advertencias

- Solo soporta inglés; no se ha entrenado ni validado para otros idiomas.
- Es un modelo ASR, no un modelo de lenguaje: no genera texto libre, no razona ni responde preguntas.
- Riesgo de errores de transcripción en audio con ruido, acentos fuertes, solapamiento de hablantes o vocabulario técnico; no se documentan métricas de WER que permitan acotar el riesgo.
- No realiza diarización ni identificación de hablantes.
- La cuantización int8 puede degradar ligeramente la precisión frente al modelo original en NeMo; no hay mediciones publicadas.
- Licencia CC-BY-4.0: permite uso comercial, pero exige atribución a NVIDIA (modelo) e istupakov (export ONNX). ClickUp no modificó los ficheros.
- Los ficheros son inmutables: cualquier actualización se publicará con un nuevo nombre de fichero, según indica la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una réplica de conveniencia, no un proyecto mantenido de forma independiente.
- Para producción, conviene verificar los hashes SHA-256 publicados antes de desplegar, ya que el valor del repositorio reside en su reproducibilidad byte a byte.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/clickup/parakeet-tdt-0.6b-v2-onnx
- Modelo base de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Repositorio original del export ONNX: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v2-onnx
- Proyecto onnx-asr: https://github.com/istupakov/onnx-asr
- ClickUp (producto que motiva la réplica): https://clickup.com/
