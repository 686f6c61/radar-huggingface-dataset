# LIA-AvignonUniversity/SENSE

## Resumen

SENSE es un modelo de extraccion de embeddings semanticos de habla multilingue desarrollado por el laboratorio LIA de la Universidad de Avignon. Se trata de un encoder derivado de facebook/w2v-bert-2.0, afinado para producir representaciones vectoriales a nivel de enunciado (utterance-level) a partir de audio de 16 kHz. Su proposito es servir como bloque base para tareas semanticas sobre voz, como recuperacion de informacion hablada, clasificacion de intenciones o busqueda por similitud entre audios, en un contexto multilingue.

El modelo se entrena sobre 90 idiomas de Common Voice siguiendo el marco SENSE descrito en el articulo "SENSE models: an open source solution for multilingual and multimodal semantic-based tasks" (ASRU 2025). Con 580 millones de parametros y un repositorio de 4,6 GB, se distribuye en formato safetensors con codigo personalizado y se carga a traves de la libreria speechbrain, aunque la model card muestra un ejemplo de uso con transformers y trust_remote_code.

Es relevante porque cubre un hueco practico: la mayoria de los encoders de habla multilingues disponibles estan orientados a reconocimiento automatico del habla (ASR) o a tareas acusticas, mientras que SENSE se centra explicitamente en representaciones semanticas reutilizables. Al estar construido sobre un modelo base abierto y con receta de entrenamiento publica en SpeechBrain, permite reproducir y adaptar el pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder w2v-BERT 2.0 (transformer convolucional y auto-atencion) afinado para embeddings de habla |
| Parametros totales | 580.494.145 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio a 16 kHz; longitud maxima de utterance no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 90 idiomas de Common Voice |
| Licencia | no disponible |
| Formato de pesos | safetensors (custom_code, libreria speechbrain) |

## Arquitectura y entrenamiento

SENSE parte de facebook/w2v-bert-2.0, un encoder de habla que combina capas convolucionales de extraccion de caracteristicas con un transformer de auto-atencion, y lo afina para la produccion de embeddings semanticos a nivel de enunciado. La entrada es audio mono a 16 kHz procesado por un feature extractor; la salida es un vector por utterance que puede emplearse directamente en tareas de similitud o como entrada a clasificadores posteriores.

El entrenamiento se realizo con SpeechBrain sobre datos multilingues de Common Voice, cubriendo 90 idiomas. La receta completa esta publicada en el repositorio de SpeechBrain (recipes/CommonVoice/SENSE). La model card no detalla el numero de horas de audio, la composicion exacta del dataset, ni si se emplearon tecnicas de alineamiento contrastivo, RLHF o DPO; esa informacion debe consultarse en el articulo asociado. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Extraccion de embeddings semanticos de habla a nivel de enunciado a partir de audio de 16 kHz.
- Soporte multilingue sobre 90 idiomas de Common Voice, lo que permite comparar y recuperar audios entre idiomas en un mismo espacio vectorial.
- Uso como encoder base para tareas posteriores: clasificacion, recuperacion, agrupamiento y deteccion de similitud semantica entre utterances.
- Integracion con el ecosistema SpeechBrain y carga mediante transformers con trust_remote_code.
- No es un modelo generativo: no produce texto, no razona, no ejecuta codigo ni soporta tool calling.
- No se documentan capacidades de vision, audio generativo, modo thinking ni razonamiento multi-paso.

## Casos de uso

