# alphaedge-ai/whisper-medium-asm-16384

## Resumen

whisper-medium-asm-16384 es una versión "trimmed" (podada) del modelo openai/whisper-medium, desarrollada por alphaedge-ai y optimizada específicamente para el idioma asamés (código ISO `as`). El modelo reduce el vocabulario original de Whisper de 51.865 a 16.384 tokens mediante la técnica de trimming descrita por Loïck Bourdois en el blog de Hugging Face, lo que supone una reducción del 68,41% en el tamaño del vocabulario y del 4,76% en el número total de parámetros (de 763.857.920 a 727.525.376).

El objetivo es mantener un rendimiento similar al modelo original en asamés con una huella de memoria significativamente menor, a costa de degradar el rendimiento en otros idiomas cuyos tokens fueron eliminados del vocabulario. Es un modelo de reconocimiento automático del habla (ASR) basado en la arquitectura encoder-decoder de Whisper, con una ventana de contexto de audio de 30 segundos (estándar de la familia Whisper) y licencia Apache 2.0.

Su relevancia radica en que permite desplegar ASR en asamés en entornos con recursos limitados, con un repositorio de 1,5 GB y compatibilidad con la librería `transformers` y endpoints de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 727.525.376 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio estándar de Whisper: 30 s) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización posterior no documentada) |
| Idiomas soportados | Asamés (`as`) únicamente (optimizado para este idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de openai/whisper-medium: un transformer encoder-decoder con 24 capas de encoder y 24 de decoder, entrenado originalmente por OpenAI sobre 680.000 horas de audio débilmente supervisado (paper arXiv:2212.04356). Sobre esa base, alphaedge-ai aplica trimming de vocabulario: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del asamés y eliminar los no utilizados, reduciendo el vocabulario de 51.865 a 16.384 tokens.

No se documenta en la información disponible si hubo reentrenamiento adicional, fine-tuning o ajuste de los embeddings tras el trimming. La relación con el modelo base se marca como `quantized` en los metadatos del Hub, aunque la técnica aplicada es poda de vocabulario más que cuantización numérica.

## Capacidades

- Reconocimiento automático del habla (transcripción) en asamés.
- Traducción de voz a texto hacia inglés (tarea estándar de Whisper, aunque no verificada específicamente en esta versión podada).
- Procesamiento de audio a 16 kHz, con ventana de 30 segundos por segmento.
- Compatible con el pipeline `automatic-speech-recognition` de `transformers`.
- Soporte de endpoints de inferencia (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de audio en asamés para medios locales: el modelo convierte grabaciones de radio, podcasts o vídeos en asamés a texto con una huella de memoria reducida, adecuado para despliegues en servidores modestos.
- Subtitulado automático de contenido audiovisual en asamés: integrable en pipelines de postproducción para generar subtítulos con la ventana de 30 segundos de Whisper.
- Archivado y búsqueda de documentos orales: transcripción de entrevistas, actas o grabaciones históricas en asamés para indexación y búsqueda textual posterior.
- Asistentes de voz regionales: componente ASR en aplicaciones de atención al ciudadano o servicios públicos en Assam, donde el asamés es el idioma principal.
- Investigación lingüística y corpus: generación de transcripciones para estudios de fonética o construcción de corpus en asamés, aprovechando la reducción de parámetros para experimentos rápidos.
- Despliegue en dispositivos con recursos limitados: al reducir el vocabulario un 68,41%, el modelo ocupa menos memoria que whisper-medium original, lo que facilita su uso en entornos con GPU de gama media o incluso CPU para lotes pequeños.
- Integración en pipelines de accesibilidad: transcripción de audio en asamés para generar texto accesible en aplicaciones educativas o administrativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,9 GB solo para pesos (727,5 M de parámetros), más overhead de activaciones y buffers de audio; en fp16/bf16, aproximadamente 1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en fp16 (RTX 3050, RTX 4060, T4); para fp32, se recomienda al menos 6-8 GB (RTX 3060, RTX 4070).
- Cabe en GPU de consumo: sí, en tarjetas consumer con 4 GB o más en fp16.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face (tag `endpoints_compatible`); no se documenta soporte explícito de vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Contexto de audio |
|---|---|---|---|---|---|
| whisper-medium-asm-16384 | 727.525.376 | 16.384 | Asamés | Apache 2.0 | 30 s |
| openai/whisper-medium | 763.857.920 | 51.865 | Multilingüe (99 idiomas) | Apache 2.0 | 30 s |
| whisper-medium (versiones trimmed para otros idiomas) | ~727 M | 16.384 | Un idioma específico | Apache 2.0 | 30 s |

La principal diferencia frente a openai/whisper-medium es el vocabulario reducido y la especialización en asamés, con una reducción del 4,76% en parámetros y del 68,41% en vocabulario. Frente a otras versiones trimmed del mismo autor o de la comunidad, el rendimiento depende del idioma objetivo; no hay datos comparativos publicados en la información disponible.

## Limitaciones y advertencias

- El modelo está optimizado únicamente para asamés; el rendimiento en otros idiomas puede degradarse significativamente porque se eliminaron tokens de sus vocabularios.
- Riesgo de alucinación en transcripciones con audio ruidoso o fuera de dominio, inherente a la familia Whisper.
- No se documenta reentrenamiento tras el trimming, por lo que los embeddings de tokens eliminados y la adaptación al asamés pueden no estar perfectamente calibrados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Whisper tiene sus propios términos que conviene revisar.
- Ventana de audio limitada a 30 segundos por segmento; audios más largos requieren segmentación.
- No se han publicado benchmarks que validen el rendimiento real en asamés frente al modelo original.
- El modelo tiene muy pocas descargas (24) y ningún like, lo que sugiere una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-medium-asm-16384
- Modelo base: https://huggingface.co/openai/whisper-medium
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Whisper: https://arxiv.org/abs/2212.04356
