# GinDuck/microduck-sock-heist-6m-daily-1-ab

## Resumen

`sock-heist-6m-daily-1-ab` es una política de control para el robot bípedo microduck, desarrollada por GinDuck y publicada en Hugging Face dentro de la librería `microduck`. No es un modelo de lenguaje: es una política de aprendizaje por refuerzo entrenada para que el robot camine y desarrolle la tarea denominada "sock-heist" (desplazamiento de unos 6 metros), con una duración aproximada de 10 segundos por episodio. El artefacto principal es un grafo ONNX (`policy.onnx`) que consume observaciones brutas de 61 dimensiones y produce 14 acciones a 50 Hz.

La política se describe como "perpetua": se ejecuta de forma continua hasta que se le indique lo contrario, y se carga en una ranura de política del demonio `robotctl`. El entrenamiento se realizó con el framework `mjlab` sobre el repositorio `pollen-robotics/microduck-challenges`, en la rama `daily-1`, commit `32c69bc64`, checkpoint 280 y semilla 3, con 4096 entornos paralelos y hasta 600 iteraciones.

Su relevancia es acotada pero clara para la comunidad de robótica: es un ejemplo reproducible de pipeline de RL con MuJoCo/mjlab, exportación a ONNX y despliegue en hardware real mediante un manifiesto versionado. El modelo tiene 6 millones de parámetros según su nombre, aunque el tamaño del repositorio aparece como 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (red neuronal) exportada a ONNX; arquitectura interna no detallada |
| Parametros totales | 6M (según el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control; observación de 61 dimensiones por paso) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX, sin cuantizaciones publicadas) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (schema 2 del manifiesto de políticas de microduck) |
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Biblioteca | microduck |
| Pipeline | robotics |
| Tamano del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (capas, activaciones, tipo de política). Se sabe que es una política de RL entrenada con `mjlab` (versión `mjlab-microduck 0.1.0`, commit `1efd853be`) sobre la tarea `Mjlab-SockHeist6m-MicroDuck`, definida en el repositorio `pollen-robotics/microduck-challenges`. El entrenamiento se ejecutó con 4096 entornos paralelos, un máximo de 600 iteraciones, semilla 3 y registro en TensorBoard bajo el nombre de ejecución `daily-1`.

Un detalle técnico relevante es que el normalizador de observaciones está embebido dentro de `policy.onnx`, de modo que el consumidor debe alimentar observaciones brutas sin preprocesado adicional. El autor advierte explícitamente que el entrenamiento con RL sobre GPU no es reproducible bit a bit entre máquinas: repetir el comando con la misma semilla produce una política comparable, no los mismos pesos.

## Capacidades

- Control locomotor del robot microduck: genera una marcha continua ("perpetual policy") a 50 Hz.
- Tarea "sock-heist": desplazamiento de aproximadamente 6 metros en unos 10 segundos.
- Consumo de observaciones de 61 dimensiones y emisión de 14 acciones por paso.
- Normalización de observaciones integrada en el grafo ONNX.
- Ejecución continua hasta recibir una orden de parada o sustitución de política.
- Carga en ranura mediante `robotctl policy load <slot> ...`.
- Compatibilidad con el manifiesto de políticas schema 2 del demonio microduck.
- No dispone de generación de texto, visión, tool calling, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Despliegue en el robot microduck real: cargar la política en una ranura con `robotctl policy load` y ejecutar la marcha continua para pruebas de locomoción en laboratorio.
- Benchmark de referencia en competiciones: el autor menciona carreras y copas en la Arena, consultables desde la app QuackPack, por lo que la política sirve como baseline medible frente a otras políticas de la misma tarea.
- Evaluación comparativa de checkpoints: al estar documentados commit, semilla, checkpoint y comando de entrenamiento, permite comparar el efecto de continuar el entrenamiento (checkpoint 280 frente a checkpoints anteriores).
- Reproducción de experimentos de RL: el repositorio `microduck-challenges` y el comando exacto permiten replicar el pipeline con `uv sync` y `uv run train`, útil para docencia o validación de infraestructura de entrenamiento.
- Integración en simulación: el grafo ONNX puede ejecutarse en un bucle de simulación compatible con la interfaz de observación de 61 dimensiones para validar comportamiento antes de pasar a hardware.
- Base para fine-tuning o continuación de entrenamiento: al ser una política "perpetua" con manifiesto versionado, puede servir como inicialización para nuevas tareas o semillas en la misma familia de retos.
- Pruebas de integración del demonio `robotctl`: útil para verificar la carga de políticas, el formato del manifiesto schema 2 y el ciclo de vida de una ranura de política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica declarada en la model card es cualitativa y aproximada: "about 10 s over 6 m" para la tarea sock-heist en el checkpoint 280.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 6M de parámetros y formato ONNX, la huella es del orden de decenas de MB, pero no se publica una cifra.
- GPU recomendadas: no disponible. Para inferencia en robot, el autor no especifica requisitos; para entrenamiento se usó RL sobre GPU con 4096 entornos paralelos, sin detallar el modelo de GPU.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño del modelo, pero no está confirmado en la documentación.
- Opciones de despliegue: `robotctl` (demonio de microduck) con `policy load`; el artefacto es ONNX, por lo que puede ejecutarse con cualquier runtime ONNX compatible.
- Latencia y throughput estimados: no disponibles; el control opera a 50 Hz (20 ms por paso), lo que fija el presupuesto temporal de inferencia.

## Comparativa con modelos similares

No disponible. La model card no referencia otras políticas de la misma tarea ni ofrece métricas comparables. Como referencia estructural, todas las políticas de la familia microduck comparten interfaz (61 observaciones, 14 acciones, 50 Hz) y formato ONNX con manifiesto schema 2, pero no hay datos públicos en la información proporcionada para comparar rendimiento entre ellas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- El entrenamiento con RL sobre GPU no es reproducible bit a bit; misma semilla y mismo comando producen políticas comparables, no idénticas.
- El rendimiento declarado ("about 10 s over 6 m") es aproximado y no está respaldado por benchmarks publicados.
- La arquitectura interna de la red no está documentada en la model card.
- El modelo está especializado en una única tarea (sock-heist) y un único robot (microduck); no es transferible a otros dominios sin reentrenamiento.
- El normalizador está embebido en el ONNX: alimentar observaciones ya normalizadas produciría un comportamiento incorrecto.
- El repositorio aparece con tamaño 0.0 GB y 0 descargas, lo que sugiere que los pesos pueden no estar materializados o que las métricas de Hugging Face no reflejan el contenido real; conviene verificar los archivos antes de desplegar.
- No hay información sobre sesgos, alucinación ni comportamiento fuera de distribución; en robótica, esto se traduce en riesgo de fallos de locomoción ante perturbaciones no vistas durante el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-ab
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- App QuackPack (Arena): https://www.imundo.ch/quackpack/
