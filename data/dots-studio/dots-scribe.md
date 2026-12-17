# dots-studio/dots.scribe

## Resumen

dots.scribe es un modelo de reconocimiento automático del habla (ASR) con diarización de hablantes y atribución de hablante, desarrollado por dots studio. Está construido como un fine-tuning del modelo multimodal Qwen3-Omni-30B-A3B-Instruct (arquitectura MoE de 30 mil millones de parámetros totales y 3 mil millones activos) y se especializa en conversaciones multiturno con solapamiento de voces, el clásico problema del "cocktail party".

Su propuesta diferencial es priorizar la detección de habla solapada: en lugar de descartar interrupciones, devuelve segmentos concurrentes separados con atribución de hablante, marcas temporales y transcripción, todo en un único objeto JSON validado. En el benchmark ciego CHiME-8 NOTSOFAR-1 (160 sesiones de reunión, canal único) reporta un 91,90 % de recuerdo de solapamiento sostenido (`SOR@0.6s`) con un 5,43 % de `DER@0.25s` y un 23,25 % de `tcp@5s`, sin ventanas deslizantes ni diarizadores externos.

Es relevante ahora porque cubre un hueco que los sistemas ASR end-to-end habituales dejan abierto: las reuniones reales con cross-talk, donde los modelos convencionales pierden entre el 15 % y el 80 % del habla solapada. El modelo se distribuye con licencia Apache 2.0 y soporte de vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen3-Omni MoE Thinker), fine-tuning para ASR con diarizacion |
| Parametros totales | 30B (heredados del modelo base Qwen3-Omni-30B-A3B-Instruct) |
| Parametros activos | 3B (MoE, segun el sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y FP8 (checkpoints separados: `dots.scribe` y `dots.scribe-fp8`) |
| Idiomas soportados | Chino (zh), ingles (en); la model card menciona ademas cantonés y code-switching en una sola pasada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (via Transformers); compatible con vLLM 0.32.0 |

## Arquitectura y entrenamiento

dots.scribe parte de Qwen3-Omni-30B-A3B-Instruct, un modelo multimodal con arquitectura MoE (30B totales, 3B activos) cuyo componente "Thinker" procesa audio y texto. Sobre esa base, dots studio aplica un fine-tuning orientado a ASR con atribución de hablante y detección de solapamiento, manteniendo el pipeline de audio del modelo original.

La innovación técnica principal es TM2S (temporal grounding): el modelo inserta anclas temporales en texto plano (segundos) dentro del span de tokens de audio, lo que proporciona referencias temporales densas a lo largo de ventanas largas sin necesidad de ventanas deslizantes. La salida se contrata como un JSON estricto con el esquema `{speaker_count, segments[]}`, con exportadores integrados a RTTM, SRT y VTT. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) en chino e inglés, con mención de cantonés y code-switching en una sola pasada.
- Diarización de hablantes integrada (quién habla y cuándo), sin diarizador externo.
- Atribución de hablante por segmento (speaker-attributed ASR).
- Detección de habla solapada de alto recuerdo: segmentos concurrentes separados y con solapamiento temporal, en lugar de descartar el cross-talk.
- Anclaje temporal denso mediante TM2S (anclas en segundos dentro del span de audio).
- Salida JSON estricta y validada, con exportación a RTTM, SRT y VTT.
- Procesamiento end-to-end de ventanas largas sin ventanas deslizantes.
- Despliegue unificado en vLLM 0.32.0 (BF16 y FP8 con el mismo lanzador); backend Transformers opcional.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Actas de reuniones multipartito: el modelo transcribe y diariza reuniones de 10+ minutos con cross-talk, devolviendo quién habló, cuándo y qué dijo en un JSON con marcas temporales, lo que permite generar actas estructuradas sin post-procesado de diarización.
- Subtitulado con atribución de hablante: la exportación nativa a SRT y VTT con etiquetas de hablante permite generar subtítulos listos para publicar en vídeos de entrevistas, paneles o podcasts con varias voces.
- Análisis de llamadas de atención al cliente: al separar segmentos solapados y atribuir cada intervención a un hablante, facilita el cálculo de métricas de interrupción, tiempos de habla por agente y calidad de la conversación.
- Investigación en diarización y ASR solapado: el benchmark CHiME-8 NOTSOFAR-1 y las seis particiones bilingües (AMI, AliMeeting, AISHELL-4) lo convierten en una línea base reproducible para medir `SOR@0.6s`, `DER@0.25s` y `tcp@5s`.
- Generación de transcripciones para entornos con ruido y micrófono único: el modelo está evaluado en canal único ciego, por lo que es adecuado para grabaciones de sala con un solo micro sin array de micrófonos.
- Pipelines de cumplimiento y archivo: la salida RTTM es el formato estándar de evaluación de diarización, lo que facilita integrar las transcripciones en sistemas de auditoría o archivo con marcas temporales verificables.
- Transcripción bilingüe chino-inglés con cambio de código: útil en equipos o eventos donde los hablantes alternan idiomas dentro de la misma intervención.

