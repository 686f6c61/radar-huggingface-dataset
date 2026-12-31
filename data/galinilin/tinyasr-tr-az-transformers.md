# galinilin/tinyasr-tr-az-transformers

## Resumen

TinyASR tr-az para Transformers es una conversión no oficial del paquete lingüístico `tr-az` de TinyASR, un modelo de reconocimiento automático del habla desarrollado por el equipo de TelegramMessenger. El modelo transcribe voz a texto en turco y azerbaiyano con puntuación y mayúsculas, y está pensado para aplicaciones donde el tamaño reducido y la latencia importan más que la precisión bruta.

La arquitectura es un transducer TDT (Transducer with Duration Targets) en el que el codificador es un Zipformer, la misma familia que emplea icefall de Xiaomi. Con 60.906.485 parámetros y un repositorio de 244 MB en pesos float32, ocupa un espacio muy pequeño para un modelo de ASR y puede ejecutarse en CPU. La ventana de contexto de audio no está publicada como un número: el autor indica que se ha probado con clips de hasta 36 segundos.

Esta conversión permite cargar el modelo con la librería estándar de Transformers usando `AutoModelForTDT` y `AutoProcessor`, en lugar de la librería propia de TinyASR. El autor incluye una comparación frente al modelo original: sobre FLEURS test, las 250 transcripciones son idénticas token a token, con una tasa de palabras erróneas del 6,6 % en turco y del 12,2 % en azerbaiyano. No hay publicados benchmarks propios en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer TDT con codificador Zipformer |
| Parametros totales | 60.906.485 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como número; probado con clips de hasta 36 s |
| Tipos de cuantizacion | Float32 en este repositorio; el modelo original usa pesos INT4 en la librería del autor |
| Idiomas soportados | Turco (`tr`) y azerbaiyano (`az`); el idioma se selecciona manualmente, no se detecta |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (float32) |

## Arquitectura y entrenamiento

El modelo es un transducer TDT con codificador Zipformer, procedente de la familia de modelos de icefall de Xiaomi Corp. Los parámetros publicados en este repositorio son 60.906.485. Los pesos no son los de entrenamiento: el autor indica que son pesos float expandidos a partir del archivo INT4 que publica el proyecto original, por lo que no contienen más detalle que ese archivo cuantizado. La función de pérdida es la TDT que Transformers implementa para el modelo Parakeet.

Los datos de entrenamiento no están documentados específicamente para este paquete. El autor remite a la información del proyecto TinyASR, que afirma entrenar principalmente con YODAS v3 (ESPnet, CC BY 3.0), una colección de audio de YouTube bajo licencias Creative Commons. No se reporta número de tokens ni de horas de audio para este paquete concreto, ni se menciona RLHF o DPO. La conversión no implementa decodificación especulativa ni atención lineal: solo incluye el código básico de atención y no soporta kernels rápidos como SDPA o Flash Attention.

## Capacidades

- Reconocimiento automático del habla a texto con puntuación y mayúsculas.
- Transcripción en turco (`tr`) y azerbaiyano (`az`), con el idioma indicado manualmente por el usuario.
- Procesamiento por lotes: acepta una lista de arrays de audio y puede recibir un idioma por elemento.
- Uso de `AutoModelForTDT` y `AutoProcessor` de Transformers, con `trust_remote_code=True`.
- Entrenamiento: el procesador acepta transcripciones (`text=[...]`) y la pérdida está disponible como `model(**inputs).loss`.
- No incluye detección de actividad de voz, búsqueda por haz, marcas de tiempo por palabra ni segmentación de grabaciones largas.

## Casos de uso

- Transcripción de reuniones en turco o azerbaiyano: el modelo procesa clips de hasta 36 segundos, por lo que se segmentarían las grabaciones en pausas y se transcribiría cada fragmento en lotes, con la ventaja de que los 61 millones de parámetros permiten ejecutarlo en CPU.
- Subtitulado de vídeo con voz clara: admite audio de 16 kHz en float32, por lo que puede integrarse en pipelines de vídeo que ya generan segmentos cortos y devuelven texto con puntuación y mayúsculas.
- Prototipado y evaluación en investigación: al estar disponible en Transformers, permite comparar directamente contra otros modelos de ASR en la misma interfaz sin integrar la librería propia de TinyASR.
- Aplicaciones embebidas o con restricciones de memoria: el repositorio ocupa 244 MB en float32 y el modelo original aporta pesos INT4, lo que permite despliegues en dispositivos con recursos limitados sin GPU dedicada.
- Atención al cliente con idiomas de nicho: permite cubrir consultas en turco y azerbaiyano donde los modelos generalistas tienen menos cobertura, con la salvedad de que el idioma debe indicarse explícitamente en cada petición.
- Ajuste fino ligero sobre dominio propio: el modelo devuelve una pérdida TDT utilizable para entrenamiento; el autor avisa de que la pérdida y los gradientes se han comprobado, pero no se ha realizado un ajuste fino real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación es la comparación del autor frente al modelo original sobre FLEURS test:

