# csukuangfj/sherpa-onnx-tiny-asr-zipformer-fr

## Resumen

`sherpa-onnx-tiny-asr-zipformer-fr` es una exportación a ONNX del checkpoint desquantizado en francés (derivado del checkpoint bilingüe fr-de) del modelo TinyASR de TelegramMessenger, preparada por csukuangfj para el runtime sherpa-onnx. Se trata de un sistema de reconocimiento automático del habla (ASR) en francés con arquitectura Zipformer (transducer), pensado para inferencia local y en dispositivos con recursos limitados.

El paquete contiene los grafos separados de encoder, decoder y joiner en FP32 e INT8 (cuantización dinámica mediante ONNX Runtime), lo que permite ejecutar ASR en streaming o por lotes sin depender de marcos de deep learning completos. Su relevancia radica en que ofrece un modelo ASR en francés pequeño, autocontenido y portable, con soporte nativo en sherpa-onnx para aplicaciones de voz offline.

El repositorio ocupa 0,3 GB y no registra descargas ni "likes" en el momento de la consulta; la licencia GPL-3.0 condiciona su uso en productos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (transducer ASR: encoder + decoder + joiner) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, no de lenguaje) |
| Tipos de cuantizacion | FP32 (grafos originales) e INT8 (cuantizacion dinamica ONNX Runtime); el decoder recurrente se mantiene en FP32 |
| Idiomas soportados | Frances (fr); el checkpoint de origen es fr-de |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `encoder.int8.onnx`, `decoder.onnx`, `joiner.onnx`, `joiner.int8.onnx`) y `tokens.txt` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Zipformer aplicada a un sistema transducer de reconocimiento del habla: un encoder que procesa las características acústicas, un decoder recurrente que modela el historial de tokens y un joiner que combina ambos para predecir el siguiente token. Los tres componentes se exportan como grafos ONNX independientes mediante `scripts/tiny_asr/export_onnx.py` de sherpa-onnx, que además convierte el `tokens.json` original en `tokens.txt`.

La cuantización INT8 se obtiene con cuantización dinámica de ONNX Runtime a partir de los grafos FP32. El paquete INT8 mantiene el decoder recurrente en FP32 y recomienda combinar `decoder.onnx` con `encoder.int8.onnx` y `joiner.int8.onnx`. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF/DPO en el modelo base.

## Capacidades

- Reconocimiento automático del habla en francés a partir de audio convertido a PCM de 16 bits.
- Inferencia nativa mediante sherpa-onnx (requiere una build con soporte TinyASR Zipformer, ver PR 4641).
- Exportación en FP32 e INT8 para equilibrar precisión y rendimiento en distintos entornos.
- Ejecución offline y en local sin dependencias de servicios en la nube.
- No se documenta soporte de tool calling, agentes, visión ni otras modalidades.
- No se documentan capacidades multilingües más allá del francés y el origen bilingüe fr-de del checkpoint.

## Casos de uso

- Transcripción offline de audio en francés en aplicaciones de escritorio o móviles: el paquete ONNX se integra en sherpa-onnx y permite transcribir PCM de 16 bits sin conexión.
- Subtitulado y actas de reuniones en entornos sin conectividad: el modelo se ejecuta localmente en CPU con la variante INT8, reduciendo el ancho de banda y los costes de nube.
- Integración en asistentes de voz embebidos: los grafos de encoder, decoder y joiner permiten streaming de reconocimiento con huella de memoria reducida.
- Procesamiento por lotes de archivos WAV en pipelines de datos: la conversión a PCM de 16 bits y la inferencia ONNX facilitan automatizar transcripciones en scripts o servicios.
- Pruebas de concepto de ASR en francés para investigación: el repositorio sirve como base reproducible sobre la que comparar cuantización FP32 frente a INT8.
- Aplicaciones de dictado en francés en dispositivos con recursos limitados: la variante INT8 con decoder en FP32 busca mantener precisión con menor coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita; el repositorio ocupa 0,3 GB, por lo que la inferencia cabe holgadamente en memoria de CPU o GPU consumer.
- GPU recomendadas: no se especifican; el modelo ONNX está pensado para ejecutarse en CPU o en GPU compatibles con ONNX Runtime.
- Cabe en GPU consumer: sí, por el reducido tamaño del paquete, aunque no hay cifras concretas de memoria.
- Opciones de despliegue: sherpa-onnx (con soporte TinyASR Zipformer, PR 4641) y ONNX Runtime; requiere los ficheros `encoder.int8.onnx`, `decoder.onnx` y `joiner.int8.onnx` para el modo INT8.
- Latencia y throughput: no disponibles.
- Nota de audio: el test incluido procede de Google FLEURS (archivo convertido a PCM de 16 bits), lo que indica el formato de entrada esperado.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zipformer-fr | Zipformer transducer | no disponible | no aplica (ASR) | fr (origen fr-de) | GPL-3.0 | ONNX (FP32/INT8) |
| TelegramMessenger/TinyASR | TinyASR (checkpoint base) | no disponible | no disponible | fr-de | no disponible en la informacion | safetensors/checkpoints |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft en productos derivados; conviene revisar la compatibilidad antes de un uso comercial propietario.
- Idiomas: solo se documenta francés; el checkpoint de origen es fr-de, pero el paquete se etiqueta únicamente como `fr`.
- No hay benchmarks publicados, por lo que no se puede verificar la calidad del reconocimiento frente a alternativas.
- El paquete INT8 mantiene el decoder en FP32 y requiere una build concreta de sherpa-onnx (PR 4641); incompatibilidades de versión pueden impedir la carga.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: soporte comunitario y mantenimiento no demostrados.
- No se dispone de información sobre sesgos acústicos, robustez frente a ruido, ni tasa de alucinación en ASR.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-fr
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint fr-de: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/fr-de/model.dequantized.safetensors
- Directorio de checkpoints: https://huggingface.co/TelegramMessenger/TinyASR/tree/7a22af6ecb5b28aab96afb92be6b528b079a4d7d
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- PR de soporte TinyASR Zipformer: https://github.com/k2-fsa/sherpa-onnx/pull/4641
- Dataset Google FLEURS (audio de prueba): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/fr_fr/audio/test.tar.gz
- Licencia CC BY 4.0 del audio FLEURS: https://creativecommons.org/licenses/by/4.0/
