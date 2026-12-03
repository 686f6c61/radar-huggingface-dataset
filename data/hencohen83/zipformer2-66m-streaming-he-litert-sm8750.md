# hencohen83/zipformer2-66m-streaming-he-litert-sm8750

## Resumen

Zipformer2 66M streaming Hebrew para LiteRT es una conversión del modelo de reconocimiento automático del habla (ASR) en hebreo `ivrit-ai/zipformer2-66m-streaming-he`, desarrollado originalmente por ivrit.ai y Yakov Kolani. El autor de esta ficha, hencohen83, ha convertido los pesos originales en float32 a formato LiteRT (`.tflite`) y los ha compilado de forma anticipada (ahead-of-time) para la NPU del SoC Qualcomm Snapdragon 8 Elite (SM8750), usando LiteRT 2.4.1 y el compilador QAIRT 2.52.0.261104.

El modelo resuelve el problema de ejecutar ASR en hebreo en tiempo real sobre hardware móvil de gama alta, aprovechando la NPU Hexagon V79 en lugar de la CPU. La arquitectura es un transducer Zipformer2 (encoder, decoder y joiner separados) con capacidad de streaming, lo que permite transcripción continua por chunks. El modelo base tiene 66 millones de parámetros y un vocabulario de 1493 tokens.

