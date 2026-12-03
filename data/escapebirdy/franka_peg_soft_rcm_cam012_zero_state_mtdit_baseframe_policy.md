# escapebirdy/franka_peg_soft_rcm_cam012_zero_state_mtdit_baseframe_policy

## Resumen

`franka_peg_soft_rcm_cam012_zero_state_mtdit_baseframe_policy` es una política de control robótico (visuomotor policy) entrenada con la librería LeRobot de Hugging Face y publicada por el usuario `escapebirdy`. No es un modelo de lenguaje: es un modelo de comportamiento que mapea observaciones (imágenes de cámaras y estado del robot) a acciones de control de un brazo Franka, orientado a la tarea de inserción de una clavija blanda ("peg soft") en un entorno de manipulación. El nombre indica una variante Multi-Task Diffusion Transformer (mtdit) con estado cero, tres cámaras (`cam012`) y sistema de coordenadas de la base del robot (`baseframe`).

El modelo tiene 277.355.274 parámetros y un tamaño de repositorio de 1,1 GB en formato safetensors, lo que es coherente con un transformer de difusión de tamaño medio para control robótico. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial y modificación. El entrenamiento se realizó sobre el dataset `escapebirdy/franka_peg_soft_rcm_cam012_baseframe`, también del mismo autor.

La relevancia de este modelo es acotada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni model card detallada. Su interés principal es como ejemplo reproducible de un pipeline LeRobot para políticas de imitación con difusión, no como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multi-Task Diffusion Transformer (mtdit), política visuomotora de difusión |
| Parametros totales | 277.355.274 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control por pasos) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no aplica; modelo de control robótico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería | LeRobot |
| Pipeline | robotics |
| Dataset de entrenamiento | `escapebirdy/franka_peg_soft_rcm_cam012_baseframe` |
| Cámaras de entrada | 3 (`cam012`) |
| Sistema de referencia | base del robot (`baseframe`) |
| Tamaño del repo | 1,1 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura es un Diffusion Transformer multi-tarea (mtdit) integrado en el ecosistema LeRobot. Las políticas de difusión para robótica modelan la distribución de acciones condicionada a observaciones (imágenes de tres cámaras y estado del robot) mediante un proceso de denoising iterativo, en lugar de una regresión directa. El sufijo `zero_state` sugiere que el estado inicial o el vector de estado se inicializa a cero en algún punto del pipeline, y `baseframe` indica que las acciones y observaciones se expresan en el marco de la base del robot, lo que simplifica la generalización entre configuraciones de cámara.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables en este dominio). La model card es una plantilla autogenerada por LeRobot que no reconoce el tipo de modelo y no aporta detalles técnicos adicionales. El entrenamiento se realizó presumiblemente con `lerobot-train` sobre el dataset citado, pero no se documentan hiperparámetros, número de episodios ni duración del entrenamiento.

## Capacidades

- Control visuomotor de un brazo Franka para la tarea de inserción de clavija blanda (peg soft).
- Procesamiento de tres cámaras simultáneas (`cam012`) como entrada de observación.
- Generación de acciones en el marco de la base del robot (`baseframe`).
- Política multi-tarea (multi_task) según la nomenclatura del modelo, aunque no se detallan las tareas concretas.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- No soporta tool calling, function calling, agentes de texto, razonamiento multilingüe ni generación de lenguaje: es un modelo puramente de control.

## Casos de uso

- Investigación en imitación robótica: servir como punto de partida reproducible para estudiar políticas de difusión en tareas de inserción, usando LeRobot para reentrenar o evaluar con `lerobot-record`.
- Benchmark de manipulación fina: la tarea de inserción de clavija es un estándar en robótica de precisión; este modelo permite comparar variantes de arquitectura (mtdit frente a ACT) en el mismo entorno.
- Evaluación de generalización de cámara: al usar tres cámaras y marco base, permite estudiar la robustez a cambios de punto de vista en el dataset `cam012`.
- Docencia y prototipado: ejemplo funcional de un pipeline LeRobot completo (dataset, entrenamiento, checkpoint, evaluación) para cursos de aprendizaje por imitación.
- Reproducción de experimentos: al estar bajo Apache 2.0 y con pesos en safetensors, se puede descargar, inspeccionar y modificar sin restricciones de licencia.
- Base para fine-tuning en tareas de ensamblaje: el checkpoint puede adaptarse a tareas de inserción similares (peg-in-hole) con datasets propios, dado su tamaño moderado (277 M de parámetros).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB solo para pesos (277 M de parámetros × 4 bytes), más overhead de activaciones y buffers de las tres cámaras; en la práctica, entre 2 y 4 GB según el tamaño de las imágenes de entrada.
- VRAM estimada en fp16/bf16: alrededor de 0,6 GB para pesos; el cuello de botella suele ser el preprocesado de imágenes, no el modelo.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente; RTX 3060, RTX 4070, RTX 4090, A100 o H100 funcionan sin problema. Para entrenamiento se recomienda al menos 16 GB.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con 8 GB o más.
- Opciones de despliegue: LeRobot (`lerobot-record`, `lerobot-eval`), con soporte de PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a políticas robóticas).
- Latencia y throughput: no disponible; dependen del hardware, del número de pasos de denoising y de la frecuencia de control del robot.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (mtdit Franka peg soft) | 277 M | Diffusion Transformer visuomotor | no aplica | Apache 2.0 | Hugging Face, 0 descargas |
| ACT (Action Chunking Transformer, LeRobot) | ~80 M típico | Transformer de imitación | no aplica | Apache 2.0 | Hugging Face / LeRobot |
| Diffusion Policy (Chi et al.) | variable (~100-300 M) | Política de difusión | no aplica | MIT / Apache 2.0 según implementación | Repos públicos |
| π0 (Physical Intelligence) | ~3 B | VLA (visión-lenguaje-acción) | no disponible | no disponible | no disponible |

La comparación es cualitativa: no hay benchmarks comunes publicados para este checkpoint, por lo que no se puede establecer una jerarquía de rendimiento frente a ACT o Diffusion Policy. El modelo destacado por tamaño (277 M) es mayor que un ACT típico y comparable a implementaciones de Diffusion Policy de tamaño medio.

## Limitaciones y advertencias

- Model card autogenerada por plantilla: no reconoce el tipo de modelo y no documenta hiperparámetros, datos de entrenamiento ni evaluación.
- Cero descargas y cero likes: no hay evidencia de uso o validación por parte de la comunidad.
- Sin benchmarks publicados: no se puede verificar el rendimiento en la tarea de inserción.
- Específico de un robot y una tarea: entrenado para un Franka con tres cámaras y una tarea concreta; no generaliza a otros robots, tareas o configuraciones de cámara sin reentrenamiento.
- Riesgo de sobreajuste al dataset: al no documentarse el número de episodios ni la diversidad del dataset, no se puede descartar sobreajuste al entorno de recogida.
- No es un modelo de lenguaje: no soporta generación de texto, razonamiento ni multilingüismo; cualquier uso fuera de control robótico es inadecuado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el usuario asume el riesgo de despliegue.
- Reproducibilidad limitada: sin información sobre semillas, versiones de LeRobot ni hardware de entrenamiento, la reproducción exacta no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/escapebirdy/franka_peg_soft_rcm_cam012_zero_state_mtdit_baseframe_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/escapebirdy/franka_peg_soft_rcm_cam012_baseframe
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
