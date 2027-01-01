# csukuangfj/sherpa-onnx-tiny-asr-zipformer-de

## Resumen

TinyASR Zipformer (de) es un paquete de modelos ONNX para reconocimiento automático de voz (ASR) en alemán, publicado por csukuangfj en Hugging Face. Deriva del checkpoint desquantizado fr-de (francés y alemán) del modelo base TelegramMessenger/TinyASR, exportado a ONNX mediante los scripts de sherpa-onnx.

El paquete contiene el encoder, decoder y joiner del modelo Zipformer, con versiones cuantizadas dinámicamente a INT8 mediante ONNX Runtime. Su relevancia radica en que permite ejecutar ASR de bajo coste en local con sherpa-onnx, sin depender de un backend de Python pesado, lo que facilita el despliegue en dispositivos y aplicaciones de escritorio.

El repo ocupa 0,5 GB y, aunque no se detalla el número exacto de parámetros en la información disponible, el modelo pertenece a la categoría TinyASR, orientada a inferencia eficiente. Está publicado con licencia Apache 2.0 y soporte únicamente para alemán.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer (transducer ASR: encoder, decoder y joiner) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP32 y INT8 (cuantización dinámica con ONNX Runtime) |
| Idiomas soportados | Alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (.onnx y .int8.onnx) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Zipformer en configuración transducer, con tres componentes: encoder, decoder y joiner. El paquete ONNX se obtuvo exportando estos tres grafos desde el checkpoint fr-de desquantizado de TelegramMessenger/TinyASR, usando `scripts/tiny_asr/export_onnx.py` de sherpa-onnx. No se han publicado en la información disponible detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO.

La innovación técnica del paquete es la conversión a ONNX con cuantización dinámica para generar los ficheros `.int8.onnx`, manteniendo el decoder recurrente en FP32. El tokenizador se entrega como `tokens.txt` en formato sherpa-onnx. Para inferencia nativa se requiere una build de sherpa-onnx con soporte de TinyASR Zipformer (PR #4641 del repositorio k2-fsa/sherpa-onnx).

## Capacidades

- Reconocimiento automático de voz en alemán, generando transcripciones a partir de audio.
- Funciona como transducer, por lo que soporta decodificación en tiempo real o por streaming según la integración.
- Inferencia nativa mediante sherpa-onnx, sin necesidad de Python para la ejecución del modelo.
- Versiones cuantizadas INT8 para reducir requisitos de memoria y latencia en CPU.
- No se han documentado en la información disponible capacidades adicionales como detección de idioma, puntuación, tool calling o multimodalidad.

## Casos de uso

- Transcripción en tiempo real en aplicaciones de escritorio: integrar el paquete ONNX con sherpa-onnx para dictado por voz en alemán sin depender de servicios en la nube.
- Subtitulado de contenido: generar subtítulos para vídeos o reuniones en alemán ejecutando la inferencia en CPU local.
- Asistentes de voz en dispositivos con recursos limitados: el tamaño reducido de TinyASR y las versiones INT8 permiten desplegar ASR en Raspberry Pi o portátiles sin GPU.
- Grabación y actas de reuniones: transcribir audio de reuniones en alemán y postprocesar con un LLM para resumir las actas.
- Sistemas de accesibilidad: conversión de voz a texto para personas con discapacidad auditiva en entornos germano parlantes.
- Evaluación de pipelines de ASR: como modelo base ligero para prototipos y pruebas en aplicaciones que necesiten transcripción en alemán sin infraestructura costosa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El paquete es ONNX orientado a CPU, con tamaño de repo de 0,5 GB, lo que sugiere requisitos de memoria moderados para las versiones INT8.
- GPU recomendadas: no se especifican; el diseño de sherpa-onnx está orientado a ejecución en CPU y dispositivos embebidos.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del paquete, aunque no se han publicado cifras concretas.
- Opciones de despliegue: sherpa-onnx (nativo, con soporte TinyASR Zipformer en PR #4641). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, que no son adecuados para modelos ASR transducer.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. La alternativa más directa sería el modelo base TelegramMessenger/TinyASR en su checkpoint fr-de, del que este paquete deriva, pero no se dispone de datos de rendimiento para comparar objetivamente.

## Limitaciones y advertencias

- Soporta únicamente alemán; no es un modelo multilingüe en su configuración actual.
- No se han publicado benchmarks ni evaluaciones de precisión (WER) en la información disponible, lo que dificulta estimar su calidad en producción.
- La cuantización INT8 puede degradar notablemente la precisión en ASR; se recomienda validar con datos propios antes de usar en producción.
- El decoder recurrente debe cargarse en FP32 (`decoder.onnx`) emparejado con `encoder.int8.onnx` y `joiner.int8.onnx`; no se ha validado una cuantización INT8 del decoder.
- Requiere una versión de sherpa-onnx con soporte de TinyASR Zipformer (PR #4641), lo que puede limitar la compatibilidad con releases estables.
- Se desconoce si existe un uso comercial restringido adicional; la licencia declarada es Apache 2.0, pero el modelo base upstream debería verificarse por si tuviera condiciones distintas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-de
- Modelo base TelegramMessenger/TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint fr-de desquantizado (base): https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/fr-de/model.dequantized.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- PR de soporte TinyASR Zipformer en sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/pull/4641
- Audio de prueba (Google FLEURS, CC BY 4.0): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/de_de/audio/test.tar.gz
