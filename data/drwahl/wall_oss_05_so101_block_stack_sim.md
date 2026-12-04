# drwahl/wall_oss_05_so101_block_stack_sim

## Resumen

wall_oss_05_so101_block_stack_sim es un adaptador LoRA de robótica publicado por el usuario drwahl sobre el modelo base lerobot/wall-oss-0.5, un modelo de visión-lenguaje-acción (VLA) de X Square Robot. El adaptador especializa el modelo base para una tarea concreta de manipulación: apilar un bloque de 30 mm sobre otro con el brazo robótico de bajo coste SO-101, en entorno de simulación. Se trata, por tanto, de un artefacto de investigación y demostración, no de un modelo de propósito general.

El entrenamiento se realizó con el pipeline vla-test del propio autor sobre el dataset drwahl/so101_block_stack_sim, aplicando LoRA (r=32, alpha=64) únicamente sobre el flujo de lenguaje del componente Qwen2.5-VL del modelo base, mientras que el flujo de acción, sus normas y las proyecciones de acción se mantienen densos y la torre de visión queda congelada. Son 20 000 pasos con batch efectivo de 4 (dos micro-batches de 2 por actualización), reutilizando la normalización, el optimizador y la longitud de chunk del checkpoint base, con un decaimiento coseno acortado de 200k a 20k pasos.

Su relevancia es acotada pero clara para quien trabaja en VLA de código abierto: muestra cómo adaptar con recursos modestos un modelo VLA preentrenado a una tarea de manipulación específica y publica una evaluación reproducible sobre 150 layouts retenidos. El repo ocupa 1,0 GB y contiene el adaptador y los procesadores (normalización y renombrado de cámaras) en formato safetensors, que LeRobot carga sobre los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en Qwen2.5-VL (flujo de lenguaje) con flujo de acción y proyecciones de acción; adaptador LoRA sobre el modelo base lerobot/wall-oss-0.5 |
| Parametros totales | no disponible (el adaptador LoRA es un subconjunto; el modelo base no declara recuento en la informacion disponible) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (el autor indica que ni lerobot/wall-oss-0.5 ni x-square-robot/wall-oss-0.5 declaran licencia; el adaptador hereda los terminos que X Square Robot aplique a Wall-OSS-0.5) |
| Formato de pesos | safetensors (adaptador LoRA r=32, alpha=64, mas procesadores en el directorio adapter/) |

## Arquitectura y entrenamiento

El modelo base Wall-OSS-0.5 es un VLA que combina un backbone de visión-lenguaje Qwen2.5-VL con un flujo de acción que produce chunks de acción motora. El adaptador congela la visión y aplica LoRA exclusivamente sobre el flujo de lenguaje, dejando densos el flujo de acción, sus estadísticas de normalización y las proyecciones de acción. Esta elección concentra el ajuste fino en la comprensión semántica de la escena y la instrucción, preservando la política motora preentrenada.

