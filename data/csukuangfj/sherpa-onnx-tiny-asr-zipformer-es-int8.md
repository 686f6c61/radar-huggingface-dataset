# csukuangfj/sherpa-onnx-tiny-asr-zipformer-es-int8

## Resumen
`csukuangfj/sherpa-onnx-tiny-asr-zipformer-es-int8` es un modelo de reconocimiento automático del habla (ASR) en formato ONNX cuantizado a INT8, derivado del checkpoint multilingüe de `TelegramMessenger/TinyASR` (inglés, español, italiano y portugués). Lo publica el mantenedor del ecosistema sherpa-onnx, csukuangfj, y está orientado a la inferencia nativa y embebida en producción con ONNX Runtime. El modelo resuelve transcripción de voz a texto en español manteniendo un huella de memoria reducida, adecuada para dispositivos de gama media y entornos con recursos limitados.

La ficha corresponde a una exportación de un modelo base Zipformer de tamaño "tiny" (los parámetros exactos no están disponibles en la información proporcionada), cuantizado dinámicamente a INT8 y empaquetado en tres grafos ONNX (encoder, decoder y joiner) más un vocabulario `tokens.txt`. Con un tamaño de repositorio de 0,1 GB, está pensado para integrarse en pipelines de ASR en tiempo real. Su relevancia actual reside en que sherpa-onnx acaba de añadir soporte nativo para el zipformer de TinyASR, lo que habilita su uso en streaming y en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (transductor ASR con encoder, decoder y joiner) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de streaming por tramas de audio) |
| Tipos de cuantizacion | INT8 (cuantizacion dinamica de ONNX Runtime a partir de grafos FP32) |
| Idiomas soportados | es (el checkpoint de origen cubre en, es, it, pt; esta exportacion esta orientada a español) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`*.int8.onnx`) + `tokens.txt` |

## Arquitectura y entrenamiento
El modelo es una exportación del checkpoint `en-es-it-pt` de `TelegramMessenger/TinyASR`, con digest SHA-256 `d1e1800a1db4a6ea9c4d1f019bc933efa05076c44087b348a7c77e1a2bc85532`. La arquitectura Zipformer es un transductor de secuencia a secuencia que separa la red en encoder, decoder y joiner, lo que permite decodificar audio en streaming trama a trama. sherpa-onnx exporta los tres componentes mediante `scripts/tiny_asr/export_onnx.py` y aplica cuantización dinámica de ONNX Runtime para generar los ficheros `*.int8.onnx` a partir de los grafos FP32. El `tokens.json` original se convierte a `tokens.txt`.

No se dispone del número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO: esa información no está en la model card. La cuantización dinámica a INT8 reduce el tamaño del repositorio a 0,1 GB y el coste computacional de la inferencia, a cambio de una posible pérdida de precisión frente al checkpoint FP32 original. La inferencia nativa requiere una build de sherpa-onnx con soporte de TinyASR Zipformer (PR 4641).

## Capacidades
- Transcripción de audio a texto en español en modo streaming o por ficheros completos.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Soporte en el runtime nativo sherpa-onnx para los tres grafos exportados (encoder, decoder, joiner).
- Modelo multilingüe en origen (es, en, it, pt) aunque la exportación está configurada para español.
- No dispone de tool calling, function calling ni capacidades de agente o razonamiento multi-step: el modelo es exclusivamente ASR.
- No incorpora visión, audio generativo ni modo de razonamiento.

## Casos de uso
- Transcripción en tiempo real en aplicaciones móviles o de escritorio: el modelo puede integrarse mediante sherpa-onnx en entornos sin GPU, decodificando tramas de audio a medida que llegan gracias a su arquitectura de transductor Zipformer.
- Subtitulado automático de contenido en español: con 0,1 GB de pesos en INT8, cabe en dispositivos de gama media y permite generar subtítulos offline sin enviar audio a la nube.
- Asistentes de voz para atención al cliente: la transcripción local de las intervenciones del usuario puede alimentar a un modelo de lenguaje posterior, reduciendo latencia y costes de API.
- Sistemas de notas y dictado para oficinas: el modelo transcribe audio grabado en español para generar actas o documentos, con inferencia en CPU y sin dependencias externas.
- Análisis de llamadas y compliance: la transcripción batch de grabaciones permite construir índices de búsqueda sobre conversaciones para auditoría o detección de incumplimientos.
- Automatización de accesibilidad: transcripción de mensajes de voz en aplicaciones de mensajería o lectores de pantalla que necesitan pasar audio a texto en español sin conexión.
- Prototipado de pipelines ASR en investigación: su formato ONNX y cuantización INT8 permiten validar modelos Zipformer en entornos embebidos antes de escalar a variantes mayores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Repositorio de 0,1 GB: el modelo INT8 completo ocupa un espacio mínimo en disco y en memoria.
- Inferencia en CPU: al estar exportado a ONNX con cuantización dinámica INT8, puede ejecutarse en CPUs x86 y ARM sin GPU dedicada.
- GPU: no es necesario; si se usa GPU, el modelo cabría en cualquier GPU consumer (RTX 4090, etc.), pero no hay datos de latencia ni throughput específicos.
- Despliegue: sherpa-onnx es el runtime nativo recomendado; también puede ejecutarse con ONNX Runtime directamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No disponible: no se han proporcionado datos de benchmarks ni comparativas con otros modelos ASR Zipformer de tamaño similar en la información disponible. Como referencia estructural, el modelo base es `TelegramMessenger/TinyASR` (multilingüe, FP32); esta exportación es una cuantización INT8 para español y runtime sherpa-onnx.

## Limitaciones y advertencias
- No hay datos públicos de WER ni de rendimiento en benchmarks; la precisión real en español debe validarse con un conjunto de evaluación propio.
- La cuantización dinámica INT8 puede degradar ligeramente la precisión frente al checkpoint FP32 de origen.
- La exportación está orientada al español, aunque el checkpoint base cubre en, it y pt; el comportamiento en otros idiomas dentro de esta ficha no está documentado.
- No es un modelo de propósito general: no genera texto, no hace razonamiento y no soporta tool calling.
- La inferencia nativa requiere una versión de sherpa-onnx con soporte de TinyASR Zipformer (PR 4641); buildes anteriores no lo cargarán.
- La licencia es Apache-2.0, que permite uso comercial; conviene revisar igualmente el `LICENSE` del repositorio y la licencia del modelo base `TelegramMessenger/TinyASR`.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta: el ecosistema de usuarios y la validación comunitaria son todavía muy limitados.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-es-int8
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint de origen (en-es-it-pt): https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/en-es-it-pt/model.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Soporte TinyASR Zipformer en sherpa-onnx (PR 4641): https://github.com/k2-fsa/sherpa-onnx/pull/4641
- Dataset de audio de prueba (Google FLEURS, CC BY 4.0): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/es_419/audio/test.tar.gz
