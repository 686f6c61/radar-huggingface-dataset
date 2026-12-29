# csukuangfj/sherpa-onnx-tiny-asr-zipformer-it-int8

## Resumen

`csukuangfj/sherpa-onnx-tiny-asr-zipformer-it-int8` es una exportación a ONNX con cuantización dinámica int8 del modelo de reconocimiento automático del habla TinyASR de Telegram (checkpoint multilingüe en-es-it-pt), empaquetada para su uso con la librería sherpa-onnx. El modelo está especializado en transcripción de audio en italiano y se distribuye como un conjunto de grafos ONNX (encoder, decoder y joiner) junto con el vocabulario en `tokens.txt`.

La relevancia de esta ficha es práctica: se trata de un modelo ASR de huella muy reducida (el repositorio ocupa 0,1 GB) pensado para inferencia en local y en dispositivos con recursos limitados, sin necesidad de GPU dedicada. Al estar exportado a ONNX Runtime con cuantización int8, puede integrarse en aplicaciones de escritorio, móviles o servidores ligeros mediante sherpa-onnx.

El modelo deriva del checkpoint FP32 `en-es-it-pt` de `TelegramMessenger/TinyASR` y mantiene la licencia GPL-3.0 del proyecto original. No se dispone de datos publicados de benchmarks ni de métricas de precisión en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (encoder-decoder transducer, exportado a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (cuantizacion dinamica de ONNX Runtime sobre grafos FP32) |
| Idiomas soportados | italiano (it); el checkpoint origen cubre en, es, it y pt |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`*.int8.onnx`, encoder/decoder/joiner) y `tokens.txt` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Zipformer, un transducer de reconocimiento de voz que combina un encoder con estructura de pirámide temporal, un decoder de predicción y un joiner que produce la distribución sobre el vocabulario. En esta exportación, los tres componentes se han convertido a grafos ONNX mediante el script `scripts/tiny_asr/export_onnx.py` de sherpa-onnx, aplicando cuantización dinámica int8 con ONNX Runtime para reducir el tamaño y acelerar la inferencia en CPU.

El checkpoint de origen es el modelo multilingüe `en-es-it-pt` de `TelegramMessenger/TinyASR` (SHA-256 `d1e1800a1db4a6ea9c4d1f019bc933efa05076c44087b348a7c77e1a2bc85532`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. El vocabulario original `tokens.json` se convirtió a `tokens.txt` para su uso con sherpa-onnx.

## Capacidades

- Reconocimiento automático del habla (ASR) en italiano, con salida de transcripción a partir de audio PCM de 16 bits.
- Inferencia offline mediante ONNX Runtime, sin dependencia de servicios en la nube.
- Ejecución en CPU y en dispositivos con recursos limitados gracias a la cuantización int8.
- Integración con sherpa-onnx (se requiere una build con soporte para TinyASR Zipformer, ver PR 4641).
- No se documentan capacidades de traducción, diarización, puntuación, timestamps ni detección de idioma en la información disponible.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento (no aplica a un modelo ASR).

## Casos de uso

- Transcripción de notas de voz en aplicaciones móviles: el modelo puede ejecutarse en el propio dispositivo con ONNX Runtime y un tamaño de repositorio de 0,1 GB, lo que permite transcribir audio en italiano sin enviar datos a la nube.
- Subtitulado offline de vídeo en italiano: integrado en un pipeline de procesado por lotes, el modelo convierte pistas de audio PCM en texto para generar subtítulos en entornos sin conexión.
- Asistentes de voz locales: al ser un modelo pequeño y cuantizado, puede embeberse en sistemas de reconocimiento de comandos o dictado en aplicaciones de escritorio.
- Transcripción en servidores ligeros: con sherpa-onnx y CPU, se puede desplegar un servicio de ASR para volúmenes moderados de audio en italiano sin GPU.
- Procesado de audio en dispositivos embebidos: la cuantización int8 y el formato ONNX facilitan la ejecución en Raspberry Pi u otros dispositivos con CPU ARM.
- Investigación y evaluación de ASR: sirve como referencia ligera para comparar calidad de transcripción en italiano frente a modelos más grandes, usando el audio de prueba de Google FLEURS incluido en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el modelo cabe holgadamente en cualquier GPU con más de 1 GB de memoria, dado el tamaño del repositorio (0,1 GB).
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en CPU mediante ONNX Runtime.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (por ejemplo, RTX 3060 o superior) e incluso en iGPU, aunque no es el escenario objetivo.
- Opciones de despliegue: sherpa-onnx (requiere build con soporte TinyASR Zipformer, PR 4641) y ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zipformer-it-int8 | no disponible | no disponible | no disponible | GPL-3.0 | Hugging Face (ONNX int8) |
| TelegramMessenger/TinyASR (checkpoint en-es-it-pt) | no disponible | no disponible | no disponible | GPL-3.0 | Hugging Face (safetensors FP32) |
| Whisper small (OpenAI) | 244 M | 30 s de audio | no disponible en esta ficha | MIT | Hugging Face / múltiples formatos |

La comparación con Whisper small se ofrece como referencia de categoría (ASR multilingüe de tamaño pequeño), pero no se dispone de métricas comparativas en la información proporcionada. TinyASR destaca por su menor huella y su exportación directa a ONNX int8 para sherpa-onnx, mientras que Whisper small ofrece soporte multilingüe más amplio y una licencia permisiva (MIT) frente a la GPL-3.0 de este modelo.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft para uso comercial y distribución; es un caveat importante para productos propietarios.
- El modelo está orientado al italiano; no se garantiza un rendimiento adecuado en otros idiomas aunque el checkpoint origen sea multilingüe.
- No se han publicado métricas de precisión (WER) ni benchmarks, por lo que la calidad real en producción no está cuantificada.
- La cuantización int8 puede introducir una ligera degradación de precisión frente al checkpoint FP32 original.
- Requiere una build específica de sherpa-onnx con soporte TinyASR Zipformer (PR 4641), lo que puede limitar la compatibilidad con versiones estables.
- Riesgo de alucinación y errores de transcripción en audio con ruido, acentos marcados o vocabulario especializado; no se documentan medidas de mitigación.
- No se documentan sesgos conocidos ni limitaciones específicas de contexto en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-it-int8
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint origen (en-es-it-pt): https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/en-es-it-pt/model.safetensors
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- PR de soporte TinyASR Zipformer: https://github.com/k2-fsa/sherpa-onnx/pull/4641
- Audio de prueba (Google FLEURS, CC BY 4.0): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/it_it/audio/test.tar.gz
