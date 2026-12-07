# GetmanY1/wav2vec2-base-fi-conf015-filter

## Resumen

wav2vec2-base-fi-conf015-filter es un modelo base de representación del habla (speech SSL) para finés, desarrollado por Yaroslav Getman y colaboradores del grupo de investigación en tecnología del habla de la Universidad Aalto (autores del artículo "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL"). Se trata de un checkpoint wav2vec 2.0 Base de 95 millones de parámetros entrenado de forma auto-supervisada sobre un corpus masivo de audio de archivo de televisión y radio finlandesa, complementado con VoxPopuli, el corpus del Parlamento finlandés y Lahjoita puhetta.

El modelo no es un sistema de reconocimiento automático del habla (ASR) listo para usar: es un extractor de representaciones acústicas que debe afinarse sobre habla transcrita para tareas downstream. Su interés particular es que forma parte de un ablation de filtrado de datos: este checkpoint corresponde concretamente al filtrado por confianza de ASR con umbral τ = −0.15, que retuvo el 66 % de los datos deduplicados (588K horas). Existe para comparar el efecto del filtrado con los demás checkpoints del estudio, no como modelo de uso general.

La relevancia actual reside en la escala del preentrenamiento (cientos de miles de horas de audio real de broadcast) y en la evidencia empírica sobre cómo el filtrado por confianza afecta al WER tras el ajuste fino. El autor recomienda explícitamente usar los modelos principales del artículo para uso general y reservar este checkpoint para experimentos de comparación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 Base (transformer, 12 capas, dimensión 768, FFN 3072) |
| Parametros totales | 95.044.608 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio a 16 kHz, ventana dependiente de la implementación; el paper no especifica límite explícito) |
| Tipos de cuantizacion | no disponible (safetensors en fp32; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | fi (finés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) y checkpoint.pt original de fairseq |

## Arquitectura y entrenamiento

wav2vec 2.0 Base es un transformer de 12 capas con dimensión oculta 768 y FFN de 3072, que aprende representaciones del habla mediante auto-supervisión: enmascaramiento de latentes en el espacio continuo y una pérdida contrastiva sobre representaciones cuantizadas. El modelo consume audio mono a 16 kHz con `do_normalize=False` y produce representaciones contextualizadas por frame; no incluye tokenizador ni cabeza CTC, por lo que no genera texto directamente.

El preentrenamiento se realizó sobre 588K horas (66 % del corpus deduplicado) procedentes del archivo de radio y televisión de la Agencia Finlandesa de Arte y Cultura (KUVI, antes KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandés y Lahjoita puhetta. Todo el audio pasó por detección de actividad de voz (VAD) y deduplicación basada en transcripciones, seguido de un filtrado por confianza de ASR con umbral τ = −0.15. El entrenamiento consistió en 125K actualizaciones con learning rate 6e-4, usando aproximadamente 3 minutos de audio por GPU en 512 GPUs. El código y las configuraciones están disponibles en el repositorio aalto-speech/large-scale-monolingual-speech-foundation-models.

La innovación metodológica del trabajo es el estudio sistemático del filtrado de datos a gran escala: comparar VAD + deduplicación, identificación de idioma y varios umbrales de confianza de ASR, midiendo el WER tras ajuste fino. Este checkpoint concreto representa el punto τ = −0.15 del ablation.

## Capacidades

- Extracción de representaciones acústicas auto-supervisadas del habla en finés (features por frame).
- Base para ajuste fino en ASR (requiere añadir cabeza CTC o módulo de decodificación y entrenar con habla transcrita).
- Base para otras tareas de habla: reconocimiento de emociones, identificación de hablante, detección de palabras clave, clasificación de audio, según el ajuste fino.
- No incluye generación de texto, tool calling, agentes ni razonamiento multi-step.
- No soporta visión, audio generativo ni modo thinking.
- Capacidad multilingüe limitada al finés (entrenado solo con datos en fi).
- No dispone de tokenizador ni de cabeza de clasificación preentrenada.

## Casos de uso

- Investigación en filtrado de datos para SSL: usar este checkpoint junto a los demás del ablation (τ = −0.30, −0.25, −0.20, −0.10, identificación de idioma, sin filtro) para reproducir la Figura 1 del paper y analizar el impacto del umbral en el WER.
- Ajuste fino para ASR en finés: añadir una cabeza CTC y entrenar sobre habla transcrita (por ejemplo, Common Voice fi, FLEURS fi o el propio corpus del Parlamento) para obtener un sistema de transcripción; el modelo parte de representaciones entrenadas con 588K horas de audio real de broadcast.
- Transcripción de archivos audiovisuales finlandeses: ajustar el modelo sobre material de archivo de radio y televisión permite construir sistemas de transcripción adaptados al dominio de broadcast, con vocabulario y acústica propios de ese registro.
- Reconocimiento de habla en entornos con ruido y variabilidad de canal: el preentrenamiento con audio de broadcast (múltiples micrófonos, condiciones heterogéneas) proporciona robustez inicial frente a dominio cruzado, útil tras ajuste fino en dominios específicos.
- Sistemas de subtitulado y accesibilidad: servir como encoder acústico en pipelines de subtitulado automático para contenido en finés, combinado con un decoder de lenguaje entrenado por separado.
- Investigación comparativa de arquitecturas SSL: al ser un wav2vec 2.0 Base estándar con pesos públicos en safetensors y fairseq, facilita la comparación con HuBERT, WavLM o XLS-R en tareas de habla finlandesa.
- Extracción de embeddings para búsqueda por voz o agrupación de hablantes: usar las representaciones del modelo como features para clustering y recuperación, sin necesidad de ajuste fino supervisado en todos los casos.

## Benchmarks y rendimiento

Resultados de WER (%) en validación tras ajuste fino sobre el conjunto transcrito de 4.6K horas (Figura 1 del paper). LP = Lahjoita puhetta, FP = Finnish Parliament, CV = Common Voice. Este modelo corresponde a la fila Confidence τ = −0.15.

| Filtro de datos de preentrenamiento | Retenido | LP | FP | CV | FLEURS |
|---|---|---|---|---|---|
| Ninguno (VAD + deduplicación) | 100% | 22.57 | 16.19 | 14.59 | 13.65 |
| Identificación de idioma | 73% | 20.49 | 15.49 | 12.24 | 12.45 |
| Confianza, τ = −0.30 | 78% | 21.52 | 18.75 | 12.92 | 13.00 |
| Confianza, τ = −0.25 | 76% | 20.50 | 15.14 | 12.70 | 12.59 |
| Confianza, τ = −0.20 | 72% | 20.00 | 15.37 | 12.00 | 12.64 |
| **Confianza, τ = −0.15 (este modelo)** | 66% | 19.94 | 14.89 | 11.78 | 11.81 |
| Confianza, τ = −0.10 | 53% | 19.92 | 14.34 | 11.70 | 11.67 |

El modelo queda a menos de 0.1 puntos de WER del mejor umbral (τ = −0.10) en LP, FP y CV, y a 0.14 puntos en FLEURS, reteniendo 13 puntos porcentuales más de datos que τ = −0.10. No se han publicado en la información disponible resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K, que no aplican a un modelo de habla.

## Requisitos de hardware

- VRAM para inferencia: el modelo tiene 95M parámetros; en fp32 ocupa aproximadamente 0.38 GB de pesos, y en fp16 unos 0.19 GB. Con activaciones y overhead de framework, una GPU consumer de 4-8 GB es suficiente para inferencia.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia (RTX 3050, RTX 4060, RTX 4090, A100, H100). Para ajuste fino sobre corpus grandes, se recomienda A100/H100 o GPUs con 24 GB o más.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con 4 GB o más; incluso en CPU es viable para inferencia de audio corto.
- Opciones de despliegue: transformers (Wav2Vec2Model / Wav2Vec2FeatureExtractor), fairseq (checkpoint original), y exportación a ONNX. No hay soporte documentado específico para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo generativo de texto.
- Latencia y throughput: no disponibles en la información proporcionada. El coste depende de la longitud del audio y del backend; para audio de broadcast de larga duración se recomienda segmentar por VAD antes de la extracción de features.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / datos | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GetmanY1/wav2vec2-base-fi-conf015-filter | 95M | 588K h de audio finlandés filtrado (τ = −0.15) | fi | apache-2.0 | Hugging Face |
| wav2vec2-base (Facebook/Meta, original) | 95M | 960 h de LibriSpeech (inglés) | en | apache-2.0 | Hugging Face |
| XLS-R (wav2vec 2.0 multilingüe, Meta) | 300M–2B | 436K h en 128 idiomas | multilingüe (incluye fi) | apache-2.0 | Hugging Face |
| WavLM Base (Microsoft) | 94M | 960 h de LibriSpeech + datos de denoising | en | MIT | Hugging Face |

La comparación directa con modelos SSL multilingües como XLS-R es la más relevante para finés: XLS-R cubre finés dentro de su mezcla multilingüe, mientras que este checkpoint está especializado monolingüemente con datos de broadcast finlandeses. No se dispone en la información proporcionada de comparaciones de WER entre este modelo y XLS-R o WavLM sobre los mismos conjuntos de evaluación finlandeses.

## Limitaciones y advertencias

- No es un modelo de ASR listo para usar: carece de tokenizador y de cabeza CTC; requiere ajuste fino supervisado para producir transcripciones.
- Sesgos de dominio: el preentrenamiento se basa en audio de broadcast de archivo (radio y televisión), lo que puede introducir sesgos hacia registros formales, locutores profesionales y condiciones acústicas de estudio; el rendimiento puede degradarse en habla espontánea, dialectos o entornos ruidosos no representados.
- Riesgo de alucinación: no aplica directamente al ser un encoder, pero los sistemas ASR construidos sobre él pueden producir transcripciones incorrectas en segmentos de baja calidad acústica.
- Limitación idiomática: entrenado exclusivamente con datos en finés; su uso en otros idiomas requiere reentrenamiento o ajuste fino sustancial.
- Restricciones de licencia: apache-2.0 permite uso comercial y modificación, pero se recomienda revisar las licencias de los corpus de origen (KUVI, VoxPopuli, Parlamento finlandés, Lahjoita puhetta) por si imponen condiciones adicionales sobre los datos subyacentes.
- Checkpoint de ablation: el propio autor indica que para uso general deben preferirse los modelos principales del artículo; este checkpoint existe para comparación experimental.
- Sin datos publicados de robustez frente a ruido, acentos o habla infantil en la información disponible.
- La fecha de creación del repositorio (2026) y el identificador arXiv (2610.13102) figuran tal cual en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-base-fi-conf015-filter
- Colección de modelos wav2vec2 en finés del autor: https://huggingface.co/collections/GetmanY1/wav2vec2-fi-471k
- Artículo: From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL: Confidence Filtering and Architectural Analysis at Scale — https://arxiv.org/abs/2610.13102
- Código y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
