# ltuncay/Audio-JEPA-base

## Resumen

Audio-JEPA-base es un codificador de audio auto-supervisado desarrollado por ltuncay (Ludovic Tuncay) que genera embeddings de audio de 768 dimensiones a partir de formas de onda mono a 16 kHz. Se entrenó sobre AudioSet durante 200.000 pasos de optimización y sigue el paradigma JEPA (Joint-Embedding Predictive Architecture), aprendiendo a predecir las representaciones latentes de parches de espectrograma enmascarados a partir de un profesor con media móvil exponencial. El repositorio contiene únicamente el codificador estudiante, que es la ruta de inferencia del modelo de investigación; el predictor y el profesor del preentrenamiento se omiten.

Es relevante ahora porque ofrece una alternativa ligera (85,5 millones de parámetros, 0,3 GB) para extracción de características de audio sin necesidad de instalar el repositorio de investigación, con implementación custom dentro de Transformers y licencia MIT. Esta versión es una ejecución de entrenamiento actualizada (16 kHz, 200.000 pasos) y no una reproducción exacta del modelo original presentado en ICME 2025 (32 kHz, 100.000 pasos); el autor reporta mejores resultados en X-ARES para este checkpoint.

El modelo no está pensado para generación de texto ni para tareas generativas: es un extractor de features que sirve como base para fine-tuning en clasificación de audio, etiquetado de eventos sonoros, reconocimiento de habla, música y entornos acústicos. Su comparativa interna con la familia BEST-RQ-2 muestra que es un punto de partida razonable pero claramente superado por los checkpoints más recientes del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA (Joint-Embedding Predictive Architecture) sobre codificador tipo transformer con implementación custom en Transformers |
| Parametros totales | 85.484.928 (85,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio definida por la configuración de preprocesamiento; no se especifica en la información) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo de audio, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Frecuencia de muestreo | 16 kHz, mono |
| Dimensión de embedding | 768 (clip y frame) |
| Pasos de entrenamiento | 200.000 |
| Dataset de entrenamiento | AudioSet |
| Tamaño del repositorio | 0,3 GB |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

Audio-JEPA-base emplea el paradigma JEPA: un codificador estudiante procesa parches de espectrograma parcialmente enmascarados y se entrena para predecir las representaciones latentes de esos parches tal como las produce un profesor con media móvil exponencial (EMA). El objetivo opera en el espacio latente, no en el espacio de píxeles o de espectrograma reconstruido, lo que evita la necesidad de reconstruir la señal y favorece representaciones semánticas de alto nivel. El export publicado incluye solo el estudiante, que coincide con la ruta de inferencia del modelo de investigación.

El entrenamiento se realizó sobre AudioSet durante 200.000 pasos de optimización con formas de onda de 16 kHz. Esta ejecución (identificada como `jp6l70l6`) difiere del modelo original de ICME 2025, que usaba 32 kHz y 100.000 pasos. No se detalla en la información disponible la composición exacta del dataset, el número de tokens vistos ni si hubo etapas de ajuste fino supervisado o preferencias; el modelo es puramente auto-supervisado en su fase publicada. La implementación es custom dentro de Transformers, por lo que no requiere instalar el repositorio de investigación para usar el checkpoint.

## Capacidades

- Extracción de embeddings de audio a nivel de clip (768 dimensiones) y a nivel de frame (768 dimensiones) a partir de audio mono a 16 kHz.
- Aprendizaje auto-supervisado orientado a representaciones transferibles para tareas downstream de audio.
- Soporte de fine-tuning sobre el codificador para clasificación y etiquetado de eventos sonoros.
- Cobertura de tres dominios acústicos evaluados: habla, música y entorno.
- Integración nativa con el pipeline `feature-extraction` de Transformers.
- No soporta generación de texto, tool calling, agentes, visión ni audio generativo.
- Capacidades multilingües: no aplicable (modelo de audio, no de lenguaje).
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Etiquetado de eventos sonoros en producción: el codificador genera embeddings de frame que se pueden alimentar a un clasificador ligero para detectar eventos (cristales rotos, alarmas, tráfico) en streams de audio continuos, con un coste de cómputo bajo gracias a sus 85,5 M de parámetros.
- Clasificación de escenas acústicas: usar los embeddings de clip como entrada a una regresión logística o MLP para categorizar entornos (oficina, calle, parque, interior doméstico) en sistemas de monitorización ambiental.
- Preprocesado para pipelines de ASR: extraer representaciones de frame como características intermedias en sistemas de reconocimiento de habla de bajo recursos, especialmente cuando no se dispone de un modelo ASR preentrenado específico del dominio.
- Búsqueda y recuperación de audio por similitud: indexar embeddings de clip en una base vectorial para recuperación semántica de fragmentos de audio en archivos de podcasts, grabaciones de campo o bibliotecas musicales.
- Detección de anomalías acústicas en mantenimiento industrial: entrenar un detector sobre embeddings de frame para identificar patrones sonoros anómalos en maquinaria, aprovechando que el modelo captura estructura acústica general de AudioSet.
- Análisis de contenido musical: usar los embeddings de clip para tareas de similitud entre fragmentos, agrupación por género o estilo, o como base para clasificadores de instrumentos, dado el rendimiento relativamente alto en la categoría de música (44,27 en X-ARES).
- Prototipado rápido en investigación: al estar disponible como modelo de Transformers con licencia MIT, permite experimentar con representaciones JEPA de audio sin montar el repositorio de investigación ni dependencias adicionales.

