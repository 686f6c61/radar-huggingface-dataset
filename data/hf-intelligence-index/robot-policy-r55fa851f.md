# hf-intelligence-index/robot-policy-r55fa851f

## Resumen

`robot-policy-r55fa851f` es una política de imitación para robótica entrenada con el framework LeRobot de Hugging Face, basada en el método Diffusion Policy (arXiv:2303.04137). Implementa el control visuomotor como un proceso generativo de difusión que produce trayectorias de acción suaves y multi-paso, una formulación especialmente adecuada para tareas de manipulación con contacto rico.

El modelo está entrenado para el entorno `pusht_mirror` de la suite PushT, con la tarea "Push the T-shaped block onto the T-shaped target". Consume observaciones de estado del robot (2 dimensiones) y del entorno (3 dimensiones) y genera acciones de 2 dimensiones. El checkpoint ocupa 1,2 GB en el repositorio y contiene aproximadamente 10,7 millones de parámetros en formato safetensors.

Es relevante como ejemplo reproducible de un pipeline completo de aprendizaje por imitación con LeRobot: dataset público de 206 episodios y 25.650 fotogramas a 10 FPS, configuración de entrenamiento documentada (500 pasos, batch 128, Adam, learning rate 1e-4) y comandos listos para ejecutar tanto el despliegue (`lerobot-rollout`) como el reentrenamiento (`lerobot-train`). No obstante, el modelo no incluye evaluación publicada, licencia declarada ni idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política generativa por difusión para control visuomotor) |
| Parámetros totales | 10.721.538 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no aplica; salida es acción continua) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |
| Tipo de robot | `pusht_mirror` |
| Entrada `observation.state` | STATE, shape `(2,)` |
| Entrada `observation.environment_state` | ENV, shape `(3,)` |
| Salida `action` | ACTION, shape `(2,)` |
| Tamaño del repositorio | 1,2 GB |
| Versión de LeRobot | 0.7.1 |

## Arquitectura y entrenamiento

El modelo sigue la formulación de Diffusion Policy: en lugar de predecir directamente una acción, aprende a denoizar una trayectoria de acciones condicionada por las observaciones. Esto permite generar secuencias de acción coherentes y suaves, lo que reduce el ruido de control típico de políticas regresivas y mejora el rendimiento en tareas con contacto físico. La arquitectura concreta (backbone de red, número de pasos de difusión, horizonte de predicción) no está detallada en la model card.

El entrenamiento se realizó con LeRobot 0.7.1 sobre el dataset `hf-intelligence-index/fx-robot-policy`: 206 episodios, 25.650 fotogramas a 10 FPS, para la tarea "Push the T-shaped block onto the T-shaped target". La configuración registrada es de 500 pasos de entrenamiento, batch size 128, optimizador Adam, learning rate 0,0001 y semilla 1000. No se documenta el número de tokens ni si hubo fases de RLHF/DPO (no aplica a una política de imitación). Tampoco se indica el número de pasos de difusión ni el esquema de ruido empleado.

## Capacidades

- Generación de trayectorias de acción continuas de 2 dimensiones para control robótico.
- Control visuomotor condicionado por estado del robot y estado del entorno.
- Producción de acciones multi-paso suaves mediante difusión, adecuada para manipulación con contacto.
- Ejecución en bucle cerrado sobre el robot `pusht_mirror` mediante `lerobot-rollout`.
- Reentrenamiento sobre nuevos datasets con `lerobot-train --policy.type=diffusion`.
- Integración con el ecosistema LeRobot (visualización de datasets, CLI, checkpoints).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No se documentan capacidades de visión más allá de las observaciones de estado declaradas; no se listan cámaras en las entradas de la model card.

## Casos de uso