Es relevante porque demuestra el despliegue de ASR en hebreo directamente en la NPU de un teléfono comercial (validado en un Galaxy S25), con un tamaño total de repo de 0,2 GB y sin dependencia de servidores externos. Los ficheros son una forma modificada del modelo original (convertidos y compilados, no reentrenados), por lo que la autoría intelectual del modelo corresponde a ivrit.ai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2, transducer (encoder + decoder + joiner) con streaming |
| Parametros totales | 66 M (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; procesa chunks de 141 frames de fbank de 80 bandas y avanza 128 frames por chunk |
| Tipos de cuantizacion | no disponible (conversión desde float32; no se documenta cuantización explícita) |
| Idiomas soportados | hebreo (he) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.tflite` (LiteRT): `encoder.tflite` (152,2 MB), `decoder.tflite` (2,2 MB), `joiner.tflite` (1,6 MB), `tokens.txt` (17 KB) |

## Arquitectura y entrenamiento

El modelo es un transducer Zipformer2, una arquitectura de ASR que combina un encoder convolucional-transformer con un decoder predictivo y un joiner que produce la distribución sobre el vocabulario. En esta conversión, la red se ha dividido en tres ficheros TFLite independientes. El encoder acepta `args_0` (141 frames de fbank de 80 bandas) y 98 estados de streaming (`args_1` a `args_98`, inicializados a cero), y devuelve `output_k` como siguiente valor de `args_k`, con `output_0` como salida del encoder; el avance por chunk es de 128 frames. El decoder recibe los dos últimos tokens (inicio con `[-1, 0]`) y el joiner combina un frame del encoder con la salida del decoder. El token en blanco es 0.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos detalles corresponden al modelo base `ivrit-ai/zipformer2-66m-streaming-he`. La innovación técnica de esta ficha es la compilación ahead-of-time para la NPU del SM8750: se convirtió desde `model.pt` del commit `ee769a2a13b887f91572eec349458bfb0fe79e7a` usando los wrappers ONNX de streaming de icefall y `litert-torch` 0.10 de Google, y se compiló con LiteRT 2.4.1 y QAIRT 2.52.0.261104.

## Capacidades

- Reconocimiento automático del habla en hebreo en modo streaming, con procesamiento por chunks de 128 frames.
- Transcripción incremental con estado de streaming persistente entre chunks (98 estados del encoder).
- Ejecución en la NPU Hexagon V79 del Snapdragon 8 Elite (SM8750) mediante LiteRT `CompiledModel`.
- Salida de texto a partir de audio representado como fbank de 80 bandas.
- Validado en un Galaxy S25: en un clip de hebreo de 20 segundos produjo el mismo texto que el mismo checkpoint ejecutado con QNN directamente.
- Uso previsto en la función "Write out my missed pushes" de la aplicación Talk.
- No se documentan capacidades de tool calling, agentes, visión, audio multilingüe ni modo de razonamiento.

## Casos de uso

- Transcripción en tiempo real en aplicaciones móviles: el modelo procesa audio por chunks de 128 frames con estados de streaming, lo que permite mostrar texto conforme se habla en hebreo sin esperar al final de la locución.
- Subtitulado de reuniones y llamadas en hebreo: al ejecutarse en la NPU del teléfono, la transcripción se realiza en el dispositivo, sin enviar audio a servidores externos.
- Dictado por voz en hebreo en apps de notas: el modelo convierte el habla en texto de forma local, con un tamaño de repo de 0,2 GB que cabe en el almacenamiento de un móvil de gama alta.
- Accesibilidad para personas con discapacidad auditiva: transcripción en directo de conversaciones presenciales en hebreo sobre un Galaxy S25 u otro dispositivo con SM8750.
- Recuperación de notificaciones perdidas: es el caso documentado por el autor en la app Talk ("Write out my missed pushes"), donde el modelo transcribe los mensajes de voz acumulados.
- Procesamiento de audio sin conectividad: al no depender de la nube, el modelo es adecuado para entornos con red limitada o para escenarios con requisitos de privacidad estrictos.
- Integración en pipelines de ASR en hebreo sobre Android: mediante LiteRT 2.4.1, la librería de dispatch de Qualcomm y el runtime HTP de QAIRT 2.52 (Hexagon V79).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única validación documentada es cualitativa: en un clip de hebreo de 20 segundos en un Galaxy S25, el texto generado coincidió con el del mismo checkpoint ejecutado con QNN directamente.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para la NPU móvil del Snapdragon 8 Elite (SM8750), no para GPU de escritorio.
- Hardware objetivo: SoC Qualcomm Snapdragon 8 Elite (SM8750) con NPU Hexagon V79. Los ficheros solo funcionan en ese chip.
- Para otros teléfonos, el autor remite a la build de CPU: `hencohen83/zipformer2-66m-streaming-he-litert`.
- Software necesario (no incluido en el repositorio): LiteRT 2.4.1 (`CompiledModel`, NPU), la librería de dispatch LiteRT de Qualcomm y el runtime HTP de QAIRT 2.52 (Hexagon V79).
- GPU de escritorio (A100, H100, RTX 4090): no disponible; no se documenta soporte.
- Opciones de despliegue: LiteRT con `CompiledModel` sobre NPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware | Licencia |
|---|---|---|---|---|---|
| hencohen83/zipformer2-66m-streaming-he-litert-sm8750 (este) | 66 M | no disponible (streaming por chunks) | `.tflite` compilado para NPU | Snapdragon 8 Elite (SM8750) | CC-BY-4.0 |
| hencohen83/zipformer2-66m-streaming-he-litert (build CPU) | 66 M | no disponible (streaming por chunks) | `.tflite` | CPU genérica | CC-BY-4.0 |
| ivrit-ai/zipformer2-66m-streaming-he (modelo base) | 66 M | no disponible (streaming por chunks) | `model.pt` (PyTorch) | CPU/GPU | CC-BY-4.0 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en el Snapdragon 8 Elite (SM8750); no es portable a otros chips ni a GPU de escritorio.
- Requiere software externo no incluido en el repositorio: LiteRT 2.4.1, la librería de dispatch de Qualcomm y el runtime HTP de QAIRT 2.52.
- Solo soporta hebreo; no hay capacidades multilingües documentadas.
- Es una conversión y compilación del modelo base, no un reentrenamiento; los posibles sesgos y errores del modelo original se heredan.
- No se documentan tasas de alucinación ni métricas de error (WER) en la información disponible.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario citar a ivrit.ai y a Yakov Kolani como autores del modelo.
- El modelo está validado con un único clip de 20 segundos en un Galaxy S25; no hay evidencia publicada de robustez en otros dominios acústicos.
- El vocabulario es fijo (1493 tokens) y el token en blanco es 0; cualquier integración debe respetar esa convención.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hencohen83/zipformer2-66m-streaming-he-litert-sm8750
- Modelo base: https://huggingface.co/ivrit-ai/zipformer2-66m-streaming-he
- Build de CPU del mismo autor: https://huggingface.co/hencohen83/zipformer2-66m-streaming-he-litert
