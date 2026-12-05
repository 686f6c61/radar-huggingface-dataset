# medbridge-ai/mms-300m-ewe-waxal-bibletts

## Resumen

El modelo `medbridge-ai/mms-300m-ewe-waxal-bibletts` es un sistema de reconocimiento automático del habla (ASR) desarrollado por medbridge-ai, consistente en un ajuste fino de MMS-300M (Massively Multilingual Speech, de Meta) sobre datos de ewe, una lengua del grupo gbe hablada principalmente en Ghana, Togo y Benín. El modelo se ha entrenado sobre la combinación del corpus Nuƒo WAXAL y BibleTTS Ewe, y está orientado a la transcripción de voz en un idioma de bajos recursos, un escenario donde los sistemas ASR comerciales suelen tener un rendimiento muy limitado.

La arquitectura subyacente es wav2vec2, una red convolucional y transformer que procesa la forma de onda de audio directamente y produce transcripciones de texto, con un total de 315.542.245 parámetros. El modelo se distribuye en formato safetensors con un tamaño de repositorio de 1,3 GB, lo que corresponde aproximadamente a una precisión de fp32 sobre los pesos del encoder.

La relevancia del modelo reside en su especialización: ofrece una línea base pública para ASR en ewe con métricas reportadas de forma explícita (39,52 % WER bruto, 35,37 % sin puntuación y 40,35 % en hablantes no vistos), lo que permite a desarrolladores e investigadores evaluar y comparar sus propios sistemas en este idioma. No obstante, se trata de un modelo con cero descargas y cero likes en el momento de la consulta, sin licencia declarada, lo que limita su uso en producción sin aclaración previa por parte del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (encoder convolucional + transformer) |
| Parametros totales | 315.542.245 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada no especificada en la model card) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | ewe (código `ee`) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | automatic-speech-recognition |
| Tamano del repositorio | 1,3 GB |
| Dataset de ajuste | Nuƒo WAXAL + BibleTTS Ewe |
| Metricas reportadas | WER, CER |

## Arquitectura y entrenamiento

El modelo parte de MMS-300M, un checkpoint de wav2vec2 preentrenado de forma autosupervisada por Meta sobre audio multilingüe a gran escala. Sobre esa base, medbridge-ai ha realizado un ajuste fino supervisado para transcripción en ewe, empleando el corpus Nuƒo WAXAL y BibleTTS Ewe. La model card no detalla el número de tokens de audio, la composición exacta del dataset, la estrategia de aumentación de datos ni si se aplicaron técnicas de regularización como dropout o especaugment durante el ajuste.

La evaluación se realizó sobre un conjunto de test fijo de 1.443 enunciados del benchmark WAXAL (`test_full`), particionado en hablantes vistos (`test_seen`, 37 hablantes) y hablantes estrictamente disjuntos (`test_unseen`, 18 hablantes). Esta separación por hablante es una práctica metodológicamente correcta que evita la fuga de información y permite medir la generalización a voces no vistas. No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o adaptación por hablante.

## Capacidades

- Reconocimiento automático del habla (ASR) en ewe: transcripción de audio a texto en este idioma de bajos recursos.
- Evaluación con métricas WER y CER, incluyendo partición por hablantes vistos y no vistos.
- Procesamiento de audio en formato de onda mediante el frontend convolucional de wav2vec2.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta modo de razonamiento, visión, audio generativo ni capacidades multimodales más allá del ASR.
- Capacidad multilingüe limitada al ewe; no se reportan resultados en otras lenguas.
- No se documenta puntuación ni normalización de texto en la salida (de hecho, la métrica "no-punct" sugiere que la evaluación se hace sin puntuación).

## Casos de uso

- Transcripción de sermones y textos religiosos: el ajuste sobre BibleTTS Ewe y el dominio del corpus de entrenamiento hacen que el modelo sea adecuado para transcribir grabaciones de lectura bíblica y material devocional en ewe, un caso frecuente en comunidades con tradición oral.
- Subtitulado de contenido audiovisual en ewe: permite generar subtítulos para vídeos, entrevistas o documentales en este idioma, facilitando el acceso a contenido digital a hablantes que no leen con fluidez el inglés o el francés.
- Investigación lingüística de campo: los investigadores pueden transcribir corpus orales recogidos en Ghana, Togo o Benín y disponer de una línea base reproducible con la que comparar sus propios modelos o adaptaciones.
- Evaluación comparativa de ASR de bajos recursos: al publicar métricas separadas para hablantes vistos y no vistos, el modelo sirve como referencia metodológica en trabajos académicos sobre ASR en lenguas gbe.
- Preservación del patrimonio oral: digitalización y transcripción de cuentos, proverbios y tradiciones orales en ewe para su archivo y estudio.
- Prototipado de asistentes de voz locales: integración en aplicaciones de dictado o búsqueda por voz en ewe, siempre que se acepte el WER reportado (~35-40 %) y se valide en el dominio concreto de despliegue.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card y corresponden al conjunto de test fijo de WAXAL (1.443 enunciados):

