# Adyansh/act-gen3-gearbox-nut-v6

## Resumen

`Adyansh/act-gen3-gearbox-nut-v6` es una política de robótica basada en ACT (Action Chunking Transformer) implementada con la librería LeRobot de Hugging Face. La desarrolla el usuario Adyansh dentro de su stack de manipulación `deft` y está entrenada específicamente para la tarea de ensamblaje de una tuerca sobre un poste roscado ("Screw the nut onto the threaded post") con un brazo Kinova Gen3 y una pinza Robotiq 2F-85.

El modelo se entrenó durante 40.000 pasos exclusivamente en simulación (Isaac Sim/Isaac Lab), usando el dataset `Adyansh/gen3-gearbox-nut-isaaclab-v6`. Su entrada de estado son las siete posiciones articulares del brazo más el estado de la pinza; los esfuerzos articulares se excluyeron del entrenamiento. Con 51,6 millones de parámetros y un repositorio de 0,2 GB, es un modelo compacto orientado a control robótico de precisión, no a generación de lenguaje.

Es relevante como ejemplo de política de imitación entrenada íntegramente en simulación para una tarea de ensamblaje de ajuste fino. El propio autor advierte de que, dentro del simulador de su stack, rinde peor que su modelo anterior `Adyansh/act-gen3-gearbox-nut`, por lo que debe considerarse una variante experimental y no un reemplazo directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), política de imitación con transformer y cabezal de predicción de chunks de acciones |
| Parametros totales | 51.601.032 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre observaciones de estado y visión por paso) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT (Action Chunking Transformer) es una política de imitación diseñada para manipulación robótica que predice secuencias (chunks) de acciones futuras en lugar de una acción individual por paso, lo que reduce el error de acumulación y mejora la estabilidad en tareas de contacto. En este caso, la política se carga mediante `ACTPolicy.from_pretrained("Adyansh/act-gen3-gearbox-nut-v6")` con la librería LeRobot.

El entrenamiento se realizó durante 40.000 pasos sobre el dataset `Adyansh/gen3-gearbox-nut-isaaclab-v6`, generado en simulación con Isaac Sim/Isaac Lab. La observación de estado comprende las siete posiciones articulares del brazo Kinova Gen3 y el estado de la pinza Robotiq 2F-85; los esfuerzos articulares se dejaron fuera del entrenamiento. La tarea comienza con la pieza ya sujetada por la pinza, ligeramente desalineada respecto a su pareja, y termina cuando el brazo suelta la tuerca tras roscarla. No se reporta información sobre composición del dataset, número de episodios ni uso de RLHF/DPO (no aplica en este dominio).

## Capacidades

- Control robótico de manipulación de precisión para la tarea concreta de roscar una tuerca sobre un poste roscado.
- Generación de chunks de acciones a partir de observaciones de estado (posiciones articulares y pinza) y, presumiblemente, observaciones visuales propias de ACT.
- Ejecución en el simulador del stack `deft` (Isaac Sim/Isaac Lab).
- Integración con el ecosistema LeRobot para carga, evaluación y despliegue.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de política robótica, no un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking mode), visión general, audio ni generación de texto.

## Casos de uso

