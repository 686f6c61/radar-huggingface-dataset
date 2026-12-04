# escapebirdy/franka_rope_cam01_zero_state_mtdit_baseframe_policy

## Resumen

`franka_rope_cam01_zero_state_mtdit_baseframe_policy` es una política de robótica entrenada con LeRobot, la librería de Hugging Face para aprendizaje por imitación en robots reales. El autor es el usuario `escapebirdy` y el modelo se publica bajo licencia Apache 2.0. Se trata de un checkpoint de tipo `multi_task_dit` (Multi-Task Diffusion Transformer) orientado a control de un brazo Franka con una cámara (cam01), estado inicial cero y representación en marco base.

El modelo resuelve el problema de generar acciones de control a partir de observaciones visuales y de estado en una tarea concreta de manipulación (cuerda, según el nombre "rope"). Con 249.043.722 parámetros y un repositorio de 1,0 GB, es un modelo de tamaño medio pensado para inferencia en tiempo real sobre hardware de gama alta de consumo o profesional.

Es relevante porque ejemplifica el flujo actual de políticas robóticas entrenadas de extremo a extremo con LeRobot, empaquetadas en safetensors y listas para desplegar con `lerobot-record`. La información pública es escasa: la model card es una plantilla sin completar y no se han publicado benchmarks ni detalles de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Multi-Task Diffusion Transformer (mtdit), política de imitación LeRobot |
| Parámetros totales | 249.043.722 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un Multi-Task Diffusion Transformer, una variante de política de imitación que modela la distribución de acciones mediante difusión condicionada por observaciones (imágenes de cámara y estado del robot). El nombre indica configuración con una sola cámara (cam01), estado inicial cero y acciones expresadas en el marco base del robot. El checkpoint contiene 249 millones de parámetros, lo que sugiere un transformer de tamaño moderado con codificador visual y cabeza de difusión para la generación de trayectorias de acción.

El entrenamiento se realizó con LeRobot sobre el dataset `escapebirdy/franka_rope_cam012_baseframe`, que no está descrito en detalle en la información disponible. No se especifican número de episodios, horas de demostración, composición del dataset ni si se aplicaron técnicas de aumento de datos o regularización. Tampoco hay información sobre el proceso de entrenamiento (número de pasos, batch size, learning rate) ni sobre evaluación.

## Capacidades

- Generación de acciones de control para un brazo Franka en una tarea de manipulación de cuerda.
- Condicionamiento por imagen de una cámara (cam01) y por estado del robot.
- Política multi-tarea según la etiqueta `multi_task_dit`, aunque no se detallan las tareas concretas.
- Inferencia en tiempo real mediante `lerobot-record` sobre el robot `so100_follower` (según el ejemplo de la model card).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los LLM.
- Sin capacidades multilingües, de visión general, audio ni modo de razonamiento.

## Casos de uso

- Manipulación de cuerda con brazo Franka: el modelo genera trayectorias de acción a partir de la imagen de cam01 y el estado del robot, adecuado para tareas de deformación de objetos lineales donde la política aprende de demostraciones.
- Investigación en aprendizaje por imitación: sirve como checkpoint de referencia para comparar variantes de políticas diffusion transformer en LeRobot, dado su tamaño medio y licencia permisiva.
- Despliegue en laboratorio con `lerobot-record`: permite ejecutar episodios de evaluación sobre el robot `so100_follower` con el comando documentado, útil para validar pipelines de inferencia.
- Reentrenamiento o fine-tuning sobre nuevos datasets: al estar en safetensors y Apache 2.0, puede adaptarse a otras tareas de manipulación con el mismo hardware.
- Benchmark interno de políticas robóticas: su tamaño (249 M parámetros) permite medir latencia y throughput en GPUs de consumo frente a políticas más grandes.
- Docencia y prototipado: ejemplo completo de flujo LeRobot (entrenamiento, publicación en Hub, evaluación) para cursos de robótica y aprendizaje automático.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 249 M parámetros en fp32 serían aproximadamente 1 GB de pesos, más overhead de activaciones y codificador visual. En fp16, alrededor de 0,5 GB de pesos.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 4090 o RTX 3090 serían suficientes; también A100 o H100 para despliegues por lotes.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más de VRAM, aunque no hay confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), que es el flujo documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `franka_rope_cam01_zero_state_mtdit_baseframe_policy` | 249 M | no disponible | no disponible | Apache 2.0 | Hugging Face (21 descargas) |
| Políticas ACT de LeRobot | variable (típicamente decenas de M) | no disponible | no disponible | según checkpoint | Hugging Face |
| Políticas Diffusion Policy (referencia) | variable | no disponible | no disponible | según implementación | repositorios académicos |

No se dispone de datos de rendimiento comparables publicados para este checkpoint ni para alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Model card incompleta: la plantilla no se ha rellenado, por lo que faltan detalles de entrenamiento, evaluación y uso previsto.
- Especialización estrecha: entrenado para una tarea y configuración concretas (Franka, cam01, marco base, cuerda); no generaliza a otras tareas sin reentrenamiento.
- Sin benchmarks: no hay evidencia publicada de éxito, robustez ni tasas de fallo.
- Riesgo de sobreajuste al dataset `franka_rope_cam012_baseframe`, cuya composición y tamaño se desconocen.
- Dependencia de la cámara y del estado inicial: el nombre indica "zero_state", lo que puede limitar el arranque desde estados no nulos.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentación sobre el dataset subyacente impide verificar posibles restricciones de los datos de demostración.
- Sin capacidades lingüísticas ni de razonamiento general: no debe evaluarse con métricas de LLM.
- Advertencia de seguridad en robótica: cualquier despliegue físico requiere validación en entorno controlado y límites de par/velocidad.

## Enlaces

- Hugging Face: https://huggingface.co/escapebirdy/franka_rope_cam01_zero_state_mtdit_baseframe_policy
- Dataset: https://huggingface.co/datasets/escapebirdy/franka_rope_cam012_baseframe
- LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