El entrenamiento usó el dataset drwahl/so101_block_stack_sim y el protocolo del adaptador hermano drwahl/pi05_so101_block_stack_sim: 20 000 pasos, batch efectivo 4 mediante acumulación de dos micro-batches de 2, normalización y optimizador del checkpoint base, y decaimiento coseno reducido de 200k a 20k pasos. La longitud de chunk se mantiene en 32 pasos, de los cuales la evaluación ejecuta 20 antes de replanificar. No se documentan en la información disponible detalles sobre volumen de tokens, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Manipulación robótica: apilado de un bloque de 30 mm sobre otro con el brazo SO-101 en simulación.
- Control visomotor a partir de observaciones de cámara y comandos de tarea, heredado del backbone Qwen2.5-VL del modelo base.
- Generación de chunks de acción de 32 pasos con replanificación cada 20 pasos en la configuración de evaluación.
- Carga directa en LeRobot sobre los pesos base, con normalización y renombrado de cámaras incluidos en los procesadores del adaptador.
- Capacidades de lenguaje, razonamiento o tool calling del modelo base: no evaluadas ni documentadas para este adaptador en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en VLA de bajo coste: reproducir el pipeline completo (dataset, entrenamiento LoRA, evaluación) con el brazo SO-101 para estudiar cómo se transfiere un VLA preentrenado a una tarea de manipulación concreta.
- Benchmark de apilado en simulación: usar los 150 layouts retenidos y las puertas de evaluación del autor como referencia comparable frente a otros adaptadores entrenados con el mismo protocolo, como pi05_so101_block_stack_sim.
- Estudio de eficiencia de adaptación: analizar el efecto de aplicar LoRA solo al flujo de lenguaje con visión congelada frente a otras estrategias de ajuste fino sobre el mismo modelo base.
- Base para transferencia a hardware real: partir de este adaptador simulado para experimentar con ajuste adicional o domain randomization antes de desplegar en un SO-101 físico.
- Docencia y demostración: ilustrar en un curso o taller el ciclo completo de un modelo VLA, desde el dataset hasta la política evaluada con métricas de apilado y levantamiento.
- Comparación de protocolos de evaluación: replicar la configuración de horizonte 20 y sin suavizado para medir la sensibilidad de la política a la frecuencia de replanificación.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Apilado correcto (sobre 150 layouts retenidos) | 58,0 de 150 (media de tres semillas adicionales) |
| Levantamiento correcto (sobre 150 layouts retenidos) | 83,0 de 150 (media de tres semillas adicionales) |
| Configuracion de evaluacion | Horizonte 20 pasos de chunk de 32, sin suavizado, mejor semilla para apilado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un adaptador de robótica evaluado con métricas específicas de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo pesa 1,0 GB, pero el adaptador se carga sobre los pesos completos del modelo base, cuyo tamaño no se detalla.
- GPU recomendadas: no disponible; al tratarse de un VLA con backbone Qwen2.5-VL, se requiere una GPU con memoria suficiente para el modelo base completo, pero no se especifica.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: LeRobot, cargando el directorio adapter/ sobre los pesos base; el comando de evaluación del autor usa uv run python sim/scripts/eval.py.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| drwahl/wall_oss_05_so101_block_stack_sim | Adaptador LoRA sobre VLA | Apilado de bloques con SO-101 (sim) | no disponible | no disponible | other (heredada del base) | Hugging Face |
| drwahl/pi05_so101_block_stack_sim | Adaptador sobre otro VLA | Apilado de bloques con SO-101 (sim) | no disponible | no disponible | no disponible | Hugging Face |
| lerobot/wall-oss-0.5 | VLA base | Manipulación general | no disponible | no disponible | no declarada | Hugging Face |

La comparación cuantitativa con pi05_so101_block_stack_sim no está disponible en la información proporcionada, aunque comparte protocolo de entrenamiento y dataset, lo que lo convierte en la referencia natural.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente en simulación; el rendimiento en un SO-101 físico no está documentado y puede degradarse por la brecha sim-a-real.
- Tarea muy estrecha: apilar un único bloque de 30 mm sobre otro; no generaliza a otras tareas de manipulación.
- Rendimiento moderado: apila correctamente en 58 de 150 layouts, por lo que falla en más de la mitad de los escenarios retenidos.
- Licencia incierta: ni el modelo base ni el checkpoint original declaran licencia, y el adaptador hereda términos no especificados de X Square Robot; el uso comercial requiere verificación legal previa.
- Riesgo de alucinación y sesgos del backbone de lenguaje: no evaluados para este adaptador.
- Idiomas soportados y limitaciones de contexto: no documentados.
- Artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento ni soporte conocidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drwahl/wall_oss_05_so101_block_stack_sim
- Modelo base: https://huggingface.co/lerobot/wall-oss-0.5
- Checkpoint original del que se convierte el base: https://huggingface.co/x-square-robot/wall-oss-0.5
- Dataset de entrenamiento: https://huggingface.co/datasets/drwahl/so101_block_stack_sim
- Adaptador con el mismo protocolo: https://huggingface.co/drwahl/pi05_so101_block_stack_sim
- Repositorio de entrenamiento y evaluación: https://github.com/danwahl/vla-test
- Brazo SO-101: https://github.com/TheRobotStudio/SO-ARM100
