# HugMinjun/MotionJEPA3-DynamicMemory

## Resumen

MotionJEPA3-DynamicMemory es un modelo de generación de vídeo basado en un DiT (Diffusion Transformer) con memoria dinámica, desarrollado por el usuario HugMinjun. Se trata de un fine-tune de nvidia/Cosmos-Predict2.5-2B, un modelo de mundo (world model) de 2.000 millones de parámetros que genera vídeo a partir de predicciones físicas. La innovación principal del modelo consiste en acoplar el DiT a un módulo Motion JEPA3 que predice el movimiento esperado y a unas estadísticas de error de predicción por fotograma (`forecast_error_B.json`) que el DiT necesita para generar, de modo que la condición de entrada incluye una señal de error de predicción explícita.

El modelo resuelve el problema de la generación de vídeo físicamente coherente en dominios con dinámica de movimiento estructurada: el codificador de movimiento se inicializa desde CompVis/WhatMoves (un modelo de representación de movimiento) y se entrena en dos etapas (Stage A y Stage B), mientras que el codificador de contenido permanece congelado. Esto permite que el DiT consuma una representación de movimiento interpretable junto con la condición de error de predicción, en lugar de depender únicamente de la condición de texto habitual en Cosmos-Predict2.5.

Es relevante ahora porque combina dos líneas de trabajo activas en IA abierta: los modelos de mundo para vídeo (Cosmos) y las arquitecturas de predicción conjunta tipo JEPA aplicadas al movimiento (WhatMoves). El repositorio ocupa 9,4 GB y distribuye pesos en `safetensors` (DiT en fp32, codificadores y estadísticas de normalización), más un script de conversión. No hay descargas ni likes al cierre de esta ficha, y la model card no publica benchmarks, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con memoria dinámica, acoplado a Motion JEPA3 y a codificadores de movimiento y contenido (WhatMoves); backbone Cosmos-Predict2.5-2B |
| Parametros totales | DiT de 2.000 millones (derivado de Cosmos-Predict2.5-2B); el total exacto del conjunto no está disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de generación de vídeo, no de texto) |
| Tipos de cuantizacion | No disponible; los pesos del DiT se publican en fp32 |
| Idiomas soportados | No disponibles |
| Licencia | NVIDIA Open Model License para los pesos del DiT; WhatMoves (MIT) y componentes subyacentes Apache 2.0 para los codificadores de movimiento y contenido |
| Formato de pesos | safetensors (`dit/step_030000.safetensors`, `motion_jepa3/last_B.safetensors`, `motion_jepa3/motion_encoder.safetensors`, `motion_jepa3/content_encoder.safetensors`); estadísticas en NPZ (`bulk_stats.npz`, `stats_m_s2.npz`) y JSON (`forecast_error_B.json`) |

## Arquitectura y entrenamiento

El componente principal es un DiT con memoria dinámica fine-tuneado a partir de nvidia/Cosmos-Predict2.5-2B. Los pesos publicados corresponden al paso 30.000 (`step_030000.safetensors`, en fp32). El modelo no genera vídeo solo: la model card indica explícitamente que necesita `dit/forecast_error_B.json`, que contiene el error de predicción de JEPA por fotograma en píxeles, como condición para generar. Cada carpeta incluye un `config.json` con los argumentos de entrenamiento, pero la model card no detalla el número de tokens, la composición del dataset, ni si se empleó RLHF o DPO.

El módulo Motion JEPA3 se entrena en dos etapas. Stage A parte del codificador de movimiento de CompVis/WhatMoves, del que se conservan los pesos EMA en el paso 4.376 (`motion_encoder.safetensors`). Stage B (`last_B.safetensors`, paso 4.376) es la variante empleada por el DiT. El codificador de contenido que lee el codificador de movimiento permanece congelado durante el entrenamiento y es idéntico al de WhatMoves. El repositorio proporciona además un script `convert_checkpoints.py` para adaptar los checkpoints y estadísticas al formato que espera el código de MotionJEPA3-DynamicMemory.

No hay información en la model card sobre innovaciones adicionales como decodificación especulativa, atención lineal o estrategias de paralelización.

## Capacidades

- Generación de vídeo condicionada por un DiT de 2.000 millones de parámetros derivado de Cosmos-Predict2.5-2B.
- Memoria dinámica en el DiT: la model card nombra el mecanismo pero no detalla su formulación ni su ventana temporal.
- Representación de movimiento mediante Motion JEPA3 (Stage B, paso 4.376) y un codificador de movimiento inicializado desde WhatMoves.
- Condición explícita de error de predicción por fotograma (`forecast_error_B.json`), necesaria para la generación.
- Codificador de contenido congelado (idéntico a WhatMoves) que alimenta al codificador de movimiento.
- Estadísticas de normalización específicas del JEPA (`bulk_stats.npz`, `stats_m_s2.npz`) para la inferencia.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión estática, audio, ni thinking mode.

## Casos de uso

