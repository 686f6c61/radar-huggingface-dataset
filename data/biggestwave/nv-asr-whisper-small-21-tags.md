# BiggestWave/NV-ASR-Whisper-Small-21-Tags

## Resumen

NV-ASR-Whisper-Small-21-Tags es un modelo de reconocimiento automático del habla (ASR) desarrollado por BiggestWave, obtenido mediante ajuste fino del checkpoint `openai/whisper-small`. Su particularidad es que no se limita a transcribir palabras: en una sola pasada genera texto con etiquetas en línea que describen características paralingüísticas y eventos no verbales (susurros, risas, llanto, gritos, toses, suspiros, canto, etc.), siguiendo el esquema WESR-21 de 21 etiquetas.

El modelo es bilingüe inglés-chino, con enrutamiento automático de idioma o selección explícita, y mantiene el tamaño compacto de Whisper-small (aproximadamente 241,8 millones de parámetros), lo que permite ejecutarlo en hardware modesto. Su relevancia radica en que integra transcripción y etiquetado acústico en un único modelo, sin necesidad de un segundo tagger ni de un pipeline de postprocesado.

La ficha se basa únicamente en la información publicada en Hugging Face y en la model card del autor; los datos no presentes se indican como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de tipo Whisper (fine-tuning de `openai/whisper-small`) |
| Parámetros totales | 241.779.456 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de Whisper-small; no se especifica en la model card) |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Inglés (en) y chino (zh), con enrutamiento automático o selección explícita |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |
| Tamaño del repositorio | 1,0 GB |
| Pipeline | automatic-speech-recognition |
| Modelo base | openai/whisper-small |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder diseñado para ASR, y lo ajusta con un vocabulario ampliado: se añaden tokens dedicados para las etiquetas paralingüísticas WESR-21, de modo que la transcripción y la predicción de etiquetas se entrenan conjuntamente. El entrenamiento refuerza con peso extra los tokens de etiqueta y de frontera, y aplica muestreo equilibrado entre fuentes y etiquetas.

Los datos de entrenamiento son corpus curados de habla y eventos vocales en inglés y chino que cubren habla susurrada, canto, habla gritada o airada, llanto/risa y eventos no verbales, junto con anclas de ASR limpio procedentes de corpus públicos. La aumentación es "veraz": los ejemplos sintéticos concatenan únicamente enunciados completos o eventos aislados reales del mismo idioma o eventos neutros al idioma, y las etiquetas siempre coinciden con el audio, sin fronteras de span fabricadas.

Como innovación destacable, el autor aplica un *checkpoint soup*: promedia varios checkpoints ajustados de iteraciones sucesivas en un único conjunto de pesos para estabilizar el comportamiento en la cola larga de etiquetas. No se documentan datos sobre número total de tokens de entrenamiento ni sobre uso de RLHF o DPO.

## Capacidades

- Transcripción ASR en inglés y chino con etiquetado paralingüístico integrado en una sola pasada.
- Detección de 6 spans continuos: `<singing>`, `<whispering>`, `<crying>`, `<shouting>`, `<laughing>`, `<panting>`.
- Detección de 15 eventos discretos: `[cough]`, `[laughs]`, `[sigh]`, `[clear_throat]`, `[cry]`, `[scream]`, `[inhale]`, `[breathing]`, `[crowd_laughter]`, `[chuckle]`, `[exhale]`, `[giggle]`, `[roar]`, `[shout]`, `[sobbing]`.
- Enrutamiento automático de idioma EN/ZH o selección explícita.
- Salida en texto plano con etiquetas en línea, compatible con la API estándar de `transformers`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio de salida ni modo de razonamiento.

## Casos de uso

- Transcripción enriquecida de entrevistas y podcasts: el modelo añade marcas de risa, suspiro, tos o canto directamente en la transcripción, lo que permite indexar y buscar por estilo de habla sin un pipeline adicional.
- Accesibilidad y subtitulado: generar subtítulos que indiquen no solo lo que se dice sino cómo se dice (susurros, gritos), útil para contenido audiovisual.
- Análisis de llamadas de atención al cliente: detectar tono gritado o susurrado y eventos como toses o suspiros para enrutar o priorizar revisiones de calidad.
- Moderación de contenido en audio: identificar gritos, llanto o gritos de multitud como señales de alerta en plataformas de audio en directo.
- Investigación en habla paralingüística: servir como línea base reproducible sobre WESR-Bench para comparar detectores de eventos no verbales.
- Transcripción de contenido musical o vocal: marcar tramos cantados (`<singing>`) en grabaciones para separar voz hablada de voz cantada.
- Pipelines de datos para entrenamiento de ASR: anotar corpus con etiquetas de estilo y eventos para filtrar o ponderar datos de entrenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre WESR-Bench congelado (927 enunciados, inglés y chino, 2,29 h), con selección automática de idioma EN/ZH, beam search de 5 haces y supresión de los marcadores inestables `laughing` y `breathing`:

