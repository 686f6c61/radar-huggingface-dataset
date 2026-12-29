# csukuangfj/sherpa-onnx-tiny-asr-zapformer-kk-int8

## Resumen
`sherpa-onnx-tiny-asr-zapformer-kk-int8` es una conversión a ONNX cuantizado en int8 de TinyASR en su variante Zapformer para kazajo (código de idioma `kk`), publicada por `csukuangfj` a partir del checkpoint kazajo-kirguís de `TelegramMessenger/TinyASR`. El problema que resuelve es el reconocimiento automático del habla (ASR) en kazajo con un modelo ligero y empaquetado para inferencia local mediante `sherpa-onnx`, sin necesidad de dependencias de PyTorch.

La exportación genera tres grafos ONNX (`*.int8.onnx`) correspondientes al encoder, el decoder y el joiner, cuantizados dinámicamente con ONNX Runtime, junto con un `tokens.txt` derivado del `tokens.json` original. El repositorio ocupa aproximadamente 0,1 GB, lo que facilita el despliegue en dispositivos con recursos limitados.

Es relevante ahora para desarrolladores que necesitan un ASR de bajo coste para kazajo, un idioma poco cubierto por los modelos comerciales, ejecutable sobre CPU con cuantización int8 y bajo licencia GPL-3.0. No se publican detalles de arquitectura interna, tamaño de parámetros ni longitud de contexto en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (variante Zapformer de TinyASR, sin detalles en la información disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (cuantización dinámica con ONNX Runtime) |
| Idiomas soportados | kazajo (`kk`); el checkpoint de origen cubre kazajo y kirguís |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`*.int8.onnx` para encoder, decoder y joiner) |

## Arquitectura y entrenamiento
El modelo procede de `TelegramMessenger/TinyASR`, un ASR ligero en su variante Zapformer. La tarjeta de modelo no describe en detalle la arquitectura interna; se sabe que el checkpoint original se distribuye con encoder, decoder y joiner, lo que indica un esquema de reconocimiento de tipo CTC/transducer o similar, pero no se confirma en la información proporcionada.

El entrenamiento original corresponde al checkpoint kazajo-kirguís de TinyASR (float32), con digest SHA-256 `6748de2ff5ff57b2bd66dd311b00f47c011f0611f72989808fcb1d1514f58bb3`. La conversión a ONNX se realiza con `scripts/tiny_asr/export_onnx.py` de `sherpa-onnx`, que exporta los tres subgrafos y aplica cuantización dinámica int8 sobre los grafos FP32. No hay información sobre número de tokens de entrenamiento, composición del dataset, RLHF o técnicas de optimización adicionales.

## Capacidades
- Reconocimiento automático del habla monolingüe en kazajo.
- Conversión de audio en formato PCM de 16 bits a transcripciones de texto mediante los grafos ONNX.
- Inferencia ligera orientada a CPU gracias a la cuantización int8.
- Integración directa con el runtime `sherpa-onnx` (encoder, decoder, joiner + `tokens.txt`).
- No se documentan capacidades de traducción, diarización, puntuación, streaming incremental, tool calling ni agentes.

## Casos de uso
- Transcripción local en kazajo para aplicaciones de escritorio y móviles: los grafos ONNX int8 son ejecutables con el runtime `sherpa-onnx` sin PyTorch, lo que permite transcripciones sin conexión en dispositivos de recursos limitados.
- Subtitulación de contenido en kazajo: el modelo convierte audio PCM de 16 bits (como el referenciado de Google FLEURS) en texto, adecuado para pipelines de subtitulación por lotes.
- Indexación y búsqueda de audio en archivos en kazajo: la transcripción previa permite construir índices de texto sobre grabaciones existentes.
- Trabajo de campo e investigación lingüística: grabaciones de corpus en kazajo pueden transcribirse localmente sin enviar audio a servicios en la nube.
- Integración en herramientas de accesibilidad para hablantes de kazajo, con ASR ejecutándose en el dispositivo.
- Preprocesado para entrenamiento de modelos de voz o de texto en kazajo: generar transcripciones preliminares de corpus de audio antes de anotaciones manuales.
- Evaluación comparativa de ASR ligero en CPUs: el formato ONNX int8 facilita mediciones de latencia y carga en hardware modesto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; al tratarse de una cuantización int8 de un modelo ligero y ejecutable en CPU, el consumo es reducido, pero la tarjeta no publica cifras concretas.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (no se especifica un requisito mínimo de GPU; el formato ONNX int8 está orientado a ejecución en CPU).
- Opciones de despliegue: `sherpa-onnx` (runtime principal del formato); inference con ONNX Runtime directamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sherpa-onnx-tiny-asr-zapformer-kk-int8` | no disponible | no disponible | sin benchmarks | GPL-3.0 | ONNX int8, vía sherpa-onnx |
| `TelegramMessenger/TinyASR` (checkpoint original `kk-ky`) | no disponible | no disponible | no disponible | no disponible en esta ficha | safetensors float32 |
| Otros ASR de sherpa-onnx | no disponible | no disponible | no disponible | variable | ONNX |

La comparativa con otros modelos ASR ligeros para lenguas turquicas (por ejemplo, wav2vec2 o Whisper basados en kk) no puede elaborarse con datos concretos: no se dispone de parámetros ni resultados de benchmarks en la información proporcionada.

## Limitaciones y advertencias
- Licencia GPL-3.0: implica obligaciones de copyleft para obras derivadas distribuidas; revisar implicaciones antes de uso comercial propietario.
- Sin benchmarks publicados: el rendimiento real en kazajo no está documentado en la tarjeta.
- Modelo monolingüe en kazajo: no está pensado para otros idiomas.
- La cuantización dinámica int8 puede introducir pequeñas pérdidas de precisión respecto al checkpoint FP32.
- Sin información sobre sesgos, tasas de alucinación ni limitaciones de longitud de audio.
- Requiere audio en formato PCM de 16 bits y conocimiento del `tokens.txt` generado para la decodificación.
- Fecha de creación muy reciente y sin descargas ni valoraciones: el modelo no ha sido validado por la comunidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-kk-int8
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint kazajo-kirguís: https://huggingface.co/TelegramMessenger/TinyASR/tree/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/kk-ky
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Audio de prueba (Google FLEURS, kk_kz): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/kk_kz/audio/test.tar.gz
- Licencia CC BY 4.0 de FLEURS: https://creativecommons.org/licenses/by/4.0/
