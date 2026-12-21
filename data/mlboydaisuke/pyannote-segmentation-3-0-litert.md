# mlboydaisuke/pyannote-segmentation-3.0-LiteRT

## Resumen

pyannote-segmentation-3.0-LiteRT es una conversión del modelo pyannote/segmentation-3.0 de CNRS a un único fichero LiteRT (`.tflite`) con pesos en coma flotante de 16 bits. Lo publica el usuario mlboydaisuke y su propósito es ejecutar la segmentación de voz y la detección de solapamiento de hablantes en entornos con recursos limitados, como CPU de escritorio o dispositivos móviles, sin depender de PyTorch.

El modelo procesa ventanas de 10 segundos de audio a 16 kHz mono y devuelve 589 fotogramas (uno cada 16,875 ms, con una ventana de 61,9 ms cada uno) con puntuaciones para 7 clases: sin voz, hablante 1, hablante 2, hablante 3, y las tres combinaciones de dos hablantes simultáneos. El fichero pesa 3,1 MB, lo que lo hace adecuado para despliegues embebidos y móviles.

Es relevante porque demuestra que un modelo de segmentación de hablantes de referencia puede reducirse a un formato portable y ejecutarse en CPU de móvil con una concordancia de fotogramas superior al 99,99 % respecto al original en PyTorch, a costa de perder la fase de clustering que asigna identidades globales de hablante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para segmentación de hablantes (derivada de pyannote/segmentation-3.0); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Ventana de entrada fija de 10 segundos (160.000 muestras a 16 kHz) |
| Tipos de cuantizacion | Pesos en coma flotante de 16 bits (float16) |
| Idiomas soportados | Independiente del idioma (procesa audio); evaluado con grabaciones en inglés y francés |
| Licencia | MIT (modelo); Apache 2.0 para run.py y parameters.json |
| Formato de pesos | LiteRT / TFLite (`.tflite`) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo original pyannote/segmentation-3.0 en la información proporcionada. Se sabe que es una red neuronal de segmentación de hablantes que produce, para cada fotograma de 61,9 ms, una distribución de probabilidad sobre 7 clases (sin voz, tres hablantes individuales y tres pares de hablantes solapados). La versión LiteRT mantiene la arquitectura del original y solo cambia el formato de pesos a float16 y el runtime a LiteRT.

La conversión se realizó desde la revisión `e66f3d3b9eb0873085418a7b813d3b369bf160bb` del repositorio original. No se dispone de información sobre los datos de entrenamiento, el número de tokens o si hubo fases de RLHF/DPO, ya que esta información no está incluida en la model card proporcionada.

## Capacidades

- Detección de actividad de voz (VAD): identifica qué fotogramas contienen al menos un hablante.
- Segmentación de hablantes locales: distingue hasta tres hablantes dentro de una ventana de 10 segundos.
- Detección de solapamiento de habla: identifica cuándo dos hablantes hablan simultáneamente (clases 4, 5 y 6).
- Procesamiento de audio a 16 kHz mono en ventanas de 10 segundos con solapamiento de 1 segundo.
- Generación de ficheros RTTM con regiones de voz, solapamiento y etiquetas locales de hablante.
- Ejecución en CPU de Linux x86-64 y en CPU de dispositivos móviles (probado en Pixel 11 Pro).
- No soporta más de tres hablantes en una ventana ni más de dos hablantes simultáneos.
- No realiza clustering global de hablantes entre ventanas (no asigna identidades consistentes a lo largo de una grabación).

## Casos de uso

- Detección de actividad de voz en dispositivos móviles: el modelo puede ejecutarse en la CPU de un teléfono (probado en Pixel 11 Pro) para activar o desactivar la captura de audio en aplicaciones de grabación o asistentes de voz, con un fichero de solo 3,1 MB.
- Preprocesado de audio para pipelines de transcripción: al generar ficheros RTTM con regiones de voz y solapamiento, se puede usar para segmentar grabaciones antes de pasarlas a un sistema ASR, evitando procesar silencios y marcando zonas con habla solapada.
- Análisis de reuniones y llamadas en entornos sin GPU: al ejecutarse en CPU x86-64, permite extraer regiones de habla y solapamiento de grabaciones de reuniones en servidores sin acelerador, como paso previo a un diarizador completo.
- Monitorización de calidad de audio en producción: la detección de solapamiento (clases 4, 5 y 6) permite marcar automáticamente segmentos donde dos personas hablan a la vez, útiles para alertar sobre problemas de calidad en grabaciones de centros de atención telefónica.
- Aplicaciones de accesibilidad en móvil: el modelo puede integrarse en apps que resaltan visualmente quién habla en una conversación grabada, usando las etiquetas locales de hablante por ventana.
- Investigación en diarización: sirve como componente de segmentación ligero para experimentos donde no se dispone de GPU, combinándolo con un modelo de embeddings de hablante externo para obtener diarización completa.
- Filtrado de audio en tiempo casi real: con ventanas de 10 segundos y solapamiento de 1 segundo, puede alimentar un pipeline que descarte silencios y separe segmentos de habla antes de un modelo de reconocimiento de voz.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Concordancia de fotogramas (Linux x86-64 CPU, 8 grabaciones, 701 ventanas de 10 s) | 99,997 % global; 99,979 % en la grabación con peor resultado |
| Concordancia de fotogramas (Pixel 11 Pro CPU, primer extracto de VoxConverse) | 99,995 % |
| Tiempo de hablante perdido o añadido por speech.rttm respecto a referencia (incluyendo solapamiento) | 14,5 % del tiempo de hablante de referencia |
| Tiempo de hablante perdido o añadido en extractos de VoxConverse | 9,6 % |
| Tiempo de hablante perdido o añadido en grabaciones de FLEURS | 46,8 % |

