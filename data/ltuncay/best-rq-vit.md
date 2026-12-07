# ltuncay/BEST-RQ-ViT

## Resumen

BEST-RQ-ViT es un codificador de audio auto-supervisado desarrollado por ltuncay (Ludovic Tuncay) y entrenado sobre AudioSet durante 200.000 pasos de optimizacion. Forma parte de una linea de investigacion sobre representaciones de audio que incluye BEST-RQ-2, BEST-RQ-2.1 y BEST-RQ-2.2, y se presenta como la variante basada en Vision Transformer (ViT) del esquema BEST-RQ clasico. Genera embeddings de clip y de frame de 768 dimensiones a partir de formas de onda mono a 16 kHz.

El modelo resuelve el problema de obtener representaciones de audio genericas reutilizables para tareas posteriores (clasificacion de eventos sonoros, habla, musica y entorno) sin necesidad de etiquetas durante el preentrenamiento. Su interes actual radica en que es el punto de partida de una saga que ha escalado hasta BEST-RQ-2.2, que obtiene puntuaciones notablemente superiores en los benchmarks X-ARES y HEAR, y en que se distribuye como exportacion nativa de Transformers con implementacion custom incluida, sin requerir el repositorio de investigacion original.

La arquitectura es un Transformer de 12 capas y 768 dimensiones con 12 cabezas de atencion, con un frontend de espectrograma mel de 128 bins y proyeccion lineal de parches. El repositorio ocupa 0,3 GB y contiene 85.484.928 parametros segun los pesos en safetensors. La licencia es MIT y la tarea declarada en el pipeline es extraccion de caracteristicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 12 capas, 768 dimensiones, 12 cabezas de atencion; frontend mel de 128 bins con proyeccion lineal de parches |
| Parametros totales | 85.484.928 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no de texto; entrenado sobre AudioSet) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, con custom_code) |

## Arquitectura y entrenamiento

BEST-RQ-ViT sigue el esquema BEST-RQ (BERT-based Speech preTraining with Random Quantization): un unico codificador predice objetivos de un codebook de proyeccion aleatoria congelado a partir de caracteristicas de audio enmascaradas, sin un predictor de contextualizacion separado. La variante ViT sustituye el codificador Conformer habitual por un Transformer de 12 capas y 768 dimensiones, con 12 cabezas de atencion, y utiliza un frontend de espectrograma mel de 128 bins con proyeccion lineal de parches (patch shape de 16 en la informacion disponible, truncada en la model card).

El entrenamiento se realizo sobre AudioSet durante 200.000 pasos de optimizacion, en el mismo split que los demas modelos de 200k pasos de la comparativa (Audio-JEPA, BEST-RQ Conformer y BEST-RQ-2 original). No se detalla en la informacion proporcionada el numero de tokens de audio, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un codificador auto-supervisado). La model card advierte que las comparaciones entre filas de la tabla no constituyen una ablacion controlada de duracion de entrenamiento, ya que los ajustes de extraccion y evaluacion difieren entre ejecuciones.

## Capacidades

- Extraccion de embeddings de audio a nivel de clip y de frame, con dimensionalidad de 768.
- Procesamiento de formas de onda mono a 16 kHz.
- Preentrenamiento auto-supervisado orientado a fine-tuning posterior en tareas de clasificacion y etiquetado de audio.
- Cobertura de tres dominios acusticos evaluados: habla, musica y entorno.
- Soporte de evaluacion con ventanas solapadas (overlap50) para extraccion de caracteristicas.
- Integracion con la libreria transformers mediante implementacion custom incluida en el repositorio.
- No soporta tool calling, function calling, agentes ni generacion de texto: es un codificador, no un modelo generativo.
- Capacidades multilingues: no aplicables (modelo de audio).

## Casos de uso

