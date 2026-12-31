# HugMinjun/MotionJEPA3-DynamicMemory

## Resumen

MotionJEPA3-DynamicMemory es un modelo experimental de predicción de movimiento y generación de vídeo desarrollado por el usuario HugMinjun, construido como un ajuste fino (fine-tune) del modelo base nvidia/Cosmos-Predict2.5-2B. Combina un DiT (Diffusion Transformer) con memoria dinámica y un codificador de movimiento propio denominado Motion JEPA3, inspirado en los modelos de predicción conjunta (JEPA) y en el trabajo previo CompVis/WhatMoves. El modelo está pensado para generar secuencias de vídeo guiadas por la dinámica del movimiento observado en fotogramas previos.

El repositorio incluye los pesos del DiT (paso 30.000 de entrenamiento) junto con el error de predicción del JEPA por fotograma, que el DiT necesita para generar, y los checkpoints de entrenamiento de Motion JEPA3 (etapas A y B). El tamaño del repositorio es de 15,4 GB. Toda la arquitectura se apoya en el espacio de latentes de Cosmos-Predict2.5-2B y añade un mecanismo de memoria dinámica que incorpora la predicción de movimiento del codificador JEPA al proceso de difusión.

Su relevancia es experimental: se publica con 0 descargas y 0 likes en el momento de redactar esta ficha, y bajo la NVIDIA Open Model License, por lo que no es un modelo de producción, sino una línea de investigación abierta que muestra cómo acoplar un encoder JEPA de movimiento a un DiT de difusión para generar vídeo sensible al movimiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con memoria dinámica, ajustado desde nvidia/Cosmos-Predict2.5-2B; incluye un codificador de movimiento Motion JEPA3 y un codificador de contenido de CompVis/WhatMoves |
| Parámetros totales | No disponible (el modelo base Cosmos-Predict2.5-2B tiene 2B; el repositorio pesa 15,4 GB) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (trabaja sobre secuencias de vídeo por fotogramas) |
| Tipos de cuantización | No disponible (los pesos del DiT están publicados en fp32) |
| Idiomas soportados | No disponible |
| Licencia | nvidia-open-model-license (NVIDIA Open Model License); los codificadores de movimiento y contenido proceden de WhatMoves (MIT / Apache 2.0) |
| Formato de pesos | safetensors (DiT y codificadores); checkpoints de entrenamiento en .pt; estadísticas en .npz; metadatos en JSON |

## Arquitectura y entrenamiento

La arquitectura combina dos componentes principales. Por un lado, un DiT con memoria dinámica, ajustado desde nvidia/Cosmos-Predict2.5-2B en fp32, cuyo checkpoint publicado corresponde al paso 30.000 de entrenamiento (`dit/step_030000.safetensors`). El DiT incorpora un mecanismo de memoria dinámica que consume la predicción de movimiento del modelo JEPA (proporcionada en `dit/forecast_error_B.json` como error de predicción por fotograma en píxeles) durante el proceso generativo. Por otro, Motion JEPA3, un codificador de movimiento entrenado en dos etapas: una etapa A con codificador en línea y EMA (`enc_online`, `enc_ema`) y predictor, que finaliza en el paso 4.376, y una etapa B que parte de esa etapa A y solo entrena el predictor. El codificador de movimiento parte de CompVis/WhatMoves, del que hereda también el codificador de contenido congelado durante el entrenamiento.

El repositorio conserva además checkpoints de experimentos previos en `motion_jepa3/checkpoints/history/`: una ejecución con máscara completa, una variante de posición que predice desplazamiento desde la posición actual y otra que corrige una extrapolación a velocidad constante. Todos ellos se detuvieron antes de tiempo y se mantienen solo con fines comparativos. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es la integración de un módulo de predicción de movimiento tipo JEPA como señal de memoria dentro del DiT de difusión, una combinación poco habitual frente a los condicionamientos porCLIP o texto.

## Capacidades

- Generación de vídeo condicionada por la dinámica de movimiento predicha por el codificador JEPA, orientada a secuencias por fotogramas.
- Predicción de movimiento con Motion JEPA3 (etapas A y B) mediante un predictor en el espacio latente del codificador de movimiento.
- Estimación de desplazamiento de objetos: los checkpoints históricos documentan variantes de cabeza de posición que predicen desplazamiento desde la última posición conocida, desde la posición actual o corrigiendo una extrapolación a velocidad constante.
- Capacidad de memoria dinámica: el DiT consume el error de predicción por fotograma para mantener coherencia temporal entre fotogramas.
- Reutilización del codificador de contenido de WhatMoves (congelado) como entrada del codificador de movimiento.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, function calling, agentes ni multilingüismo.