La concordancia de fotogramas mide la proporción de fotogramas cuya clase de mayor puntuación coincide con la del original en PyTorch. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (modelo de 3,1 MB, ejecutable en CPU; no requiere GPU).
- GPU recomendadas: no se requiere GPU; probado en CPU de Linux x86-64 y CPU de Pixel 11 Pro.
- Cabe en cualquier dispositivo con al menos unos pocos MB de RAM libre; no se han publicado requisitos mínimos de memoria.
- Opciones de despliegue: LiteRT (ai-edge-litert 2.4.1) con Python; el fichero `.tflite` es portable a otros runtimes LiteRT/TFLite.
- Latencia y throughput estimados: no disponibles; la model card indica que la velocidad "se sigue ajustando".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pyannote-segmentation-3.0-LiteRT | no disponible (3,1 MB en float16) | Ventana fija de 10 s | TFLite | MIT | Hugging Face |
| pyannote/segmentation-3.0 (original) | no disponible | Ventana fija de 10 s | PyTorch | MIT | Hugging Face |
| pyannote/speaker-diarization-3.0 | Pipeline completo (segmentación + embeddings + clustering) | Ventana fija de 10 s | PyTorch | MIT | Hugging Face |

La versión LiteRT es una cuantización del original que sacrifica la fase de clustering global de hablantes a cambio de portabilidad y tamaño reducido. El pipeline completo de diarización añade un modelo de embeddings de hablante y clustering que no está incluido en este repositorio.

## Limitaciones y advertencias

- No asigna identidades globales de hablante: los números de hablante son locales a cada ventana de 10 segundos, por lo que no se puede saber si un hablante de una ventana es la misma persona que en la siguiente.
- No soporta más de tres hablantes en una ventana de 10 segundos ni más de dos hablantes hablando simultáneamente.
- Solo acepta ficheros WAV mono a 16 kHz no vacíos; no procesa otros formatos ni tasas de muestreo.
- En móvil solo se probó el fichero en la CPU de un Pixel 11 Pro con una grabación; no se probó la GPU.
- El rendimiento en grabaciones con referencias que marcan cada intervención insertada como un turno completo (incluyendo pausas) es notablemente peor (46,8 % de tiempo de hablante perdido o añadido en FLEURS) que en VoxConverse (9,6 %).
- La licencia MIT del modelo permite uso comercial; run.py y parameters.json están bajo Apache 2.0. Tres funciones de run.py siguen pyannote.audio según el fichero NOTICE.
- Riesgo de alucinación no aplica (modelo de audio, no generativo), pero sí hay riesgo de errores de segmentación en condiciones de audio adversas no evaluadas.
- La velocidad de inferencia aún está en ajuste según la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/pyannote-segmentation-3.0-LiteRT
- Fichero del modelo: https://huggingface.co/mlboydaisuke/pyannote-segmentation-3.0-LiteRT/blob/main/segmentation.tflite
- Script de ejecución: https://huggingface.co/mlboydaisuke/pyannote-segmentation-3.0-LiteRT/blob/main/run.py
- Parámetros: https://huggingface.co/mlboydaisuke/pyannote-segmentation-3.0-LiteRT/blob/main/parameters.json
- Modelo original: https://huggingface.co/pyannote/segmentation-3.0
- Pipeline de diarización: https://huggingface.co/pyannote/speaker-diarization-3.0
- Revisión base: https://huggingface.co/pyannote/segmentation-3.0/tree/e66f3d3b9eb0873085418a7b813d3b369bf160bb
- VoxConverse: https://github.com/joonson/voxconverse
- FLEURS: https://huggingface.co/datasets/google/fleurs
- dscore / RTTM: https://github.com/nryant/dscore#rttm
- Licencia MIT: https://huggingface.co/mlboydaisuke/pyannote-segmentation-3.0-LiteRT/blob/main/LICENSE
- Licencia Apache 2.0: https://huggingface.co/mlboydaisuke/pyannote-segmentation-3.0-LiteRT/blob/main/LICENSE-APACHE
- NOTICE: https://huggingface.co/mlboydaisuke/pyannote-segmentation-3.0-LiteRT/blob/main/NOTICE
