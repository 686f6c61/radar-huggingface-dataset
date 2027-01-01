# csukuangfj/sherpa-onnx-tiny-asr-zipformer-pt-int8

## Resumen
`csukuangfj/sherpa-onnx-tiny-asr-zipformer-pt-int8` es una exportación en ONNX cuantizada dinámicamente a INT8 de un modelo de reconocimiento automático del habla (ASR) de tipo Zipformer, derivado del checkpoint "TinyASR" de TelegramMessenger (concretamente del checkpoint multilingüe `en-es-it-pt`). Lo publica `csukuangfj` dentro del ecosistema [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) y está orientado al idioma portugués (`pt`).

El modelo resuelve la transcripción de voz a texto en portugués con un pie muy ligero: el repositorio ocupa unos 0,1 GB e incluye redes ONNX ya cuantizadas a INT8 (encoder, decoder y joiner), pensadas para ejecutarse con inferencia nativa en CPU o GPU mediante sherpa-onnx. La cuantización dinámica de ONNX Runtime reduce el tamaño y coste computacional respecto al grafo FP32 original, lo que facilita despliegues en dispositivos de borde o servidores sin GPU.

Es relevante porque permite integrar ASR en producción sin depender de servicios en la nube y con una arquitectura compacta: el checkpoint base de TelegramMessenger/TinyASR se exporta con los scripts de sherpa-onnx, se conviene el vocabulario de `tokens.json` a `tokens.txt` y se ofrecen ficheros `*.int8.onnx` listos para uso. La licencia es Apache 2.0 y el pipeline declarado es `automatic-speech-recognition`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (transducer ASR: encoder, decoder y joiner) exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (cuantizacion dinamica de ONNX Runtime a partir de grafos FP32) |
| Idiomas soportados | portugues (`pt`); el checkpoint base cubre ingles, espanol, italiano y portugues |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`*.int8.onnx`), vocabulario en `tokens.txt` (convertido desde `tokens.json`) |

## Arquitectura y entrenamiento
El modelo sigue la familia Zipformer aplicada a ASR basado en transducer (RNN-T): un encoder que procesa la secuencia acustica, un decoder que produce predicciones linguisticas y un joiner que combina ambas para la decodificacion. En este repositorio se distribuyen los tres grafos exportados a ONNX y cuantizados a INT8, de modo que la inferencia puede ejecutarse con sherpa-onnx sin necesidad de PyTorch.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF/DPO (no procede en un modelo ASR, pero no se documenta el esquema de entrenamiento supervisado). El checkpoint de origen es la variante multilingüe `en-es-it-pt` de `TelegramMessenger/TinyASR` (SHA-256 `d1e1800a1db4a6ea9c4d1f019bc933efa05076c44087b348a7c77e1a2bc85532`), y la exportación se realiza con `scripts/tiny_asr/export_onnx.py` de sherpa-onnx. La prueba de audio referenciada procede de Google FLEURS (`pt_br`, CC BY 4.0).

## Capacidades
- Reconocimiento automático del habla en portugués a partir de audio convertido a PCM de 16 bits.
- Decodificación transducer (encoder + decoder + joiner) mediante inferencia nativa en sherpa-onnx.
- Modelo compacto (repositorio de 0,1 GB) apto para despliegue en CPU y dispositivos con recursos limitados.
- Soporte de ejecución con la build de sherpa-onnx que incluye soporte para TinyASR Zipformer (PR 4641).
- Capacidad multilingüe heredada del checkpoint base (en, es, it, pt), aunque este paquete se etiqueta para `pt`.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso
- Transcripción de audio en portugués en aplicaciones móviles o de escritorio: al ser un modelo ONNX INT8 de bajo peso, puede embeberse en apps con inferencia local sin conexión a la nube.
- Subtitulado y actas de reuniones en portugués: integración en pipelines de audio a texto mediante sherpa-onnx, con encoder/decoder/joiner ligeros que reducen el coste de infraestructura.
- Atención al cliente por voz: transcripción de llamadas o mensajes de voz en portugués para alimentar un sistema de búsqueda o un chatbot posterior.
- Investigación y evaluación de ASR: base ligera para comparar calidad de transcripción frente a modelos más grandes usando audios de FLEURS u otros corpus en portugués.
- Despliegue en dispositivos de borde (Raspberry Pi, mini-PC): la cuantización INT8 y el tamaño de 0,1 GB permiten ejecución en CPU sin GPU dedicada.
- Procesamiento por lotes de archivos WAV en servidores: conversión previa a PCM 16 bits y transcripción masiva con sherpa-onnx en entornos Linux.
- Prototipado de asistentes de voz en portugués: combinación de este ASR con un generador de texto posterior en un pipeline de extremo a extremo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 0,1 GB y los grafos INT8 son compactos, por lo que cabe en memoria de CPU y en GPUs consumer.
- GPU recomendadas: no disponible en la información; cualquier GPU compatible con ONNX Runtime (por ejemplo, RTX 4090 u otras) podría ejecutarlo, pero no hay datos oficiales.
- Cabe en GPU consumer: sí, por el tamaño reducido del paquete (0,1 GB); modelos concretos no confirmados.
- Opciones de despliegue: sherpa-onnx (requiere build con soporte TinyASR Zipformer, PR 4641); al ser ONNX, también es ejecutable con ONNX Runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zipformer-pt-int8 | no disponible | no disponible | no disponible (sin benchmarks) | Apache 2.0 | Hugging Face + sherpa-onnx |
| TelegramMessenger/TinyASR | no disponible | no disponible | no disponible | según LICENSE del modelo base (no detallado aquí) | Hugging Face (checkpoint original) |
| Otros modelos ASR en portugués (p. ej. Whisper) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; el checkpoint base es multilingüe (en-es-it-pt) y puede arrastrar sesgos de sus datos de entrenamiento no documentados.
- Riesgo de alucinación/errores de transcripción: propio de modelos ASR; no se documentan métricas de WER.
- Limitaciones de idioma: el paquete se etiqueta para portugués (`pt`), aunque el checkpoint base también contempla inglés, español e italiano.
- Restricciones de licencia: Apache 2.0 según la model card y los tags, pero se remite a `LICENSE` del modelo base para la licencia upstream; conviene verificar antes de uso comercial.
- La inferencia nativa requiere una build de sherpa-onnx con soporte TinyASR Zipformer (PR 4641); versiones anteriores no lo soportarán.
- No se detallan el número de parámetros, la longitud de contexto acústico ni el rendimiento esperado; cualquier planificación de producción debe validarse con pruebas propias.

## Enlaces
- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-pt-int8
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint base (en-es-it-pt): https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/en-es-it-pt/model.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Soporte TinyASR Zipformer en sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/pull/4641
- Dataset de prueba (Google FLEURS, CC BY 4.0): https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
