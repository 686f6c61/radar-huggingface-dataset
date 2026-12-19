# kiel2/kiel-4-Astra

## Resumen

kiel-4-Astra es un sistema multimodal "any-to-any" publicado por kiel2 bajo la marca KielTech. No es un modelo único, sino un ensamblaje de dos rutas de ejecución: por un lado, un checkpoint de Qwen/Qwen3-Omni-30B-A3B-Instruct con 288/288 adaptadores LoRA fusionados en los pesos (ruta "Thinker", orientada a texto, código, matemáticas y robótica), y por otro, un pipeline SDXL en el subdirectorio `sdxl/` para generación de imágenes de 1024x1024. Un router híbrido (`SmartHybridRouter`) decide qué backend ejecutar según la intención del prompt.

El modelo base Qwen3-Omni-30B-A3B-Instruct es un transformer MoE de ~35.259.818.545 parámetros totales según los metadatos del Hub, con la arquitectura `qwen3_omni_moe` y pipeline `any-to-any`. La propuesta de valor de este repositorio es integrar en un solo paquete de 92,5 GB tanto el razonamiento multimodal (con la rama de audio/talker desactivada en inferencia de texto) como la generación visual SDXL, con gestión secuencial de memoria GPU mediante `unload_sdxl()` y `unload_thinker()`.