| Idioma | Clips | Palabras erróneas, original | Palabras erróneas, este repositorio | Texto idéntico |
|---|---|---|---|---|
| Turco (`tr`) | 200 | 6,6 % | 6,6 % (intervalo del 95 %: 5,4-7,8) | 200 de 200 |
| Azerbaiyano (`az`) | 50 | 12,2 % | 12,2 % (intervalo del 95 %: 8,9-15,6) | 50 de 50 |

La medición se hizo con búsqueda voraz, float32, en CPU, en lotes de 8, con Transformers 5.27.1, y las mayúsculas y la puntuación no cuentan como errores. Los resultados no son directamente comparables con los de la librería del autor, que añade búsqueda por haz y trabaja con pesos INT4.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 como orden de magnitud, dado el tamaño de 244 MB del repositorio; no se publica una cifra exacta.
- GPU recomendadas: no disponibles. El modelo se ha probado únicamente en CPU; no se han probado GPU ni media precisión.
- Cabe en GPU de consumo: no hay datos publicados, pero el tamaño de los pesos no plantea problemas de memoria en ninguna GPU de consumo moderna.
- Opciones de despliegue: Transformers 5.27.1 (o la versión de desarrollo del 30 de diciembre de 2026) con `trust_remote_code=True`; el autor recomienda la librería propia de TinyASR para aplicaciones móviles, transcripción en vivo o el paquete más pequeño.
- Latencia y throughput: no disponibles. No se reportan mediciones de velocidad.
- Restricciones técnicas: solo atención básica; no están soportados los kernels rápidos SDPA ni Flash Attention.

## Comparativa con modelos similares

No hay datos suficientes para una comparativa cuantitativa con alternativas de la misma tarea. La única referencia disponible es el propio TinyASR original, del que esta conversión reproduce exactamente la salida.

| Modelo | Parametros | Contexto de audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR tr-az (este repositorio) | 60.906.485 | Clips de hasta 36 s (probado) | 6,6 % WER en `tr`, 12,2 % en `az` (FLEURS test) | Apache 2.0 | Hugging Face, Transformers |
| TinyASR original tr-az | No disponible | No disponible | Igual token a token según el autor | Apache 2.0 | Repositorio de TinyASR del autor |
| Otros modelos ASR de turco o azerbaiyano | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Conversión no oficial: los autores de TinyASR no han revisado ni aprobado esta versión, y los problemas deben reportarse a `galinilin`, no a ellos.
- Los pesos se obtuvieron expandiendo el archivo INT4 del proyecto original; contienen la misma precisión efectiva que ese archivo cuantizado, sin más detalle.
- La `pipeline(...)` que sugiere la interfaz de Hugging Face no funciona con este repositorio; hay que usar el código de la model card.
- El modelo no detecta el idioma: hay que indicar `tr` o `az` en cada llamada.
- Solo se ha probado en CPU y en float32; no hay pruebas en GPU ni en media precisión.
- No hay soporte para kernels rápidos (SDPA, Flash Attention).
- Las pruebas se limitan a clips de hasta 36 segundos; las grabaciones más largas deben cortarse en pausas.
- Los resultados corresponden a habla leída y audio limpio; se esperan más errores con ruido, micrófonos lejanos o conversación libre.
- La pérdida y los gradientes se han verificado, pero no se ha realizado ningún ajuste fino real.
- No incorpora búsqueda por haz, detección de actividad de voz, marcas de tiempo por palabra ni segmentación de audio largo; el emparejamiento de comillas y la corrección de puntos y mayúsculas que añade la librería original no están presentes aquí.
- `trust_remote_code=True` ejecuta los archivos Python del repositorio en la máquina local; conviene revisarlos y fijar la revisión con `revision="<commit>"`.
- Una versión futura de Transformers puede romper el código personalizado; el autor recomienda usar 5.27.1 si ocurre.
- El entrenamiento del proyecto original usa datos de YouTube con licencias Creative Commons (YODAS v3) y exige citación; no hay más detalle sobre composición ni sesgos demográficos o dialectales.

## Enlaces

- Hugging Face: https://huggingface.co/galinilin/tinyasr-tr-az-transformers
- Autor de la conversión: https://huggingface.co/galinilin
- Repositorio de código de TinyASR: https://github.com/dkaraush/tinyasr
- Pesos originales (TinyASR): https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint float32 `tr-az` (commit `0b8ad96`): https://huggingface.co/TelegramMessenger/TinyASR/tree/0b8ad96c026b90e3d47e20fa2b3d7b0c87a68239/checkpoints/float32/tr-az
- Zipformer, icefall de Xiaomi Corp.: https://github.com/k2-fsa/icefall
- Paper de Zipformer: https://arxiv.org/abs/2310.11230
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
- Paper YODAS v3 (Interspeech 2026): https://doi.org/10.21437/Interspeech.2026-386
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
