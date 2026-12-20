# dots-studio/dots.scribe

## Resumen

dots.scribe es un modelo de reconocimiento automático del habla (ASR) con diarización de hablantes desarrollado por dots-studio, orientado específicamente a conversaciones con solapamiento de voces ("cocktail party"). Se construye como un fine-tuning del modelo multimodal Qwen/Qwen3-Omni-30B-A3B-Instruct, por lo que hereda su arquitectura MoE de tipo Thinker, con 31.719.205.488 parámetros totales y un tamaño de repositorio de 63,5 GB en precisión BF16.

Su aportación principal es priorizar la detección de habla solapada: en lugar de descartar las interrupciones, devuelve segmentos concurrentes con atribución de hablante, marcas temporales y transcripción en un único objeto JSON validado. En el benchmark ciego CHiME-8 NOTSOFAR-1 (160 sesiones, canal único) reporta un 91,90 % de recuerdo de solapamiento sostenido (`SOR@0.6s`) y un 5,43 % de `DER@0.25s`, cifras que sus autores sitúan entre 21 y 67 puntos por encima de modelos end-to-end comparables.

El modelo está publicado bajo licencia Apache 2.0, con checkpoints BF16 y FP8, soporte de vLLM 0.32.0 y salidas exportables a JSON, RTTM, SRT y VTT. Está pensado para actas de reuniones, subtitulado y análisis de audio multihablante en chino, inglés, cantonés y cambio de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-Omni MoE Thinker (transformer multimodal con mezcla de expertos) |
| Parametros totales | 31.719.205.488 (~31,7 mil millones) |
| Parametros activos | no disponible (la nomenclatura A3B del modelo base sugiere ~3 mil millones activos, dato no confirmado en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y FP8 (checkpoints publicados); otras cuantizaciones no disponibles |
| Idiomas soportados | zh, en (la model card menciona además cantonés y cambio de código en la misma pasada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers; también ejecutable en vLLM) |

## Arquitectura y entrenamiento

dots.scribe parte de Qwen/Qwen3-Omni-30B-A3B-Instruct mediante fine-tuning. La arquitectura subyacente es un modelo multimodal de tipo Mezcla de Expertos (MoE) con el componente Thinker de Qwen3-Omni, que procesa audio y texto y genera la salida estructurada. Sobre esa base, dots-studio introduce TM2S (anclas temporales en texto plano en segundos dentro del tramo de tokens de audio), que proporciona referencias temporales densas a lo largo de ventanas largas sin necesidad de ventanas deslizantes ni diarizadores externos.

El entrenamiento se orienta a la detección explícita de habla concurrente: el modelo emite segmentos solapados en el tiempo con atribución de hablante, en lugar de fusionar o descartar el cross-talk. La evaluación se realizó de extremo a extremo sobre el conjunto de test ciego de canal único CHiME-8 NOTSOFAR-1 y sobre seis divisiones de reuniones bilingües (AMI, AliMeeting, AISHELL-4) con 2.359 grabaciones, que cubren clips cortos (≤60 s) y formato largo (10+ min). No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla multihablante con diarización integrada en una sola pasada.
- Detección de habla solapada de alto recuerdo: captura hablantes concurrentes como segmentos separados y solapados en el tiempo (91,90 % de `SOR@0.6s` en CHiME-8 NOTSOFAR-1).
- ASR con atribución de hablante (speaker-attributed ASR): devuelve quién habló, cuándo y qué dijo.
- Anclaje temporal TM2S: referencias temporales en segundos embebidas en el tramo de tokens de audio.
- Salida JSON estricta y validada con el esquema `{speaker_count, segments[]}`.
- Exportadores integrados a RTTM, SRT y VTT.
- Soporte multilingüe en chino, inglés, cantonés y cambio de código en una misma pasada.
- Procesamiento de audio de formato corto y largo (clips ≤60 s y reuniones de 10+ min) sin ventanas deslizantes.
- Compatibilidad con vLLM 0.32.0 para despliegue unificado de los checkpoints BF16 y FP8, y backend opcional de Transformers.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni modo de razonamiento explícito.

## Casos de uso

- Actas de reuniones multihablante: el modelo transcribe y diariza reuniones de 10+ minutos en una sola pasada, devolviendo segmentos con hablante y marcas temporales en JSON; es adecuado porque evita ventanas deslizantes y diarizadores externos, y mantiene el recuerdo de interrupciones (84,57 % de `SOR@0.6s` en las seis divisiones de reuniones bilingües).
- Subtitulado y transcripción para publicación: los exportadores integrados a SRT y VTT permiten generar subtítulos con identificación de hablante directamente desde la salida del modelo, sin postprocesado adicional.
- Análisis de reuniones con solapamiento intenso (salas de conferencias, mesas redondas): al detectar explícitamente el habla concurrente, el modelo conserva las interrupciones que otros sistemas end-to-end descartan, lo que resulta crítico para actas fieles en debates.
- Atención al cliente y centros de llamadas: la ASR con atribución de hablante permite separar agente y cliente en grabaciones con solapamiento y generar transcripciones etiquetadas por rol para auditoría y control de calidad.
- Investigación en procesamiento de audio: el benchmark CHiME-8 NOTSOFAR-1 y la métrica `SOR@0.6s` propuesta por los autores lo convierten en una referencia para evaluar detección de solapamiento en condiciones de cocktail party.
- Pipelines de datos para entrenamiento de modelos de voz: la salida JSON estricta con hablante, tiempos y texto facilita la generación de corpus etiquetados a partir de grabaciones reales en chino, inglés y cantonés.
- Documentación de juicios, entrevistas y focus groups: la salida RTTM y JSON permite reconstruir quién dijo qué y cuándo, con marcas temporales densas gracias a TM2S.

## Benchmarks y rendimiento

Evaluación end-to-end sin ventanas deslizantes ni diarizadores externos, según la model card:

| Benchmark | Overlap Recall (`SOR@0.6s↑`) | `DER@0.25s↓` | `tcp@5s↓` |
|---|---|---|---|
| CHiME-8 NOTSOFAR-1 (ciego, canal único, 160 sesiones) | 91,90 % (otros modelos: 19,6 %–85,4 %) | 5,43 % | 23,25 % |
| 6 divisiones de reuniones bilingües (AMI, AliMeeting, AISHELL-4; 2.359 clips) | 84,57 % (otros modelos: 17,2 %–63,5 %) | 6,28 % | 14,62 % |

La métrica `SOR@0.6s` (Sustained Overlap Recall) mide la proporción de intervalos de habla solapada de ≥600 ms recuperados con ≥50 % de cobertura temporal. No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K, ni una comparativa nominal con los modelos competidores citados en el rango.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 31,7 mil millones de parámetros, el checkpoint BF16 (63,5 GB de repositorio) requiere del orden de 60–70 GB de VRAM; el checkpoint FP8 reduce aproximadamente a la mitad, en torno a 30–35 GB.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, encajan GPU de centro de datos como A100 80 GB o H100; el checkpoint FP8 podría caber en GPU de 40–48 GB.
- GPU de consumo: el checkpoint BF16 no cabe en GPU de consumo de 24 GB (RTX 4090); el FP8 tampoco cabe holgadamente en 24 GB. No se documentan cuantizaciones de menor precisión (GGUF, AWQ, GPTQ).
- Opciones de despliegue: vLLM 0.32.0 (launcher unificado para BF16 y FP8 con TM2S) y backend opcional de Transformers. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos nominales de los modelos competidores en la información proporcionada; la model card solo indica rangos agregados de otros sistemas end-to-end.

| Modelo | Parámetros | Contexto | Overlap Recall (`SOR@0.6s`) | DER | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| dots.scribe | 31,7 mil millones (MoE) | no disponible | 91,90 % (CHiME-8 NOTSOFAR-1) | 5,43 % | Apache 2.0 | Hugging Face, vLLM |
| Otros modelos end-to-end (sin identificar) | no disponible | no disponible | 19,6 %–85,4 % | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como modelo generativo de audio a texto, puede producir transcripciones incorrectas en audio ruidoso o con acentos no representados en el entrenamiento.
- Limitaciones de idioma: el soporte declarado se limita a chino, inglés, cantonés y cambio de código; no hay datos sobre otros idiomas.
- Variabilidad por precisión y runtime: la propia model card advierte de que el número de hablantes y las marcas temporales pueden variar según la precisión del checkpoint y el entorno de ejecución; recomienda registrar ambos al comparar resultados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-Omni-30B-A3B-Instruct debe verificarse por separado para confirmar compatibilidad de licencias en producción.
- Requisitos de hardware elevados: 63,5 GB de repositorio en BF16 y ausencia de cuantizaciones ligeras documentadas limitan el despliegue en GPU de consumo.
- Madurez: el informe técnico figura como "coming soon" y el modelo tiene pocas descargas (383) y 12 likes en el momento de la consulta, por lo que la validación comunitaria es todavía escasa.

## Enlaces

- Hugging Face: https://huggingface.co/dots-studio/dots.scribe
- Checkpoint FP8: https://huggingface.co/dots-studio/dots.scribe-fp8
- Colección dots.scribe: https://huggingface.co/collections/dots-studio/dotsscribe
- Repositorio GitHub: https://github.com/studio-dots-ai/dots.scribe
- Documentación de uso: https://github.com/studio-dots-ai/dots.scribe/blob/main/docs/USAGE.md
- Demo interactiva: https://studio-dots-ai.github.io/dots.scribe/
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Web de dots studio: https://studio.dots.ai/
- Licencia: https://huggingface.co/dots-studio/dots.scribe/blob/main/LICENSE
