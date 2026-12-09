# GinDuck/microduck-sock-heist-6m-continue-2-i

## Resumen

microduck-sock-heist-6m-continue-2-i es un checkpoint de política de refuerzo (reinforcement learning) entrenado para el robot cuadrúpedo microduck de Pollen Robotics. No es un modelo de lenguaje: es una política de control motor que mapea observaciones de 61 dimensiones a 14 acciones a 50 Hz, empaquetada en formato ONNX y distribuida mediante el manifiesto de políticas del daemon `robotctl`. El autor, GinDuck, lo publica como parte de una serie de runs de la tarea "Sock Heist" dentro del repositorio de retos `microduck-challenges`.

El modelo resuelve una tarea concreta de manipulación y navegación: un agente cuadrúpedo debe esquivar guardias y recoger un calcetín sin ser detectado, completando el episodio en aproximadamente 10 segundos. Es un checkpoint intermedio (iteración 400) del segundo run de la rama `sock-continue-2`, con semilla 1 y 4096 entornos paralelos durante el entrenamiento.

Su relevancia es acotada pero clara para quien trabaja con robótica de bajo coste y aprendizaje por refuerzo: demuestra un flujo completo de entrenamiento con mjlab, exportación a ONNX con normalizador de observaciones embebido y despliegue directo en hardware mediante una única orden de CLI. El repositorio ocupa 0,0 GB, lo que confirma que se trata de una política compacta (red neuronal pequeña) y no de un modelo generativo de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning (red neuronal para control motor); arquitectura interna no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible; pesos exportados a ONNX (el normalizador de observaciones va embebido en `policy.onnx`) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` con esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La política se entrena con mjlab (base `mjlab-microduck 0.1.0` en el commit `1efd853be`) sobre la tarea `Mjlab-SockHeist6m-MicroDuck`, definida en el repositorio `pollen-robotics/microduck-challenges`, rama `sock-continue-2`, commit `10ba3a426`. El entrenamiento usa 4096 entornos paralelos, un máximo de 1000 iteraciones, semilla 1 y logging a TensorBoard; este checkpoint corresponde a la iteración 400 y arrancó el 2026-11-01T07:12:53Z. La model card no detalla la topología de la red (capas, activaciones, tamaño de las capas ocultas), por lo que ese dato queda como no disponible.

Un detalle técnico relevante es que el normalizador de observaciones está integrado dentro de `policy.onnx`, de modo que el consumidor debe alimentar observaciones crudas sin preprocesar. La política es "perpetua": se ejecuta de forma continua hasta que se le indique lo contrario, comportándose como una marcha cargada en una ranura de política del daemon. El autor advierte que el entrenamiento no es bit-reproducible entre máquinas: repetir el comando con el mismo código, `uv.lock` y semilla produce una política comparable, no los mismos pesos.

## Capacidades

- Control motor de un robot cuadrúpedo microduck con observación de 61 dimensiones y 14 acciones a 50 Hz.
- Ejecución de una política perpetua (marcha continua) hasta recibir una orden de parada.
- Navegación evasiva: esquiva guardias en el escenario de la tarea Sock Heist.
- Recogida de objeto (calcetín) sin ser detectado, con episodios de aproximadamente 10 segundos.
- Despliegue directo en hardware mediante `robotctl policy load <slot> <repo>`.
- Consumo de observaciones crudas gracias al normalizador embebido en el ONNX.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente lingüístico ni multilingüismo.

## Casos de uso

- Despliegue en robot microduck real: cargar la política en una ranura con `robotctl policy load` y dejar que el robot ejecute la marcha de forma continua para demostraciones de recogida de objetos.
- Investigación en aprendizaje por refuerzo: usar el checkpoint como referencia de un run intermedio (iteración 400 de 1000) para estudiar la evolución de la política y comparar curvas de recompensa en TensorBoard.
- Reproducción de experimentos: clonar `microduck-challenges`, hacer checkout del commit `10ba3a426`, sincronizar con `uv` y relanzar el entrenamiento para obtener una política comparable y analizar la varianza entre máquinas.
- Benchmarking de simulación a realidad: evaluar la transferencia de una política entrenada con 4096 entornos paralelos en mjlab al hardware físico del microduck.
- Educación y divulgación en robótica: el escenario "Sock Heist" y la visualización de runs en 3D mediante QuackPack facilitan demostraciones didácticas de RL aplicado a locomoción y evasión.
- Integración en pipelines de evaluación de políticas: consumir `policy.onnx` desde un runtime ONNX propio para validar latencia y comportamiento fuera del daemon `robotctl`.
- Pruebas de compatibilidad del manifiesto: servir como ejemplo práctico del esquema 2 del manifiesto de políticas documentado en `docs/policy-manifest.md`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la política completa la tarea en aproximadamente 10 segundos; no hay métricas de recompensa, tasa de éxito ni comparaciones numéricas con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB, lo que sugiere una red muy pequeña que cabe holgadamente en cualquier GPU, e incluso en CPU.
- GPU recomendadas: no especificadas. El entrenamiento se realizó con 4096 entornos paralelos, lo que requiere una GPU de datacenter (A100/H100 o similar), pero la inferencia de la política exportada es ligera.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna e incluso en CPU, dado el tamaño del artefacto; no hay cifras oficiales.
- Opciones de despliegue: daemon `robotctl` del stack microduck (carga de políticas por ranura) y runtime ONNX estándar para `policy.onnx`.
- Latencia y throughput estimados: la política opera a 50 Hz (20 ms por paso) por diseño; no se publican cifras de latencia adicionales.

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acción | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sock-heist-6m-continue-2-i | Política RL para microduck | 61-D / 14 acciones | 50 Hz | no disponible | Hugging Face (28 descargas) |
| Otros checkpoints de la rama `sock-continue-2` | Políticas RL para microduck | 61-D / 14 acciones | 50 Hz | no disponible | Repositorio `microduck-challenges` |
| Políticas de locomoción de referencia de microduck | Políticas RL para microduck | no disponible | 50 Hz | no disponible | Repositorio `microduck-challenges` |

No se dispone de datos de rendimiento comparativo entre estos checkpoints en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no razona y no tiene capacidades generativas; cualquier uso fuera del control del microduck carece de sentido.
- La licencia no está declarada, lo que impide asumir permisos de uso comercial; hay que contactar con el autor antes de cualquier explotación.
- El entrenamiento no es bit-reproducible: los pesos exactos no pueden regenerarse, solo políticas comparables.
- El checkpoint corresponde a la iteración 400 de 1000; puede estar por debajo del rendimiento final del run.
- El comportamiento está especializado en una única tarea (Sock Heist) y en un único robot (microduck); no hay evidencia de generalización a otros escenarios u hardware.
- El autor no documenta sesgos, tasas de fallo ni robustez ante variaciones del entorno físico.
- Depende del esquema 2 del manifiesto de políticas y del daemon `robotctl`; cambios de versión en el stack pueden romper la carga.
- El número de descargas (28) y la ausencia de likes indican validación comunitaria mínima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-continue-2-i
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Visor de runs QuackPack (iMundo): https://www.imundo.ch/quackpack/