| Conjunto de evaluacion | WER |
|---|---|
| `test_full` (bruto, con puntuacion) | 39,52 % |
| `test_full` (sin puntuacion) | 35,37 % |
| `test_unseen` (hablantes no vistos) | 40,35 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros modelos ASR en ewe) en la informacion disponible. Tampoco se reporta CER en la model card, pese a que la etiqueta `cer` figura entre las métricas declaradas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 315,5 M de parámetros, en fp32 los pesos ocupan aproximadamente 1,26 GB; en fp16 unos 0,63 GB; en int8 unos 0,32 GB. A ello hay que sumar el estado de activaciones y el búfer de audio, por lo que una GPU con 4 GB o más es suficiente en la práctica.
- GPU recomendadas: cualquier GPU moderna sirve; para alto throughput, A100, H100 o L40S; para desarrollo y prototipos, RTX 4090, RTX 3090, RTX 4080 o incluso GPUs de gama media como RTX 3060 (12 GB).
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer con al menos 4 GB de VRAM, incluidas GTX 1650, RTX 3050 y superiores.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), vLLM no aplica de forma estándar a wav2vec2, pero sí es posible servir el modelo con TorchServe, Triton Inference Server, FastAPI + transformers o Hugging Face Inference Endpoints. Para CPU, es viable con ONNX Runtime o con el backend de transformers en fp32.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia orientativa de la familia wav2vec2-300M, en una GPU moderna se suele procesar audio en tiempo real o más rápido, pero no se aporta una medición concreta para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medbridge-ai/mms-300m-ewe-waxal-bibletts | 315,5 M | audio wav2vec2 | ewe | no disponible | Hugging Face (0 descargas) |
| facebook/mms-300m (base) | ~315 M | audio wav2vec2 | 1.100+ idiomas | CC-BY-NC 4.0 | Hugging Face, ampliamente usado |
| Modelos ASR comerciales (p. ej. Whisper large-v3) | ~1.550 M | audio 30 s | multilingue (ewe no soportado oficialmente) | MIT (Whisper) | Hugging Face, OpenAI API |
| BibleTTS Ewe (sistemas previos) | variable | audio | ewe | variable | Publicaciones académicas |

La comparación directa con MMS-300M base es la más pertinente: este checkpoint es un ajuste fino del mismo, por lo que debería superar al modelo base en ewe a costa de perder cobertura multilingüe. Whisper no incluye ewe entre sus idiomas oficiales, por lo que no constituye una alternativa directa sin ajuste. No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del checkpoint, lo que impide determinar si el uso comercial está permitido. Es imprescindible contactar con el autor antes de cualquier despliegue en producción.
- Rendimiento moderado: un WER del 35-40 % implica que entre uno de cada tres y uno de cada dos caracteres o palabras pueden ser incorrectos según la métrica, lo que limita su uso directo en aplicaciones que requieran transcripciones precisas sin revisión humana.
- Degradación en hablantes no vistos: el WER sube del 35,37 % al 40,35 % al pasar a hablantes estrictamente disjuntos, lo que indica cierta dependencia de las voces del conjunto de entrenamiento.
- Sesgo de dominio: el ajuste sobre BibleTTS Ewe puede introducir sesgo hacia el registro religioso y la lectura formal, con posible degradación en habla espontánea, conversacional o con ruido ambiental.
- Cobertura lingüística limitada: solo se declara ewe (`ee`); no hay evidencia de funcionamiento en otras lenguas gbe ni en variantes dialectales del ewe.
- Riesgo de alucinación en ASR: como todo sistema de reconocimiento, puede generar texto plausible pero incorrecto en segmentos de audio ruidosos o con solapamiento de hablantes.
- Ausencia de validación externa: cero descargas y cero likes en el momento de la consulta, sin revisión por parte de la comunidad; las métricas reportadas no han sido replicadas de forma independiente.
- Sin cuantizaciones publicadas: no se ofrecen variantes GGUF, ONNX ni int8, lo que obliga a convertir el modelo para despliegues en CPU o entornos con restricciones de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medbridge-ai/mms-300m-ewe-waxal-bibletts
- Dataset Nuƒo (referenciado en la model card): https://huggingface.co/datasets/medbridge-ai/Nufo
- Repositorio MMS de Meta (modelo base): https://github.com/facebookresearch/fairseq/tree/main/examples/mms
- Paper de MMS (Meta AI): https://arxiv.org/abs/2305.13516
- Paper de wav2vec 2.0: https://arxiv.org/abs/2006.11477
- BibleTTS (dataset y paper): https://github.com/david-ifakade/BibleTTS