Es relevante como ejemplo de empaquetado de modelos compuestos para entornos con VRAM limitada, y por su enfoque específico en robótica ROS 2 Humble (TF2, URDF, cinemática). El repositorio tiene 116 descargas y 1 like en el momento de la consulta, lo que indica un uso incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen3_omni_moe`) + pipeline SDXL (`diffusers`) para la ruta visual |
| Parametros totales | 35.259.818.545 (metadatos del Hub, ruta Thinker) |
| Parametros activos | No disponible (el nombre del modelo base sugiere 3B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; la carga usa `dtype="auto"`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (código del sistema y router); los checkpoints base se rigen por las licencias de Qwen3-Omni-30B-A3B-Instruct y stable-diffusion-xl-base-1.0 |
| Formato de pesos | safetensors (15 shards fusionados, ~45 GB) + pesos Diffusers SDXL en subcarpeta `sdxl/` |

## Arquitectura y entrenamiento

La ruta Thinker parte de Qwen/Qwen3-Omni-30B-A3B-Instruct, un modelo MoE multimodal de la familia Qwen3-Omni. Sobre él se aplicaron LoRA en 288 objetivos y los deltas se fusionaron directamente en los shards `00001`–`00013` del checkpoint, de modo que el modelo se carga como un checkpoint estándar sin necesidad de aplicar adaptadores en tiempo de carga. Durante la inferencia de texto, código, matemáticas y robótica se desactiva el `talker` y se usa `return_audio=False`, es decir, la rama de generación de audio queda fuera del camino de ejecución.

La ruta visual es un pipeline SDXL (`stabilityai/stable-diffusion-xl-base-1.0`) alojado en `sdxl/`, según la model card entrenado sobre 1.000 imágenes reales para generar salidas de 1024x1024. La muestra publicada se generó con 25 pasos en `float16`. El router `SmartHybridRouter` clasifica la intención y despacha al backend correspondiente; no se documentan detalles del dataset de entrenamiento del router, número de tokens de entrenamiento, ni si hubo RLHF o DPO.

## Capacidades

- Razonamiento y cadena de pensamiento multi-paso con explicaciones estructuradas (la model card menciona CoT y etiquetas think).
- Generación, depuración y refactorización de código, además de scripting de sistemas.
- Razonamiento matemático cuantitativo, derivaciones y ecuaciones.
- Robótica con ROS 2 Humble: cinemática, transformadas de coordenadas TF2, flujos de trabajo con URDF y controladores, y depuración de robótica.
- Generación de imágenes de 1024x1024 mediante la ruta SDXL (renders conceptuales, diseño, ilustración).
- Enrutado híbrido de intención entre la ruta Thinker y la ruta visual.
- Capacidad multimodal heredada del modelo base `any-to-any` (la model card no detalla qué modalidades de entrada están activas en esta integración).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcialmente cubierto por la cadena de pensamiento y el router, sin detalles de integración con frameworks de agentes.
- Capacidades multilingües: no disponible.

## Casos de uso

- Depuración de stacks ROS 2: el modelo conoce TF2, URDF y controladores, por lo que puede analizar errores de transformadas o de configuración de controladores y proponer correcciones concretas en código.
- Asistente de desarrollo para robótica móvil: generación de scripts de cinemática y de nodos ROS 2 Humble con explicaciones paso a paso, aprovechando la ruta Thinker con cadena de pensamiento.
- Generación de activos visuales para documentación técnica: la ruta SDXL produce renders de 1024x1024 para ilustrar manuales, fichas de producto o diagramas conceptuales de robots.
- Prototipado en entornos con VRAM limitada: el intercambio secuencial de backends (`unload_sdxl()` / `unload_thinker()`) permite usar un mismo despliegue para texto y para imagen sin mantener ambos modelos residentes en GPU.
- Tutoría de matemáticas y análisis cuantitativo: derivaciones y resolución de ecuaciones con explicaciones estructuradas.
- Generación y revisión de código en pipelines internos: refactorización y scripting de sistemas, con la salvedad de que no se documenta tool calling, por lo que la integración con CI/CD requeriría orquestación externa.
- Exploración de arquitecturas compuestas: como referencia para empaquetar un modelo de razonamiento y un modelo de difusión en un único repositorio con enrutado de intención.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra métrica cuantitativa, ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para la ruta Thinker: los 15 shards fusionados ocupan aproximadamente 45 GB en disco y el repo completo 92,5 GB. Con 35.259.818.545 parámetros, la inferencia en `float16` requeriría del orden de 70 GB de VRAM si se cargan todos los pesos; no se documenta cuantización.
- La model card recomienda descargar espacio en disco suficiente antes de cargar el Thinker (`min_thinker_free_gib` por defecto 8,0 GiB) y evitar montajes tmpfs pequeños en `/dev/shm`.
- Se contempla el offload de pesos MoE a disco mediante la variable `ASTRA_OFFLOAD_SUBFOLDER` (subcarpeta `offload_thinker` dentro de la caché local), lo que permite ejecutar en GPUs con menos VRAM a costa de latencia.
- GPU recomendadas: no disponible. Por el tamaño del checkpoint, el despliegue completo encaja en GPUs de centro de datos (A100 80 GB, H100); no se indica compatibilidad con GPUs de consumo.
- La ruta SDXL se ejecuta en `float16` con 25 pasos a 1024x1024, lo que en la práctica cabe en GPUs de consumo de gama alta, pero el modelo no publica cifras de latencia.
- Opciones de despliegue: carga con `transformers` (`AutoProcessor` y `Qwen3OmniMoeForConditionalGeneration` con `device_map="auto"` y `trust_remote_code=True`) y `diffusers` para la subcarpeta `sdxl/`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kiel-4-Astra | 35.259.818.545 | No disponible | MoE multimodal + SDXL | Apache 2.0 (código); checkpoints base con sus licencias | Hugging Face, 116 descargas |
| Qwen/Qwen3-Omni-30B-A3B-Instruct | ~30B (según nombre) | No disponible | MoE multimodal | Según licencia del modelo base | Hugging Face |
| stabilityai/stable-diffusion-xl-base-1.0 | No disponible | No disponible | Difusión (texto a imagen) | Según licencia del modelo base | Hugging Face |

La comparativa se limita a los dos checkpoints base declarados, ya que no se proporcionan datos de rendimiento ni de contexto de terceros. kiel-4-Astra se diferencia de Qwen3-Omni-30B-A3B-Instruct por incorporar los LoRA fusionados, el router híbrido y el pipeline SDXL en el mismo repositorio, a costa de un tamaño de repo de 92,5 GB frente al checkpoint base por separado.

## Limitaciones y advertencias

- No hay datos de benchmarks ni de evaluación de calidad; el rendimiento real de los LoRA fusionados no está cuantificado.
- Los idiomas soportados no están documentados, por lo que no se puede garantizar cobertura multilingüe.
- La longitud de contexto no está documentada.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponible.
- La licencia Apache 2.0 cubre el código del sistema y el router, pero los checkpoints base (Qwen3-Omni y SDXL) tienen sus propias licencias, que deben verificarse antes de uso comercial.
- El modelo se apoya en `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar antes de desplegar en producción.
- El tamaño del repositorio (92,5 GB) y de los shards fusionados (~45 GB) exige planificación de almacenamiento y caché; la model card advierte sobre límites de `/dev/shm`.
- El intercambio secuencial de backends implica recargas de modelo y latencia adicional; no está pensado para servir ambas rutas de forma concurrente en GPUs con memoria limitada.
- El repositorio tiene un historial muy corto (creado el 2026-12-14, actualizado el 2026-12-17) y un volumen de descargas bajo (116), lo que reduce la evidencia empírica de su estabilidad en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kiel2/kiel-4-Astra
- Modelo base de razonamiento: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Modelo base visual: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
