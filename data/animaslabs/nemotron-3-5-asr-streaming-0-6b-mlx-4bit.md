# animaslabs/nemotron-3.5-asr-streaming-0.6b-mlx-4bit

## Resumen

Nemotron 3.5 ASR Streaming 0.6B es un modelo de reconocimiento automático del habla (ASR) desarrollado por NVIDIA, distribuido aquí como una conversión cuantizada a 4 bits en formato MLX por animaslabs. Se trata de un modelo de ~638 millones de parámetros basado en una arquitectura FastConformer con decodificador RNNT (Recurrent Neural Network Transducer), diseñado específicamente para transcripción en streaming con latencia controlable mediante modos de lookahead configurables.

El modelo resuelve el problema de la transcripción multilingüe en tiempo real sobre hardware Apple Silicon, gracias a su conversión a MLX y su cuantización selectiva. Soporta 35 idiomas y permite condicionar el idioma de salida o dejar que lo detecte automáticamente, emitiendo etiquetas de idioma por frase. Es relevante para desarrolladores que necesitan ASR de baja latencia en local, sin depender de servicios en la nube, y que trabajan en el ecosistema Apple (MLX).

Esta variante concreta es una cuantización de 4 bits del modelo original de NVIDIA, con las capas lineales del encoder cuantizadas y el resto de componentes (decoder, joint, prompt de idioma) en precisión flotante para preservar la exactitud. El repositorio ocupa 0,7 GB y está pensado para ejecutarse con mlx-audio o mlx-voice-rs.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + RNNT (decoder transducer), cache-aware streaming |
| Parámetros totales | 637.991.968 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana dependiente del modo de streaming) |
| Tipos de cuantización | 4 bits (affine, group size 64) en capas lineales del encoder; resto en punto flotante; matrices LSTM en float32 |
| Idiomas soportados | 35: en, es, de, fr, it, ar, ja, ko, pt, ru, hi, zh, vi, he, nl, cs, da, pl, no, sv, th, tr, bg, el, et, fi, hr, hu, lt, lv, ro, sk, uk, mt, sl |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (layout MLX); incluye tokenizer SentencePiece, vocab.txt, config.json y model_config.yaml |

## Arquitectura y entrenamiento

El modelo original de NVIDIA emplea una arquitectura FastConformer como encoder acústico, combinada con un decodificador RNNT (transducer). La variante aquí presentada es cache-aware streaming, lo que significa que mantiene estado entre fragmentos de audio para permitir transcripción continua con distintos modos de lookahead (por ejemplo, el modo 3 con configuración [56, 13] ofrece la mayor precisión y latencia; existen modos de menor latencia).

La conversión a MLX cuantiza únicamente las capas lineales del encoder a 4 bits con group size 64, dejando el kernel del prompt de idioma, el decoder y el joint sin cuantizar, lo que mantiene la exactitud cerca de la precisión completa. Las matrices de pesos LSTM se conservan en float32. Los datos de entrenamiento del modelo base incluyen NVIDIA Granary, Multilingual LibriSpeech, FLEURS, Common Voice 8.0, VoxPopuli y Europarl, según los datasets declarados en la model card. No se dispone en la información proporcionada de detalles sobre número de tokens, composición exacta del dataset ni si hubo RLHF/DPO.

## Capacidades

- Reconocimiento automático del habla multilingüe en 35 idiomas.
- Transcripción en streaming con latencia configurable mediante modos de lookahead.
- Detección automática de idioma (modo `auto`) con emisión de etiquetas de idioma por frase (por ejemplo, `<de-DE>`), que las librerías compatibles eliminan del texto por defecto.
- Condicionamiento explícito del idioma de salida mediante claves de prompt (por ejemplo, `de-DE` o `de`).
- Salida de texto plano (transcripción), sin capacidades de visión ni audio generativo.
- No soporta tool calling ni razonamiento multi-paso (es un modelo ASR puro).
- Compatible con los runtimes mlx-voice-rs (0.3.0) y mlx-audio (0.5.9); no compatible con parakeet-mlx (0.5.3) por ser cache-aware streaming.

## Casos de uso

- Subtitulado en directo en local: el modelo puede transcribir audio en streaming con baja latencia sobre Apple Silicon, adecuado para generar subtítulos en tiempo real sin enviar audio a la nube.
- Transcripción de reuniones multilingües: con 35 idiomas y detección automática, puede procesar conversaciones donde se alternan idiomas y etiquetar cada frase.
- Dictado por voz en aplicaciones macOS/iOS: integrable vía mlx-audio o mlx-voice-rs para convertir voz a texto en editores y herramientas de productividad.
- Análisis de llamadas de atención al cliente: transcripción por lotes o en streaming de grabaciones para extraer texto indexable, aprovechando el soporte multilingüe.
- Generación de actas y notas: transcripción de audio de reuniones o clases para su posterior resumen con un LLM.
- Procesamiento de audio en el borde (edge): al ocupar 0,7 GB en 4 bits, puede desplegarse en equipos Apple con memoria unificada sin GPU dedicada.
- Accesibilidad: conversión de voz a texto para personas con discapacidad auditiva en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que se verificó la compatibilidad con los runtimes transcribiendo 10 clips de evaluación en 8 idiomas y comparándolos con el modelo original `.nemo`, pero no se aportan cifras de WER ni de latencia.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 0,7 GB; en memoria unificada de Apple se requiere aproximadamente ese orden de magnitud más overhead del runtime.
- GPU recomendadas: hardware Apple Silicon (M1/M2/M3/M4 y posteriores) con memoria unificada; el formato MLX está orientado a estos chips.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente (el tamaño del repo es de 0,7 GB).
- Opciones de despliegue: mlx-audio (Python) y mlx-voice-rs (Rust); no compatible con parakeet-mlx para modelos cache-aware streaming.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del modo de streaming elegido (el modo 3 prioriza precisión y mayor latencia).

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| nemotron-3.5-asr-streaming-0.6b-mlx-4bit (este) | ~638 M | 35 | MLX safetensors 4-bit | openmdw-1.1 | Cache-aware streaming, Apple Silicon |
| nemotron-3.5-asr-streaming-0.6b-mlx-8bit | ~638 M | 35 | MLX safetensors 8-bit | openmdw-1.1 | Misma base, mayor precisión y tamaño |
| nvidia/nemotron-3.5-asr-streaming-0.6b (original) | ~638 M | 35 | NeMo (.nemo) | openmdw-1.1 | Modelo base sin cuantizar |

No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo ASR puro: no genera texto libre, no razona ni soporta tool calling.
- Riesgo de errores de transcripción (WER) en audio con ruido, acentos marcados o solapamiento de hablantes; no se aportan cifras de WER.
- La detección automática de idioma puede fallar en fragmentos cortos o con cambio de idioma intra-frase.
- No compatible con parakeet-mlx 0.5.3 por ser cache-aware streaming.
- La cuantización a 4 bits puede degradar ligeramente la exactitud frente al modelo original o la variante de 8 bits, aunque se preservan decoder y joint en punto flotante.
- Licencia openmdw-1.1: revisar los términos en el enlace de licencia antes de uso comercial.
- No se dispone de información sobre sesgos específicos del modelo en la documentación proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/animaslabs/nemotron-3.5-asr-streaming-0.6b-mlx-4bit
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Variante 8 bits: https://huggingface.co/animaslabs/nemotron-3.5-asr-streaming-0.6b-mlx-8bit
- Repositorio de conversión: https://github.com/animaslabs/mlx-models
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Revisión del modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b/tree/ea30d66debe3740a08b573244286791d423d6b3e
