# csukuangfj/sherpa-onnx-tiny-asr-zipformer-it

## Resumen

`sherpa-onnx-tiny-asr-zipformer-it` es una exportación a ONNX del modelo de reconocimiento automático del habla TinyASR de Telegram Messenger, en su variante Zipformer, orientada al idioma italiano. El autor de la conversión es csukuangfj, mantenedor del ecosistema sherpa-onnx (proyecto de k2-fsa), y el artefacto deriva del checkpoint multilingüe en inglés, español, italiano y portugués publicado en formato safetensors dentro del repositorio `TelegramMessenger/TinyASR`.

El paquete contiene los tres grafos propios de una arquitectura Zipformer transducer (encoder, decoder y joiner) en versión FP32 y con cuantización dinámica a int8 generada por ONNX Runtime. El objetivo es ofrecer inferencia local de ASR en italiano sin dependencias de Python pesadas, integrándose en el runtime sherpa-onnx mediante la build que añade soporte nativo para TinyASR Zipformer.

Su relevancia radica en que permite desplegar reconocimiento de voz en dispositivos con recursos limitados (móviles, Raspberry Pi, navegadores mediante WebAssembly) con una huella de disco de 0,5 GB en el repositorio y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer transducer (encoder, decoder y joiner) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 e int8 (cuantizacion dinamica con ONNX Runtime) |
| Idiomas soportados | Italiano (el checkpoint base cubre inglés, español, italiano y portugués) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`*.onnx` en FP32 y `*.int8.onnx` cuantizados), tokenizador en `tokens.txt` |

## Arquitectura y entrenamiento

El modelo es un transducer de reconocimiento del habla basado en Zipformer, la variante de encoder con bloques jerárquicos de atención y downsampling progresivo que sustituye al conformador clásico en las recetas de k2-fsa. La conversión exporta por separado encoder, decoder y joiner mediante el script `scripts/tiny_asr/export_onnx.py` del repositorio sherpa-onnx, y genera las variantes int8 a partir de los grafos FP32 usando la cuantización dinámica de ONNX Runtime.

El checkpoint de origen es el archivo `en-es-it-pt/model.safetensors` del repositorio `TelegramMessenger/TinyASR`, con digest SHA-256 `d1e1800a1db4a6ea9c4d1f019bc933efa05076c44087b348a7c77e1a2bc85532`. La model card no documenta el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o ajuste fino supervisado. El tokenizador original (`tokens.json`) se convierte a `tokens.txt`, el formato que consume sherpa-onnx.

## Capacidades

- Reconocimiento automático del habla en tiempo real en italiano, con salida de transcripción.
- Soporte nativo en el runtime sherpa-onnx mediante la build que incluye TinyASR Zipformer (PR 4641 del repositorio k2-fsa/sherpa-onnx).
- Inferencia local sin Python, con opciones de despliegue en C++, Android, iOS, WebAssembly y Python bindings.
- Ejecución offline y en entornos de baja latencia al ser un modelo compacto de tipo Tiny.
- No incluye, según la información disponible, capacidades de visión, tool calling, agentes, traducción directa ni diálogo multi-turno: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción de voz en aplicaciones móviles italianas: el paquete ONNX se integra con las builds de sherpa-onnx para Android e iOS, permitiendo dictado y subtitulado sin enviar audio a la nube.
- Subtitulado en directo de vídeo para contenido en italiano: el encoder Zipformer procesa chunks de audio de forma continua y puede alimentar un pipeline de generación de subtítulos con baja latencia.
- Asistentes de voz embebidos en dispositivos con pocos recursos: gracias a los archivos int8 y a una huella de repositorio de 0,5 GB, encaja en Raspberry Pi o SoCs ARM para comandos por voz en italiano.
- Aplicaciones web de dictado en el navegador: la exportación ONNX permite ejecutar el modelo sobre WebAssembly con ONNX Runtime Web, sin backend de servidor.
- Telefonía y atención al cliente: transcripción de llamadas en italiano para análisis posterior de calidad o indexación de conversaciones, al funcionar offline y sin coste por petición.
- Etiquetado de corpus de audio italiano: uso batch para generar transcripciones preliminares en proyectos de investigación, que después se revisan manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de WER, CER ni comparativas con otros modelos; tampoco se detallan cifras de latencia o throughput.

## Requisitos de hardware

- VRAM/GPU: el modelo está diseñado para inferencia en CPU; no se especifican requisitos de GPU en la documentación disponible.
- Memoria en disco: 0,5 GB para el repositorio completo; las variantes int8 reducen notablemente el consumo frente a los grafos FP32.
- Cabe en GPU de consumo (RTX 4090, RTX 3060, etc.) y en hardware integrado, aunque no es su escenario previsto.
- Despliegue: runtime sherpa-onnx (C++, Python, Android, iOS, WebAssembly) con la build que incorpora soporte TinyASR Zipformer; también es posible cargar los `.onnx` con ONNX Runtime directamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `csukuangfj/sherpa-onnx-tiny-asr-zipformer-it` | Zipformer transducer ONNX | Italiano (base en/es/it/pt) | Apache 2.0 | ONNX FP32 e int8 | Exportación sherpa-onnx del checkpoint TinyASR |
| `TelegramMessenger/TinyASR` (checkpoint base en/es/it/pt) | TinyASR Zipformer | Inglés, español, italiano, portugués | Apache 2.0 | safetensors | Modelo de origen, sin exportación ONNX |
| Otros modelos sherpa-onnx (p. ej. Zipformer italianos) | Zipformer | Italiano | Apache 2.0 | ONNX | Disponibles en el catálogo de sherpa-onnx; no se dispone de comparativas numéricas |

No hay cifras de benchmarks publicadas para este artefacto que permitan comparar rendimiento frente a alternativas.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en italiano; no se debe asumir buen comportamiento en otros idiomas aunque el checkpoint base sea multilingüe.
- No hay benchmarks publicados que avalen la precisión (WER) en italiano; conviene validar antes de usarlo en producción.
- La cuantización int8 puede degradar ligeramente la precisión frente a FP32; se recomienda comparar ambos grafos en el caso de uso concreto.
- Requiere una build de sherpa-onnx que incluya el soporte TinyASR Zipformer (PR 4641); las versiones anteriores no cargarán correctamente el modelo.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o solapamiento de hablantes, como en cualquier modelo ASR.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el `LICENSE` del repositorio y las condiciones del modelo base `TelegramMessenger/TinyASR`.
- El audio de ejemplo citado en la model card proviene de Google FLEURS (CC BY 4.0), lo que impone atribución si se reutiliza.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-it
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint en/es/it/pt: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/en-es-it-pt/model.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- PR de soporte TinyASR Zipformer: https://github.com/k2-fsa/sherpa-onnx/pull/4641
- Dataset de ejemplo (Google FLEURS, italiano): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/it_it/audio/test.tar.gz
