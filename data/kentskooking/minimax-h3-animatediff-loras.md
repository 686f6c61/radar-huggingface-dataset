# kentskooking/MiniMax-H3-AnimateDiff-LoRAs

## Resumen

MiniMax-H3-AnimateDiff-LoRAs es una colección de adaptadores LoRA publicada por el usuario kentskooking para el modelo base MiniMaxAI/MiniMax-H3, un modelo de generación de vídeo a partir de imagen (image-to-video) y texto (text-to-video). Los adaptadores están entrenados específicamente para inyectar movimiento de tipo AnimateDiff (morphing surrealista, transiciones fluidas entre fotogramas) preservando la textura fotográfica y la iluminación naturales del modelo base, evitando el aspecto "ceroso" o plástico habitual en este tipo de animaciones.

El repositorio incluye tres LoRAs: una versión V2 (AnimateDiff V2 768) entrenada con adaptadores de atención de rango 12 sobre los 50 bloques principales del transformer, y dos versiones V1 (General AnimateDiff FLF 768 y Single AnimateDiff Loop 768) con adaptadores de rango 16 sobre 208 capas. Todos se entrenaron con Ostris AI Toolkit sobre MiniMax H3 FL2VA con el codificador de texto congelado.

La relevancia de esta publicación reside en que democratiza el control de movimiento en un modelo de vídeo de gran escala, con flujos de trabajo listos para ComfyUI, un kit de entrenamiento open source completo y checkpoints intermedios publicados, lo que facilita la reproducibilidad y la experimentación por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre transformer de difusión MiniMax-H3 |
| Parametros totales | no disponible (depende del modelo base MiniMax-H3) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Compatible con checkpoints INT8 ConvRot y NVFP4 del modelo base (via H3ExperimentsBypassLoRA); no se especifican cuantizaciones propias del LoRA |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos LoRA); el uso con MiniMax H3 queda sujeto a la MiniMax H3 Community License Agreement |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los LoRAs se entrenaron con Ostris AI Toolkit sobre MiniMax H3 FL2VA con el codificador de texto congelado. La versión V2 (AnimateDiff V2 768) emplea adaptadores de atención de rango 12 aplicados únicamente a `attn.qkv_proj` y `attn.out_proj` en los 50 bloques principales del transformer (0–49), sumando 100 capas adaptadas y excluyendo `mlp.fc1`, `mlp.fc2` y los dos bloques `token_refiner`. El entrenamiento de V2 se realizó en dos fases: 1.750 pasos a resolución 512p y 1.000 pasos a 768p, con acumulación de gradiente 2, un absorbedor de apariencia congelado desechable en la fase 1, enmascaramiento Soft-TAP / partial-RoPE pre-plegado, pérdida Parseval de bandpass temporal, muestreo de banda sigma de alta a media (0% < 0.60) y EMA de 0.99.

Las dos versiones V1 (General AnimateDiff FLF 768 y Single AnimateDiff Loop 768) usan adaptadores de rango 16 sobre cuatro proyecciones por bloque (`attn.qkv_proj`, `attn.out_proj`, `mlp.fc1`, `mlp.fc2`) en los 50 bloques principales y ambos bloques token-refiner, totalizando 208 capas adaptadas. La LoRA FLF se entrenó durante 2.500 pasos y la Loop durante 2.000 pasos. La innovación técnica principal es el diseño de pérdida y enmascaramiento que preserva el realismo fotográfico del modelo base mientras impone un movimiento de morphing controlado y coherente.

## Capacidades

- Inyección de movimiento AnimateDiff de tipo morphing surrealista sobre generaciones de vídeo del modelo base MiniMax-H3.
- Soporte tanto para text-to-video (T2V) como para image-to-video (I2V) en la versión V2.
- Generación de transiciones entre primer y último fotograma (FLF) con la LoRA General AnimateDiff FLF 768.
- Generación de movimiento en bucle a partir de una única imagen inicial con la LoRA Single AnimateDiff Loop 768.
- Funcionamiento con prompt vacío en las versiones V1, útil para preservar los colores de la imagen de entrada.
- Disparadores de prompt específicos: `AnimateDiff, ` (con coma y espacio final) para V2, `animatediff` para FLF y `pinkmorph` para Loop.
- Integración directa con ComfyUI mediante flujos de trabajo estándar y el nodo `H3ExperimentsBypassLoRA`.
- Compatibilidad con Turbo LoRA del modelo base para muestreo rápido o con pasos completos.

## Casos de uso