- Investigación en aprendizaje por imitación: reproducir el pipeline completo de Diffusion Policy sobre PushT para comparar variantes de arquitectura o hiperparámetros con una configuración de referencia documentada.
- Evaluación de algoritmos de difusión para control: usar el checkpoint como línea base al probar cambios en el número de pasos de denoizado, el horizonte de predicción o el esquema de ruido.
- Benchmarking de frameworks de robótica: ejecutar la política con `lerobot-rollout` para medir latencia, throughput y estabilidad del bucle de control en hardware real o simulado.
- Desarrollo de pipelines de datos robóticos: emplear el dataset asociado (206 episodios, 25.650 fotogramas) para validar herramientas de grabación, visualización y conversión de formatos en LeRobot.
- Prototipado de tareas de manipulación con contacto: adaptar la receta de entrenamiento a tareas propias de inserción o empuje donde las políticas regresivas suelen fallar.
- Docencia y formación técnica: ilustrar de forma práctica cómo se entrena, publica y despliega una política de imitación con LeRobot, incluyendo la gestión de checkpoints y la CLI.
- Validación de infraestructura de entrenamiento: usar la configuración conocida (500 pasos, batch 128, Adam, lr 1e-4) para comprobar el rendimiento de GPUs y el almacenamiento antes de lanzar entrenamientos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito en robot real, ni comparaciones con otras políticas sobre PushT.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Con 10,7 millones de parámetros y pesos safetensors, el modelo es pequeño y cabe holgadamente en cualquier GPU consumer; el cuello de botella real será el bucle de difusión y la latencia de las cámaras, no la memoria.
- GPU recomendadas: no se especifican. Cualquier GPU NVIDIA con CUDA es suficiente para inferencia; para entrenamiento con batch 128 se recomienda una GPU con al menos 16-24 GB de VRAM, aunque no hay cifras oficiales.
- Cabe en GPU consumer: sí, previsiblemente en cualquier RTX con CUDA (incluso gamas de entrada), dado el tamaño del checkpoint.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial de LeRobot) con `--strategy.type=base`; entrenamiento con `lerobot-train` y `--policy.device=cuda`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. La model card no reporta tiempos de inferencia ni frecuencia de control efectiva; el dataset se grabó a 10 FPS, pero no se confirma que la política opere a esa frecuencia.

## Comparativa con modelos similares

No hay datos de benchmarks ni comparativas publicadas en la información disponible. Como referencias conceptuales de la misma categoría (políticas de imitación para PushT en LeRobot), podrían considerarse otras políticas Diffusion o ACT entrenadas sobre el mismo entorno, pero no se dispone de sus métricas ni de sus fichas en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `robot-policy-r55fa851f` | 10,7 M | no aplica | sin evaluación publicada | no disponible | Hugging Face (LeRobot) |
| Otras políticas Diffusion/ACT en LeRobot | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sin evaluación publicada: no hay tasas de éxito en robot real ni en simulación, por lo que no se puede afirmar su fiabilidad en producción.
- Licencia no declarada: la model card indica "\[More Information Needed]"; no se puede asumir uso comercial sin consultar al autor.
- Tarea y robot muy específicos: entrenada solo para `pusht_mirror` y la tarea "Push the T-shaped block onto the T-shaped target"; no generaliza a otros robots, objetos o tareas sin reentrenamiento.
- Entradas limitadas: solo consume `observation.state` (2) y `observation.environment_state` (3); no se documentan entradas de imagen, pese a que el comando de despliegue incluye cámaras.
- Entrenamiento corto: 500 pasos con batch 128 es una configuración reducida; es probable que no represente el rendimiento máximo alcanzable con Diffusion Policy.
- Riesgo de alucinación en el sentido de acciones fuera de distribución: como toda política de imitación, puede producir trayectorias erráticas ante observaciones no vistas durante el entrenamiento.
- Sin datos de sesgo, robustez ni comportamiento ante perturbaciones (posiciones nuevas, iluminación, distractores).
- Sin idiomas ni capacidades de lenguaje: no debe emplearse como modelo conversacional ni de razonamiento.
- Dependencia de la versión de LeRobot 0.7.1: cambios de API en versiones posteriores pueden romper los comandos documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hf-intelligence-index/robot-policy-r55fa851f
- Dataset de entrenamiento: https://huggingface.co/datasets/hf-intelligence-index/fx-robot-policy
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=hf-intelligence-index/fx-robot-policy
- Paper Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- arXiv del método: https://arxiv.org/abs/2303.04137
