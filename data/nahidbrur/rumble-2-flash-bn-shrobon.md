# nahidbrur/Rumble-2-Flash-bn-Shrobon

## Resumen

Rumble-2-Flash-bn-Shrobon (শ্রবণ, "escucha" en bengalí) es un modelo de reconocimiento automático del habla (ASR) especializado exclusivamente en bengalí, desarrollado por el usuario nahidbrur a partir del modelo base Reson8/Rumble-2-Flash, un modelo de voz multilingüe. Se trata de un fine-tuning orientado a un único idioma y con foco explícito en dialectos regionales de Bangladés, según los tags de la ficha (bengali, bangla-dialects).

El modelo resuelve un problema concreto: la calidad del ASR en bengalí del modelo base es insuficiente en entornos reales, especialmente en habla espontánea, ruido de fondo y dialectos regionales. Según los datos del autor, el fine-tuning reduce la tasa de error por palabra (WER) de 22,9% a 12,8% en FLEURS y de 30,5% a 7,3% en SUBAK.KO, y de 84,8% a 61,7% en el conjunto de 12 dialectos regionales RegSpeech12.

Con 407 millones de parámetros (bfloat16, 814 MB de descarga), se posiciona como un modelo compacto para despliegue en una sola GPU, con soporte declarado para Transformers y vLLM (el autor reporta unas 1370× de velocidad en tiempo real en una RTX 5090). La versión actual (creado 2026-12-30) tiene 0 descargas y 2 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como qwen3_asr / qwen3-asr) |
| Parametros totales | 407.075.328 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (procesa archivos completos, separa grabaciones largas automáticamente) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | bengalí (bn), incluyendo dialectos regionales de Bangladés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca transformers) |

Datos adicionales: tamaño del repositorio 0,8 GB; entrada de audio a cualquier frecuencia de muestreo, mono o estéreo (convertido a 16 kHz mono); salida en escritura bengalí, sin puntuación y con números escritos en palabras; modo de archivo completo, sin decodificación en streaming.

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de las etiquetas `qwen3_asr` / `qwen3-asr` del Hub, que la vinculan a la familia de modelos ASR de Qwen 3. El modelo es un fine-tuning del modelo base Reson8/Rumble-2-Flash (relación `finetune`), que es de tipo multilingüe y fue especializado aquí únicamente en bengalí.

Los datos de entrenamiento declarados en la model card son ai4bharat/IndicVoices, SUST-CSE-Speech/SUBAK.KO, bengaliAI/Ben-10, google/fleurs y ARTPARK-IISc/Vaani; también se evaluó con google/svq (bn_bd). La card describe dos secciones de entrenamiento (Training data y Data processing) y afirma que ningún clip de los conjuntos de evaluación se usó en entrenamiento, salvo el split *train* de IndicVoices, que es compartido por hablantes con el *valid* y por tanto "in-domain". Como innovación destacable, la card menciona la evaluación con decodificación greedy y normalización de texto consistente (NFC, puntuación eliminada, dígitos escritos en palabras bengalíes), lo que permite comparar directamente con el base. No se indican número total de tokens de audio, composición exacta del dataset ni si se usó RLHF/DPO.

## Capacidades

- Reconocimiento automático del habla en bengalí: transcripción de audio a texto en escritura bengalí.
- Procesamiento de archivos de audio completos, con división automática de grabaciones largas.
- Robustez frente a múltiples condiciones de audio: voz limpia, ruido de fondo de otras personas (background speech), ruido de media (TV, música) y ruido de tráfico, según los resultados reportados en SVQ.
- Cobertura de dialectos regionales: el autor reporta resultados específicos para 12 dialectos de Bangladés y para un conjunto propio de 18 distritos.
- CONTROL DE FORMATO DE SALIDA: sin puntuación, números en palabras; no debe usarse para tareas que requieran puntuación o dígitos.
- No dispone de capacidades de generación de texto, razonamiento, código, visión ni tool calling: es un modelo exclusivamente ASR.
- No soporta streaming en vivo ni transcripción incremental: el modo es solo por archivo completo.

## Casos de uso

- Transcripción de audio de llamadas y atención al cliente en bengalí: procesar grabaciones de turnos completos y volcarlas a texto bengalí para análisis de calidad; el modelo está ajustado sobre habla espontánea (IndicVoices) con WER 12,76%.
- Subtitulado y archivado de contenido de medios: transcribir entrevistas, podcasts o programas con ruido de fondo (TV, música), condición donde el modelo mantiene WER 14,20% (SVQ media noise).
- Dictado y creación de actas en bengalí: transcripción de reuniones grabadas de hasta varias horas gracias a la división automática de grabaciones largas.
- Investigación lingüística y sociolingüística: análisis de habla dialectal en 12 dialectos o áreas regionales, con la salvedad de que el WER en RegSpeech12 sigue siendo alto (61,74%) y requiere revisión humana.
- Evaluación de calidad de datos de ASR: servir como línea base de bengalí comparando contra Rumble-2-Flash base en los mismos conjuntos (FLEURS, SUBAK.KO, IndicVoices).
- Procesado por lotes en backend de servicios: con vLLM y varias clips simultáneas, el autor reporta ~1370× tiempo real en una RTX 5090, adecuado para pipelines de transcripción masiva off-line.
- Generación de corpus anotados para entrenamiento posterior: emplear las transcripciones, con revisión manual, como datos anotados en bengalí y dialectos regionales.

