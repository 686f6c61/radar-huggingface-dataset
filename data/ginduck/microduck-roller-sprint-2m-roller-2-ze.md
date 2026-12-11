# GinDuck/microduck-roller-sprint-2m-roller-2-ze

## Resumen

`microduck-roller-sprint-2m-roller-2-ze` es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de bajo coste microduck, desarrollado por Pollen Robotics. El modelo no es un modelo de lenguaje: es un checkpoint de política (policy) que genera comandos de actuación a 50 Hz a partir de observaciones proprioceptivas del robot, y se distribuye en formato ONNX para su ejecución embebida en el robot.

El checkpoint proviene de la segunda campaña de entrenamiento del autor (GinDuck) orientada a maximizar velocidad sobre ruedas (rollers), con la receta ajustada para sprint. Según la model card, la política se mantiene sobre sus ruedas y cruzó la línea de meta en las cinco pruebas realizadas por el autor. Se trata de una política perpetua: una vez cargada en una ranura de política del demonio `robotctl`, se ejecuta de forma continua hasta que se le indique lo contrario.

La relevancia es acotada pero concreta: sirve como ejemplo reproducible de un pipeline completo de RL para robótica de bajo coste, con observaciones de 61 dimensiones, 14 acciones y un manifiesto de política versionado (schema 2). El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y no se dispone de información sobre licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (red neuronal para control robótico); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible (exportado a ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2) |
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Entorno de entrenamiento | mjlab-microduck 0.1.0 (commit 1efd853be) |
| Checkpoint | 1500 |
| Semilla | 1 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (número de capas, anchura, tipo de MLP o si incorpora recurrencia). Lo que sí se documenta es el pipeline de entrenamiento: se usó el repositorio `microduck-challenges` de Pollen Robotics, rama `race-2`, commit `b44f7ffc9`, sobre la base `mjlab-microduck 0.1.0`. El entrenamiento se lanzó con 2048 entornos paralelos, un máximo de 6000 iteraciones del agente, semilla 1 y registro en TensorBoard bajo el nombre de ejecución `roller-2`. El checkpoint publicado corresponde a la iteración 1500.

El modelo se entrenó con aprendizaje por refuerzo en simulación (GPU), presumiblemente con el simulador mjlab (basado en MuJoCo, aunque no se confirma explícitamente en la información). El autor advierte que el entrenamiento no es bit-reproducible entre máquinas: repetir el comando con la misma semilla produce una política comparable, no los mismos pesos. La normalización de observaciones está integrada dentro del propio `policy.onnx`, de modo que el robot debe alimentar observaciones en bruto.

## Capacidades

- Control locomotor de un robot cuadrúpedo microduck equipado con ruedas (rollers), generando 14 acciones a 50 Hz.
- Política perpetua: se ejecuta de forma continua hasta que se descarga o se sustituye.
- Marcha de sprint orientada a velocidad, con estabilidad sobre ruedas validada por el autor en cinco pruebas.
- Integración directa con el demonio `robotctl` mediante carga en una ranura de política.
- Normalización de observaciones embebida en el ONNX, lo que simplifica el despliegue.
- Manifiesto de política conforme al schema 2 documentado en `docs/policy-manifest.md` del repositorio del demonio.
- No soporta tool calling, agentes de razonamiento, capacidades multilingües ni visión: no es un modelo de lenguaje.

## Casos de uso

- Carreras de robots microduck: la política está diseñada específicamente para pruebas de sprint sobre ruedas y puede cargarse en el robot para competir en las Arena races y cups organizadas por la comunidad (QuackPack).
- Demostración de pipelines de RL en robótica de bajo coste: sirve como referencia reproducible para investigadores que quieran replicar el flujo de entrenamiento con mjlab-microduck, 2048 entornos y TensorBoard.
- Benchmark de recetas de entrenamiento: al estar documentados commit, semilla, checkpoint e hiperparámetros, permite comparar variantes de la receta (por ejemplo, la primera campaña frente a esta segunda ajustada para velocidad).
- Pruebas de integración del demonio `robotctl`: la política perpetua y el manifiesto schema 2 permiten validar la carga, sustitución y descarga de políticas en el robot.
- Educación y divulgación: un checkpoint con instrucciones de reproducción claras es útil para talleres sobre aprendizaje por refuerzo aplicado a robótica.
- Investigación en transferencia sim-a-real: la política entrenada en simulación y validada por el autor en el robot físico sirve como caso de estudio de robustez de políticas locomotoras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica cualitativa reportada por el autor es que la política se mantuvo sobre sus ruedas y cruzó la línea de meta en las cinco pruebas realizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una política de control exportada a ONNX con 61 entradas y 14 salidas, la huella debería ser muy reducida, pero no se publican parámetros ni tamaño del fichero.
- GPU recomendadas: no disponible. El entrenamiento se realizó con 2048 entornos paralelos en GPU, lo que sugiere el uso de una GPU de datacenter, pero no se especifica el modelo.
- Cabe en GPU de consumo: probablemente sí, dado el reducido tamaño típico de una política de control, pero no se confirma en la información disponible.
- Opciones de despliegue: ejecución en el propio robot mediante el demonio `robotctl` (`sudo robotctl policy load <slot> GinDuck/microduck-roller-sprint-2m-roller-2-ze`). El formato ONNX permite inferencia con ONNX Runtime, pero no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: control a 50 Hz (periodo de 20 ms por paso); no se publican latencias medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension observacion | Dimension accion | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-roller-sprint-2m-roller-2-ze (este) | Política RL para microduck sobre rollers | 61 | 14 | 50 Hz | no disponible | Hugging Face, 0 descargas |
| Políticas de la primera campaña del mismo autor | Política RL para microduck | no disponible | no disponible | no disponible | no disponible | no disponible en la información |
| Otras políticas del repositorio microduck-challenges | Políticas RL para microduck | no disponible | no disponible | no disponible | no disponible | Repositorio de Pollen Robotics |

No se dispone de datos suficientes para comparar parámetros, contexto ni rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona simbólicamente ni soporta tool calling; cualquier uso fuera del control del robot microduck carece de sentido.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- Validación limitada: la única evidencia de rendimiento es la afirmación del autor sobre cinco pruebas; no hay benchmarks cuantitativos ni evaluación independiente.
- Entrenamiento no bit-reproducible: repetir el comando con la misma semilla produce pesos distintos, lo que complica la auditoría exacta del modelo.
- Dependencia del hardware: la política está entrenada para el microduck con rollers; su comportamiento en otra configuración del robot o en terreno distinto no está documentado.
- Riesgo de sobreajuste a la receta: al estar ajustada para sprint, puede sacrificar estabilidad en condiciones no vistas (pendientes, obstáculos, empujones).
- Sin información sobre sesgos: al no ser un modelo de lenguaje, no aplican sesgos lingüísticos, pero tampoco se documentan sesgos de simulación (sim-to-real gap).
- Fecha de creación futura (2026-12-11) en los metadatos: conviene verificar la integridad del repositorio antes de confiar en él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-roller-sprint-2m-roller-2-ze
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Documentación del manifiesto de política: `docs/policy-manifest.md` en el repositorio del demonio (no se proporciona URL directa)
- QuackPack (Arena races y cups): https://www.imundo.ch/quackpack/
