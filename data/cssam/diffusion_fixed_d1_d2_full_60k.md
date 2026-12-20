# cssam/diffusion_fixed_d1_d2_full_60k

## Resumen

`cssam/diffusion_fixed_d1_d2_full_60k` es una política de robótica basada en Diffusion Policy, publicada en Hugging Face por el usuario `cssam` y entrenada con la librería LeRobot de Hugging Face. El modelo resuelve el problema del control visuomotor: dado un estado de observación (típicamente imágenes de cámara y estado de las articulaciones), genera trayectorias de acción multi-paso de forma suave y coherente mediante un proceso generativo de difusión.

El modelo se ha entrenado sobre el dataset `cssam/toy_blocks_d1_d2_full`, orientado a tareas de manipulación con bloques. Cuenta con 266.812.160 parámetros (aproximadamente 267 millones) y un repositorio de 1,1 GB en formato safetensors. La arquitectura sigue el enfoque Diffusion Policy descrito en el paper arXiv:2303.04137, que trata el control como un proceso de difusión condicionado por observaciones.

Es relevante porque representa un ejemplo reproducible de entrenamiento de políticas de imitación con LeRobot, el framework de Hugging Face para aprendizaje por imitación en robótica, y porque las políticas de difusión destacan especialmente en tareas de manipulación con contacto físico, donde los enfoques deterministas tienden a producir trayectorias poco suaves.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo generativo de difusión condicionado por observaciones, para control visuomotor) |
| Parametros totales | 266.812.160 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre ventanas de observación/horizonte de acciones) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robótica, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El modelo implementa Diffusion Policy, un enfoque que modela la generación de acciones como un proceso de difusión: parte de ruido y lo desruidiza iterativamente condicionado por las observaciones del entorno, produciendo trayectorias de acción multi-paso. Este diseño permite representar distribuciones multimodales de acciones, algo crítico en manipulación donde una misma observación puede admitir varias estrategias válidas.

El entrenamiento se ha realizado con LeRobot sobre el dataset `cssam/toy_blocks_d1_d2_full`. El nombre del checkpoint (`full_60k`) sugiere 60.000 pasos o iteraciones de entrenamiento, aunque este dato no está confirmado explícitamente en la model card. No se dispone de información sobre el número de tokens, la composición detallada del dataset, ni sobre si se emplearon técnicas de RLHF o DPO (no aplicables en este dominio). La model card menciona el paper de Diffusion Policy (arXiv:2303.04137) como referencia metodológica.

## Capacidades

- Generación de trayectorias de acción multi-paso para control robótico visuomotor.
- Manipulación con contacto físico, donde las políticas de difusión producen movimientos más suaves que enfoques deterministas.
- Aprendizaje por imitación a partir de demostraciones (behavior cloning con difusión).
- Inferencia condicionada por observaciones (imágenes de cámara y estado del robot, según el pipeline estándar de LeRobot).
- Integración con el ecosistema LeRobot para entrenamiento (`lerobot-train`) y evaluación (`lerobot-record`).
- No dispone de capacidades lingüísticas, de tool calling, de agentes ni multimodales en el sentido de modelos de lenguaje.

## Casos de uso

- Manipulación de bloques en entornos de laboratorio: el modelo está entrenado específicamente sobre el dataset `toy_blocks_d1_d2_full`, por lo que su uso directo más realista es la ejecución de tareas de apilado o colocación de bloques con un brazo robótico tipo SO-100.
- Investigación en aprendizaje por imitación: sirve como punto de partida reproducible para comparar Diffusion Policy frente a otras políticas (ACT, VQ-BeT) en el mismo dataset y configuración de entrenamiento.
- Evaluación de políticas en simulación o robot real: mediante `lerobot-record` con `--policy.path` apuntando a este checkpoint, se pueden grabar episodios de evaluación y medir tasas de éxito.
- Generación de datos sintéticos de trayectorias: las trayectorias generadas por el modelo de difusión pueden usarse para aumentar datasets de demostraciones en tareas de contacto.
- Benchmark interno de infraestructura de entrenamiento: con 267 millones de parámetros y 1,1 GB de pesos, es un caso de prueba manejable para validar pipelines de entrenamiento distribuido o de inferencia en GPU consumer.
- Prototipado de control visuomotor en robótica educativa: al estar bajo licencia Apache 2.0 y usar LeRobot, es adecuado para cursos y talleres donde se enseña behavior cloning con modelos generativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de evaluación ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 266,8 millones de parámetros en safetensors (1,1 GB de repo), la inferencia en fp32 requeriría del orden de 1-2 GB de VRAM, y en fp16 aproximadamente 0,5-1 GB, además del coste del proceso de difusión iterativo (múltiples pasos de denoising por acción).
- GPU recomendadas: no especificadas en la model card. Por tamaño, cualquier GPU con al menos 4 GB de VRAM debería poder ejecutar la inferencia; para entrenamiento se recomienda una GPU con al menos 8-16 GB.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4090 o similares, dado el tamaño del modelo.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de dispositivo CUDA según los comandos de la model card (`--policy.device=cuda`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cssam/diffusion_fixed_d1_d2_full_60k | 266.812.160 | No aplica | No disponible | Apache 2.0 | Hugging Face (LeRobot) |
| Políticas ACT en LeRobot | No disponible | No aplica | No disponible | Apache 2.0 (framework) | Hugging Face (LeRobot) |
| Otras políticas Diffusion Policy en LeRobot Hub | No disponible | No aplica | No disponible | Variable | Hugging Face (LeRobot) |

No se dispone de datos comparativos publicados en la información proporcionada para establecer una comparación cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El modelo está entrenado sobre un dataset muy específico (`toy_blocks_d1_d2_full`); su generalización a otras tareas, objetos o entornos no está garantizada y probablemente sea limitada.
- No se han publicado métricas de evaluación, por lo que no hay evidencia cuantitativa de su tasa de éxito en la tarea.
- Al ser un modelo de difusión, la inferencia implica múltiples pasos de denoising, lo que incrementa la latencia frente a políticas deterministas de un solo paso.
- No es un modelo de lenguaje: no procesa texto ni tiene capacidades de razonamiento simbólico, tool calling ni agentes.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La model card incluye comandos de ejemplo que usan `--policy.type=act` en el entrenamiento, lo que puede ser una plantilla genérica de LeRobot y no reflejar la configuración exacta de este checkpoint de difusión; conviene verificar la configuración antes de reentrenar.

## Enlaces

- Hugging Face: https://huggingface.co/cssam/diffusion_fixed_d1_d2_full_60k
- Dataset: https://huggingface.co/datasets/cssam/toy_blocks_d1_d2_full
- Paper Diffusion Policy: https://huggingface.co/papers/2303.04137
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