## Benchmarks y rendimiento

Resultados en X-ARES (escala 0-100, mayor es mejor). Todas las filas de 200.000 pasos usan el mismo split de AudioSet; BEST-RQ-2.2 (2M) usa 2.000.000 pasos.

| Modelo | Speech | Music | Environment | Global Mean | Mean of Means |
|---|---:|---:|---:|---:|---:|
| data2vec | 50,62 | 23,24 | 15,41 | 37,83 | 29,76 |
| wav2vec 2.0 | 41,79 | 34,94 | 29,52 | 37,84 | 35,42 |
| Whisper | 49,19 | 38,67 | 28,61 | 42,75 | 38,82 |
| Audio-JEPA (este modelo) | 29,64 | 44,27 | 25,61 | 31,18 | 33,17 |
| BEST-RQ (Conformer) | 40,43 | 35,58 | 30,81 | 37,43 | 35,60 |
| BEST-RQ (ViT) | 32,87 | 41,62 | 34,50 | 34,88 | 36,33 |
| BEST-RQ-2 | 38,49 | 54,40 | 46,39 | 43,21 | 46,43 |
| BEST-RQ-2.1 | 52,60 | 62,23 | 53,38 | 54,59 | 56,07 |
| BEST-RQ-2.2 | 53,78 | 63,90 | 55,71 | 56,11 | 57,80 |
| BEST-RQ-2.2 (2M) | 58,62 | 65,74 | 61,80 | 58,77 | 62,05 |
| BEST-RQ-2.2 (2M, overlap50) | 60,87 | 65,78 | 65,90 | 61,13 | 64,18 |

Resultados en HEAR (escala 0-100, mayor es mejor), extracción `overlap50_two_phase`, cobertura 19/19 tareas en todos los modelos del proyecto:

| Modelo | Speech | Music | Environment | Global Mean | Mean of Means |
|---|---:|---:|---:|---:|---:|
| Audio-JEPA (este modelo) | 36,53 | 74,20 | 51,85 | 56,42 | 54,19 |
| BEST-RQ-2 | 50,74 | 79,46 | 69,21 | 67,69 | 66,47 |
| BEST-RQ-2.1 | 64,74 | 86,47 | 70,83 | 75,50 | 74,02 |
| BEST-RQ-2.2 | 65,76 | 85,13 | 76,19 | 76,66 | 75,69 |
| BEST-RQ-2.2 (2M) | 70,18 | 85,38 | 81,82 | 79,64 | 79,13 |

Advertencia del autor: las puntuaciones de Audio-JEPA corresponden a la ejecución de 16 kHz y 200.000 pasos (`jp6l70l6`), no al modelo original de ICME 2025 (32 kHz, 100.000 pasos). Las configuraciones de extracción y evaluación difieren entre ejecuciones, por lo que la tabla no constituye una ablación controlada de duración de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 85,5 M de parámetros (0,34 GB de pesos), más el coste de activaciones de la ventana de audio; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, aunque para este tamaño las consumer son suficientes.
- Cabe en GPU consumer: sí, en cualquier modelo con 4 GB o más de VRAM, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: Transformers con `pipeline("feature-extraction")` y carga vía `trust_remote_code=True` por la implementación custom; exportación a ONNX o TorchScript para servir con FastAPI o Triton; no se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | X-ARES Global Mean | HEAR Global Mean | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Audio-JEPA-base (este) | 85,5 M | no disponible | 31,18 | 56,42 | MIT | Hugging Face, Transformers |
| BEST-RQ-2.2-base | no disponible | no disponible | 56,11 | 76,66 | no disponible | Hugging Face |
| BEST-RQ-2.2-base-2M | no disponible | no disponible | 58,77 (61,13 con overlap50) | 79,64 | no disponible | Hugging Face |
| data2vec-audio-base | no disponible | no disponible | 37,83 | no disponible | no disponible | Hugging Face |
| wav2vec2-large-100k-voxpopuli | no disponible | no disponible | 37,84 | no disponible | no disponible | Hugging Face |
| whisper-base | no disponible | no disponible | 42,75 | no disponible | no disponible | Hugging Face |

