# GinDuck/microduck-sprint-1

## Resumen

microduck-sprint-1 es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. El modelo no es un modelo de lenguaje ni un sistema multimodal: es un controlador neuronal que traduce observaciones del robot (61 dimensiones) en acciones de los actuadores (14 dimensiones) a una frecuencia de 50 Hz, con el objetivo concreto de que el robot camine de forma estable durante dos metros y complete cada ejecución. Lo publica el usuario GinDuck bajo el identificador GinDuck/microduck-sprint-1.

La relevancia de esta ficha es acotada y muy específica: se trata de una política perpetua (se ejecuta de forma continua hasta que se le indica lo contrario) empaquetada como un archivo ONNX con el normalizador de observaciones incorporado, lista para cargarse en una ranura de política del daemon del robot mediante el comando `robotctl policy load`. Es, por tanto, un artefacto de robótica orientado a despliegue en hardware real, no un modelo generativo.

El repositorio es de tamaño mínimo (0.0 GB según Hugging Face) y tiene un uso muy reducido (19 descargas, 0 likes en el momento de la consulta). No se dispone de información sobre licencia ni sobre idiomas, y la model card no documenta parámetros totales ni arquitectura de red más allá de las dimensiones de entrada y salida.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (entrenada con RL); topología interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; se distribuye como ONNX |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas de microduck) |

Especificaciones adicionales declaradas en la model card:

| Parametro | Valor |
|---|---|
| Dimensión de observación | 61 |
| Dimensión de acción | 14 |
| Frecuencia de control | 50 Hz |
| Comportamiento | política perpetua (caminata continua) |
| Normalizador de observaciones | incorporado en `policy.onnx` (se alimenta con observaciones en bruto) |
| Librería | microduck |
| Pipeline | robotics |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (número de capas, anchura, tipo de capas). Lo que sí se documenta es el proceso de entrenamiento: la política se entrenó con la tarea `Mjlab-Sprint2m-MicroDuck` del repositorio `pollen-robotics/microduck-challenges` (rama `main`, commit `dc73b9237`), sobre la base `mjlab-microduck 0.1.0 @ 1efd853be`, con semilla 1 y checkpoint 1000. El entrenamiento se inició el 2026-11-01T08:27:21Z.

El procedimiento de reproducción indicado usa 4096 entornos paralelos, un máximo de 3000 iteraciones del agente, semilla 1 y registro en TensorBoard. El autor advierte explícitamente que el entrenamiento por refuerzo en GPU no es bit-reproducible entre máquinas: repetir el comando con el mismo código, el mismo `uv.lock` y la misma semilla produce una política comparable, no los mismos pesos. La arquitectura de referencia es mjlab (entorno de simulación y entrenamiento de locomoción), y la política resultante se exporta a ONNX con el normalizador de observaciones embebido, lo que simplifica el despliegue al eliminar el preprocesado externo.

## Capacidades

- Locomoción cuadrúpeda: genera una marcha estable que recorre dos metros y finaliza cada ejecución, según declara el autor.
- Política perpetua: se ejecuta de forma continua hasta que se le ordena detenerse, pensada para cargarse en una ranura de política del daemon.
- Control a 50 Hz con 14 acciones y 61 observaciones en bruto.
- Autocontenida en un único `policy.onnx` con normalización de observaciones integrada.
- Compatible con el flujo de despliegue `robotctl policy load <slot> GinDuck/microduck-sprint-1`.
- Metadatos de entrenamiento trazables mediante `manifest.json` (schema 2).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso

- Despliegue de referencia en microduck: cargar la política en una ranura y verificar que el robot camina dos metros de forma estable; sirve como política base para comparar con otras del ecosistema Microduck Arena.
- Pruebas de integración del daemon: al ser una política perpetua y autocontenida, permite validar el ciclo completo de carga, ejecución y parada del daemon `robotctl` sin dependencias de preprocesado.
- Docencia y experimentación en RL para robótica: el comando de reproducción documentado (4096 entornos, 3000 iteraciones, semilla 1) permite a estudiantes reentrenar una política comparable y estudiar la variabilidad entre ejecuciones.
- Punto de partida para fine-tuning o comparación: sirve como línea base de gait para experimentos posteriores sobre la misma tarea `Mjlab-Sprint2m-MicroDuck`.
- Validación de pipelines ONNX en robótica: al incluir el normalizador en el grafo, es útil para probar cadenas de inferencia ONNX en tiempo real a 50 Hz en hardware embebido.
- Demostraciones y vídeos de la arena: su comportamiento perpetuo y su finalización garantizada lo hacen adecuado para grabaciones de demostración y repeticiones en 3D en la aplicación QuackPack.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente declara cualitativamente que la política "camina los dos metros de forma estable y termina cada ejecución"; no se aportan métricas numéricas de recompensa, tasa de éxito, velocidad ni consumo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0.0 GB) y la naturaleza del artefacto (política ONNX de control), se espera un modelo de muy pocos parámetros, pero no se confirma.
- GPU recomendadas: no disponible. El entrenamiento se realizó con RL en GPU (4096 entornos), pero no se especifica el modelo de GPU empleado.
- ¿Cabe en GPU de consumo? No disponible con certeza; por el tamaño del artefacto es plausible, pero no está documentado.
- Opciones de despliegue: el despliegue previsto es en el propio robot microduck mediante `robotctl policy load`; el artefacto es ONNX y podría ejecutarse con cualquier runtime ONNX, aunque no se documentan alternativas.
- Latencia y throughput: la política opera a 50 Hz (periodo de 20 ms), dato declarado en la model card; no se aportan cifras de latencia real ni de throughput.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas de microduck ni datos de modelos comparables (parámetros, contexto, rendimiento o licencia) que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- Ámbito muy restringido: es una política de locomoción para una tarea concreta (caminar dos metros), no un modelo general.
- Sin licencia declarada: no se especifican condiciones de uso comercial ni de redistribución; debe contactarse con el autor antes de cualquier uso en producción.
- Sin datos de arquitectura ni de número de parámetros: dificulta evaluar su coste computacional y su robustez.
- Entrenamiento no bit-reproducible: el propio autor advierte que repetir el entrenamiento produce pesos distintos.
- Validación limitada: 19 descargas y 0 likes; no hay evidencia de uso independiente ni de evaluación por terceros.
- Riesgo de sobreajuste a la simulación: al entrenarse en mjlab, el comportamiento en hardware real puede degradarse si las condiciones difieren del dominio simulado; no se documenta randomización de dominio.
- Sin soporte lingüístico ni multimodal: no debe emplearse para tareas de texto, visión o razonamiento.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas por no ser un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-sprint-1
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack (iMundo): https://www.imundo.ch/quackpack/
