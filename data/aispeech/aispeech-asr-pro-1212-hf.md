# AISpeech/aispeech-ASR-pro-1212-hf

## Resumen

aispeech-ASR-pro-1212-hf es un sistema de reconocimiento automatico del habla (ASR) en ingles construido como un ensemble de ocho modelos residentes mas un adaptador LoRA conmutable, desarrollado por AISpeech en colaboracion con SJTU X-LANCE. El sistema agrega 20.390 millones de parametros distribuidos entre backbones de reconocimiento (aispeech-ASR-1206-hf, thewhisper-large-v3-turbo, ishiki-asr-1.0, granite-speech-5.0-2b), modelos de mejora y restauracion de voz (tfgridnet_for_urgent24, nvidia/RE-USE, TIMUSE/Dream-GSR native162m) y un modelo generativo (Fun-CosyVoice3-0.5B).

El modelo resuelve el problema de la transcripcion robusta en audio corto y por fragmentos en ingles, combinando seleccion dirigida de datos de entrenamiento (SURE-Tagger), verificacion de hipotesis sin referencia mediante discrepancia acustica (READ) y modelado de referencia acustica para restauracion generativa de voz (TIMUSE). Su relevancia actual radica en que alcanza un WER medio del 4,07% en las siete particiones publicas por defecto del Open ASR Leaderboard, con resultados destacados en SPGISpeech (1,52%) y VoxPopuli (1,34%).

La inferencia se ejecuta en un unico proceso Python 3.12 en bfloat16, con 39,01 GiB de VRAM residente y 58,98 GiB de pico sobre una A800 de 80 GB. Incorpora un kernel Triton fusionado para Mamba-1 y un wrapper PyTorch puro para TIMUSE, sin necesidad de compilar extensiones CUDA personalizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble multi-backbone: Audio-LLM, transformer encoder-decoder, Mamba-1 y modelos generativos de restauracion |
| Parametros totales | 20,39B (8 modelos residentes + adaptador LoRA de 158 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio corto y por fragmentos con chunk_size=1024) |
| Tipos de cuantizacion | bfloat16 para inferencia; el repo incluye safetensors y ONNX; no se documentan otras cuantizaciones |
| Idiomas soportados | ingles (en); incluye variante en-IN en Voice Arena Monsoon |
| Licencia | other: apache-2.0-and-cc-by-4.0-and-mit-and-nsclv1 |
| Formato de pesos | safetensors, onnx |

## Arquitectura y entrenamiento

El sistema es un ensemble de ocho modelos residentes que combina varias familias arquitectonicas. El backbone principal, aispeech-ASR-1206-hf, es un Audio-LLM entrenado con SFT de parametros completos sobre habla en ingles curada con SURE-Tagger, seguido de aprendizaje por refuerzo GSPO con senales de recompensa READ (4,74% de WER en Public-7 como modelo individual). A este se suman thewhisper-large-v3-turbo, ishiki-asr-1.0 y granite-speech-5.0-2b como backbones de reconocimiento, tfgridnet_for_urgent24 y nvidia/RE-USE (con kernel Triton fusionado Mamba-1) para mejora y restauracion de voz, TIMUSE/Dream-GSR native162m para modelado de referencia acustica generativa y Fun-CosyVoice3-0.5B como componente generativo.

El entrenamiento integra tres contribuciones de investigacion: SURE-Tagger (arXiv:2610.32198) para seleccion dirigida de datos mediante representaciones de habla semiestructuradas con atributos acusticos, paralinguisticos y ambientales; READ (arXiv:2606.04680, Interspeech 2026) para evaluacion de hipotesis sin referencia basada en discrepancia acustica bidireccional; y TIMUSE (arXiv:2610.34814) para modelado de tokens semanticos enmascarados inicializados por texto orientado a mejora universal del habla. El enrutamiento es algoritmico por enunciado, sin estadisticas entre enunciados ni ramificacion por nombre de dataset.

## Capacidades

- Reconocimiento automatico del habla en ingles para audio corto y por fragmentos.
- Ensemble multi-backbone con enrutamiento algoritmico por enunciado.
- Mejora y restauracion de voz para audio severamente degradado (URGENT2024, URGENT2024-Clean).
- Verificacion de hipotesis sin referencia mediante discrepancia acustica (READ).
- Puntuacion NLL forward y decodificacion Audio-LLM en Stage-3.
- Adaptador LoRA conmutable Audio-GER-2B-LoRA sobre el backbone principal.
- Soporte de audio por llamadas agrupadas (chunking con merge de llamadas, como en Earnings22).
- Evaluacion con normalizador oficial del Open ASR Leaderboard y scorer WER alineado por compuestos.
- Soporte multilingue limitado: solo ingles, con variante en-IN.
- No se documentan tool calling, agentes, vision ni audio generativo como capacidades de salida.

## Casos de uso

- Transcripcion de reuniones y actas: el sistema procesa audio corto y por fragmentos con WER del 6,03% en AMI-Cleaned, adecuado para generar transcripciones de reuniones tecnicas con habla solapada y ruido de sala.
- Subtitulado de llamadas de resultados financieros: con 3,96% de WER en Earnings22-Cleaned-AA-chunked y soporte de chunking con merge de llamadas, puede transcribir llamadas de varias horas manteniendo coherencia entre fragmentos.
- Transcripcion de audio de dominio publico y podcasts: 6,65% de WER en GigaSpeech-Cleaned y 1,34% en VoxPopuli permiten indexar y buscar contenido hablado a gran escala.
- Reconocimiento de habla limpia para asistentes y dictado: 0,89% en LibriSpeech test.clean y 1,81% en test.other lo hacen apto para dictado de alta precision en entornos controlados.
- Transcripcion de audio degradado en emergencias: 6,24% en URGENT2024 y 3,74% en URGENT2024-Clean gracias a los modulos de restauracion generativa (TIMUSE, RE-USE, tfgridnet), util para servicios de emergencia y grabaciones de calidad pobre.
- Procesamiento de habla con acento indio: 2,72% de WER en Voice Arena Monsoon en-IN permite desplegar transcripcion para centros de atencion en India.
- Evaluacion de codigo dictado o comandos tecnicos: 4,42% de WER alineado por compuestos en VoiceCodeBench, adecuado para entornos de desarrollo con dictado de identificadores y APIs.

