# csukuangfj/sherpa-onnx-tiny-asr-zipformer-es

## Resumen

`sherpa-onnx-tiny-asr-zipformer-es` es un modelo de reconocimiento automático del habla (ASR) en español, publicado por csukuangfj en formato ONNX y listo para su uso con el runtime sherpa-onnx. Deriva del checkpoint multilingüe inglés, español, italiano y portugués de TinyASR, desarrollado por TelegramMessenger, y la exportación se ha realizado desde el checkpoint FP32 mediante el script `scripts/tiny_asr/export_onnx.py` del repositorio sherpa-onnx.

La arquitectura es un Zipformer (un transformer conv-encoder eficiente típico de los modelos de reconocimiento con transducer, en este caso encoder, decoder y joiner), con cuantización dinámica int8 aplicada por ONNX Runtime sobre los grafos FP32. El repositorio ocupa 0,5 GB, lo que indica un tamaño reducido pensado para inferencia en dispositivo o en entornos con recursos limitados.

Su relevancia ahora mismo radica en que ofrece una alternativa open source (licencia Apache 2.0) y ligera para ASR en español, exportada y verificada con sherpa-onnx, lo que facilita integrarla en aplicaciones en tiempo real sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (transducer: encoder, decoder y joiner) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX Runtime dynamic quantization (int8) y grafos FP32 |
| Idiomas soportados | Español (checkpoint de origen en inglés, español, italiano y portugués) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`*.onnx` y `*.int8.onnx`), vocabulario en `tokens.txt` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Zipformer, un diseño de encoder basado en bloques transformer con convoluciones y submuestreo multiescala ampliamente utilizado en sistemas de reconocimiento de voz de tipo transducer (speech-to-text con encoder, decoder y joiner). La exportación divide el modelo en tres componentes ONNX: encoder, decoder y joiner.

Los datos de entrenamiento del checkpoint base (TelegramMessenger/TinyASR) no se detallan en la información disponible, por lo que no se conocen el número de tokens ni la composición exacta del corpus; la model card indica que el checkpoint de origen cubre inglés, español, italiano y portugués. La cuantización dinámica int8 se aplica sobre los grafos FP32 mediante ONNX Runtime, y se convierte el `tokens.json` original en `tokens.txt`.

## Capacidades

- Reconocimiento automático del habla en español a partir de audio.
- Transcripción offline y en tiempo real mediante el runtime sherpa-onnx.
- Inferencia ligera basada en ONNX, apta para CPU y dispositivos con recursos limitados.
- Conversión de segmentos de audio a texto con un vocabulario cerrado (`tokens.txt`).
- Integración con builds nativos de sherpa-onnx que incluyan el soporte TinyASR Zipformer (PR 4641).
- No se documentan capacidades de traducción, identificación de idioma, timestamps por palabra ni herramientas de calling.

## Casos de uso

- Transcripción en tiempo real en español: usar el modelo en un pipeline de captura de micrófono con sherpa-onnx para generar subtítulos o notas de reuniones sin conexión a la nube, aprovechando su pequeño tamaño (repositorio de 0,5 GB).
- Subtitulado automático de vídeo: procesar pistas de audio de vídeos en español con sherpa-onnx para generar subtítulos SRT de forma local, adecuado porque el modelo es de ASR puro y la inferencia se puede ejecutar por lotes.
- Asistentes de voz on-device: integrar el modelo en aplicaciones de escritorio o móviles para convertir comandos de voz en español en texto antes de pasar a un motor de intenciones, gracias a su formato ONNX y cuantización int8.
- Accesibilidad para personas con discapacidad auditiva: transcribir conversaciones presenciales o aulas en español en dispositivos modestos (portátil o mini-PC), ya que el modelo no requiere GPU.
- Procesado de call centers y grabaciones de atención al cliente: transcribir llamadas en español y alimentar análisis posteriores (búsqueda, clasificación) con inferencia local para evitar enviar audio a servicios externos.
- Pruebas y evaluación de ASR en español: usar el modelo como referencia ligera para comparar calidad de transcripción frente a modelos más grandes en pipelines de investigación, aprovechando su licencia Apache 2.0 y su disponibilidad en ONNX.
- Prototipado de aplicaciones de voz sin servidor: desplegar en entornos edge (Raspberry Pi, portátiles) gracias al runtime sherpa-onnx y al soporte CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Almacenamiento: el repositorio completo ocupa aproximadamente 0,5 GB, incluyendo grafos FP32 e int8.
- VRAM estimada: no disponible; el modelo está pensado para ejecución en CPU mediante ONNX Runtime, por lo que no requiere GPU.
- GPU recomendadas: no aplica de forma específica; puede ejecutarse en CPU con sherpa-onnx. En caso de usar GPU, se requeriría soporte ONNX Runtime con GPU, no documentado en la model card.
- Cabe en GPU consumer: no disponible como requisito; no hay datos de perfil de memoria GPU.
- Opciones de despliegue: sherpa-onnx (con soporte TinyASR Zipformer, PR 4641) y ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sherpa-onnx-tiny-asr-zipformer-es | no disponible | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (ONNX, sherpa-onnx) |
| TelegramMessenger/TinyASR (checkpoint multilingüe en-es-it-pt) | no disponible | no disponible | sin benchmarks en la info | no disponible | Hugging Face (FP32 safetensors) |
| Alternativas ASR en español (p. ej. Whisper, Ente/otros) | no disponibles en la info | no disponible | no disponibles en la info | variable | no disponible |

No se dispone de datos comparativos cuantitativos en la información proporcionada para establecer una comparativa más allá de señalar que este modelo es una exportación ONNX cuantizada del checkpoint de TinyASR.

## Limitaciones y advertencias

- No hay datos publicados de sesgos ni evaluación de robustez para este modelo.
- Al ser un modelo de ASR pequeño y cuantizado, puede presentar mayor tasa de errores en audio con ruido, solapamiento de voces o acentos marcados; no hay métricas que lo confirmen.
- Riesgo de transcripciones erróneas y alucinaciones en segmentos de audio con baja señal; no se ha evaluado.
- El idioma soportado de forma declarada es español, aunque el checkpoint de origen cubre también inglés, italiano y portugués; no se garantiza su calidad en esos idiomas a través de esta exportación.
- La licencia Apache 2.0 permite uso comercial, pero debe revisarse el LICENSE del modelo original y las condiciones del checkpoint base TelegramMessenger/TinyASR.
- Requiere un build de sherpa-onnx con soporte TinyASR Zipformer (PR 4641); versiones anteriores no podrán cargar el modelo.
- Los archivos de prueba usan audio de Google FLEURS (CC BY 4.0) convertido a PCM de 16 bits; cualquier uso de esos datos debe respetar su licencia.
- No existen benchmarks públicos en la información disponible para validar precisión (WER) en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-es
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint multilingüe en-es-it-pt: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/en-es-it-pt/model.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Soporte TinyASR Zipformer en sherpa-onnx (PR): https://github.com/k2-fsa/sherpa-onnx/pull/4641
- Dataset de audio de prueba (Google FLEURS): https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
