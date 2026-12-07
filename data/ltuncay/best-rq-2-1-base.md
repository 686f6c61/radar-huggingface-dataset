# ltuncay/BEST-RQ-2.1-base

## Resumen

BEST-RQ-2.1-base es un codificador de audio auto-supervisado desarrollado por ltuncay, entrenado sobre AudioSet durante 200.000 pasos de optimizador. Forma parte de la familia BEST-RQ-2, una revisión del método BEST-RQ original presentada en el artículo arXiv 2606.30700, y su propósito es generar representaciones (embeddings) de audio de alta calidad que sirvan como base para tareas posteriores de clasificación, etiquetado y recuperación de audio.

El modelo procesa formas de onda mono a 16 kHz y produce embeddings de 768 dimensiones, tanto a nivel de clip completo como a nivel de frame. Su arquitectura es un transformer de 12 capas con 768 dimensiones ocultas y 12 cabezas de atención, con un frontend basado en espectrograma mel de 128 bandas y proyección lineal de parches de 128 bins por 4 frames. Incorpora RoPE temporal, RMSNorm, SwiGLU y normalización QK.

La relevancia de este checkpoint radica en su rendimiento en los benchmarks X-ARES y HEAR, donde supera de forma clara a los codificadores auto-supervisados clásicos (data2vec, wav2vec 2.0, Whisper base) y a las variantes previas de BEST-RQ. Con 85,5 millones de parámetros y licencia MIT, es un modelo ligero y permisivo para construir pipelines de embeddings de audio en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 12 capas, 768 dimensiones, 12 cabezas de atencion; frontend mel de 128 bandas con proyeccion lineal de parches (128 bins x 4 frames) |
| Parametros totales | 85.482.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrada definida por la configuracion de extraccion; el modelo opera sobre parches de 4 frames) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no de texto; entrenado sobre AudioSet, multilingue por naturaleza de los datos) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, requiere custom_code) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer estándar de 12 capas con 768 dimensiones y 12 cabezas de atención. La entrada es un espectrograma mel de 128 bandas que se divide en parches de 128 bins por 4 frames temporales, proyectados linealmente al espacio del transformer. Sobre el tronco se aplican RoPE temporal (para codificar posición en el eje de tiempo), RMSNorm, activaciones SwiGLU y normalización QK, innovaciones tomadas de transformers modernos de lenguaje adaptadas al dominio audio.

El entrenamiento es auto-supervisado sobre AudioSet con el objetivo BEST-RQ-2, una evolución del método BEST-RQ original. El checkpoint se entrenó con un presupuesto configurado de 200.000 pasos de optimizador. El repositorio incluye el codificador entrenado, la configuración de preprocesado y la implementación custom de Transformers, de modo que no es necesario instalar el repositorio de investigación para usar el modelo. No se detalla en la información disponible el número total de tokens de audio vistos, la composición exacta del dataset ni si hubo etapas de ajuste fino supervisado o preferencias.

## Capacidades

- Extracción de embeddings de audio a nivel de clip (768 dimensiones) y a nivel de frame.
- Procesamiento de audio mono a 16 kHz.
- Aprendizaje auto-supervisado orientado a representaciones transferibles para tareas downstream.
- Soporte de fine-tuning posterior sobre tareas específicas de clasificación y etiquetado.
- Cobertura de tres dominios acústicos: habla, música y entorno, según los benchmarks X-ARES y HEAR.
- Integración con la librería transformers mediante custom_code, sin dependencias del repositorio de investigación.
- No dispone de generación de texto, tool calling, capacidades de agente ni modo de razonamiento; es exclusivamente un codificador de características.

## Casos de uso