## Benchmarks y rendimiento

Resultados medidos en NVIDIA A800-SXM4-80GB, bfloat16, batch_size=256, chunk_size=1024, con normalizador oficial del Open ASR Leaderboard.

| Dataset | WER (%) | RTFx |
|---|---:|---:|
| AMI-Cleaned | 6,03 | 55,46 |
| Earnings22-Cleaned-AA-chunked | 3,96 | 24,98 |
| GigaSpeech-Cleaned | 6,65 | 50,11 |
| SPGISpeech | 1,52 | 149,82 |
| URGENT2024 | 6,24 | 9,42 |
| Voice Arena Monsoon en-IN | 2,72 | 81,66 |
| VoxPopuli-AA-Cleaned | 1,34 | 63,83 |
| Media (7 particiones publicas) | 4,07 | 81,63 |
| LibriSpeech test.clean | 0,89 | 118,91 |
| LibriSpeech test.other | 1,81 | 67,83 |
| URGENT2024-Clean | 3,74 | 72,20 |
| VoiceCodeBench (WER alineado por compuestos) | 4,42 | 47,79 |

La media de las 7 particiones publicas es 4,066% (redondeada a 4,07%); incluyendo LibriSpeech test.clean y test.other la media es 3,463%. El RTFx resumen de 81,63 corresponde a 154,57 horas de audio decodificadas en 113,62 minutos (media macro de RTFx: 62,18). En VoiceCodeBench, el WER estandar con data_utils es 5,48%.

## Requisitos de hardware

- VRAM residente: 39,01 GiB; pico de 58,98 GiB en una A800 de 80 GB.
- GPU recomendada: NVIDIA A800-SXM4-80GB (referencia de medida); se requiere una GPU con al menos 80 GB para el pico documentado.
- No cabe en GPU de consumo (RTX 4090 con 24 GB, RTX 3090 con 24 GB) segun el pico de 58,98 GiB.
- Despliegue en un unico proceso Python 3.12 con inferencia bfloat16.
- Kernel Triton fusionado Mamba-1 para nvidia/RE-USE y wrapper PyTorch puro para TIMUSE/Dream-GSR native162m; no requiere compilar extensiones CUDA.
- Throughput: RTFx de 81,63 en media agregada de las 7 particiones publicas; RTFx por dataset entre 9,42 (URGENT2024) y 149,82 (SPGISpeech) en A800-80GB.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI para este ensemble.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aispeech-ASR-pro-1212-hf | 20,39B (ensemble) | no disponible | 4,07% (Public-7) | other (apache-2.0 + cc-by-4.0 + mit + nsclv1) | Hugging Face |
| aispeech-ASR-1206-hf | no disponible | no disponible | 4,74% (Public-7, modelo individual) | no disponible | Hugging Face |
| thewhisper-large-v3-turbo | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| granite-speech-5.0-2b | 2B | no disponible | no disponible | no disponible | Hugging Face |

No se han publicado en la informacion disponible resultados comparativos directos con alternativas externas al ecosistema AISpeech.

## Limitaciones y advertencias

- Ambito limitado a ingles; solo se documenta una variante en-IN, sin cobertura multilingue general.
- Solo audio corto y por fragmentos; no se documenta manejo de audio largo sin chunking.
- El sistema es un ensemble de 8 modelos: el autor exige etiquetarlo como ensemble donde se liste.
- Pico de 58,98 GiB de VRAM impide su uso en GPU de consumo; requiere A800/H100 de 80 GB.
- El enrutamiento es algoritmico por enunciado; no se documentan garantias fuera de las condiciones de medida (A800, bfloat16, batch_size=256, chunk_size=1024).
- El RTFx depende de la GPU: solo es comparable con numeros medidos en A800-80GB.
- La licencia es compuesta (apache-2.0, cc-by-4.0, mit, nsclv1); es necesario revisar el archivo LICENSE para uso comercial, ya que el campo license es "other".
- En VoiceCodeBench, la metrica CTEM de coincidencia de entidades requiere un verificador externo fijado; el WER estandar (5,48%) difiere del alineado por compuestos (4,42%).
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible.
- Estado del repo: 0 descargas y 0 likes en el momento de la consulta; modelo creado el 2026-12-11.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AISpeech/aispeech-ASR-pro-1212-hf
- Modelo base principal: https://huggingface.co/AISpeech/aispeech-ASR-1206-hf
- Paper SURE-Tagger: https://arxiv.org/abs/2610.32198
- Paper READ: https://arxiv.org/abs/2606.04680
- Paper TIMUSE: https://arxiv.org/abs/2610.34814
- Open ASR Leaderboard: no disponible (no se proporciona URL directa en la informacion)
- Informe tecnico: docs/TECHNICAL_REPORT.md (dentro del repositorio)
- Resultados de evaluacion: eval_results/ y system.json (dentro del repositorio)
