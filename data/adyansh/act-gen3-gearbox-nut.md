# Adyansh/act-gen3-gearbox-nut

## Resumen

`Adyansh/act-gen3-gearbox-nut` es una política de robótica basada en ACT (Action Chunking with Transformers) publicada en Hugging Face bajo el ecosistema LeRobot. La desarrolla el usuario Adyansh como parte de su stack de manipulación `deft`, y está entrenada para una única tarea: enroscar una tuerca en un poste roscado ("Screw the nut onto the threaded post") en un entorno simulado de Isaac Sim con un brazo Kinova Gen3 y una pinza Robotiq 2F-85.

El modelo tiene 51.601.032 parámetros (unos 51,6 millones), un tamaño de repositorio de 0,2 GB y se distribuye en formato safetensors con licencia BSD-3-Clause. Se entrenó durante 40.000 pasos sobre el dataset `Adyansh/gen3-gearbox-nut-isaaclab` y su estado de entrada son las siete posiciones articulares del brazo más el estado de la pinza, sin incluir los esfuerzos articulares.

Es relevante como ejemplo de política de imitación de extremo a extremo para manipulación fina (ensamblaje roscado) entrenada íntegramente en simulación, sin validación en hardware real, y con muy poca tracción en el Hub (0 descargas, 0 likes en el momento de la consulta). No es un modelo de lenguaje: no procesa ni genera texto, y no tiene idiomas, contexto ni capacidades conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación de LeRobot |
| Parametros totales | 51.601.032 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de robótica, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Entradas | 7 posiciones articulares + estado de la pinza (sin esfuerzos articulares) |
| Entorno de entrenamiento | Isaac Sim / Isaac Lab (simulación) |
| Hardware objetivo | Kinova Gen3 + Robotiq 2F-85 |
| Pasos de entrenamiento | 40.000 |
| Dataset | Adyansh/gen3-gearbox-nut-isaaclab |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es una política de imitación que predice bloques de acciones futuras (chunks) en lugar de una sola acción por paso, lo que reduce el error de composición acumulado en tareas de manipulación de precisión. La política consume el estado propioceptivo del robot (siete posiciones articulares del Kinova Gen3 y el estado de la pinza Robotiq 2F-85) y produce comandos de acción; el modelo card no detalla si existe entrada visual ni qué codificador de visión se emplea en caso de haberla.

El entrenamiento se realizó durante 40.000 pasos sobre el dataset `Adyansh/gen3-gearbox-nut-isaaclab`, generado en Isaac Lab. La tarea empieza con la pieza en los dedos ligeramente desalineada respecto a su pareja (el punto en el que el stack de picking la entrega) y termina cuando la política suelta la tuerca tras enroscarla. Los esfuerzos articulares se excluyeron explícitamente del entrenamiento. No se documenta el número de episodios, la composición del dataset, ni si hubo aumento de datos o entrenamiento con refuerzo; tampoco se reporta validación en un brazo físico.

## Capacidades