- Etiquetado automático de audio en catálogos musicales: los embeddings de clip permiten entrenar clasificadores lineales de género, instrumento o estado de ánimo con pocos datos etiquetados, gracias a la puntuación de 86,47 en la categoría de música de HEAR.
- Detección de eventos sonoros en entornos urbanos o industriales: los embeddings por frame y la puntuación de 70,83 en la categoría de entorno de HEAR lo hacen adecuado para monitorización acústica y vigilancia de maquinaria.
- Búsqueda y recuperación de audio por similitud: indexar los embeddings de 768 dimensiones en una base vectorial permite búsquedas por similitud semántica sobre archivos de audio.
- Preprocesado para sistemas de reconocimiento de habla: el modelo sirve como extractor de características congelado para modelos ASR de dominio específico, reduciendo la necesidad de datos etiquetados de habla.
- Moderación de contenido audiovisual: clasificación de clips con habla, música o ruido de fondo para enrutar contenido o aplicar políticas automáticas.
- Segmentación y análisis de podcasts: los embeddings por frame permiten detectar cambios de locutor, secciones musicales o pausas, útil para indexación y resúmenes de episodios.
- Investigación en representaciones auto-supervisadas: como checkpoint ligero y de licencia MIT, sirve de base para experimentos de transferencia y ablaciones sin coste de licencia.

## Benchmarks y rendimiento

Resultados en X-ARES (0-100, mayor es mejor). Los modelos de 200k pasos comparten el mismo split de AudioSet; BEST-RQ-2.2 (2M) usa 2.000.000 pasos.

| Modelo | Habla | Musica | Entorno | Media global | Media de medias |
|---|---:|---:|---:|---:|---:|
| data2vec | 50,62 | 23,24 | 15,41 | 37,83 | 29,76 |
| wav2vec 2.0 | 41,79 | 34,94 | 29,52 | 37,84 | 35,42 |
| Whisper base | 49,19 | 38,67 | 28,61 | 42,75 | 38,82 |
| Audio-JEPA | 29,64 | 44,27 | 25,61 | 31,18 | 33,17 |
| BEST-RQ (Conformer) | 40,43 | 35,58 | 30,81 | 37,43 | 35,60 |
| BEST-RQ (ViT) | 32,87 | 41,62 | 34,50 | 34,88 | 36,33 |
| BEST-RQ-2 | 38,49 | 54,40 | 46,39 | 43,21 | 46,43 |
| **BEST-RQ-2.1** | **52,60** | **62,23** | **53,38** | **54,59** | **56,07** |
| BEST-RQ-2.2 | 53,78 | 63,90 | 55,71 | 56,11 | 57,80 |
| BEST-RQ-2.2 (2M) | 58,62 | 65,74 | 61,80 | 58,77 | 62,05 |
| BEST-RQ-2.2 (2M, overlap50) | 60,87 | 65,78 | 65,90 | 61,13 | 64,18 |

Resultados en HEAR (0-100, mayor es mejor), extracción `overlap50_two_phase`.

| Modelo | Habla | Musica | Entorno | Media global | Media de medias | Cobertura |
|---|---:|---:|---:|---:|---:|---|
| Audio-JEPA | 36,53 | 74,20 | 51,85 | 56,42 | 54,19 | 19/19 |
| BEST-RQ-2 | 50,74 | 79,46 | 69,21 | 67,69 | 66,47 | 19/19 |
| **BEST-RQ-2.1** | **64,74** | **86,47** | **70,83** | **75,50** | **74,02** | 19/19 |
| BEST-RQ-2.2 | 65,76 | 85,13 | 76,19 | 76,66 | 75,69 | 19/19 |
| BEST-RQ-2.2 (2M) | 70,18 | 85,38 | 81,82 | 79,64 | 79,13 | 19/19 |

Nota del autor: las puntuaciones de 2M usan la métrica Combined registrada (media de linear-probe y k-NN) y las configuraciones de extracción difieren entre ejecuciones, por lo que no constituyen una ablación controlada de duración de entrenamiento. Estas evaluaciones preceden a la exportación a Transformers.

## Requisitos de hardware

