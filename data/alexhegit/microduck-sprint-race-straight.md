# alexhegit/microduck-sprint-race-straight

## Resumen

`microduck-sprint-race-straight` es una política de control para el robot caminante Microduck, publicada por el usuario alexhegit en Hugging Face. El modelo resuelve la tarea de carrera en línea recta (`race_straight`) dentro de la competición Microduck Arena, evento `sprint-2m`: el controlador recibe 61 observaciones del estado del robot y emite 14 objetivos de posición articular a 50 Hz.

Se trata de un modelo de refuerzo (no de un modelo de lenguaje): una política entrenada con PPO sobre MuJoCo mediante el framework `microduck_rl_unilab`, en una GPU AMD ROCm. El checkpoint corresponde a `model_14500`, reanudado en un rango de velocidad de 1,8 a 2,4 m/s con una retención de carril reforzada, y reporta un tiempo de 1,403 s con 5/5 de éxito en la tarea de sprint.

Su relevancia es acotada pero clara: es un ejemplo reproducible de entrenamiento RL para robótica de bajo coste, exportado a ONNX y con licencia Apache 2.0, lo que permite desplegarlo en el robot o en simuladores sin restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control entrenada con PPO (red neuronal no especificada; salida de 14 objetivos de posición articular) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (entrada fija de 61 observaciones por paso, a 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La política mapea un vector de 61 observaciones (estado del robot y de la tarea) a 14 objetivos de posición articular, con una frecuencia de control de 50 Hz. El entrenamiento se realizó con PPO (Proximal Policy Optimization) sobre el simulador MuJoCo, usando el repositorio `microduck_rl_unilab` y una GPU AMD con ROCm.

El checkpoint publicado es `model_14500`, obtenido al reanudar el entrenamiento de `race_straight` en el rango de velocidad de 1,8 a 2,4 m/s con una retención de carril más estricta. Según la model card, el modelo fue remapeado desde el entorno Arena 0.20-1.20 y alcanza 1,403 s con 5/5 de éxito. No se detallan el número total de pasos de entrenamiento, la composición de los datos ni la arquitectura interna de la red (capas, activaciones, tamaño de las capas ocultas).

## Capacidades

- Control locomotor de carrera en línea recta para el robot Microduck en el evento `sprint-2m` de Microduck Arena.
- Seguimiento de carril con retención reforzada, entrenado específicamente para reducir la deriva lateral.
- Operación en un rango de velocidad objetivo de 1,8 a 2,4 m/s.
- Inferencia a 50 Hz con 61 entradas y 14 salidas, compatible con exportación ONNX.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades multilingües.

## Casos de uso

- Competición en Microduck Arena: la política se carga directamente en el evento `sprint-2m` para completar la carrera de 2 m en línea recta con el menor tiempo posible; su entrenamiento específico en retención de carril la hace adecuada para pistas estrechas.
- Despliegue embebido en el robot físico: al estar exportada a ONNX y operar a 50 Hz con vectores pequeños (61 entradas, 14 salidas), puede ejecutarse en la electrónica de a bordo del Microduck sin GPU dedicada.
- Línea base de comparación en investigación RL: sirve como referencia reproducible (PPO + MuJoCo + ROCm) para medir el efecto de cambios en recompensa, rango de velocidad o retención de carril sobre el tiempo de carrera.
- Validación de pipelines de simulación a realidad: permite probar el flujo completo de entrenamiento en MuJoCo, exportación ONNX y transferencia al robot antes de escalar a tareas más complejas.
- Benchmark de entrenamiento en AMD ROCm: el modelo documenta un caso real de PPO sobre MuJoCo ejecutado en GPU AMD, útil para evaluar el soporte ROCm en cargas de robótica.
- Docencia y prototipado en robótica de bajo coste: su licencia Apache 2.0 y su tamaño reducido lo hacen apto para prácticas de control con aprendizaje por refuerzo sin restricciones de uso comercial.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo en `sprint-2m` (race_straight) | 1,403 s |
| Tasa de exito | 5/5 |
| Rango de velocidad entrenado | 1,8-2,4 m/s |
| Frecuencia de control | 50 Hz |

No se han publicado resultados de benchmarks adicionales (comparativas con otras políticas, curvas de recompensa o métricas de simulación a realidad) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del vector de entrada y salida (61 y 14 valores) y el formato ONNX, es previsible que la política sea muy pequena, pero no se especifica el numero de parametros.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una GPU AMD con ROCm, sin modelo concreto indicado.
- Cabe en GPU consumer: previsiblemente si, dado el reducido tamano de entrada y salida, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: runtime ONNX (ONNX Runtime, ejecucion en CPU o GPU) y carga directa en el entorno de Microduck Arena; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible; el control opera a 50 Hz (20 ms por paso), lo que fija el presupuesto temporal de inferencia.

## Comparativa con modelos similares

No se dispone de informacion sobre otras politicas publicadas para el evento `sprint-2m` de Microduck Arena ni sobre sus metricas, por lo que no es posible establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sprint-race-straight | no disponible | no aplica (61 observaciones) | 1,403 s, 5/5 en `sprint-2m` | Apache 2.0 | Hugging Face (ONNX) |
| Otras politicas de Microduck Arena | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en la tarea `race_straight`; no se ha validado en otras tareas, terrenos o eventos de la arena.
- El rendimiento reportado (1,403 s, 5/5) proviene del entorno de simulacion; no hay datos de transferencia al robot fisico ni de robustez ante perturbaciones.
- La retencion de carril y el rango de velocidad (1,8-2,4 m/s) estan ajustados al entorno Arena 0.20-1.20; fuera de ese rango o con cambios en la pista el comportamiento puede degradarse.
- No se especifican la arquitectura interna de la red ni el numero de parametros, lo que dificulta estimar requisitos de computo y latencia.
- El modelo no procesa lenguaje ni datos multimodales; no debe emplearse fuera de su dominio de control.
- La licencia Apache 2.0 permite uso comercial y modificaciones, pero no se ofrece ninguna garantia sobre el comportamiento del controlador en un robot real.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexhegit/microduck-sprint-race-straight
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Repositorio de entrenamiento: https://github.com/rocPAI-Forge/microduck_rl_unilab