- Recuperacion de informacion hablada: indexar un archivo de audios y buscar por similitud semantica usando los embeddings de SENSE, lo que permite encontrar utterances con contenido similar aunque esten en idiomas distintos.
- Clasificacion de intenciones en asistentes de voz: usar los embeddings como entrada a un clasificador ligero entrenado con pocos ejemplos, aprovechando que el modelo ya captura semantica multilingue.
- Deduplicacion y agrupamiento de grabaciones: calcular similitud coseno entre embeddings para detectar audios repetidos o agrupar locuciones por tema en un corpus de Common Voice o similar.
- Sistemas de atencion al cliente multilingue: representar las llamadas como vectores para enrutarlas al agente o cola adecuada segun el tema, sin depender de transcripcion previa.
- Investigacion en linguistica computacional: comparar la estructura del espacio de embeddings entre idiomas para estudiar transferencia cross-lingue y alineamiento semantico.
- Filtrado y curaduria de datasets de voz: puntuar la similitud de cada utterance con respecto a un conjunto de referencia para seleccionar o descartar muestras antes de entrenar otros modelos.
- Base para sistemas de busqueda por voz en aplicaciones moviles: el modelo, con 580 millones de parametros, puede ejecutarse en servidor y servir embeddings a un cliente ligero para busqueda por similitud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,3 GB solo para pesos, mas activaciones y buffers; en la practica se recomienda al menos 4-6 GB.
- En fp16/bf16 el peso del modelo ronda 1,2 GB, por lo que cabria en GPUs de consumo con 8 GB o mas.
- GPUs recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia en precision media (RTX 3060 12 GB, RTX 4070, RTX 4090); para procesamiento por lotes a gran escala, A100 o H100.
- Cabe en GPU de consumo: si, en modelos como RTX 3060, RTX 4060 Ti, RTX 4070 o superiores.
- Opciones de despliegue: SpeechBrain (libreria nativa del modelo), transformers con trust_remote_code, y exportacion a ONNX si se necesita servir en produccion; no se documenta soporte nativo en vLLM, TGI, llama.cpp ni Ollama, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Proposito |
|---|---|---|---|---|---|
| SENSE (LIA-AvignonUniversity) | 580 M | audio 16 kHz, utterance-level | 90 (Common Voice) | no disponible | Embeddings semanticos de habla |
| facebook/w2v-bert-2.0 | ~580 M | audio 16 kHz | multilingue (no especificado) | no disponible en la informacion | Encoder de habla base para ASR y tareas acusticas |
| XLS-R (wav2vec 2.0) | 300 M - 2 B segun variante | audio 16 kHz | ~128 idiomas | no disponible en la informacion | Representaciones acusticas multilingues |
| Whisper (encoder) | 39 M - 1,5 B segun variante | audio 16 kHz, ventanas de 30 s | ~99 idiomas | no disponible en la informacion | ASR y traduccion; embeddings menos orientados a semantica pura |

La comparativa se basa en caracteristicas generales conocidas de estos modelos; no se dispone de resultados de benchmarks de SENSE para comparar rendimiento numerico.

## Limitaciones y advertencias

- No es un modelo generativo: no puede producir texto, codigo ni respuestas; su unica salida son embeddings.
- La licencia no esta indicada en la informacion disponible, por lo que el uso comercial queda sin garantia hasta consultar el repositorio o el articulo.
- No se documentan sesgos especificos, pero al entrenarse sobre Common Voice hereda los sesgos de dominio y de composicion de ese corpus (predominio de lectura de frases, cobertura desigual entre idiomas).
- El rendimiento puede degradarse en audios con ruido, acentos poco representados en Common Voice o dominios alejados del corpus de entrenamiento.
- La longitud maxima de utterance no esta especificada; audios muy largos pueden requerir segmentacion previa.
- Requiere trust_remote_code al cargarse con transformers, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de usarlo en produccion.
- No se han publicado resultados de benchmarks en la informacion disponible, por lo que no es posible validar su calidad frente a alternativas sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LIA-AvignonUniversity/SENSE
- Articulo SENSE (ASRU 2025): https://arxiv.org/abs/2509.12093
- Receta de entrenamiento en SpeechBrain: https://github.com/speechbrain/speechbrain/tree/develop/recipes/CommonVoice/SENSE
- Repositorio SpeechBrain: https://github.com/speechbrain/speechbrain/
- Web de SpeechBrain: https://speechbrain.github.io/
- Modelo base: https://huggingface.co/facebook/w2v-bert-2.0