## Casos de uso

- Generación de vídeo con coherencia temporal: el DiT consume la predicción de movimiento por fotograma (forecast_error_B.json) para mantener la consistencia de objetos entre fotogramas; adecuado para prototipar vídeo sintético a partir de latentes condicionados por movimiento.
- Investigación en modelos JEPA aplicados a vídeo: los checkpoints de las etapas A y B permiten reproducir y analizar cómo la predicción de movimiento latente mejora la generación, comparando con las ejecuciones históricas con máscara completa y con cabeza de posición.
- Estimación de desplazamiento de objetos en secuencias: las variantes de cabeza de posición (desde última posición conocida, desde posición actual, extrapolación a velocidad constante) sirven para experimentos de seguimiento de objetos en el espacio latente.
- Estudio de acoplamiento encoder-generador: el repositorio documenta exactamente cómo se carga el codificador de movimiento de WhatMoves y se convierte al formato de MotionJEPA3-DynamicMemory, útil como caso práctico de integración de un encoder JEPA con un DiT de difusión.
- Prototipado de memoria dinámica en difusión: el mecanismo de memoria dinámica que consume el error de predicción del JEPA es un punto de partida para experimentar con condicionamientos temporales en modelos de difusión.
- Base para fine-tuning sobre Cosmos-Predict2.5-2B: los scripts de conversión y los checkpoints intermedios permiten a un equipo reanudar o reentrenar el ajuste con sus propios datos de movimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los pesos del DiT están en fp32 y el repositorio pesa 15,4 GB, lo que sugiere requisitos sustanciales de memoria; no se documenta cuantización ni tamaño de memoria de inferencia.
- GPU recomendadas: no disponible. El modelo base es Cosmos-Predict2.5-2B, de 2B de parámetros, pero no se aportan mediciones de GPU concretas (A100, H100, RTX 4090, etc.).
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. El repositorio incluye scripts de conversión de checkpoints (`convert_checkpoints.py`) para el código de MotionJEPA3-DynamicMemory, pero no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| MotionJEPA3-DynamicMemory | No disponible (base 2B) | Generación de vídeo con memoria dinámica + predicción de movimiento JEPA | NVIDIA Open Model License (DiT) + MIT/Apache 2.0 (encoders) | Hugging Face, 0 descargas |
| nvidia/Cosmos-Predict2.5-2B | 2B | Generación de vídeo con DiT | NVIDIA Open Model License | Público en Hugging Face |
| CompVis/WhatMoves | No disponible | Codificador de movimiento y contenido (base de Motion JEPA3) | MIT / Apache 2.0 | Público en Hugging Face |

Los modelos comparables de la misma categoría (generación de vídeo con DiT de 2B) son escasos; fuera de Cosmos-Predict2.5-2B no se han identificado alternativas directamente documentadas en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes: no hay validación pública independiente.
- Riesgo de alucinación: no disponible; no se documentan evaluaciones de calidad de la generación.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: no disponibles; no se documenta ningún idioma ni longitud de contexto.
- Restricciones de licencia: los pesos del DiT derivan de nvidia/Cosmos-Predict2.5-2B y se distribuyen bajo NVIDIA Open Model License, con las condiciones de uso comercial que establece dicha licencia; los codificadores de movimiento y contenido proceden de WhatMoves (MIT/Apache 2.0), con sus propios avisos en `motion_jepa3/WHATMOVES_LICENSE` y en `THIRD_PARTY_NOTICES.md`. Hay que verificar ambas licencias antes de un uso comercial.
- El DiT necesita `forecast_error_B.json` para generar: sin ese archivo el proceso de generación no funciona según la model card.
- Los checkpoints en `history/` se detuvieron antes de tiempo y no deben usarse en producción.
- No se publican datos de entrenamiento (tokens, dataset, RLHF/DPO), por lo que no se puede evaluar la procedencia de los datos ni posibles sesgos.
- El repositorio ocupa 15,4 GB y los pesos están en fp32: conviene prever requisitos de almacenamiento y memoria antes de descargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/HugMinjun/MotionJEPA3-DynamicMemory
- Modelo base: https://huggingface.co/nvidia/Cosmos-Predict2.5-2B
- Codificador de movimiento y contenido (WhatMoves): https://huggingface.co/CompVis/WhatMoves
- Notices de terceros de WhatMoves: https://github.com/CompVis/WhatMoves/blob/main/THIRD_PARTY_NOTICES.md
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
