# GinDuck/microduck-roller-sprint-2m-roller-2-t

## Resumen

Microduck-roller-sprint-2m-roller-2-t es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de código abierto microduck de Pollen Robotics. No es un modelo de lenguaje: es un checkpoint de control motor que produce acciones de 14 dimensiones a partir de observaciones de 61 dimensiones a 50 Hz, pensado para ejecutarse sobre ruedas (rollers) en el robot físico. El autor, GinDuck, lo publica como parte de su segunda tanda de entrenamientos ("second roller run") sobre una receta compartida por TheSauceman.

El checkpoint corresponde a la iteración 4500 de un entrenamiento con 2048 entornos paralelos, semilla 1, sobre la tarea `Mjlab-RollerSprint2m-MicroDuck` del repositorio `microduck-challenges` (rama `race-2`, commit `b44f7ffc9`). Según el autor, la política abandona el patrón de patinaje y prioriza la velocidad, completando el recorrido en aproximadamente 1,5-1,6 segundos en sus pruebas.

Su relevancia es acotada pero concreta: se trata de una política perpetua (se ejecuta de forma continua hasta que se le indique lo contrario) lista para cargarse en una ranura de política del demonio `robotctl` del microduck, con el normalizador de observaciones ya integrado en el fichero ONNX. El repositorio tiene un tamaño de 0,0 GB, lo que sugiere un artefacto muy ligero, coherente con una política de control de pequeña dimensión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control entrenada por reinforcement learning (arquitectura de red no especificada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible; se distribuye como ONNX |
| Idiomas soportados | no aplica (modelo de control robótico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` (esquema 2 del manifiesto de políticas microduck) |
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Entorno de entrenamiento | mjlab-microduck 0.1.0 (commit 1efd853be) |
| Checkpoint | 4500 |
| Semilla | 1 |
| Entornos paralelos | 2048 |

## Arquitectura y entrenamiento

La model card no detalla la topología de la red neuronal de la política; únicamente indica que se entrena mediante aprendizaje por refuerzo en el entorno de simulación mjlab-microduck, sobre la tarea `Mjlab-RollerSprint2m-MicroDuck`. La política opera a 50 Hz con observaciones crudas de 61 dimensiones y emite 14 acciones, y el normalizador de observaciones está embebido en `policy.onnx`, de modo que el consumidor debe alimentar observaciones sin preprocesar.

El entrenamiento se realizó con 2048 entornos en paralelo, un máximo de 6000 iteraciones y semilla 1, registrando en TensorBoard bajo el nombre de ejecución `roller-2`. El autor advierte explícitamente de que el entrenamiento no es reproducible bit a bit entre máquinas: repetir el comando con el mismo código, `uv.lock`, comando y semilla produce una política comparable, pero no idéntica. La receta de entrenamiento proviene de TheSauceman y el autor la reutiliza para esta segunda tanda centrada en velocidad en lugar de patinaje.

## Capacidades

- Locomoción sobre ruedas (rollers) del robot microduck a 50 Hz, con política perpetua que se ejecuta hasta recibir una orden de parada o sustitución.
- Desplazamiento orientado a velocidad: el autor reporta tiempos de recorrido de aproximadamente 1,5-1,6 segundos en sus pruebas.
- Control de cuerpo completo con 14 acciones de salida a partir de 61 observaciones.
- Integración directa con el demonio `robotctl` mediante carga en una ranura de política.
- Normalización de observaciones integrada en el ONNX, lo que simplifica el despliegue en el robot.
- No soporta tool calling, function calling, razonamiento multi-paso, generación de texto ni capacidades multilingües: es exclusivamente una política de control motor.

## Casos de uso

- Carreras de velocidad en la Microduck Arena: la política está entrenada específicamente para la tarea de sprint sobre rollers y puede emplearse como participante en las competiciones de la arena, comparando su tiempo de recorrido con otras políticas.
- Benchmark de recetas de entrenamiento: al compartir receta con otros checkpoints de la misma tanda, sirve para evaluar el efecto de cambios en la recompensa (velocidad frente a patinaje) manteniendo el resto de condiciones.
- Demostración de locomoción sobre ruedas: útil para exhibir el comportamiento del microduck en rollers en demostraciones o vídeos, cargándola en una ranura con `robotctl policy load`.
- Base para ajuste fino: al ser un checkpoint intermedio de una tanda más amplia, puede servir como punto de partida para experimentos posteriores de RL sobre la misma tarea.
- Validación de la infraestructura de políticas microduck: el manifest sigue el esquema 2, por lo que resulta útil para probar el pipeline de carga de políticas del demonio y el formato ONNX con normalizador embebido.
- Reproducción de experimentos: el comando de entrenamiento documentado permite regenerar una política comparable para estudiar la variabilidad entre ejecuciones de RL con GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la afirmación del autor de que completa el recorrido en aproximadamente 1,5-1,6 segundos en sus propias pruebas, sin comparación formal con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB, lo que indica un artefacto muy pequeño que probablemente se ejecuta en CPU o en el propio robot.
- GPU recomendadas para entrenamiento: no especificadas; el entrenamiento usó 2048 entornos paralelos, lo que habitualmente requiere una GPU de datacenter (A100, H100 o similar), pero la model card no lo confirma.
- ¿Cabe en GPU de consumo? Para inferencia es muy probable que sí, dado el tamaño del artefacto, aunque no hay datos oficiales.
- Opciones de despliegue: el demonio `robotctl` del microduck cargando `policy.onnx` en una ranura de política; también puede ejecutarse con cualquier runtime ONNX compatible.
- Latencia y throughput: control a 50 Hz (20 ms por paso); no se publican cifras de latencia adicionales.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension observacion / accion | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-roller-sprint-2m-roller-2-t | Política RL para microduck sobre rollers | 61 / 14 | 50 Hz | no disponible | Hugging Face (GinDuck) |
| Otros checkpoints de la misma tanda (`roller-2`) | Políticas RL para microduck | 61 / 14 | 50 Hz | no disponible | Hugging Face (GinDuck) |
| Políticas de la receta de TheSauceman | Políticas RL para microduck | no disponible | no disponible | no disponible | Referenciadas en la model card |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una política de control específica para el microduck sobre rollers; no es un modelo de propósito general ni un modelo de lenguaje.
- El rendimiento reportado (1,5-1,6 s) procede de las pruebas del autor y no está verificado de forma independiente.
- El entrenamiento no es reproducible bit a bit: repetir la receta produce pesos distintos, lo que dificulta la auditoría exacta del comportamiento.
- La licencia no está indicada, por lo que el uso comercial queda sin clarificar y requiere contactar con el autor.
- No se documentan sesgos, pero al ser una política entrenada en simulación puede presentar una brecha simulación-real (sim-to-real gap) no cuantificada en la model card.
- Depende de la versión del demonio y del esquema 2 del manifiesto de políticas; cambios en la infraestructura podrían romper la compatibilidad.
- El normalizador está embebido en el ONNX: alimentar observaciones ya normalizadas produciría un comportamiento incorrecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-roller-sprint-2m-roller-2-t
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack (Microduck Arena): https://www.imundo.ch/quackpack/