- Generación de acciones de manipulación para una única tarea: enroscar una tuerca en un poste roscado.
- Control de un brazo Kinova Gen3 de 7 grados de libertad con pinza Robotiq 2F-85.
- Predicción de chunks de acción (característica de ACT) para movimiento continuo y preciso.
- Consumo de estado propioceptivo (posiciones articulares y pinza) como entrada.
- Ejecución en simulación (Isaac Sim / Isaac Lab) mediante `ACTPolicy.from_pretrained("Adyansh/act-gen3-gearbox-nut")`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general, audio ni capacidades multilingües.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Automatización de ensamblaje en simulación: la política se carga en Isaac Sim para ejecutar la secuencia completa de enroscado de tuerca sobre poste roscado, útil como baseline en estudios de manipulación fina antes de transferir a hardware.
- Generación de datos sintéticos para entrenamiento: al ejecutarse en Isaac Lab, puede producir trayectorias adicionales que alimenten datasets de imitación para otras políticas o para aumentar la diversidad de `gen3-gearbox-nut-isaaclab`.
- Evaluación de stacks de manipulación: sirve como política de referencia para comparar el rendimiento de otras arquitecturas (difusión, flow matching, VLA) sobre la misma tarea y el mismo robot simulado.
- Integración en pipelines de LeRobot: al seguir la interfaz estándar `ACTPolicy.from_pretrained`, se puede enchufar en scripts de evaluación y despliegue de LeRobot sin adaptadores adicionales.
- Estudio de transferencia sim-a-real: aunque el modelo no se ha probado en hardware, es un punto de partida para experimentos de domain randomization y fine-tuning sobre un Kinova Gen3 físico con Robotiq 2F-85.
- Docencia e investigación en robótica de imitación: ejemplo reproducible de entrenamiento ACT de 40.000 pasos con estado propioceptivo y sin esfuerzos articulares, útil para ilustrar el efecto de excluir fuerzas en tareas de contacto.
- Benchmarking de precisión en ensamblaje: la tarea de roscado exige tolerancias milimétricas; el modelo puede emplearse para medir tasas de éxito por episodio en condiciones controladas de simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model card no incluye tasas de éxito, curvas de pérdida, número de episodios de evaluación ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 millones de parámetros en safetensors (0,2 GB de repositorio), la huella en memoria de la política es del orden de cientos de MB en fp32, pero el coste dominante es el simulador Isaac Sim, no la política.
- GPU recomendadas: no especificadas por el autor. Isaac Sim requiere GPU NVIDIA con RTX (por ejemplo, RTX 4090, RTX A6000) o datacenter (A100, H100) para renderizado y física en tiempo real; la política ACT en sí cabe en cualquier GPU consumer moderna.
- Cabe en GPU consumer: sí, la política por sí sola; el entorno de simulación condiciona el requisito real.
- Opciones de despliegue: `ACTPolicy.from_pretrained("Adyansh/act-gen3-gearbox-nut")` mediante LeRobot, ejecutado dentro de Isaac Sim / Isaac Lab. No se documentan exportaciones a ONNX, TensorRT ni despliegue en hardware embebido.
- Latencia y throughput estimados: no disponibles. No se reportan FPS ni tiempos de inferencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, ACT es una familia de políticas de imitación de LeRobot que comparte interfaz (`ACTPolicy.from_pretrained`) con otras políticas del mismo ecosistema, pero no se han facilitado parámetros, contexto ni rendimiento de alternativas concretas para comparar en tabla.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adyansh/act-gen3-gearbox-nut | 51.601.032 | no aplica | no disponible | BSD-3-Clause | Hugging Face (0 descargas) |
| Alternativas ACT de LeRobot | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado y ejecutado únicamente en simulación (Isaac Sim); nunca se ha probado en un brazo Kinova Gen3 físico, por lo que la transferencia sim-a-real no está validada.
- Especializado en una sola tarea ("Screw the nut onto the threaded post"); no generaliza a otras tareas de manipulación.
- El estado de entrada excluye los esfuerzos articulares, lo que puede limitar la robustez en tareas de contacto real donde la retroalimentación de fuerza es informativa.
- No se documenta el número de episodios del dataset ni la composición de escenarios, por lo que se desconoce la cobertura de condiciones (posiciones iniciales, variaciones de la pieza, iluminación si hubiera visión).
- Sin métricas publicadas de tasa de éxito ni de precisión de roscado; no hay evidencia cuantitativa de rendimiento.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso, pero conviene revisar las obligaciones de redistribución del aviso de copyright.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay señales de uso comunitario ni mantenimiento.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto (MMLU, HumanEval, GSM8K) ni usarse para tareas de NLP.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Adyansh/act-gen3-gearbox-nut
- Dataset de entrenamiento: https://huggingface.co/datasets/Adyansh/gen3-gearbox-nut-isaaclab
- Repositorio del stack deft: https://github.com/Adyansh04/deft
- LeRobot (librería): https://github.com/huggingface/lerobot
- Isaac Sim / Isaac Lab: https://developer.nvidia.com/isaac/sim