## Benchmarks y rendimiento

Evaluación end-to-end sin ventanas deslizantes ni diarizadores externos. `SOR@0.6s` mide la fracción de intervalos de solapamiento de ≥600 ms recuperados con ≥50 % de cobertura temporal; `DER@0.25s` es la tasa de error de diarización con tolerancia de 0,25 s; `tcp@5s` es la tasa de confusión de hablante con ventana de 5 s.

| Benchmark | SOR@0.6s (↑) | DER@0.25s (↓) | tcp@5s (↓) |
|---|---|---|---|
| CHiME-8 NOTSOFAR-1 (ciego, canal único, 160 sesiones) | 91,90 % (otros: 19,6 %–85,4 %) | 5,43 % | 23,25 % |
| 6 particiones de reuniones bilingües (AMI, AliMeeting, AISHELL-4; 2.359 clips) | 84,57 % (otros: 17,2 %–63,5 %) | 6,28 % | 14,62 % |

La model card indica que estos resultados corresponden a la evaluación original; no se detallan los modelos comparados individualmente ni sus cifras completas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 30B parámetros totales y 3B activos, en BF16 el peso completo ronda los 60 GB; el checkpoint FP8 reduce aproximadamente a la mitad. Estas cifras son estimaciones por tamaño de parámetros, no datos publicados en la model card.
- GPU recomendadas: el checkpoint FP8 está pensado para "GPU compatible" (la model card no especifica cuáles); por tamaño, encajan A100 80 GB, H100 80 GB y GPUs con ≥40 GB en FP8.
- GPU de consumo: no se documenta soporte en RTX 4090 (24 GB) ni en GPUs de menor VRAM; el tamaño del modelo lo hace inviable en configuraciones de consumo típicas sin cuantización adicional no publicada.
- Despliegue: vLLM 0.32.0 con el lanzador TM2S (BF16 y FP8); backend Transformers opcional. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota importante: los pesos BF16 están pendientes de subida según la model card; para ejecutar el modelo ahora hay que usar el checkpoint FP8.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas detalladas con modelos concretos de la misma categoría (ASR con diarización end-to-end). La model card solo indica rangos agregados de "otros" modelos en los benchmarks: 19,6 %–85,4 % de `SOR@0.6s` en CHiME-8 NOTSOFAR-1 y 17,2 %–63,5 % en las seis particiones bilingües, sin identificar qué sistemas componen ese grupo. Como referencia estructural, el modelo base es Qwen3-Omni-30B-A3B-Instruct (misma arquitectura MoE 30B/3B activos, licencia y disponibilidad no verificadas en esta información).

## Limitaciones y advertencias

- Los pesos BF16 no están subidos todavía; solo el checkpoint FP8 está disponible para ejecución inmediata.
- Cobertura lingüística limitada: la metadata declara chino e inglés; el cantonés y el code-switching se mencionan en la model card, pero no hay evaluación publicada para ellos.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación en transcripción: no cuantificado en la información disponible; como todo ASR generativo, conviene validar en dominios ruidosos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-Omni-30B-A3B-Instruct tiene su propia licencia que debe verificarse por separado.
- La model card advierte de que los resultados de benchmark describen la evaluación original y que el recuento de hablantes (speaker count) tiene matices no detallados en el texto disponible.
- La página de demo y el informe técnico están marcados como "coming soon", por lo que no hay documentación técnica adicional publicada.
- El repo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un lanzamiento muy reciente y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dots-studio/dots.scribe
- Checkpoint FP8: https://huggingface.co/dots-studio/dots.scribe-fp8
- Colección en Hugging Face: https://huggingface.co/collections/dots-studio/dotsscribe
- Repositorio GitHub: https://github.com/studio-dots-ai/dots.scribe
- Documentación de uso: https://github.com/studio-dots-ai/dots.scribe/blob/main/docs/USAGE.md
- README en chino: https://github.com/studio-dots-ai/dots.scribe/blob/main/README_zh.md
- Web de dots studio: https://studio.dots.ai/
- Licencia: https://huggingface.co/dots-studio/dots.scribe/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
