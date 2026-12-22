# HugMinjun/MotionJEPA3-DynamicMemory

## Resumen

MotionJEPA3-DynamicMemory es un modelo experimental publicado por el usuario HugMinjun en Hugging Face, consistente en un DiT (Diffusion Transformer) con memoria dinamica afinado a partir de nvidia/Cosmos-Predict2.5-2B, junto con un modulo de representacion de movimiento denominado Motion JEPA3 derivado del proyecto WhatMoves de CompVis. El repositorio agrupa cuatro ficheros de pesos: el DiT afinado (step 30.000, fp32), el checkpoint Stage B de Motion JEPA3 (step 4.376), un motion encoder entrenado con Motion JEPA3 y un content encoder congelado procedente de WhatMoves.

El modelo aborda el problema de modelar movimiento y contenido de forma desacoplada en el contexto de generacion y prediccion de video: el motion encoder extrae representaciones de movimiento que el DiT consume como memoria dinamica, mientras que el content encoder aporta informacion estatica. La relevancia actual radica en que explora la combinacion de objetivos de prediccion auto-supervisada en el espacio de representacion (estilo JEPA) con modelos de difusion de video de ultima generacion como Cosmos-Predict2.5.

El repo ocupa 9,4 GB y no registra descargas ni likes en el momento de la consulta. La informacion disponible sobre arquitectura, datos de entrenamiento y evaluacion es muy limitada: la model card solo documenta los ficheros, el origen de los pesos y las licencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con memoria dinamica, afinado desde nvidia/Cosmos-Predict2.5-2B; modulos auxiliares Motion JEPA3 (motion encoder y content encoder) |
| Parametros totales | no disponible (el modelo base Cosmos-Predict2.5-2B indica ~2B, pero no se detalla el recuento exacto del DiT afinado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos del DiT se distribuyen en fp32) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License para el DiT; MIT (con partes Apache 2.0) para los encoders de WhatMoves |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El componente principal es un Diffusion Transformer (DiT) con mecanismo de memoria dinamica, afinado a partir de nvidia/Cosmos-Predict2.5-2B. El checkpoint publicado corresponde al step 30.000 en precision fp32. El DiT consume representaciones producidas por un motion encoder entrenado con el objetivo Motion JEPA3 (Stage A con EMA, step 4.376) y por un content encoder congelado durante el entrenamiento, ambos derivados de CompVis/WhatMoves. El checkpoint `motion_jepa3/last_B.safetensors` corresponde a la Stage B de Motion JEPA3 (step 4.376) utilizada en la ejecucion del DiT.

Los encoders se cargan en las clases `WhatMoves.motion_encoder` y `WhatMoves.content_encoder`, lo que indica compatibilidad directa con el codigo de WhatMoves. El content encoder es identico al de WhatMoves y permanece congelado; el motion encoder se afina con el objetivo JEPA3. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones adicionales como decodificacion especulativa o atencion lineal. Cada carpeta incluye un `config.json` con los argumentos de entrenamiento.

## Capacidades

- Generacion y prediccion de video en el espacio de difusion, heredadas del modelo base Cosmos-Predict2.5-2B.
- Extraccion de representaciones de movimiento mediante el motion encoder de Motion JEPA3.
- Extraccion de representaciones de contenido estatico mediante el content encoder de WhatMoves.
- Modelado desacoplado de movimiento y contenido como mecanismo de memoria dinamica en el DiT.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el modelo es de video/difusion, no de texto.

## Casos de uso

- Investigacion en representaciones de movimiento: el motion encoder de Motion JEPA3 permite estudiar representaciones auto-supervisadas de movimiento sobre video, comparando con el objetivo original de WhatMoves.
- Generacion de video condicionada por movimiento: el DiT con memoria dinamica puede emplearse para sintetizar clips cuyo movimiento se controla a traves de las representaciones del motion encoder.
- Prediccion de video a corto plazo: al estar afinado desde Cosmos-Predict2.5, el DiT puede utilizarse en tareas de prediccion de frames futuros en entornos simulados.
- Experimentos de desacoplamiento movimiento/contenido: la combinacion de motion encoder afinado y content encoder congelado permite analizar que informacion aporta cada rama en la generacion.
- Base para fine-tuning en dominios especificos: al publicarse los pesos en fp32 y con `config.json` de entrenamiento, el modelo sirve como punto de partida para afinar sobre datasets de video propios.
- Reproduccion de experimentos: los checkpoints por step (30.000 para el DiT, 4.376 para Motion JEPA3) permiten reproducir y comparar el entrenamiento en distintas fases.
- Evaluacion de objetivos JEPA en difusion: util para investigar si las representaciones JEPA mejoran la coherencia temporal de modelos de difusion de video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo ocupa 9,4 GB y el DiT se distribuye en fp32; como referencia, un modelo de ~2B parametros en fp32 requiere del orden de 8 GB solo para pesos, mas memoria para activaciones y el resto de modulos.
- GPU recomendadas: no disponible. Por tamano del modelo base (~2B), cabria esperar ejecucion en GPUs de gama alta consumer y profesionales, pero no hay datos confirmados.
- Cabe en consumer GPU: no confirmado; el modelo base de 2B sugiere que si en GPUs con 16-24 GB en fp16/bf16, pero los pesos publicados estan en fp32.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al tratarse de un modelo de difusion de video, el despliegue previsible seria mediante el codigo de Cosmos-Predict2.5 y WhatMoves.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MotionJEPA3-DynamicMemory | no disponible (~2B base) | no disponible | no disponible | NVIDIA Open Model License (DiT) / MIT (encoders) | Hugging Face, 0 descargas |
| nvidia/Cosmos-Predict2.5-2B | ~2B | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (modelo base) |
| CompVis/WhatMoves | no disponible | no disponible | no disponible | MIT (partes Apache 2.0) | Hugging Face / GitHub |
| Otros DiT de video (p. ej. familia Wan, HunyuanVideo) | no disponible | no disponible | no disponible | variable | Hugging Face |

La comparativa se limita a los modelos de los que se tiene informacion en la consulta; no hay datos de rendimiento para contrastar.

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion externa.
- La model card no documenta datos de entrenamiento, composicion del dataset ni evaluacion, lo que impide valorar sesgos y calidad.
- Riesgo de alucinacion y artefactos de generacion: no evaluado; en modelos de difusion de video es habitual encontrar incoherencias temporales, pero no hay datos especificos.
- Restricciones de licencia: el DiT esta bajo NVIDIA Open Model License, con condiciones especificas para uso comercial que deben revisarse; los encoders estan bajo MIT con partes Apache 2.0.
- Los pesos del DiT se publican en fp32, lo que incrementa los requisitos de memoria frente a versiones en fp16/bf16.
- No se documenta soporte multilingue ni de texto; el modelo es de video/difusion.
- La fecha de creacion (2026-12-21) y actualizacion (2026-12-22) indican un lanzamiento muy reciente y posiblemente inestable.
- No hay pipeline declarado en Hugging Face, por lo que la inferencia requiere codigo externo (Cosmos-Predict2.5 / WhatMoves).

## Enlaces

- Hugging Face: https://huggingface.co/HugMinjun/MotionJEPA3-DynamicMemory
- Modelo base: https://huggingface.co/nvidia/Cosmos-Predict2.5-2B
- WhatMoves (modelo): https://huggingface.co/CompVis/WhatMoves
- WhatMoves (repositorio): https://github.com/CompVis/WhatMoves
- Avisos de terceros de WhatMoves: https://github.com/CompVis/WhatMoves/blob/main/THIRD_PARTY_NOTICES.md
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
