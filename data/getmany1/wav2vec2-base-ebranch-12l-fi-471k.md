# GetmanY1/wav2vec2-base-ebranch-12l-fi-471k

## Resumen

wav2vec2-base-ebranch-12l-fi-471k es un modelo de representacion auto-supervisada del habla (speech SSL) para fines, desarrollado por Yaroslav Getman y colaboradores del grupo de investigacion en habla de la Universidad Aalto (equipo de Mikko Kurimo). Sustituye el encoder Transformer estandar de wav2vec 2.0 por un encoder E-Branchformer de 12 capas, con 98,4 millones de parametros, y se ha preentrenado sobre 471.000 horas de audio de habla finlandesa procedente de archivos de radio y television, corpus parlamentarios y datasets como Lahjoita puhetta o Finnish VoxPopuli.

El modelo no es un sistema ASR listo para usar: es un extractor de caracteristicas (feature-extraction) que produce representaciones latentes del audio a 16 kHz y debe afinarse con datos transcritos para tareas de reconocimiento automatico del habla. Su relevancia radica en que forma parte de una linea de trabajo que escala el preentrenamiento SSL monilingue a 2,1 millones de horas de audio bruto de radiodifusion, aplicando deteccion de actividad de voz, deduplicacion basada en transcripciones y filtrado por confianza de ASR, y analiza el impacto de la arquitectura a esa escala.