- Clasificacion de eventos sonoros: el modelo actua como extractor de caracteristicas congelado y se entrena una cabeza lineal sobre los embeddings de clip para detectar clases de AudioSet en sistemas de monitorizacion acustica.
- Etiquetado de audio para catalogos musicales: los embeddings de frame permiten segmentar y etiquetar generos, instrumentos o estados de animo en bibliotecas de audio, aprovechando la puntuacion de 41,62 en la categoria Music de X-ARES.
- Analisis de entornos urbanos: con 34,50 en la categoria Environment de X-ARES, es adecuado para detectar sirenas, trafico o maquinaria en proyectos de sensorizacion acustica.
- Baseline de investigacion en representaciones de audio: sirve como punto de comparacion reproducible (200k pasos, AudioSet) frente a data2vec, wav2vec 2.0 o Audio-JEPA en estudios de aprendizaje auto-supervisado.
- Preentrenamiento para fine-tuning en dominios con pocas etiquetas: al ser un codificador auto-supervisado, se puede adaptar con conjuntos pequenos de datos etiquetados en tareas verticales (deteccion de fallos en maquinaria, bioacustica).
- Sistemas de busqueda y recuperacion de audio: los embeddings de 768 dimensiones permiten indexar clips y realizar busqueda por similitud vectorial en bases de datos de audio.
- Prototipado rapido con transformers: al incluir la implementacion custom y los pesos en safetensors, se puede cargar el modelo sin instalar el repositorio de investigacion original, lo que facilita la integracion en pipelines de experimentacion.

## Benchmarks y rendimiento

Resultados en X-ARES (0-100, mayor es mejor) para el modelo y las referencias de la misma comparativa:

| Modelo | Speech | Music | Environment | Global Mean | Mean of Means |
|---|---:|---:|---:|---:|---:|
| data2vec | 50,62 | 23,24 | 15,41 | 37,83 | 29,76 |
| wav2vec 2.0 | 41,79 | 34,94 | 29,52 | 37,84 | 35,42 |
| Whisper | 49,19 | 38,67 | 28,61 | 42,75 | 38,82 |
| Audio-JEPA | 29,64 | 44,27 | 25,61 | 31,18 | 33,17 |
| BEST-RQ (Conformer) | 40,43 | 35,58 | 30,81 | 37,43 | 35,60 |
| BEST-RQ (ViT) | 32,87 | 41,62 | 34,50 | 34,88 | 36,33 |
| BEST-RQ-2 | 38,49 | 54,40 | 46,39 | 43,21 | 46,43 |
| BEST-RQ-2.1 | 52,60 | 62,23 | 53,38 | 54,59 | 56,07 |
| BEST-RQ-2.2 | 53,78 | 63,90 | 55,71 | 56,11 | 57,80 |
| BEST-RQ-2.2 (2M) | 58,62 | 65,74 | 61,80 | 58,77 | 62,05 |
| BEST-RQ-2.2 (2M, overlap50) | 60,87 | 65,78 | 65,90 | 61,13 | 64,18 |

En HEAR (0-100, mayor es mejor), con extraccion `overlap50_two_phase`, los resultados disponibles son:

| Modelo | Speech | Music | Environment | Global Mean | Mean of Means | Cobertura |
|---|---:|---:|---:|---:|---:|---|
| Audio-JEPA | 36,53 | 74,20 | 51,85 | 56,42 | 54,19 | 19/19 |
| BEST-RQ-2 | 50,74 | 79,46 | 69,21 | 67,69 | 66,47 | 19/19 |
| BEST-RQ-2.1 | 64,74 | 86,47 | 70,83 | 75,50 | 74,02 | 19/19 |
| BEST-RQ-2.2 | 65,76 | 85,13 | 76,19 | 76,66 | 75,69 | 19/19 |
| BEST-RQ-2.2 (2M) | 70,18 | 85,38 | 81,82 | 79,64 | 79,13 | 19/19 |

No se han publicado resultados de HEAR para BEST-RQ-ViT en la informacion disponible. La model card advierte que estas cifras son resultados de investigacion reportados, no nuevas ejecuciones de benchmark de las exportaciones de Transformers, y que las metricas de las filas de 2M usan la metrica Combined registrada en W&B.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,35 GB solo para pesos (85,5 M de parametros); en fp16 aproximadamente 0,17 GB. El consumo real dependera de la longitud de audio y del tamano de lote.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en fp32; para procesamiento por lotes a gran escala se recomiendan A100 o H100.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: transformers con `trust_remote_code=True` (la implementacion custom esta incluida); el formato safetensors es compatible con pipelines de inferencia estandar. No se confirma soporte de llama.cpp, Ollama, vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | X-ARES Global Mean | HEAR Global Mean | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BEST-RQ-ViT | 85,5 M | no disponible | 34,88 | no disponible | MIT | Hugging Face (ltuncay) |
| BEST-RQ-2.2 | no disponible | no disponible | 56,11 | 76,66 | no disponible | Hugging Face (ltuncay) |
| Audio-JEPA | no disponible | no disponible | 31,18 | 56,42 | no disponible | Hugging Face (ltuncay) |
| data2vec-audio-base | no disponible | no disponible | 37,83 | no disponible | no disponible | Hugging Face (facebook) |
| wav2vec2-large-100k-voxpopuli | no disponible | no disponible | 37,84 | no disponible | no disponible | Hugging Face (facebook) |

