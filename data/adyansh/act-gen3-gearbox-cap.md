# Adyansh/act-gen3-gearbox-cap

## Resumen

`Adyansh/act-gen3-gearbox-cap` es una política de robótica basada en ACT (Action Chunking with Transformers) publicada por el usuario Adyansh dentro de la librería LeRobot de Hugging Face. El modelo está entrenado para una tarea concreta de manipulación: ensamblar la tapa de una caja de cambios sobre un eje mediante un giro ("Lock the cap onto the shaft with a twist"), partiendo de la pieza ya sujeta entre los dedos y finalizando cuando el manipulador la suelta.

Se trata de un modelo de robótica sim-a-real únicamente simulado: se entrenó durante 40.000 pasos sobre el conjunto de datos `Adyansh/gen3-gearbox-cap-isaaclab` generado en Isaac Sim, y no se ha probado nunca en un brazo físico. El entorno objetivo es un Kinova Gen3 con pinza Robotiq 2F-85, y la entrada de estado se limita a las siete posiciones articulares y el estado de la pinza (se excluyeron los esfuerzos articulares durante el entrenamiento).

Con 51,6 millones de parámetros y un repositorio de 0,2 GB en formato safetensors, es un modelo pequeño y ligero pensado para ejecutarse en el bucle de control de un robot, no para inferencia de lenguaje. Su relevancia radica en que ejemplifica el flujo actual de entrenamiento de políticas de imitación en simulación con LeRobot e Isaac Lab, reproducible y con licencia permisiva BSD-3-Clause.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación para robótica |
| Parametros totales | 51.601.032 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; ventana de observación definida por la política ACT) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

La arquitectura es ACT (Action Chunking with Transformers), una política de imitación que predice secuencias de acciones (chunks) a partir de observaciones, en lugar de una acción individual por paso. El modelo se carga con `ACTPolicy.from_pretrained("Adyansh/act-gen3-gearbox-cap")` mediante la librería LeRobot. La observación de estado comprende las siete posiciones articulares del brazo Kinova Gen3 más el estado de la pinza Robotiq 2F-85; los esfuerzos articulares se omitieron explícitamente del entrenamiento.

El entrenamiento se realizó durante 40.000 pasos sobre el dataset `Adyansh/gen3-gearbox-cap-isaaclab`, generado en Isaac Sim/Isaac Lab, dentro del stack de manipulación `Adyansh04/deft`. No se documenta en la información disponible el número de episodios, la composición del dataset, el uso de aumentos de datos ni si hubo etapas de refinamiento posteriores (RL, DPO u otras). Tampoco se detalla la configuración del transformer (número de capas, dimensión de embedding, tamaño del chunk de acciones).

## Capacidades

- Control robótico de manipulación: ejecuta una política de imitación para la tarea específica de ensamblar una tapa sobre un eje con un giro.
- Entrada de estado proprioceptivo: siete posiciones articulares del Kinova Gen3 y estado de la pinza Robotiq 2F-85.
- Predicción de chunks de acción (característica de ACT), que reduce el error de acumulación en tareas de contacto.
- Integración con LeRobot: carga directa mediante `ACTPolicy.from_pretrained` y compatible con el ecosistema LeRobot.
- Entrenado y evaluado en simulación (Isaac Sim/Isaac Lab); no hay evidencia de transferencia a hardware real.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general, audio ni capacidades multilingües: es un modelo de robótica, no un modelo de lenguaje.

## Casos de uso

- Ensamblaje simulado de precisión: usar la política como referencia o línea base en Isaac Sim para la tarea de enroscar la tapa sobre el eje, evaluando tasas de éxito antes de entrenar variantes propias.
- Investigación en imitación robótica: reproducir el pipeline completo (dataset en Isaac Lab, entrenamiento ACT con LeRobot, 40.000 pasos) y comparar hiperparámetros o arquitecturas alternativas sobre la misma tarea.
- Generación de datos sintéticos y aumento: emplear la política como generador de trayectorias en simulación para ampliar el dataset `gen3-gearbox-cap-isaaclab` con variaciones de posición inicial.
- Benchmark interno de manipulación de contacto: servir como tarea de referencia para medir la robustez de políticas ACT frente a perturbaciones en la posición inicial de la pieza.
- Desarrollo de stacks de manipulación: integrar la política en el stack `Adyansh04/deft` para validar la interfaz entre percepción, planificación de agarre y ejecución de la política.
- Formación y docencia: ejemplo didáctico y reproducible de entrenamiento de una política de imitación con LeRobot e Isaac Lab, con un modelo pequeño (51,6 M de parámetros) que cabe en cualquier GPU de consumo.
- Pruebas de transferencia sim-a-real: punto de partida para evaluar técnicas de domain randomization o fine-tuning antes de desplegar en un Kinova Gen3 físico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, métricas de error de trayectoria ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 M de parámetros en safetensors (repositorio de 0,2 GB), la inferencia cabe holgadamente en cualquier GPU con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se documentan requisitos específicos. Para entrenamiento en Isaac Sim/Isaac Lab se recomienda una GPU con soporte RTX (por ejemplo, RTX 4090 o superior) y drivers de simulación física.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño del modelo.
- Opciones de despliegue: LeRobot (`ACTPolicy.from_pretrained`) para inferencia; Isaac Sim/Isaac Lab para el entorno simulado de entrenamiento y evaluación. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de robótica).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada. Como referencia cualitativa, el modelo pertenece a la familia de políticas ACT de LeRobot, pero no se han encontrado en la información disponible métricas ni fichas de modelos comparables de la misma tarea (ensamblaje de tapa en Kinova Gen3) para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adyansh/act-gen3-gearbox-cap | 51,6 M | No disponible | No disponible | BSD-3-Clause | Hugging Face (LeRobot) |
| Alternativas ACT de LeRobot | No disponible | No disponible | No disponible | No disponible | No disponible |
| Alternativas de manipulación (diffusion policy, etc.) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado y ejecutado únicamente en simulación (Isaac Sim); no hay validación en un brazo Kinova Gen3 físico, por lo que el rendimiento sim-a-real es desconocido.
- Tarea extremadamente específica: ensamblar la tapa de una caja de cambios con un giro; no generaliza a otras tareas de manipulación sin reentrenamiento.
- La observación de estado omite los esfuerzos articulares, lo que puede limitar la detección de contacto o atascos en hardware real.
- Riesgo de sobreajuste al dominio simulado: variaciones de fricción, iluminación, calibración o dinámica del robot real no están cubiertas.
- Sin métricas publicadas de tasa de éxito ni de robustez; no se puede evaluar su calidad sin reproducir el entrenamiento o la evaluación.
- Licencia BSD-3-Clause: permisiva para uso comercial, con obligación de conservar el aviso de copyright y la cláusula de no aval; no se documentan restricciones adicionales.
- El modelo no tiene capacidades de lenguaje, visión general ni razonamiento; cualquier uso fuera del control robótico de la tarea descrita no está soportado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Adyansh/act-gen3-gearbox-cap
- Dataset de entrenamiento: https://huggingface.co/datasets/Adyansh/gen3-gearbox-cap-isaaclab
- Repositorio del stack de manipulación: https://github.com/Adyansh04/deft
- LeRobot (librería): https://github.com/huggingface/lerobot
- Isaac Sim / Isaac Lab (entorno de simulación): https://developer.nvidia.com/isaac/sim
