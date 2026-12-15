# anira-project/nemotron-3.5-asr-streaming-int4

## Resumen

Nemotron 3.5 ASR Streaming 0.6B (int4) es un modelo de reconocimiento automático del habla (ASR) en streaming, exportado a ONNX y cuantizado a int4, publicado por el proyecto anira como réplica del export de onnx-community del modelo base de NVIDIA. Emplea una arquitectura híbrida compuesta por un encoder FastConformer cache-aware, una red de predicción RNNT basada en LSTM y una red conjunta (joint network), con 0,6 mil millones de parámetros en su versión original. El modelo está pensado para transcripción incremental de audio: procesa bloques de 560 ms (9 tramas de arrastre más 56 nuevas, con log-mel de 128 bandas a 16 kHz y hop de 10 ms) manteniendo cachés de estado entre pasos.

Su relevancia radica en que permite ASR de baja latencia en local, con un peso de repositorio de 0,8 GB y una licencia permisiva (OpenMDW 1.1), lo que facilita su integración en aplicaciones de escritorio, móviles o edge sin depender de servicios en la nube. El modelo base declara soporte para 40 idiomas mediante un identificador de idioma (`lang_id`) que se pasa al encoder en cada paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer cache-aware + decoder RNNT (LSTM) + joint network |
| Parametros totales | 0,6 B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (streaming por bloques de 560 ms; caché de 24 capas x 56 x 1024) |
| Tipos de cuantizacion | int4 (export ONNX) |
| Idiomas soportados | 40 (segun model card del modelo base); lista concreta no disponible |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | ONNX (encoder.onnx, decoder.onnx, joint.onnx con ficheros .data externos) |

## Arquitectura y entrenamiento

El modelo sigue el esquema RNNT (Recurrent Neural Network Transducer) de NVIDIA Nemotron: un encoder FastConformer con atención cache-aware que procesa tramas log-mel de 128 bandas a 16 kHz y mantiene dos cachés (`cache_last_channel` de forma [1, 24, 56, 1024] y `cache_last_time` de forma [1, 24, 1024, 8]) para conservar contexto entre pasos de streaming. El decoder es una red de predicción LSTM con estado (`h_in`, `c_in` de forma [2, 1, 640]) que genera `decoder_output` de dimensión 640, y la joint network combina salidas de encoder y decoder para producir logits sobre un vocabulario de 13.088 tokens (con índice 13087 reservado para el token blank).

La exportación a ONNX e int4 proviene del repositorio onnx-community/nemotron-3.5-asr-streaming-0.6b-onnx-int4 (commit 8364d9e), que a su vez deriva de nvidia/nemotron-3.5-asr-streaming-0.6b (commit ea30d66). Este mirror de anira reorganiza los ficheros ONNX en un subdirectorio `onnx/` y omite el `silero_vad.onnx` original, ya que anira gestiona el VAD por separado con anira-project/silero-vad. No se dispone de detalles sobre el dataset de entrenamiento, número de tokens, composición ni si se aplicó RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en streaming con latencia de bloque de 560 ms.
- Transcripción incremental con estado persistente entre pasos (cachés de atención y estado LSTM).
- Soporte multilingüe declarado para 40 idiomas mediante el parámetro `lang_id`.
- Detección de fin de emisión y emisión de tokens blank mediante la joint network.
- Integración con la librería anira para pipelines de audio en tiempo real.
- Compatible con el ecosistema ONNX Runtime para despliegue multiplataforma.
- No soporta tool calling, agentes, visión ni otras modalidades: es un modelo exclusivamente de ASR.

## Casos de uso