BEST-RQ-ViT obtiene el mejor resultado de su grupo de 200k pasos en la categoria Environment de X-ARES (34,50) y el segundo mejor en Music (41,62), pero queda por detras de data2vec y wav2vec 2.0 en Speech y en Global Mean. Las variantes posteriores de la saga (BEST-RQ-2.1 y 2.2) superan ampliamente a este baseline en todas las categorias.

## Limitaciones y advertencias

- Es un codificador de caracteristicas, no un modelo generativo: no produce texto, no soporta instrucciones ni razonamiento.
- Rendimiento en habla limitado (32,87 en X-ARES Speech), inferior a data2vec, wav2vec 2.0 y Whisper; no es la mejor opcion para tareas centradas en voz.
- Las comparativas de la model card mezclan ajustes de extraccion y evaluacion distintos; el propio autor advierte que no constituyen una ablacion controlada.
- Riesgo de sesgo derivado de AudioSet: la distribucion de clases y dominios del dataset condiciona las representaciones aprendidas.
- No hay informacion sobre el comportamiento en idiomas o acentos concretos, ni sobre robustez ante ruido o dominios fuera de AudioSet.
- La licencia MIT permite uso comercial, pero no se detallan condiciones adicionales sobre los datos de entrenamiento (AudioSet tiene sus propias condiciones de uso).
- No se han publicado datos de latencia, throughput ni consumo de VRAM medidos para esta exportacion concreta.
- El modelo ha sido superado por versiones posteriores de la misma linea; para nuevos proyectos conviene evaluar BEST-RQ-2.2 o BEST-RQ-2.2-base-2M, recomendado explicitamente por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ltuncay/BEST-RQ-ViT
- BEST-RQ-2.2-base-2M (recomendado por el autor): https://huggingface.co/ltuncay/BEST-RQ-2.2-base-2M
- BEST-RQ-2.2-base: https://huggingface.co/ltuncay/BEST-RQ-2.2-base
- BEST-RQ-2.1-base: https://huggingface.co/ltuncay/BEST-RQ-2.1-base
- BEST-RQ-2: https://huggingface.co/ltuncay/BEST-RQ-2
- Audio-JEPA-base: https://huggingface.co/ltuncay/Audio-JEPA-base
- Paper BEST-RQ-2 (arXiv 2606.30700): https://arxiv.org/abs/2606.30700
- Paper X-ARES (arXiv 2505.16369): https://arxiv.org/abs/2505.16369
- Paper HEAR (arXiv 2203.03022): https://arxiv.org/abs/2203.03022
- Repositorio del proyecto: https://github.com/LudovicTuncay/audio-embeddings
- Resultados HEAR 2M: https://github.com/LudovicTuncay/audio-embeddings/blob/master/docs/data/best_rq_2_2_2m_results.json
- Evaluacion X-ARES en W&B: https://wandb.ai/tuncay-ludovic/X-ARES/runs/cw0rrt7o
- Evaluacion X-ARES overlap50 en W&B: https://wandb.ai/tuncay-ludovic/X-ARES/runs/a7a3fy9z
- Evaluacion HEAR 2M en W&B: https://wandb.ai/tuncay-ludovic/HEAR/runs/hear-v2-aa56c55deb6099f6
- data2vec-audio-base: https://huggingface.co/facebook/data2vec-audio-base
- wav2vec2-large-100k-voxpopuli: https://huggingface.co/facebook/wav2vec2-large-100k-voxpopuli
- whisper-base: https://huggingface.co/openai/whisper-base