- VRAM estimada para inferencia: con 85,5 millones de parámetros en fp32, los pesos ocupan aproximadamente 0,34 GB; en fp16, unos 0,17 GB. La memoria adicional depende de la longitud del audio y del tamaño de lote.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM es suficiente para inferencia por lotes pequeños; A100 o H100 solo son necesarias para extracción masiva a gran escala.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, con amplio margen.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere custom_code del repositorio); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que están orientadas a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | X-ARES media global | HEAR media global | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BEST-RQ-2.1-base | 85,5 M | audio 16 kHz, parches de 4 frames | 54,59 | 75,50 | MIT | Hugging Face (transformers) |
| BEST-RQ-2.2-base | no disponible | audio 16 kHz | 56,11 | 76,66 | no disponible | Hugging Face |
| wav2vec 2.0 large | no disponible | audio 16 kHz | 37,84 | no disponible | no disponible | Hugging Face (facebook) |
| Whisper base | no disponible | audio 16 kHz | 42,75 | no disponible | no disponible | Hugging Face (openai) |
| data2vec-audio-base | no disponible | audio 16 kHz | 37,83 | no disponible | no disponible | Hugging Face (facebook) |

BEST-RQ-2.1-base supera a los codificadores clásicos en X-ARES por un margen amplio (más de 11 puntos sobre Whisper base y más de 16 sobre wav2vec 2.0) y queda ligeramente por debajo de BEST-RQ-2.2-base, su sucesor inmediato dentro de la misma familia.

## Limitaciones y advertencias

- Es un codificador de características, no un modelo generativo: no produce texto, transcripciones ni respuestas; requiere una cabeza de clasificación o un pipeline downstream.
- El entrenamiento se realizó sobre AudioSet, con los sesgos de dominio y de anotación de ese corpus; el rendimiento puede degradarse en dominios acústicos poco representados.
- No se han publicado datos sobre sesgos demográficos, acentos o idiomas específicos; conviene validar en el dominio objetivo antes de producción.
- Riesgo de alucinación no aplicable en el sentido generativo, pero los embeddings pueden producir clasificaciones erróneas con alta confianza en audio fuera de distribución.
- La longitud de contexto y la ventana de entrada no están documentadas de forma explícita; la configuración de extracción (por ejemplo, ventanas solapadas al 50 %) afecta a los resultados y debe replicarse para obtener cifras comparables.
- Requiere `trust_remote_code=True` en transformers, lo que implica ejecutar código del autor; auditar el código antes de desplegar.
- Las puntuaciones de benchmarks proceden de ejecuciones de investigación previas a la exportación a Transformers y no de una reevaluación del checkpoint exportado.
- Licencia MIT: permisiva para uso comercial, pero sin garantías del autor; verificar la procedencia de los datos de AudioSet para usos sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ltuncay/BEST-RQ-2.1-base
- Modelo recomendado sucesor (BEST-RQ-2.2-base-2M): https://huggingface.co/ltuncay/BEST-RQ-2.2-base-2M
- Modelo previo (BEST-RQ-2): https://huggingface.co/ltuncay/BEST-RQ-2
- Modelo sucesor (BEST-RQ-2.2-base): https://huggingface.co/ltuncay/BEST-RQ-2.2-base
- Variante ViT (BEST-RQ-ViT): https://huggingface.co/ltuncay/BEST-RQ-ViT
- Audio-JEPA-base: https://huggingface.co/ltuncay/Audio-JEPA-base
- Articulo BEST-RQ-2 (arXiv 2606.30700): https://arxiv.org/abs/2606.30700
- Articulo X-ARES (arXiv 2505.16369): https://arxiv.org/abs/2505.16369
- Articulo HEAR (arXiv 2203.03022): https://arxiv.org/abs/2203.03022
- Repositorio del proyecto: https://github.com/LudovicTuncay/audio-embeddings
- Resultados por tarea de BEST-RQ-2.2 (2M): https://github.com/LudovicTuncay/audio-embeddings/blob/master/docs/data/best_rq_2_2_2m_results.json
- Evaluacion X-ARES en W&B: https://wandb.ai/tuncay-ludovic/X-ARES/runs/cw0rrt7o
- Evaluacion X-ARES con ventanas solapadas: https://wandb.ai/tuncay-ludovic/X-ARES/runs/a7a3fy9z
- Evaluacion HEAR en W&B: https://wandb.ai/tuncay-ludovic/HEAR/runs/hear-v2-aa56c55deb6099f6
