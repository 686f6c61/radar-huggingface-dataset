# DAS-DeepAudioSegmenter/whisperseg-aer

## Resumen

WhisperSeg AER es una familia de checkpoints para segmentación de vocalizaciones animales derivada de la arquitectura Whisper. La publica el colectivo DAS-DeepAudioSegmenter y se distribuye bajo licencia Apache 2.0. El modelo no transcribe habla ni genera texto libre: su tarea es delimitar en el tiempo eventos acústicos (cantos, llamadas, vocalizaciones) dentro de grabaciones de audio, un problema central en bioacústica, monitorización de fauna y análisis ecológico a gran escala.

La familia cubre un rango amplio de tamaños, desde un modelo Tiny de 17,89 millones de parámetros y 34,5 MiB hasta un Large compacto de 1.477 millones de parámetros y 2.820,9 MiB. Todos los checkpoints se empaquetan en un único fichero `.ckpt` compatible con DAS que incluye pesos y tokenizador. La compresión se consigue por tres vías: compactación de vocabulario con conversión a FP16 sin reentrenamiento, poda del decodificador sobre un encoder congelado, y adaptación de los modelos Tiny y Small multilingües de Whisper al dominio de segmentación.

El interés actual reside en que ofrece alternativas de tamaño intermedio para un mismo pipeline de segmentación, lo que permite ajustar el coste computacional al hardware disponible sin cambiar de framework. Los checkpoints Tiny y Small están entrenados en datos multiespecie y no incluyen adaptación específica al ruiseñor, por lo que su comportamiento en especies no vistas requiere validación empírica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper, adaptado a segmentación de eventos acústicos |
| Parametros totales | Desde 17,89 M (Tiny) hasta 1.477,1 M (Large compacto); variantes Base de 25,1 a 46,1 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de Whisper; no se explicita en la información) |
| Tipos de cuantizacion | Pesos en FP16 en todos los checkpoints; no se documentan otras cuantizaciones (GGUF, INT8, etc.) |
| Idiomas soportados | No disponible (modelo de audio, no de texto; Tiny y Small parten de Whisper multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ckpt` (modelo y tokenizador empaquetados, compatibles con DAS); referencias originales en `pytorch_model.bin` |

## Arquitectura y entrenamiento

La base es la arquitectura encoder-decoder de Whisper, con profundidades variables según la variante. Las versiones Base y Large compactas conservan las profundidades originales (6/6 y 32/32) y aplican dos transformaciones sin reentrenamiento: eliminación de filas de vocabulario no utilizadas, conservando los tokens numéricos y especiales necesarios para la segmentación, y conversión de pesos a FP16. Las variantes Base podadas mantienen las seis capas del encoder congeladas y entrenan decodificadores de seis, cuatro, dos o una capa sobre el split de entrenamiento del dataset `nccratliri/vad-animals`.

Los modelos Tiny y Small parten de `openai/whisper-tiny` y `openai/whisper-small`, adaptan su vocabulario y posiciones de audio a la tarea de segmentación y entrenan el decodificador con el encoder congelado sobre datos multiespecie, conservando las profundidades completas (4/4 y 12/12). La información disponible no detalla el número de tokens de entrenamiento ni la composición completa del dataset, más allá de su carácter multiespecie y de la ausencia del ruiseñor en los datos de entrenamiento. Tampoco se documenta el uso de RLHF o DPO, algo esperable en un modelo discriminativo de segmentación y no de generación abierta.

## Capacidades

- Segmentación temporal de vocalizaciones animales en audio, delimitando eventos acústicos dentro de grabaciones.
- Elección de tamaño de modelo según compromiso precisión/coste: Tiny (17,89 M), Base podado (25,1 a 46,1 M), Base compacto (46,1 M), Small (202,00 M) y Large compacto (1.477,1 M).
- Inferencia con decodificación por beams configurable (`num_beams`), número de intentos (`num_trials`), `batch_size` y `max_length`.
- Procesamiento a 16 kHz con entrada de audio en formato array NumPy.
- Ejecución en CPU o GPU mediante el parámetro `device`.
- Transferencia a especies no vistas, con rendimiento variable que el autor recomienda validar con grabaciones representativas.
- No incluye transcripción de habla, generación de texto, tool calling ni capacidades de agente.

## Casos de uso

- Monitorización de fauna con sensores acústicos: desplegar el checkpoint Tiny o Base en grabadoras de campo con recursos limitados para detectar y delimitar vocalizaciones, reduciendo el almacenamiento al conservar solo los segmentos con eventos.
- Análisis ecológico a gran escala: procesar archivos de audio de horas de duración con el checkpoint Large compacto para obtener marcas temporales de eventos que alimenten índices de actividad acústica por especie.
- Investigación bioacústica: usar la segmentación como paso previo al etiquetado manual, de modo que los anotadores solo revisen fragmentos candidatos en lugar de la grabación completa.
- Evaluación de transferencia a nuevas especies: aplicar los checkpoints multiespecie a grabaciones de especies ausentes del entrenamiento (como el ruiseñor) y comparar con un ajuste fino sobre audio etiquetado de desarrollo.
- Detección de presencia/ausencia en estudios de impacto ambiental: emplear el modelo como filtro de eventos antes de un clasificador de especie, aprovechando que el coste del Base podado es inferior al del Large.
- Integración en pipelines de investigación reproducibles: cargar el `.ckpt` con DAS y fijar la revisión del checkpoint mediante los checksums SHA256 del `manifest.json` para garantizar resultados repetibles.
- Prototipado rápido en estaciones de trabajo sin GPU: el checkpoint Tiny, de 34,5 MiB, permite iterar sobre el pipeline de segmentación en CPU antes de escalar a modelos mayores.

## Benchmarks y rendimiento

La información disponible menciona tablas de evaluación que distinguen transferencia a especie no vista frente a ajuste fino, y señala que la evaluación de precisión con entrada compartida de los modelos Base podados está en proceso de actualización. Sin embargo, no se incluyen los valores numéricos de esas tablas en la información proporcionada.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; como referencia de magnitud, los pesos van de 34,5 MiB (Tiny) a 2.820,9 MiB (Large compacto) en FP16, a lo que hay que sumar activaciones y memoria del decodificador durante la generación.
- GPU recomendadas: no disponibles en la información. Por tamaño de pesos, el Tiny y las variantes Base podadas son candidatos claros a GPU de consumo; el Large compacto requiere GPU de mayor memoria.
- GPU de consumo: el Tiny (34,5 MiB) y el Base 6E+1D (48,2 MiB) caben con holgura en cualquier GPU de consumo moderna e incluso en CPU.
- Opciones de despliegue: el paquete DAS de PyPI mediante la clase `WhisperSegmenter`, con parámetros `device`, `batch_size`, `num_beams` y `max_length`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, coherente con un modelo de audio y no de texto.
- Latencia y throughput: no disponibles. El autor indica que los modelos más pequeños reducen el coste de inferencia, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WhisperSeg AER Tiny | 17,89 M | No disponible | Segmentación de vocalizaciones animales | Apache 2.0 | Hugging Face (DAS-DeepAudioSegmenter) |
| WhisperSeg AER Base compacto | 46,1 M | No disponible | Segmentación de vocalizaciones animales | Apache 2.0 | Hugging Face (DAS-DeepAudioSegmenter) |
| WhisperSeg AER Large compacto | 1.477,1 M | No disponible | Segmentación de vocalizaciones animales | Apache 2.0 | Hugging Face (DAS-DeepAudioSegmenter) |
| nccratliri/whisperseg-base-animal-vad | 72,1 M | No disponible | Segmentación de vocalizaciones animales | No disponible | Hugging Face (referencia original) |
| nccratliri/whisperseg-animal-vad | 1.542,0 M | No disponible | Segmentación de vocalizaciones animales | No disponible | Hugging Face (referencia original) |

Las referencias originales de `nccratliri` se incluyen como controles de comparación de tamaño y no como alternativas de otro desarrollador. No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Los modelos Tiny y Small están entrenados en datos multiespecie y no tienen adaptación específica al ruiseñor; su rendimiento en esa especie debe medirse, no asumirse.
- El rendimiento en sonidos no familiares varía más que en especies representadas en el entrenamiento; el autor recomienda elegir el checkpoint con una grabación de prueba representativa de la aplicación real.
- La poda del decodificador implica cierta pérdida de precisión o de capacidad de transferencia respecto a las variantes completas; la evaluación de precisión con entrada compartida de los Base podados está pendiente de actualización.
- Los modelos Tiny y Small no aíslan el efecto de la compresión frente a un WhisperSeg original de igual tamaño, ya que son segmentadores entrenados desde cero sobre esa base.
- No se documentan sesgos demográficos o de otro tipo, ni tasas de alucinación; en un modelo de segmentación el riesgo relevante es la detección de falsos positivos o la omisión de eventos, no la generación de texto inventado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia de los datos de entrenamiento (`nccratliri/vad-animals`) y de los modelos base de OpenAI antes de un despliegue en producción.
- Es necesario usar una versión reciente de DAS que incluya la corrección de memoria en la generación de Whisper; versiones antiguas pueden fallar.
- El cambio de configuración de generación del 2026-11-09 fija `language = "en"` y es solo de metadatos; las tablas de evaluación conservan mediciones anteriores a ese cambio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DAS-DeepAudioSegmenter/whisperseg-aer
- Dataset de entrenamiento: https://huggingface.co/datasets/nccratliri/vad-animals
- Modelo base de referencia (Base Animal VAD): https://huggingface.co/nccratliri/whisperseg-base-animal-vad
- Modelo base de referencia (Animal VAD Large): https://huggingface.co/nccratliri/whisperseg-animal-vad
- Modelo base de referencia (Large multispecies): https://huggingface.co/nccratliri/whisperseg-large-ms
- Whisper Tiny de OpenAI: https://huggingface.co/openai/whisper-tiny
- Whisper Small de OpenAI: https://huggingface.co/openai/whisper-small
- Paquete DAS en PyPI: https://pypi.org/project/das/
