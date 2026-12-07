# davitlive5/Lapillus-v1

## Resumen

Lapillus-v1 es un modelo de reconocimiento automatico del habla (ASR) especializado en armenio oriental, desarrollado por Davit Ghazaryan. Se trata de un ajuste fino (fine-tuning) del modelo `nvidia/stt_hy_fastconformer_hybrid_large_pc` de NVIDIA, que emplea una arquitectura FastConformer con decodificacion hibrida RNN-T y CTC y 115 millones de parametros. El modelo resuelve el problema de la transcripcion de audio en armenio con puntuacion y mayusculas automaticas, un idioma con escasa representacion en los sistemas ASR comerciales y de codigo abierto.

El modelo se entrena sobre un conjunto de datos privado de habla armenia oriental con aumentacion de ruido, codec y velocidad, durante 8 epocas, promediando los 5 mejores checkpoints. Su relevancia radica en que mejora de forma consistente al modelo base de NVIDIA en todos los subconjuntos del benchmark ArmBench-ASR, con una reduccion del WER normalizado del 10,23 % al 9,03 % en el conjunto combinado.

La ficha tecnica se basa en la informacion publicada en Hugging Face: la model card, los metadatos del repositorio y los resultados declarados por el autor (no verificados de forma independiente). El modelo tiene 59 descargas y 0 likes en el momento de la consulta, y su licencia CC-BY-4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer hibrido (RNN-T + CTC) |
| Parametros totales | 115 millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; se recomienda segmentar audio de mas de 30 segundos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | armenio (hy), variante oriental |
| Licencia | CC-BY-4.0 |
| Formato de pesos | NeMo (.nemo), libreria `nemo_toolkit[asr]` |
| Frecuencia de muestreo de entrada | 16 kHz mono |
| Tamano del repositorio | 0,5 GB |
| Modelo base | nvidia/stt_hy_fastconformer_hybrid_large_pc |

## Arquitectura y entrenamiento

Lapillus-v1 hereda la arquitectura FastConformer del modelo base de NVIDIA: un encoder Conformer con atencion por bloques (blockwise attention) que reduce el coste computacional frente a un Conformer estandar, combinado con una cabeza de decodificacion hibrida que integra RNN-T (transducer) y CTC. Esta hibridacion permite elegir entre decodificacion por transducer, mas precisa, y decodificacion CTC, mas rapida, mediante `model.change_decoding_strategy(decoder_type="ctc")`.

El ajuste fino se realizo durante 8 epocas sobre un dataset privado de habla armenia oriental con aumentacion de ruido, codec y velocidad. El checkpoint final es el promedio de los 5 mejores checkpoints de validacion. La model card no especifica el numero de horas de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en ASR). Tampoco se detalla si se uso decodificacion especulativa ni otras optimizaciones de inferencia mas alla de la eleccion entre RNN-T y CTC.

## Capacidades

- Transcripcion de audio en armenio oriental a texto con puntuacion y mayusculas automaticas.
- Decodificacion hibrida: RNN-T (mayor precision) o CTC (mayor velocidad) segun la necesidad.
- Manejo de audio de 16 kHz mono; se recomienda segmentar entradas de mas de 30 segundos.
- Robustez mejorada frente al modelo base en dominios como poesia, peliculas, conversaciones de MCV26, FLEURS e Infocom.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo puramente ASR).
- No soporta vision, audio generativo ni modo de razonamiento (thinking mode).
- Capacidad multilingue limitada: solo armenio oriental; el armenio occidental presenta mas errores.

## Casos de uso

