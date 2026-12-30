# alexhegit/microduck-sitstand

## Resumen

`alexhegit/microduck-sitstand` es una política de control para el robot caminante Microduck, un cuadrúpedo de pequeño tamaño impulsado por la comunidad de Pollen Robotics. El modelo resuelve una tarea concreta: ejecutar la transición de sentarse y levantarse bajo demanda, interpretando una señal binaria (twist[0]: 1 para sentarse, 0 para levantarse) y emitiendo 14 objetivos de posición articular a 50 Hz.

La política se entrenó con PPO sobre el simulador MuJoCo, utilizando el entorno `microduck_rl_unilab` y una GPU AMD con ROCm. Se distribuye en formato ONNX, con 61 observaciones de entrada y 14 salidas, y cuenta con licencia Apache 2.0. El repositorio es un espejo de la versión mantenida en `alexhegit/microduck-policies` (`sitstand-xl330-unilab-v1`), que es donde se publican las actualizaciones.

Su relevancia actual radica en que forma parte de la Microduck Arena (evento `got-a-talent`) y ofrece un ejemplo reproducible de entrenamiento de políticas de locomoción en hardware no NVIDIA. El tamaño del repositorio es de 0,0 GB y no se han publicado detalle sobre número de parámetros ni longitud de contexto, ya que no es un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal entrenada con PPO (arquitectura exacta no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; política de control por paso temporal) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

Dimensiones de la interfaz de la política según la model card:

| Entrada/Salida | Dimension |
|---|---|
| Observaciones | 61 |
| Objetivos de posición articular | 14 |
| Frecuencia de control | 50 Hz |
| Señal de comando | twist[0] binario (1 = sentarse, 0 = levantarse) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la política (número de capas, tipo de red, función de activación). Se sabe que se entrena mediante PPO (Proximal Policy Optimization) en el simulador MuJoCo, utilizando el entorno `microduck_rl_unilab` del repositorio `rocPAI-Forge/microduck_rl_unilab`. El entrenamiento se realizó en una GPU AMD con stack ROCm, lo que constituye un caso de uso relevante para quienes trabajan en entrenamiento de RL fuera del ecosistema CUDA.

No se proporcionan datos sobre número de pasos de entrenamiento, composición de los datos, ni si hubo recompensas específicas adicionales. Tampoco se documenta si se aplicó alguna técnica de regularización o dominio aleatorio más allá de la propia configuración del entorno.

## Capacidades

- Control de locomoción para el robot Microduck: ejecutar la secuencia de sentarse y levantarse cuando se activa el flag correspondiente.
- Interpretación de una señal binaria de comando a través de uno de los componentes de la observación (twist[0]).
- Generación de 14 objetivos de posición articular de forma continua a 50 Hz.
- Inferencia en formato ONNX, compatible con runtimes estándar (ONNX Runtime y similares).
- Integración con la Microduck Arena de Pollen Robotics.
- Entrenamiento reproducible en GPU AMD con ROCm mediante el entorno `microduck_rl_unilab`.

## Casos de uso

- Demostración en la Microduck Arena: la política está registrada para el evento `got-a-talent`, donde se evalúa en transiciones de sentarse y levantarse; es adecuada porque la interfaz está normalizada en 61 observaciones y 14 objetivos a 50 Hz.
- Robot educativo y de prototipado: sirve como referencia funcional para construir políticas de transición postural en cuadrúpedos pequeños, con ONNX listo para integrar en un bucle de control a 50 Hz.
- Investigación en RL con hardware AMD: el script de entrenamiento sobre ROCm del repositorio `microduck_rl_unilab` permite replicar el pipeline PPO+MuJoCo en GPUs no NVIDIA.
- Benchmark de control de postura: la tarea de sentarse y levantarse es una prueba controlada de estabilidad postural; la señal binaria de twist[0] simplifica la preselección de la transición.
- Base para desarrollo de tareas más complejas: la política se puede emparejar con otros comandos dentro de la misma observación de 61 dimensiones para tareas compuestas en el robot.
- Validación de despliegue ONNX en robótica embebida: al distribuirse como ONNX, permite probar la latencia de inferencia y la compatibilidad con runtimes en el propio robot o en un servicio externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No se dispone de estimaciones de VRAM ni de tamaño del modelo en memoria; el repositorio indica un tamaño de 0,0 GB, lo que sugiere un artefacto ONNX de tamaño pequeño y compatibilidad con CPU, aunque no está confirmado.
- El entrenamiento se realizó en una GPU AMD con ROCm según la model card; la GPU concreta no se especifica.
- La inferencia a 50 Hz con 61 observaciones de entrada y 14 salidas es de baja demanda computacional, pero no hay latencias ni throughput medidos en la información disponible.
- Opciones de despliegue: ONNX Runtime para carga directa de `policy.onnx`; la integración con el bucle del robot se ejecuta a 50 Hz.
- No se especifican runtimes alternativos ni configuraciones de cuantización más allá del formato ONNX publicado.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/Salida | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alexhegit/microduck-sitstand` | Política de control (PPO + ONNX) | 61 observaciones / 14 objetivos | 50 Hz | Apache 2.0 | Hugging Face (espejo; versión mantenida en `microduck-policies`) |
| `sitstand-xl330-unilab-v1` | Política de control (misma política) | 61 observaciones / 14 objetivos | 50 Hz | Apache 2.0 | `alexhegit/microduck-policies` |
| Otras políticas de la Microduck Arena | Políticas de control para Microduck | no disponible en la información | no disponible | no disponible en la información | Hugging Face Spaces |

No se dispone de datos de benchmarks comparativos entre políticas del mismo evento.

## Limitaciones y advertencias

- El repositorio es un espejo: la versión mantenida es `sitstand-xl330-unilab-v1` en `alexhegit/microduck-policies`; las actualizaciones se publican allí y este repositorio permanece solo para entradas existentes de la Arena.
- La política está especializada exclusivamente en la transición sentarse/levantarse con la convención twist[0] (1 sentarse, 0 levantarse); no cubre otras tareas de locomoción.
- No se documentan sesgos del modelo, pero tampoco datos de robustez frente a perturbaciones externas, terreno irregular o variaciones entre ejemplares del robot.
- La generalización a hardware real (sim-to-real) no está cuantificada en la model card; el entrenamiento se realiza en MuJoCo y no se reportan métricas de transferencia.
- No se publican parámetros totales, arquitectura detallada, número de pasos de entrenamiento ni métricas de rendimiento; estas ausencias limitan la evaluación rigurosa del modelo.
- No hay número de descargas ni likes significativos (0 en el momento de la consulta), lo que no implica menor calidad, pero denota un artefacto de reciente creación (27 de noviembre de 2026) y uso limitado.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de las condiciones de la licencia; no se incluyen cláusulas adicionales específicas en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alexhegit/microduck-sitstand
- Repositorio mantenido (políticas): https://huggingface.co/alexhegit/microduck-policies
- Archivo ONNX de la versión mantenida: https://huggingface.co/alexhegit/microduck-policies/resolve/main/policies/sitstand-xl330-unilab-v1/sitstand-xl330-unilab-v1.onnx
- Entorno de entrenamiento (PPO + MuJoCo): https://github.com/rocPAI-Forge/microduck_rl_unilab
- Microduck Arena (evento `got-a-talent`): https://huggingface.co/spaces/pollen-robotics/microduck-arena