| Métrica | Valor |
|---|---|
| Combined micro-F1 | 0,6649 (precisión 0,7817 / recall 0,5785) |
| Span continuo (ángulo) micro-F1 | 0,6717 |
| Evento discreto (corchete) micro-F1 | 0,2921 |
| Combined F1 inglés | 0,6575 |
| Combined F1 chino | 0,6689 |
| WER sin etiquetas, inglés | 16,98 % |
| WER sin etiquetas, chino | 18,34 % |
| Referencia greedy: combined micro-F1 | 0,6597 |
| Referencia greedy: WER EN / ZH | 18,84 % / 19,36 % |

Rendimiento por etiqueta (mejor ajuste):

| Etiqueta | Tipo | F1 | Estado |
|---|---|---:|---|
| singing | span | 0,883 | fuerte |
| whispering | span | 0,774 | fuerte |
| crying | span | 0,657 | bueno |
| cough | point | 0,636 | bueno |
| sigh | point | 0,462 | moderado |
| laughs | point | 0,426 | moderado |
| clear_throat | point | 0,329 | moderado |
| scream | point | 0,300 | débil |
| cry | point | 0,268 | débil |
| inhale | point | 0,160 | débil |
| shouting | span | 0,129 | recall bajo |
| laughing / breathing | span / point | — | suprimidas en la decodificación recomendada (inestables) |
| panting, crowd_laughter, sobbing, roar, shout, chuckle, giggle, exhale | — | — | no soportadas de forma fiable todavía |

No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, al no ser un modelo de texto generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 241,8 millones de parámetros, la inferencia en fp32 ocupa aproximadamente 1 GB de pesos, y en fp16/bf16 alrededor de 0,5 GB, más el overhead de activaciones y audio.
- GPU recomendadas: no se especifican en la model card; por tamaño, cabe en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, y también en GPUs de datacenter (A100, H100) sin necesidad de ellas.
- Cabe en GPU de consumo: sí, por el tamaño compacto del modelo base Whisper-small.
- Opciones de despliegue: la model card muestra uso con la API de `transformers` (`WhisperForConditionalGeneration` y `WhisperProcessor`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, ni la disponibilidad de pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia estructural, el modelo base es `openai/whisper-small` (241 millones de parámetros, licencia MIT, ASR multilingüe sin etiquetado paralingüístico); NV-ASR-Whisper-Small-21-Tags hereda ese tamaño y añade etiquetado WESR-21 en inglés y chino. No se dispone de datos comparativos con otros sistemas de etiquetado paralingüístico.

## Limitaciones y advertencias

- El rendimiento en eventos discretos es bajo (micro-F1 0,2921) y muchas etiquetas no son fiables todavía: panting, crowd_laughter, sobbing, roar, shout, chuckle, giggle y exhale.
- `laughing` y `breathing` son inestables y la decodificación recomendada las suprime; el usuario debe aplicar ese filtrado si quiere reproducir los resultados publicados.
- El recall combinado (0,5785) es notablemente inferior a la precisión (0,7817), por lo que se esperan falsos negativos en etiquetas.
- El WER sin etiquetas es de 16,98 % en inglés y 18,34 % en chino, superior al de Whisper-small estándar en condiciones limpias; el modelo prioriza el etiquetado.
- Solo soporta inglés y chino; no hay evidencia de generalización a otros idiomas.
- No se documentan sesgos específicos, pero al estar entrenado con corpus curados de habla y eventos vocales, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación en audio ambiguo o con ruido, habitual en modelos Whisper; no se documenta evaluación en condiciones adversas.
- Licencia MIT: permite uso comercial con atribución, sin restricciones adicionales documentadas.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, sin evidencia de adopción en producción.

## Enlaces

- Hugging Face: https://huggingface.co/BiggestWave/NV-ASR-Whisper-Small-21-Tags
- Modelo base: https://huggingface.co/openai/whisper-small
- Model card en chino (referenciada en el README): README.zh.md dentro del repositorio del modelo
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