- Creación de vídeo artístico surrealista: la LoRA V2 permite transformar imágenes fijas en animaciones con morphing fluido y textura fotográfica realista, adecuada para cortometrajes experimentales y contenido creativo en redes.
- Transiciones entre fotogramas clave en producción audiovisual: la LoRA FLF 768 interpola movimiento entre una imagen inicial y una final, útil para generar transiciones controladas en montajes o secuencias publicitarias.
- Generación de bucles animados para fondos y motion graphics: la LoRA Loop 768 produce movimiento cíclico a partir de una sola imagen, ideal para fondos de web, presentaciones o pantallas LED.
- Prototipado rápido de animaciones en ComfyUI: el flujo de trabajo de ejemplo y los nodos de experimentación permiten iterar con distintos presets de sigma (`T2V - Safest`, `I2V - Safe Surreal`) sin reentrenar.
- Investigación en adaptadores de difusión para vídeo: el kit de entrenamiento open source, el dataset de 27 clips y los 17 checkpoints de progresión permiten reproducir y extender el método.
- Generación de contenido para redes sociales a partir de fotografías: la preservación de textura de piel e iluminación hace que el resultado sea apto para retratos y contenido de marca sin el aspecto plástico habitual.
- Experimentación con cuantizaciones INT8 y NVFP4: el nodo `H3ExperimentsBypassLoRA` evita la pérdida por recuantización en los pesos de atención fina, lo que permite desplegar el modelo base en hardware más limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para los LoRAs; depende del checkpoint del modelo base MiniMax-H3 y de su cuantización (INT8 ConvRot o NVFP4).
- GPU recomendadas: no disponible en la información proporcionada; el modelo base, por su naturaleza de difusión de vídeo, requiere GPUs de gama alta (A100, H100 o RTX 4090) para resolución 768p.
- Compatibilidad con GPU de consumo: no confirmada; la disponibilidad de checkpoints INT8 y NVFP4 sugiere que puede ejecutarse en GPUs con VRAM limitada, pero no se especifican cifras.
- Opciones de despliegue: ComfyUI (flujo de trabajo de ejemplo incluido), con los nodos `H3ExperimentsBypassLoRA`, `H3ExperimentsCustomSigmas` y `ModelSamplingMiniMaxH3` del paquete `comfyui-minimaxh3-experiments`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-AnimateDiff-LoRAs (este) | LoRA para vídeo | no disponible | no disponible | MIT (LoRA) / Community License (base) | Hugging Face, 634 descargas |
| AnimateDiff (original) | Adaptador de movimiento para SD | no disponible | no disponible | Apache 2.0 (según versión) | Hugging Face, ampliamente extendido |
| MotionLoRA para modelos de vídeo | LoRA de movimiento | no disponible | no disponible | variable según autor | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La licencia MIT cubre únicamente los pesos LoRA; el uso con checkpoints MiniMax-H3 queda sujeto a la MiniMax H3 Community License Agreement, que puede imponer restricciones adicionales para uso comercial.
- La versión V2 es "fuerte": presets agresivos como `T2V - Max Surreal` pueden producir resultados exagerados ("overcook"), por lo que se recomienda empezar en fuerza 1.0 y no superar 1.5.
- La LoRA Loop 768 puede virar la escena hacia tonos rosados si se usa el disparador `pinkmorph`.
- El uso de `LoraLoaderModelOnly` estándar sobre checkpoints INT8 ConvRot o NVFP4 puede provocar pérdida por recuantización en los pesos de atención fina; se recomienda usar `H3ExperimentsBypassLoRA`.
- No se especifican idiomas soportados ni sesgos conocidos; el comportamiento lingüístico depende del codificador de texto del modelo base.
- Riesgo de alucinación y artefactos visuales inherente a los modelos de difusión de vídeo; no se documentan métricas de fidelidad.
- No se proporcionan requisitos mínimos de hardware ni latencias, lo que dificulta la planificación de producción.
- El modelo base MiniMax-H3 no está descrito en detalle en esta información (parámetros, contexto, composición del dataset), por lo que las capacidades finales dependen de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kentskooking/MiniMax-H3-AnimateDiff-LoRAs
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Kit de entrenamiento y checkpoints: https://huggingface.co/kentskooking/MiniMax-H3-AnimateDiff-V2-Source
- Repositorio de nodos ComfyUI: https://github.com/Kentskooking/ComfyUI-MiniMaxH3-Experiment
- Ostris AI Toolkit: https://github.com/ostris/ai-toolkit
- Flujo de trabajo de ejemplo: https://huggingface.co/kentskooking/MiniMax-H3-AnimateDiff-LoRAs/blob/main/example_workflow_h3_animatediff_lora.json