- Ensamblaje simulado de tuerca y poste roscado: la política ejecuta la secuencia completa desde la pieza sujeta por la pinza hasta el roscado y la suelta, adecuada para validar estrategias de agarre y alineación en Isaac Sim antes de transferir a hardware real.
- Generación de datos sintéticos de manipulación: al ejecutarse en simulación, puede producir trayectorias etiquetadas que alimenten datasets de entrenamiento para políticas posteriores o para ajuste fino de modelos de imitación.
- Evaluación comparativa de políticas ACT: sirve como línea base experimental frente a `Adyansh/act-gen3-gearbox-nut` u otras variantes del stack `deft` para medir el efecto de cambios en el dataset o en el entrenamiento.
- Investigación en imitación con estado propioceptivo: útil para estudiar el impacto de excluir los esfuerzos articulares de la observación en tareas de contacto con rosca.
- Benchmark de pipelines LeRobot: permite probar flujos de carga, inferencia y registro de métricas con `ACTPolicy.from_pretrained` en un caso de manipulación de precisión.
- Prototipado de integración Kinova Gen3 + Robotiq 2F-85 en simulación: valida la configuración cinemática y de pinza antes de invertir en pruebas sobre el brazo físico.
- Docencia y formación en robótica de imitación: ejemplo reproducible de política ACT entrenada en Isaac Lab con dataset y pesos públicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que, en el simulador del stack `deft`, el modelo rinde peor que `Adyansh/act-gen3-gearbox-nut`, sin cifras de tasa de éxito ni métricas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 millones de parámetros en safetensors (repositorio de 0,2 GB), la inferencia en fp32 ocuparía del orden de 200 MB de pesos, más el coste del codificador visual y del entorno de simulación.
- GPU recomendadas: no disponible en la información proporcionada. Para ejecutar la política en sí, cualquier GPU consumer reciente es suficiente por tamaño; para el simulador Isaac Sim/Isaac Lab se requiere una GPU con soporte RTX (por ejemplo, RTX 3060 o superior), aunque el autor no especifica requisitos.
- Cabe en GPU consumer: sí, por el tamaño del modelo; el cuello de botella real es el simulador, no la política.
- Opciones de despliegue: carga mediante `ACTPolicy.from_pretrained` de LeRobot; ejecución dentro del stack `deft` sobre Isaac Sim/Isaac Lab. No se reporta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Adyansh/act-gen3-gearbox-nut-v6` | 51,6 M | Roscado de tuerca sobre poste (simulación) | No aplica | BSD-3-Clause | Hugging Face (LeRobot) |
| `Adyansh/act-gen3-gearbox-nut` | No disponible | Misma tarea (versión usada por el stack `deft`) | No aplica | No disponible | Hugging Face (LeRobot) |
| Otras políticas ACT en LeRobot | No disponible | Manipulación variada | No aplica | Variable | Hugging Face (LeRobot) |

El autor indica que `act-gen3-gearbox-nut-v6` rinde peor que `act-gen3-gearbox-nut` en el simulador del stack, por lo que la versión anterior es la referencia operativa. No se dispone de datos cuantitativos para comparar parámetros, rendimiento ni contexto con alternativas.

## Limitaciones y advertencias

- Entrenado y ejecutado únicamente en simulación; nunca se ha probado en un brazo Kinova Gen3 físico, por lo que la transferencia sim-a-real no está validada.
- El autor reporta peor rendimiento que `Adyansh/act-gen3-gearbox-nut` en el simulador del stack `deft`; no debe usarse como reemplazo directo sin evaluación previa.
- Especialización extrema: la política solo cubre la tarea de roscar la tuerca sobre el poste; no generaliza a otras tareas de manipulación.
- Los esfuerzos articulares se excluyeron del entrenamiento, lo que puede limitar la capacidad de detectar contactos o atascos en el roscado.
- Riesgo de sobreajuste al dominio del simulador y al dataset concreto (`gen3-gearbox-nut-isaaclab-v6`); no se reporta composición ni tamaño del dataset.
- Sin capacidades de lenguaje, visión general ni razonamiento: no es apta para casos de uso fuera de control robótico.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso, pero conviene revisar las condiciones del stack `deft` y de Isaac Sim/Isaac Lab, que tienen sus propias licencias.
- No se reportan sesgos, métricas de alucinación ni evaluaciones de robustez; en robótica, el riesgo principal es el fallo de agarre o alineación en ejecución real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Adyansh/act-gen3-gearbox-nut-v6
- Dataset de entrenamiento: https://huggingface.co/datasets/Adyansh/gen3-gearbox-nut-isaaclab-v6
- Stack `deft`: https://github.com/Adyansh04/deft
- Modelo anterior de referencia: https://huggingface.co/Adyansh/act-gen3-gearbox-nut
- Librería LeRobot: https://github.com/huggingface/lerobot