- Subtitulado en directo de videollamadas o retransmisiones: el encoder cache-aware procesa bloques de 560 ms manteniendo contexto, lo que permite generar subtítulos con latencia inferior a un segundo en aplicaciones de streaming.
- Asistentes de voz en local para escritorio o móvil: con 0,8 GB de pesos int4 y ONNX Runtime, el modelo cabe en dispositivos sin GPU dedicada y evita enviar audio a la nube.
- Transcripción de reuniones con separación por hablante: combinado con un VAD (como anira-project/silero-vad) y segmentación por turnos, el modelo transcribe cada intervención en tiempo real.
- Dictado por voz en editores o IDEs: la latencia por bloque y el tamaño reducido permiten integrar dictado continuo en aplicaciones de escritorio con retroalimentación casi inmediata.
- Atención al cliente con transcripción en vivo: el soporte de 40 idiomas vía `lang_id` permite enrutar llamadas multilingües y generar transcripciones para sistemas de análisis posteriores.
- Indexación y búsqueda de audio archivado: el modelo puede transcribir grabaciones por lotes usando los mismos ficheros ONNX, alimentando un índice de texto para búsqueda semántica.
- Sistemas embebidos y edge computing: la cuantización int4 reduce el consumo de memoria y ancho de banda, facilitando su despliegue en dispositivos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,8 GB en int4; en ejecución se añaden las cachés del encoder (24 x 56 x 1024 y 24 x 1024 x 8 por flotante) y el estado LSTM, por lo que se estima un uso de memoria en torno a 1-1,5 GB en CPU o GPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo es lo bastante pequeño para ejecutarse en GPUs de gama baja o incluso en CPU.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores; también en CPU moderna con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (nativo, Python, C++, móvil), librería anira (wrapper oficial del proyecto), y cualquier runtime compatible con ONNX (por ejemplo, ejecución en navegador con ONNX Runtime Web).
- Latencia y throughput estimados: no disponibles; la latencia mínima está acotada por el tamaño de bloque de 560 ms del encoder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Licencia | Disponibilidad |
|---|---|---|---|---|
| anira-project/nemotron-3.5-asr-streaming-int4 | 0,6 B (int4) | Streaming por bloques de 560 ms | OpenMDW 1.1 | Hugging Face (ONNX) |
| nvidia/nemotron-3.5-asr-streaming-0.6b | 0,6 B | Streaming, 40 idiomas | OpenMDW 1.1 | Hugging Face |
| onnx-community/nemotron-3.5-asr-streaming-0.6b-onnx-int4 | 0,6 B (int4) | Streaming, incluye Silero VAD | Metadatos: mit / NVIDIA Open Model License | Hugging Face (ONNX) |
| Whisper (variantes small/medium) | 244 M - 769 M | No streaming nativo (ventana de 30 s) | MIT | Hugging Face, múltiples runtimes |

El modelo de anira es esencialmente idéntico al export de onnx-community, con la diferencia de que reorganiza los ficheros y delega el VAD a un repositorio separado. Frente a Whisper, la principal ventaja es el streaming nativo con estado cacheado y un peso menor en int4; la desventaja es una menor disponibilidad de benchmarks públicos comparativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de un modelo entrenado por NVIDIA, puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: los modelos RNNT pueden generar transcripciones plausibles en segmentos con ruido o silencio; se recomienda combinar con VAD para filtrar audio no vocal.
- Limitaciones de contexto o idioma: el streaming por bloques de 560 ms implica que la calidad puede degradarse en audio con cambios bruscos de idioma o hablante; la lista concreta de los 40 idiomas no está disponible en la información proporcionada.
- Restricciones de licencia: OpenMDW 1.1 es una licencia permisiva, pero conviene revisar sus términos exactos en openmdw.ai antes de uso comercial; el repositorio de onnx-community declara metadatos distintos (mit y NVIDIA Open Model License), por lo que este mirror sigue la licencia del modelo base.
- Caveats para producción: el repositorio no incluye el VAD original, por lo que hay que integrar anira-project/silero-vad por separado; la cuantización int4 puede introducir una ligera pérdida de precisión frente al modelo en punto flotante; no se han publicado métricas de WER en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anira-project/nemotron-3.5-asr-streaming-int4
- Modelo base de NVIDIA: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Export ONNX int4 de onnx-community: https://huggingface.co/onnx-community/nemotron-3.5-asr-streaming-0.6b-onnx-int4
- Repositorio de anira: https://github.com/anira-project/anira
- Catálogo y wrapper de modelos de anira: https://github.com/anira-project/models
- VAD de anira: https://huggingface.co/anira-project/silero-vad
- Texto de la licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio moonshine (origen del audio de prueba): https://github.com/moonshine-ai/moonshine
