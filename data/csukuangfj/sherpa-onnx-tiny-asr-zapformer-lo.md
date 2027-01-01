# csukuangfj/sherpa-onnx-tiny-asr-zapformer-lo

## Resumen

TinyASR Zapformer (lo) es una exportación a ONNX del checkpoint tailandés-lao de TinyASR, publicado por TelegramMessenger y convertido por csukuangfj para su uso con sherpa-onnx. Se trata de un modelo de reconocimiento automático del habla (ASR) orientado al idioma lao (`lo`), disenado para inferencia eficiente en entornos de producción mediante ONNX Runtime.

El modelo sigue la arquitectura Zapformer, una variante de recognoscedor de voz de tipo transducer (encoder, decoder y joiner) que permite decodificación streaming o por lotes. La distribuación incluye grafos ONNX en FP32 y versiones cuantizadas dinámicamente a INT8 (`*.int8.onnx`), lo que reduce el espacio en disco y facilita el despliegue en CPU o dispositivos con recursos limitados.

Su relevancia actual radica en que cubre un idioma de bajos recursos como el lao dentro del ecosistema sherpa-onnx, con licencia Apache 2.0 y un repositorio de 0,8 GB. Es útil para desarrolladores que necesitan integrar ASR en lao en aplicaciones locales sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (transducer ASR: encoder, decoder y joiner) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 y ONNX Runtime dynamic quantization (INT8) |
| Idiomas soportados | lao (`lo`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`*.onnx` y `*.int8.onnx`), tokens en `tokens.txt` |

## Arquitectura y entrenamiento

El modelo es una exportación del checkpoint original `th-lo` de TelegramMessenger/TinyASR (SHA-256 `5c441ceed14152ac8ef9b40248525ee1c82997d21f16466644da2ca6fc83b2d6`). La arquitectura Zapformer corresponde a un sistema de reconocimiento de voz de tipo transducer, con tres componentes exportados de forma independiente: encoder, decoder y joiner. Esta separación permite ejecutar la decodificación de forma modular en sherpa-onnx.

La conversión la realiza el script `scripts/tiny_asr/export_onnx.py` de sherpa-onnx, que genera los grafos FP32 y aplica cuantización dinámica de ONNX Runtime para producir los ficheros INT8. El vocabulario original `tokens.json` se transforma en `tokens.txt`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla en lao (`lo`).
- Inferencia mediante ONNX Runtime, con variantes FP32 e INT8.
- Compatible con el pipeline de sherpa-onnx para transcripción de audio.
- Audio de entrada convertido a PCM de 16 bits (según el ejemplo de la model card con Google FLEURS).
- No se documentan capacidades de traducción, diarización, puntuación, tool calling ni agentes.

## Casos de uso

- Transcripción de audio en lao en aplicaciones locales: el modelo puede procesar ficheros WAV en PCM de 16 bits mediante sherpa-onnx, adecuado para herramientas de escritorio que necesitan ASR sin conexión.
- Subtitulado de contenido en lao: integrado en pipelines de procesamiento de vídeo, permite generar transcripciones automáticas de material audiovisual en lao.
- Procesamiento por lotes de grabaciones: la exportación ONNX y la cuantización INT8 facilitan el despliegue en servidores CPU para transcribir grandes volúmenes de audio.
- Aplicaciones móviles o embebidas: el tamaño reducido de los grafos INT8 permite ejecutar ASR en dispositivos con recursos limitados mediante ONNX Runtime.
- Investigación en idiomas de bajos recursos: sirve como punto de partida para evaluar y comparar ASR en lao dentro de entornos reproducibles con sherpa-onnx.
- Integración en asistentes de voz locales: al no requerir servicios en la nube, es adecuado para entornos con requisitos de privacidad donde el audio no debe salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,8 GB en disco entre grafos FP32 e INT8.
- GPU recomendadas: no disponible; el modelo está exportado para ONNX Runtime, por lo que puede ejecutarse en CPU.
- Cabe en GPU consumer: no disponible; el uso de INT8 y ONNX Runtime sugiere viabilidad en CPU y dispositivos modestos, pero no hay datos confirmados.
- Opciones de despliegue: sherpa-onnx y ONNX Runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zapformer-lo | no disponible | no disponible | no disponible | Apache 2.0 | ONNX en Hugging Face |
| TelegramMessenger/TinyASR (original th-lo) | no disponible | no disponible | no disponible | Apache 2.0 | safetensors en Hugging Face |
| Otros modelos ASR en lao | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta el idioma lao (`lo`); no hay evidencia de cobertura multilingüe.
- No se han publicado benchmarks, por lo que el rendimiento real en lao no está cuantificado en la información disponible.
- Riesgo de alucinación y errores de transcripción inherente a los modelos ASR, sin datos específicos sobre tasas de error.
- La cuantización INT8 puede degradar la precisión respecto a los grafos FP32; no se documenta la magnitud de la pérdida.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero LICENSE y las condiciones del modelo base TelegramMessenger/TinyASR.
- El modelo base es un checkpoint tailandés-lao; el rendimiento específico en lao puede ser inferior al de tailandés, aunque no hay datos que lo confirmen.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; ecosistema de uso limitado.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-lo
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint original th-lo: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/th-lo/model.safetensors
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Google FLEURS: https://huggingface.co/datasets/google/fleurs
