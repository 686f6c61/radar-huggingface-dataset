# cagataydev/microduck-arena-sock-splitter

## Resumen

MicroDuck Arena Sock Splitter es una política de control entrenada por el usuario cagataydev para el reto "6 m Sock Heist" de MicroDuck Arena, una competición de simulación de robótica impulsada por Pollen Robotics. El modelo resuelve una tarea de locomoción con paradas por sorpresa: un pato robótico debe correr 6 m, detenerse cuando el comando de velocidad baja a cero porque un gigante se gira, esperar la señal de vía libre y reanudar la marcha sin perder el equilibrio.

Técnicamente se trata de un modelo de política (policy) exportado a ONNX, con 61 valores de entrada y 14 objetivos articulares de salida a 50 Hz, entrenado mediante PPO con mjlab sobre 4.096 mundos paralelos. El checkpoint exportado es el 300 y logra un tiempo oficial de 16,932 s con 5/5 finalizaciones en la Arena.

Su relevancia es acotada pero clara: es un ejemplo reproducible de entrenamiento masivo en simulación con librerías open source (mjlab, MicroDuck), útil para investigadores en aprendizaje por refuerzo aplicado a control robótico y para participantes en la competición. No es un modelo de lenguaje ni de visión, y no está validado para robots físicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de control entrenada con PPO (mjlab); arquitectura interna de la red no especificada en la model card |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control; entrada de 61 valores, salida de 14 objetivos articulares a 50 Hz) |
| Tipos de cuantizacion | No disponible; el artefacto se distribuye en ONNX |
| Idiomas soportados | No aplica (modelo de robótica, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (policy.onnx) |

## Arquitectura y entrenamiento

La model card describe una política de control aprendida por refuerzo con PPO (Proximal Policy Optimization) usando mjlab sobre Hugging Face Jobs, ejecutando 4.096 mundos paralelos en la tarea Mjlab-SockHeist6m-MicroDuck de Pollen Robotics, con semilla 1. El export corresponde al checkpoint 300. La arquitectura interna de la red (capas, tamaño de embeddings, etc.) no se detalla; la interfaz es la que define el entorno: entrada de 61 valores y salida de 14 objetivos articulares a 50 Hz.

Cada checkpoint se evaluó con el evaluador de la Arena en Linux, y diez arranques adicionales sirvieron para seleccionar el comando de velocidad hacia delante (1,20 m/s), que es una entrada de control independiente de la velocidad real. No se menciona uso de RLHF, DPO ni fine-tuning instrumentado; el entrenamiento es puramente de RL en simulación.

## Capacidades

- Control de locomoción a 50 Hz con salida de 14 objetivos articulares.
- Tarea específica: carrera de 6 m con paradas sorpresa cuando el comando de velocidad se anula, espera de la señal de vía libre y reanudación sin perder el equilibrio.
- Consumo de una observación de 61 valores del entorno de simulación.
- Evaluación oficial mediante la Arena (puntuación con cinco arranques estándar).
- Integración con el CLI de la Arena para puntuar el modelo y para búsqueda de velocidades de comando en carreras.
- No dispone de capacidades de generación de texto, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación en aprendizaje por refuerzo continuo para control robótico: sirve como política de referencia en mjlab para comparar métodos de entrenamiento (PPO, SAC, etc.) sobre una tarea con paradas y arranques.
- Participación en MicroDuck Arena: el modelo se puede puntuar directamente con `uv run arena score policy.onnx --event sock-heist-6m` y comparar con otras políticas publicadas.
- Educación y demostraciones en simulación: el replay y el vídeo de la model card permiten visualizar un caso de control con fases de espera y reinicio, útil para explicar cómo un agente aprendido gestiona cambios de comando.
- Evaluación y reproducción de pipelines de entrenamiento masivo: como referencia de una sesión con 4.096 mundos paralelos en Hugging Face Jobs y selección de checkpoint por rendimiento en Arena.
- Generación de datos de imitación: las trayectorias de la política pueden usarse como fuente para entrenar políticas más pequeñas (destilación) o para inicializar RL en tareas sabidas.
- Pruebas de entorno y herramientas: validar la compatibilidad entre versiones del evaluador, el entorno Mjlab-SockHeist6m y el runner v5 sobre Python 3.12.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Tiempo oficial en Arena (5 arranques estándar) | 16,932 s |
| Ratio de finalización oficial | 5/5 |
| Validación independiente (10 arranques adicionales) | 10/10 finalizaciones, media 16,927 s |
| Velocidad de comando seleccionada | 1,20 m/s (entrada de control) |

El resto de métricas de benchmark comparativas no están disponibles en la información de la model card.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto es un archivo ONNX de política de control y el repositorio pesa 0,0 GB, por lo que el modelo cabe en cualquier máquina capaz de ejecutar el entorno de simulación y el runtime de ONNX.
- GPU recomendadas: no especificadas. El cuello de botella está en la simulación y en la evaluación de la Arena, no en la inferencia de la política.
- Compatibilidad con GPU consumer: el modelo en sí debería ejecutarse en CPU o en cualquier GPU consumer para inferencia; la simulación Mjlab-SockHeist6m con 4.096 mundos paralelos requiere recursos superiores y no se recomienda para portátiles.
- Opciones de despliegue: ejecución mediante el CLI de la Arena (`uv run arena score policy.onnx --event sock-heist-6m`); el export ONNX permite su integración en cualquier runtime ONNX.
- Latencia y throughput: no disponibles. La salida a 50 Hz implica una restricción temporal de 20 ms por paso, pero la model card no publica mediciones de latencia.

## Comparativa con modelos similares

No se ha aportado información sobre otras políticas publicadas para MicroDuck Arena en la búsqueda disponible.

| Modelo | Parametros | Contexto | Rendimiento en Arena | Licencia |
|---|---|---|---|---|
| microduck-arena-sock-splitter | no disponible | no aplica | 16,932 s · 5/5 | no disponible |
| Otras políticas de la Arena | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está pensado solo para simulación: la model card indica explícitamente que no ha sido validado en robots físicos y que debe mantenerse en simulación.
- Licencia no disponible: no se puede asumir uso comercial libre; consultar al autor antes de reutilizarlo.
- Tarea muy específica (carrera de 6 m con parada sorpresa); no generaliza a otras tareas de locomoción ni de control sin reentrenamiento.
- La selección de checkpoint y de comando de velocidad se hizo con datos de evaluación adicionales (diez arranques), por lo que podría existir cierto sobreajuste a los criterios de selección.
- Según la model card, para carreras el CLI busca velocidades de comando y puede seleccionar un ajuste distinto al de 1,20 m/s, así que el número oficial de 16,932 s depende del flujo de evaluación de Arena.
- No se indica el número de parámetros ni la arquitectura de la red, lo que complica estimar costes de despliegue fuera del entorno de simulación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-sock-splitter
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-sock-splitter/tree/a3b2cd173f221ac33e246050ba6c216323615d55
- Arena de MicroDuck (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Vídeo de la Arena (arranque 5): https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MAB7AV3A93PRZGKD6TA5
- Replay: https://huggingface.co/cagataydev/microduck-arena-sock-splitter/resolve/main/replay.mp4
- Política ONNX: https://huggingface.co/cagataydev/microduck-arena-sock-splitter/resolve/main/policy.onnx
- Manifiesto: https://huggingface.co/cagataydev/microduck-arena-sock-splitter/resolve/main/manifest.json
- Datos de evaluación: https://huggingface.co/cagataydev/microduck-arena-sock-splitter/resolve/main/evaluation.json
- Checksums: https://huggingface.co/cagataydev/microduck-arena-sock-splitter/resolve/main/SHA256SUMS
- Resultados oficiales (official.json): ./official.json
- Retos MicroDuck (GitHub): https://github.com/pollen-robotics/microduck-challenges/tree/5cee942d8b434aafd395070facb659034aac3b5e