- Transcripcion de reuniones y entrevistas en armenio oriental: el modelo genera texto con puntuacion y mayusculas, lo que reduce el postprocesado manual; conviene segmentar el audio en fragmentos de menos de 30 segundos.
- Subtitulado de contenido audiovisual armenio: adecuado para documentales, informativos y contenido de MCV26 o FLEURS, donde el WER se situa entre el 5,02 % y el 6,46 %; para dialogos de peliculas el WER sube al 33,05 %, por lo que requiere revision humana.
- Archivado y busqueda de audio historico o cultural: la mejora en el subconjunto de poesia (WER 10,09 % frente a 11,68 % del base) lo hace util para digitalizar recitales y grabaciones literarias.
- Atencion al cliente en armenio: integracion en pipelines de call center para transcribir llamadas y alimentar sistemas de analitica; la decodificacion CTC permite procesar volumen alto con menor latencia.
- Investigacion linguistica y corpus orales: permite generar transcripciones a escala de grabaciones en armenio oriental para estudios foneticos o de corpus.
- Integracion en aplicaciones de accesibilidad: dictado por voz y generacion de subtitulos en tiempo real para usuarios armenios, usando el decoder CTC para reducir latencia.
- Preprocesado para pipelines de NLP en armenio: transcripcion de audio como paso previo a traduccion automatica, resumen o analisis de sentimiento, dado que el modelo entrega texto ya puntuado.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre ArmBench-ASR, evaluados por Metric AI. WER y CER normalizados en porcentaje; menor es mejor.

| Dataset | WER base NVIDIA | WER Lapillus-v1 | CER base NVIDIA | CER Lapillus-v1 |
|---|---|---|---|---|
| Combined | 10,23 | 9,03 | 3,06 | 2,76 |
| MCV26 | 5,22 | 5,02 | 1,17 | 1,11 |
| FLEURS | 7,29 | 6,46 | 2,33 | 1,93 |
| Poems | 11,68 | 10,09 | 3,22 | 3,02 |
| Movies | 37,42 | 33,05 | 18,54 | 17,32 |
| Infocom May 2026 | 9,22 | 6,92 | 2,50 | 1,88 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 115 millones de parametros el modelo es muy ligero y cabe holgadamente en GPUs de consumo (por debajo de 1 GB en FP16 para los pesos, mas overhead de activaciones y decodificacion).
- GPU recomendadas: cualquier GPU NVIDIA con al menos 2-4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para lotes grandes o alto throughput, A100 o H100 aportan margen.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con soporte CUDA.
- Opciones de despliegue: NeMo Toolkit (`nemo_toolkit[asr]`) es la via oficial; tambien es posible exportar a ONNX o TensorRT para produccion, aunque la model card no lo documenta.
- Latencia y throughput estimados: no disponibles. La decodificacion CTC es mas rapida que RNN-T segun la propia model card, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER Combined | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lapillus-v1 | 115 M | segmentos de ~30 s | 9,03 | CC-BY-4.0 | Hugging Face (NeMo) |
| nvidia/stt_hy_fastconformer_hybrid_large_pc | 115 M | segmentos de ~30 s | 10,23 | CC-BY-4.0 | Hugging Face (NeMo) |
| Whisper large-v3 (OpenAI) | 1.550 M | 30 s | no disponible para armenio en esta informacion | MIT | Hugging Face / OpenAI |
| Otros ASR armenios | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con Whisper u otros ASR multilingues no puede cuantificarse con los datos disponibles, ya que la model card no incluye resultados cruzados con esos sistemas.

## Limitaciones y advertencias

- Solo armenio oriental; el rendimiento en armenio occidental es peor y no se cuantifica.
- Precision reducida en dialogos de peliculas (WER 33,05 %), ruido de fondo intenso, nombres raros y terminologia especializada.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- El dataset de entrenamiento es privado; no se conoce su composicion ni posibles sesgos de dominio, acento o genero.
- Riesgo de alucinacion en ASR: el modelo puede generar texto plausible en segmentos con silencio, ruido extremo o habla solapada.
- Requiere segmentar audio de mas de 30 segundos; no se documenta el comportamiento con entradas largas.
- Licencia CC-BY-4.0: permite uso comercial con atribucion al autor y a NVIDIA como modelo base; conviene revisar los terminos de la licencia del modelo base.
- No se documentan cuantizaciones ni formatos alternativos (GGUF, ONNX) en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davitlive5/Lapillus-v1
- Modelo base NVIDIA: https://huggingface.co/nvidia/stt_hy_fastconformer_hybrid_large_pc
- NeMo Toolkit (libreria): https://github.com/NVIDIA/NeMo
- Documentacion de NeMo ASR: https://docs.nvidia.com/nemo-framework/user-guide/latest/nemotoolkit/asr/intro.html
- Citation del autor (BibTeX en la model card): Ghazaryan, Davit (2026), Lapillus-v1: Armenian Speech Recognition.