- Predicción y generación de vídeo con dinámica física en simulación de robótica: el DiT condicionado a Motion JEPA3 y al error de predicción permite sintetizar secuencias de movimiento con una señal de control física, útil para aumentar datos de entrenamiento de políticas.
- Investigación en representación de movimiento: el codificador de movimiento (Stage A, EMA, paso 4.376) y las estadísticas de normalización permiten reproducir experimentos JEPA sobre vídeo sin reentrenar lo que ya es idéntico a WhatMoves.
- Aumentación de datos para modelos de mundo: el generador puede producir clips condicionados no solo por texto (vía el backbone Cosmos) sino por un error de predicción que orienta la síntesis hacia los fotogramas más inciertos.
- Estudio de la relación entre error de predicción JEPA y calidad de vídeo generado: al publicar `forecast_error_B.json` por fotograma, el repositorio permite reproducir el análisis de sensibilidad de la condición.
- Base para fine-tunes sobre dominios controlados: un DiT de 2.000 millones de parámetros con pesos fp32 permite adaptar a dominios específicos con relativamente pocos pasos, como muestra el propio checkpoint (paso 30.000).
- Evaluación de licencias y flujos de distribución: el repositorio exhibe un caso mixto (NVIDIA Open Model License + MIT + Apache 2.0) útil para equipos que documentan la trazabilidad de modelos derivados.
- No se documentan casos de uso adicionales como generación de texto, código o servicio al cliente, porque el modelo no es de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 9,4 GB y el DiT se distribuye en fp32, lo que supone aproximadamente 8 GB solo para los pesos del DiT (2.000 millones de parámetros × 4 bytes), más los codificadores y estadísticas.
- La VRAM estimada para inferencia en fp32 se sitúa por encima de los 10–12 GB contando activaciones y estado de muestra; para fp16/bf16, en torno a 4–6 GB. Ninguna de estas cifras está publicada en la model card: son estimaciones a partir del tamaño de los pesos.
- No hay GPU recomendadas ni requisitos mínimos documentados. Por tamaño, el modelo es candidato a GPU de gama alta para servidor (A100 40/80 GB, H100) y a GPU consumer de gama alta (RTX 4090 24 GB) en fp16/bf16; no existe validación publicada de ninguna de estas configuraciones.
- Opciones de despliegue: no documentadas. Dado que los pesos son safetensors y no hay repositorio de código publicado junto a la ficha, no consta soporte verificado de vLLM, llama.cpp, Ollama ni TGI; estas herramientas tampoco están orientadas a Difusión/DiT de vídeo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MotionJEPA3-DynamicMemory (HugMinjun) | DiT + Motion JEPA3 + codificadores WhatMoves | 2.000 millones en el DiT | No disponible | NVIDIA Open Model License + MIT + Apache 2.0 | Repo de 9,4 GB, sin descargas ni likes |
| nvidia/Cosmos-Predict2.5-2B | World model / DiT de vídeo | 2.000 millones | No disponible en esta ficha | NVIDIA Open Model License | Disponible en Hugging Face |
| CompVis/WhatMoves | Codificador de movimiento tipo JEPA | No disponible en esta ficha | No disponible | MIT (componentes Apache 2.0) | Disponible en Hugging Face y GitHub |

Frente a nvidia/Cosmos-Predict2.5-2B, el modelo del autor añade la memoria dinámica, el módulo Motion JEPA3 y la condición de error de predicción. Frente a CompVis/WhatMoves, reutiliza su codificador de movimiento y su codificador de contenido, pero los acopla a un DiT generativo. No hay benchmarks comparativos publicados en la información disponible para establecer diferencias de rendimiento.

## Limitaciones y advertencias

- No hay benchmarks, métricas de calidad de vídeo ni evaluaciones de rendimiento publicadas: no es posible comparar objetivamente el modelo con su base estratégica ni con alternativas.
- El modelo depende de un artefacto externo (`dit/forecast_error_B.json`) para generar; sin él, el DiT no puede ejecutarse tal como describe la model card.
- La licencia es mixta: NVIDIA Open Model License para los pesos derivados de Cosmos-Predict2.5-2B (con restricciones de uso empresarial propias de esa licencia) y MIT/Apache 2.0 para los componentes WhatMoves. Verificar los términos antes de uso comercial es imprescindible.
- El repo tiene cero descargas y cero likes, y la model card no describe el pipeline, los idiomas ni la resolución de vídeo soportada: el soporte real es incierto.
- El DiT se publica en fp32, lo que multiplica los requisitos de almacenamiento y memoria frente a otras variantes de la misma familia.
- No se documentan procesos de alineación (RLHF/DPO) ni filtrado de sesgos; los sesgos heredados de Cosmos-Predict2.5-2B y de WhatMoves no están caracterizados.
- Riesgo de alucinación en el sentido de generación de contenido no fiel a la condición de movimiento o de vídeo físicamente inconsistente: no se han publicado mediciones.
- No se ha verificado el soporte de herramientas de despliegue estándar (vLLM, llama.cpp, TGI, Ollama), por lo que la integración en producción requeriría una validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HugMinjun/MotionJEPA3-DynamicMemory
- Modelo base: https://huggingface.co/nvidia/Cosmos-Predict2.5-2B
- Codificadores de movimiento y contenido (WhatMoves): https://huggingface.co/CompVis/WhatMoves
- Repositorio WhatMoves en GitHub: https://github.com/CompVis/WhatMoves
- Avisos de terceros de WhatMoves: https://github.com/CompVis/WhatMoves/blob/main/THIRD_PARTY_NOTICES.md
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