## Benchmarks y rendimiento

Resultados declarados por el autor ("verified": false). WER/CER en %, menor es mejor; misma normalización de texto y decodificación greedy.

| Conjunto de test | Rumble-2-Flash (base) WER/CER | Rumble-2-Flash-bn-Shrobon WER/CER |
|---|---|---|
| SUBAK.KO, frases no vistas (3.120 clips, 9,9 h) | 30,45 / 9,46 | 7,28 / 2,26 |
| Bengali.AI MaCro valid (2.190 clips, 3,9 h) | 24,08 / 7,67 | 8,61 / 1,87 |
| FLEURS bn_in (920 clips, 3,4 h) | 22,92 / 6,95 | 12,79 / 3,18 |
| IndicVoices valid (3.291 clips, 6,5 h) | 30,93 / 12,69 | 12,76 / 4,51 |
| SVQ clean (1.183 clips, 1,7 h) | 28,52 / 7,98 | 11,59 / 2,55 |
| SVQ background speech (1.202 clips) | 29,79 / 8,90 | 13,36 / 3,46 |
| SVQ media noise (841 clips) | 33,97 / 10,60 | 14,20 / 3,83 |
| SVQ traffic noise (893 clips) | 32,39 / 10,05 | 13,13 / 3,13 |
| RegSpeech12 test (2.132 clips, 10,1 h) | 84,76 / 49,43 | 61,74 / 35,16 |
| In-house Regional, 18 distritos (806 clips, 0,5 h) | 62,60 / 28,84 | 15,94 / 5,92 |

Nota del autor: el split *train* de IndicVoices se usó para entrenamiento y comparte hablantes con el *valid*, por lo que este resultado debe considerarse in-domain. El conjunto in-house Regional es propio del autor, no público. No se han publicado otros benchmarks (p. ej. MMLU, HumanEval o GSM8K no son aplicables a un modelo ASR) en la información disponible.

## Requisitos de hardware

- VRAM estimada: pesos de 407 M de parámetros en bfloat16, tamaño de descarga 814 MB; no se publica VRAM pico con activaciones, pero a esta escala cabría holgadamente en GPUs de consumo.
- GPU recomendadas: NVIDIA con soporte para Transformers o vLLM; el autor reporta unos 1370× tiempo real con vLLM en una RTX 5090 procesando varias clips a la vez.
- GPU de consumo: cualquier GPU con al menos ~2 GB de VRAM libre en bfloat16 debería poder cargar los pesos; no se publican pruebas en tarjetas concretas.
- CPU: soportado con Transformers según la card, sin datos de latencia.
- Opciones de despliegue: transformers (GPU y CPU) y vLLM (tag `vllm` en el Hub); llama.cpp, Ollama y TGI no se mencionan.
- Latencia y throughput: ~1370× tiempo real en una RTX 5090 con vLLM y lotes de varios clips; no se publican cifras de latencia por clip ni en CPU.
- No soporta streaming, por lo que la latencia percibida se mide por archivo completo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / alcance | Rendimiento (FLEURS bn_in WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rumble-2-Flash-bn-Shrobon | 407 M | archivo completo, sin streaming | 12,79 | Apache 2.0 | Hugging Face (nahidbrur) |
| Reson8/Rumble-2-Flash (base, multilingüe) | no disponible | archivo completo, sin streaming | 22,92 | no disponible | Hugging Face (Reson8) |

No se ha encontrado en la información disponible comparación con otros modelos ASR en bengalí (p. ej., modelos de la familia IndicWhisper, wav2vec2-XLSR o Qwen3-ASR multilingüe); no disponible.

## Limitaciones y advertencias

- Restricción de formato: la salida es texto bengalí sin puntuación y con números escritos en palabras; no es válida para tareas que requieran dígitos o puntuación.
- Rendimiento insuficiente en dialectos regionales: WER de 61,74% en RegSpeech12, muy por encima de los conjuntos limpios; requiere revisión humana en ese dominio.
- Riesgo de alucinación y errores de transcripción propios de modelos ASR secuenciales (repeticiones, omisiones) no cuantificado en la información disponible.
- IndicVoices valid es parcialmente in-domain (mismos hablantes que train), de modo que el 12,76% de WER subestima la dificultad real.
- El conjunto In-house Regional (18 distritos) es privado, por lo que su resultado no es reproducible externamente.
- Los benchmarks están declarados como no verificados (`verified: false`) en el model-index.
- Sin soporte de streaming: no apto para transcripción en tiempo real.
- Modelo de un solo idioma (bengalí); no debe esperarse multilingüe a pesar del modelo base.
- Licencia Apache 2.0: uso comercial permitido con atribución y aviso de cambios, según términos de la licencia.
- El repositorio tiene 0 descargas y 2 likes, sin evidencia de uso en producción; la fecha de creación es 2026-12-30.

## Enlaces

- Hugging Face: https://huggingface.co/nahidbrur/Rumble-2-Flash-bn-Shrobon
- Modelo base: https://huggingface.co/Reson8/Rumble-2-Flash
- Datasets: ai4bharat/IndicVoices, SUST-CSE-Speech/SUBAK.KO, bengaliAI/Ben-10, google/fleurs, ARTPARK-IISc/Vaani y google/svq (todos en Hugging Face)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
