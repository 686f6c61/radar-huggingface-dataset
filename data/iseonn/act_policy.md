# iseonn/act_policy

## Resumen

`iseonn/act_policy` es una política de aprendizaje por imitación entrenada con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705. El modelo ha sido desarrollado por el usuario iseonn y entrenado con la librería LeRobot de Hugging Face, orientada a machine learning para robótica en el mundo real. A diferencia de un modelo de lenguaje, esta política consume observaciones sensoriales de un robot (estado de las articulaciones e imágenes de dos cámaras) y produce comandos de acción de 7 dimensiones.

El modelo resuelve una tarea concreta de manipulación robótica: el pickup de un objeto, etiquetada como "pickup1", sobre un robot de tipo `so_follower` (brazo SO-100/SO-101 de bajo coste). ACT predice trozos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad de la ejecución en tareas de imitación.

Es relevante como ejemplo práctico y reproducible de un pipeline completo de imitación con LeRobot: grabación de datos teleoperados, entrenamiento de una política ACT y despliegue en hardware real. Su tamaño es reducido (51,67 millones de parámetros, 0,8 GB de repositorio) y su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje; ventana de observación definida por la configuración de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; LeRobot no documenta cuantizaciones para esta política) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; la tarea se especifica con la cadena "pickup1") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para aprendizaje por imitación que predice secuencias de acciones (chunks) en lugar de una única acción por paso. La política recibe como entrada el estado del robot `observation.state` con forma `(7,)` y dos flujos visuales de `(3, 480, 640)` procedentes de las cámaras `wrist` y `top`, y emite una acción de forma `(7,)`. El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `iseonn/am_arm_test_6`, compuesto por 10 episodios y 8262 fotogramas a 30 FPS de la tarea "pickup1".

La configuración de entrenamiento reportada es de 22000 pasos, batch size 8, optimizador AdamW y learning rate 1e-05, con semilla 1000. No se documenta en la model card el uso de RLHF, DPO ni técnicas de refuerzo; se trata de imitación supervisada pura a partir de demostraciones teleoperadas. Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 7 dimensiones para un brazo `so_follower`.
- Percepción visual multimodal: integra dos cámaras (muñeca y vista superior) a resolución 640x480.
- Aprendizaje por imitación de una tarea concreta ("pickup1") a partir de demostraciones teleoperadas.
- Predicción de action chunks, lo que aporta suavidad y reduce la acumulación de error en la ejecución.
- Ejecución en bucle cerrado con `lerobot-rollout` sobre hardware real.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento textual: no es un modelo de lenguaje.
- Capacidades multilingües: no aplicables.

## Casos de uso

- Automatización de picking en laboratorio: la política ejecuta la tarea "pickup1" sobre un brazo SO-100/SO-101, adecuada para prototipos de bajo coste y entornos controlados.
- Reproducción de experimentos de imitación: sirve como referencia para validar el pipeline completo de LeRobot (grabación, entrenamiento, rollout) con un dataset pequeño de 10 episodios.
- Base para fine-tuning con nuevos objetos: al ser una política ACT de 51,67 M de parámetros, se puede reentrenar con datasets propios para variantes de la misma tarea.
- Docencia y formación en robótica: ejemplo didáctico de aprendizaje por imitación con hardware asequible y comandos CLI reproducibles.
- Pruebas de integración hardware-software: útil para validar calibración de cámaras, puertos y tasas de fotogramas antes de escalar a tareas más complejas.
- Benchmark interno de políticas ACT: punto de partida para comparar variantes de arquitectura o de configuración de entrenamiento en el mismo robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real ("No evaluation results have been provided for this policy yet").

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,67 M de parámetros, los pesos en fp32 ocupan aproximadamente 0,2 GB y en fp16 unos 0,1 GB, por lo que cualquier GPU consumer reciente es suficiente.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; una RTX 3060, RTX 4060 o superior es más que suficiente. Para entrenamiento se recomienda una GPU con 8 GB o más.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU dedicada moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para entrenamiento); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware, de la resolución de las cámaras y de la frecuencia de control del robot (30 FPS en los datos de entrenamiento).

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iseonn/act_policy | 51,67 M | ACT (imitación) | no aplica | Apache 2.0 | Hugging Face |
| Políticas ACT de referencia de LeRobot | no disponible | ACT | no aplica | Apache 2.0 | Hugging Face / LeRobot |
| Políticas Diffusion Policy | no disponible | difusión para control | no aplica | variable | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada; la comparación se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- Entrenada con solo 10 episodios y una única tarea ("pickup1"): la generalización a otros objetos, posiciones o condiciones de iluminación es muy limitada.
- Sin resultados de evaluación publicados: no hay evidencia cuantitativa de tasa de éxito en robot real.
- Dependiente del hardware exacto: la política asume un robot `so_follower` y dos cámaras con nombres y resolución concretos; cambios en la configuración pueden degradar el rendimiento.
- Riesgo de sobreajuste al dataset de entrenamiento, dado el reducido número de episodios.
- No es un modelo de lenguaje: no admite prompts textuales complejos ni razonamiento; la tarea se invoca con la cadena "pickup1".
- Sesgos conocidos: no documentados, pero cabe esperar sensibilidad a la distribución visual del entorno de grabación.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Para producción se recomienda validar con múltiples ensayos y condiciones antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iseonn/act_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/iseonn/am_arm_test_6
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