Audio-JEPA-base queda por debajo de los baselines preentrenados en la media global de X-ARES (31,18 frente a 37,83-42,75), aunque supera a todos ellos en la categoría de música (44,27). La familia BEST-RQ-2 del mismo autor lo supera de forma consistente en ambas suites, especialmente en habla y entorno.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, transcripciones ni audio; solo embeddings.
- Rendimiento en habla claramente inferior a los baselines (29,64 en X-ARES frente a 41,79-50,62 de wav2vec 2.0, data2vec y Whisper), lo que limita su uso directo en tareas centradas en voz.
- Los resultados publicados corresponden a una ejecución distinta del modelo original de ICME 2025; no deben citarse como resultados del paper original.
- Las comparativas entre filas de las tablas de benchmarks no son una ablación controlada: difieren pasos de entrenamiento, configuraciones de extracción y conjuntos de evaluación.
- Riesgo de sesgo heredado de AudioSet, que no representa de forma equilibrada todos los dominios acústicos, idiomas, acentos ni contextos culturales.
- No se documentan limitaciones de idioma porque el modelo no opera sobre lenguaje, pero su comportamiento en habla no inglesa o con acentos poco representados en AudioSet no está evaluado.
- Licencia MIT: permite uso comercial y modificación, pero el usuario debe verificar las condiciones de los datos de entrenamiento subyacentes (AudioSet) si su aplicación es sensible.
- Requiere `trust_remote_code=True` por la implementación custom, lo que implica ejecutar código del repositorio; conviene auditar el código antes de desplegarlo en producción.
- No se especifican la ventana de audio soportada, el padding, el enmascaramiento en inferencia ni los parámetros exactos de preprocesamiento más allá de la frecuencia de 16 kHz, lo que puede afectar a la reproducibilidad.
- El modelo tiene pocas descargas y un solo like en el momento de la consulta; no hay evidencia de validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ltuncay/Audio-JEPA-base
- Modelo original ICME 2025 (32 kHz, 100.000 pasos): https://huggingface.co/ltuncay/Audio-JEPA
- BEST-RQ-2.2-base-2M (recomendado por el autor): https://huggingface.co/ltuncay/BEST-RQ-2.2-base-2M
- BEST-RQ-2.2-base: https://huggingface.co/ltuncay/BEST-RQ-2.2-base
- BEST-RQ-2.1-base: https://huggingface.co/ltuncay/BEST-RQ-2.1-base
- BEST-RQ-2: https://huggingface.co/ltuncay/BEST-RQ-2
- BEST-RQ-ViT: https://huggingface.co/ltuncay/BEST-RQ-ViT
- Repositorio del proyecto: https://github.com/LudovicTuncay/audio-embeddings
- Paper BEST-RQ-2: https://arxiv.org/abs/2606.30700
- Paper X-ARES: https://arxiv.org/abs/2505.16369
- Paper HEAR: https://arxiv.org/abs/2203.03022
- Evaluación W&B de Audio-JEPA (run `jp6l70l6`): https://wandb.ai/tuncay-ludovic/audio%20embeddings/runs/jp6l70l6
- Evaluación W&B X-ARES (BEST-RQ-2.2 2M, original): https://wandb.ai/tuncay-ludovic/X-ARES/runs/cw0rrt7o
- Evaluación W&B X-ARES (BEST-RQ-2.2 2M, overlap50): https://wandb.ai/tuncay-ludovic/X-ARES/runs/a7a3fy9z
- Evaluación W&B HEAR (BEST-RQ-2.2 2M): https://wandb.ai/tuncay-ludovic/HEAR/runs/hear-v2-aa56c55deb6099f6
- data2vec-audio-base: https://huggingface.co/facebook/data2vec-audio-base
- wav2vec2-large-100k-voxpopuli: https://huggingface.co/facebook/wav2vec2-large-100k-voxpopuli
- whisper-base: https://huggingface.co/openai/whisper-base