El modelo se publica bajo licencia Apache 2.0, con pesos en safetensors y codigo de modelado personalizado para reproducir el encoder original de fairseq, por lo que requiere `trust_remote_code=True`. Es un checkpoint de investigacion, con 48 descargas en el momento de la consulta, pensado para la comunidad de procesamiento del habla en fines y para estudios comparativos de arquitecturas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 con encoder E-Branchformer (12 capas) |
| Parametros totales | 97.731.520 (98,4 M segun model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz, sin ventana fija declarada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/bf16; sin variantes GGUF publicadas) |
| Idiomas soportados | fines (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; incluye `fairseq/checkpoint.pt` original |
| Dimension del modelo | 576 |
| Dimension feed-forward | 1280 |
| Entrada | audio mono a 16 kHz, `do_normalize=False` |
| Pipeline | feature-extraction |
| Libreria | transformers (con `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El encoder es un E-Branchformer de 12 capas con dimension de modelo 576 y dimension feed-forward 1280, que combina atencion global con ramas convolucionales locales en cada bloque, una variante del Branchformer orientada a capturar dependencias locales y globales de forma paralela. El preentrenamiento sigue el paradigma wav2vec 2.0 (enmascaramiento latente y contraste), con 125.000 actualizaciones, tasa de aprendizaje 6e-4 y aproximadamente 3 minutos de audio por GPU en 512 GPUs.

Los datos de preentrenamiento son 471.000 horas de habla finlandesa: el archivo de radio y television de la Agencia Finlandesa de Arte y Cultura (KUVI, antiguo KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandes y Lahjoita puhetta. El pipeline de filtrado parte de 2,1 millones de horas de audio bruto de radiodifusion y aplica deteccion de actividad de voz, deduplicacion basada en transcripciones y filtrado por confianza de ASR con umbral tau = -0,10. El modelo no incluye tokenizer ni cabeza CTC; es puramente un extractor de representaciones.

## Capacidades

- Extraccion de representaciones latentes del habla a partir de audio mono a 16 kHz.
- Base para afinamiento en reconocimiento automatico del habla (ASR) en fines.
- Aprendizaje auto-supervisado: no requiere transcripciones durante el preentrenamiento.
- Capacidad de capturar informacion acustica y fonetica util para tareas posteriores (clasificacion, diarizacion, keyword spotting) tras el afinamiento correspondiente.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- No soporta generacion de texto, codigo, matematicas ni vision.
- Multilingue: no; exclusivamente fines.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- Reconocimiento automatico del habla en fines: punto de partida para afinar con datos transcritos y obtener un sistema ASR monilingue con un coste computacional bajo (98 M de parametros).
- Transcripcion de archivos de radiodifusion: el preentrenamiento sobre audio de radio y television finlandesa lo hace especialmente adecuado para dominios de emision con ruido, musica de fondo y habla espontanea.
- Transcripcion de sesiones parlamentarias: el corpus del Parlamento finlandes forma parte del entrenamiento, por lo que las representaciones se ajustan al registro formal y a la terminologia politica.
- Investigacion en arquitecturas SSL: permite comparar E-Branchformer frente a Transformer y Conformer con recuentos de parametros equiparables en tareas ASR.
- Extraccion de caracteristicas para modelos acusticos downstream: clasificacion de emociones, deteccion de palabras clave o segmentacion de hablantes, usando las representaciones como entrada de cabezas ligeras.
- Desarrollo de asistentes de voz en fines: combinado con un modulo de reconocimiento afinado, sirve como base acustica en pipelines de voz a texto para aplicaciones de atencion al cliente o accesibilidad.
- Evaluacion comparativa de estrategias de filtrado de datos: el paper asociado documenta el efecto del filtrado por confianza de ASR, reutilizable como referencia metodologica.

## Benchmarks y rendimiento

Resultados de WER (%) de los modelos Base afinados para ASR, segun la Tabla III del paper. LP = Lahjoita puhetta, FP = Parlamento finlandes, CV = Common Voice 16.1, KAVI = habla de radiodifusion real.

| Modelo | Parametros | LP | FP'16 | FP'20 | CV | FLEURS | KAVI |
|---|---|---|---|---|---|---|---|
| Transformer, 12 capas (baseline previo, 158K h) | 95,0 M | 22,27 | 10,92 | 8,42 | 10,61 | 13,27 | 27,45 |
| Transformer, 12 capas | 95,0 M | 22,28 | 10,72 | 8,70 | 9,74 | 13,02 | 24,85 |
| Transformer, 18 capas | 95,1 M | 21,33 | 10,64 | 8,66 | 8,99 | 12,71 | 23,91 |
| Conformer, 12 capas | 96,7 M | 18,89 | 10,08 | 8,07 | 6,46 | 11,20 | 23,71 |
| Conformer, 17 capas | 96,5 M | 18,50 | 9,83 | 7,94 | 5,69 | 10,56 | 22,71 |
| E-Branchformer, 12 capas (este modelo) | 98,4 M | 19,14 | 10,10 | 7,80 | 6,91 | 11,53 | 22,89 |
| E-Branchformer, 17 capas | 96,6 M | 18,80 | 9,54 | 7,85 | 6,19 | 11,09 | 22,44 |

En su categoria de 12 capas, el E-Branchformer obtiene el mejor WER en FP'20 (7,80) y el segundo mejor en KAVI (22,89), mientras que el Conformer de 12 capas es mejor en CV (6,46) y FLEURS (11,20). Las diferencias entre arquitecturas son de decimas a un punto porcentual.

## Requisitos de hardware

- VRAM estimada para inferencia: con 98 M de parametros, en fp32 ocupa aproximadamente 0,4 GB de pesos; en bf16, unos 0,2 GB. La memoria real dependera de la longitud del audio de entrada y del tamano de lote.
- GPU recomendadas: cualquier GPU moderna es suficiente. Para procesamiento por lotes a gran escala se recomiendan A100 o H100; para desarrollo, RTX 4090, RTX 3090 o incluso GPUs de gama media.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con al menos 2-4 GB de VRAM, incluidas GTX 1660 o RTX 3050.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via oficial; al no haber variantes GGUF publicadas, llama.cpp u Ollama no son opciones directas sin conversion. vLLM y TGI no estan orientados a este tipo de modelo. El checkpoint original de fairseq se carga con el fork del autor.
- Latencia y throughput: no disponibles en la informacion proporcionada. El coste de preentrenamiento reportado (unos 3 minutos de audio por GPU en 512 GPUs) no es extrapolable a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | WER KAVI | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| E-Branchformer 12L (este modelo) | 98,4 M | E-Branchformer | audio 16 kHz | 22,89 | Apache 2.0 | Hugging Face |
| Conformer 12L (paper) | 96,7 M | Conformer | audio 16 kHz | 23,71 | no disponible en la informacion | checkpoint del paper |
| Transformer 12L (paper) | 95,0 M | Transformer | audio 16 kHz | 24,85 | no disponible en la informacion | checkpoint del paper |
| E-Branchformer 17L (paper) | 96,6 M | E-Branchformer | audio 16 kHz | 22,44 | no disponible en la informacion | checkpoint del paper |

La comparativa se limita a los modelos del mismo paper, ya que no se dispone de datos de otros modelos SSL finlandeses en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo ASR listo para produccion: carece de tokenizer y de cabeza CTC; requiere afinamiento con datos transcritos.
- Solo cubre el fines; no generaliza a otras lenguas sin reentrenamiento o afinamiento.
- Riesgo de sesgo hacia el dominio de radiodifusion: el entrenamiento se basa en archivos de radio y television, corpus parlamentario y Lahjoita puhetta, por lo que el rendimiento puede degradarse en acentos, registros o condiciones acusticas alejadas de esos dominios.
- El filtrado por confianza de ASR puede introducir sesgos hacia el vocabulario y los patrones del sistema ASR usado en el filtrado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; conviene auditar el codigo antes de desplegarlo en entornos de produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base por si solo no ofrece una funcionalidad de producto sin afinamiento adicional.
- La fecha de creacion del repositorio (2026) y el identificador arXiv (2610.13102) son los declarados en la model card; verificar su vigencia antes de citarlos.
- No se han publicado datos de latencia, throughput ni consumo energetico en inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-base-ebranch-12l-fi-471k
- Version afinada para ASR: https://huggingface.co/GetmanY1/wav2vec2-base-ebranch-12l-fi-471k-finetuned
- Paper: https://arxiv.org/abs/2610.13102
- Codigo y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
- Fork de fairseq del autor: https://github.com/Getmany1/fairseq
- Perfil del autor en Hugging Face: https://huggingface.co/GetmanY1
- Perfil del coautor Tamas Grosz: https://huggingface.co/Grosy
- LinkedIn de Yaroslav Getman: https://www.linkedin.com/in/yaroslav-getman/
- LinkedIn de Tamas Grosz: https://www.linkedin.com/in/tam%C3%A1s-gr%C3%B3sz-950a049a/
