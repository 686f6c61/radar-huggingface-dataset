# FluidInference/cohere-transcribe-2.0-nano-coreml

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automático del habla (ASR) de 450 millones de parámetros desarrollado por Cohere Labs y publicado bajo licencia Apache 2.0. Esta ficha concreta corresponde a la conversión a Core ML realizada por FluidInference para su uso con FluidAudio, un runtime de audio pensado para el ecosistema Apple (iOS, macOS, Neural Engine). El modelo original se publicó el 7 de diciembre de 2026 y esta conversión se subió el mismo día, lo que indica una adopción inmediata por parte de la comunidad.

El modelo resuelve transcripción de voz a texto en 14 idiomas con detección automática de idioma, soporte de transcripción literal (verbatim) o limpia, y ventanas de audio de hasta 35 segundos. La arquitectura combina un encoder FastConformer con un decoder de 4 capas con atención GQA (grouped-query attention) y caché KV estática de 256 posiciones, lo que lo hace adecuado para inferencia de baja latencia en dispositivos.

La relevancia de esta ficha radica en que ofrece una ruta de despliegue nativa en Apple Silicon: pesos en INT8 (per-channel) o FP16, cabezas de alineación para timestamps a nivel de palabra y variantes corregidas para el Neural Engine. Es una opción práctica para aplicaciones de dictado, subtitulado y asistentes de voz que necesiten ejecutarse localmente sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer + decoder transformer de 4 capas con GQA y caché KV estática (256 slots) |
| Parametros totales | 450 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 35 s (3500 frames mel de 10 ms; 438 frames de encoder) |
| Tipos de cuantizacion | INT8 per-channel (encoder q8), FP16 (encoder f16), FP16 (decoder), FP32 (cabezas de alineación) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlmodelc` / `.mlpackage`) |

## Arquitectura y entrenamiento

El modelo original sigue una arquitectura encoder-decoder para ASR. El encoder es un FastConformer que procesa log-mel de 128 bins (ventana de 25 ms, hop de 10 ms, preénfasis 0.97, normalización por característica sobre los frames válidos) y produce estados ocultos proyectados a 1024 dimensiones, con una reducción temporal de 8x (de 3500 frames mel a 438 frames de encoder). El decoder es un transformer de 4 capas con atención GQA que genera tokens autorregresivamente usando una caché KV estática de 256 posiciones, lo que permite decodificación incremental eficiente en Core ML.

La conversión a Core ML no modifica los pesos de Cohere salvo en precisión: el encoder q8 usa pesos INT8 per-channel con activaciones FP16, y el decoder se mantiene en FP16. Se incluyen cabezas adicionales de alineación (CTC con 14.965 clases a 80 ms y detección de límites de palabra a 10 ms) que permiten timestamps a nivel de palabra mediante alineamiento forzado sobre las probabilidades CTC. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

Una innovación técnica destacable es la variante v3 del encoder y v4 del decoder, que sustituyen la operación `pow` por `mul` para el cuadrado de RMSNorm, evitando un fallo reportado en el Neural Engine de algunos chips (M2 Pro, macOS 15.6) donde `pow` en FP16 devuelve 1.0 para entradas pequeñas y produce decodificación incorrecta en ANE. FluidAudio carga estas variantes por defecto.

## Capacidades

- Transcripción de voz a texto en 14 idiomas con detección automática de idioma.
- Modo de transcripción literal (verbatim) o limpia (clean), seleccionable.
- Timestamps a nivel de palabra mediante cabezas CTC y de límites de palabra.
- Procesamiento de ventanas de audio de hasta 35 segundos por pasada.
- Tokenizador SentencePiece de 16.384 entradas con byte fallback (`<0xNN>`).
- Alineamiento forzado con `torchaudio.functional.forced_align` sobre log-probabilidades CTC.
- Ejecución en Neural Engine, GPU o CPU mediante Core ML.
- No se menciona soporte de tool calling, agentes ni otras modalidades (visión, audio además de ASR).

## Casos de uso

- Dictado por voz en aplicaciones iOS y macOS: el modelo cabe en el Neural Engine con el encoder INT8 (345 MB) y el decoder FP16 (160 MB), permitiendo transcripción local con baja latencia y sin enviar audio a la nube.
- Subtitulado automático de vídeo: las cabezas de alineación generan timestamps a nivel de palabra (resolución de 10 ms para límites y 80 ms para CTC), lo que permite sincronizar subtítulos con precisión en 14 idiomas.
- Asistentes de voz en tiempo real: la ventana de 35 s y la caché KV estática de 256 posiciones permiten decodificación incremental adecuada para interacción conversacional.
- Transcripción de reuniones y notas de voz: el modo limpio elimina muletillas y el modo verbatim conserva el texto exacto, útil para actas o análisis lingüístico.
- Aplicaciones de accesibilidad: conversión de voz a texto en dispositivo para personas con discapacidad auditiva, sin dependencia de conectividad.
- Procesamiento por lotes en servidores Apple Silicon: el formato Core ML permite ejecutar la transcripción en Mac con GPU o ANE para pipelines de archivado de audio multilingüe.
- Análisis de centros de llamadas: la detección de idioma y los timestamps por palabra facilitan la segmentación y el análisis de conversaciones en varios idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: encoder INT8 345 MB + decoder FP16 160 MB + cabezas de alineación FP32 51 MB (aproximadamente 556 MB en total para la variante q8). La variante FP16 del encoder ocupa 685 MB.
- GPU recomendadas: no aplica en el sentido tradicional; el modelo está optimizado para Apple Silicon (Neural Engine, GPU y CPU integradas). En Mac con chip M-series se ejecuta de forma nativa.
- Cabe en hardware de consumo: sí, en cualquier dispositivo Apple compatible con iOS 17 / macOS 14 o superior, incluidos iPhone y iPad recientes.
- Opciones de despliegue: Core ML a través de FluidAudio (`CoherePipeline` con `model: .transcribe2Nano`) o carga directa de los `.mlmodelc` siguiendo el contrato de entrada/salida documentado.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota: en algunos Neural Engine (M2 Pro, macOS 15.6) las variantes antiguas (`cohere_encoder`, `cohere_encoder_v2`, `cohere_decoder_cache_external_v3`) decodifican incorrectamente; usar las variantes v3/v4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (Core ML) | 450 M | 35 s de audio | 14 | Apache 2.0 | Core ML |
| Cohere Transcribe 2.0 Nano (original) | 450 M | 35 s de audio | 14 | Apache 2.0 | safetensors (no confirmado) |
| cohere-transcribe-03-2026-coreml | no disponible | no disponible | no disponible | no disponible | Core ML |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Ventana máxima de 35 segundos por pasada; audios más largos requieren segmentación.
- El modelo base puede presentar sesgos lingüísticos y de acento no documentados en la información disponible.
- Riesgo de alucinación en audio con ruido, silencios largos o habla solapada, habitual en modelos ASR.
- La detección de idioma puede fallar en fragmentos cortos o con cambio de idioma dentro de la ventana.
- Las variantes antiguas del encoder y decoder fallan en algunos Neural Engine; es necesario usar las variantes v3/v4 o forzar GPU/CPU.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base original.
- No se documentan limitaciones específicas de idioma más allá de la lista de 14 idiomas soportados.
- El tokenizador de alineación usa BPE sobre texto con casefold y NFKC; diferencias de normalización pueden afectar los timestamps.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/FluidInference/cohere-transcribe-2.0-nano-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio FluidAudio: https://github.com/FluidInference/FluidAudio
- Conversión relacionada: https://huggingface.co/FluidInference/cohere-transcribe-03-2026-coreml
- Issues de FluidAudio mencionados: #1237, #1242
