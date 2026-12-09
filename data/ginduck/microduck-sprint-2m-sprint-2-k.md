# GinDuck/microduck-sprint-2m-sprint-2-k

## Resumen

microduck-sprint-2m-sprint-2-k es un checkpoint de política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de código abierto microduck, desarrollado por el usuario GinDuck y publicado en Hugging Face. No se trata de un modelo de lenguaje, sino de una política de locomoción que mapea observaciones de 61 dimensiones a 14 acciones de control a 50 Hz, empaquetada en formato ONNX para su ejecución directa sobre el robot.

El modelo corresponde a una ejecución de entrenamiento ("sprint-2") realizada sobre el entorno `Mjlab-Sprint2m-MicroDuck`, con el checkpoint 500 de una corrida iniciada el 2 de noviembre de 2026. Según la model card, la política mantiene al robot erguido y completó el circuito en las cinco pruebas realizadas por el autor, empleando una receta de entrenamiento compartida por otro usuario de la comunidad (TheSauceman).

Su relevancia es acotada y muy específica: sirve como ejemplo reproducible de un pipeline de RL para robótica de bajo coste y como artefacto listo para cargar en el daemon del robot mediante `robotctl`. El repositorio es de tamaño prácticamente nulo (0,0 GB) y acumula 25 descargas, lo que refleja un proyecto de nicho dentro del ecosistema microduck de Pollen Robotics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control por aprendizaje por refuerzo (no es un transformer de lenguaje); red neuronal exportada a ONNX con normalizador de observaciones integrado |
| Parametros totales | no disponible |
| Parametros activos | no aplicable (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX, presumiblemente FP32) |
| Idiomas soportados | no aplicable (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` conforme al esquema 2 del manifiesto de políticas microduck |
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Tipo de politica | Perpetua (se ejecuta de forma continua hasta recibir orden de parada) |

## Arquitectura y entrenamiento

La política se entrenó con aprendizaje por refuerzo en simulación usando el framework `mjlab-microduck` (versión 0.1.0, commit `1efd853be`), sobre la rama `race-2` del repositorio `microduck-challenges` de Pollen Robotics (commit `b44f7ffc9`). La tarea se identifica como `Mjlab-Sprint2m-MicroDuck` y el entrenamiento se lanzó con 4096 entornos paralelos, un máximo de 3000 iteraciones y semilla 1, registrando en TensorBoard bajo el nombre de ejecución `sprint-2`. El checkpoint publicado corresponde a la iteración 500, es decir, una fase temprana del entrenamiento.

El artefacto distribuye el normalizador de observaciones embebido dentro de `policy.onnx`, de modo que el robot puede alimentar observaciones en crudo sin preprocesado externo. El `manifest.json` sigue el esquema 2 descrito en `docs/policy-manifest.md` del repositorio del daemon. El autor advierte explícitamente que el entrenamiento no es bit-reproducible entre máquinas: repetir el comando con la misma semilla produce una política comparable, no idéntica. No se especifican en la información disponible detalles sobre la arquitectura interna de la red (capas, activaciones, número de parámetros) ni sobre el diseño de la función de recompensa.

## Capacidades

- Locomoción continua del robot microduck: política perpetua que mantiene la marcha hasta que se le indique lo contrario.
- Control a 50 Hz con observaciones de 61 dimensiones y 14 acciones.
- Mantenerse erguido y completar el circuito de sprint: según el autor, terminó en las cinco pruebas realizadas.
- Integración directa con el daemon del robot mediante `robotctl policy load <slot>`.
- Normalización de observaciones integrada en el modelo ONNX, lo que simplifica el despliegue.
- Carga en un slot de política del robot, lo que permite alternar entre políticas.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Investigación en locomoción de bajo coste: usar la política como línea base reproducible para comparar recetas de entrenamiento en el robot microduck, ya que el autor documenta comando, semilla y commit exactos.
- Reproducción de experimentos de RL: servir de referencia para validar el pipeline `mjlab-microduck` y el flujo de exportación a ONNX con normalizador embebido.
- Demostraciones educativas de robótica: cargar la política en un microduck físico para mostrar locomoción entrenada en simulación dentro de talleres o cursos.
- Pruebas de integración del daemon: emplear el `manifest.json` (esquema 2) como caso de prueba para validar el cargador de políticas de `robotctl`.
- Competición o benchmarking interno: usar la política como participante de referencia en pruebas de sprint sobre el circuito de la comunidad microduck.
- Desarrollo de variantes: partir de este checkpoint temprano (iteración 500) para estudiar la evolución del entrenamiento y comparar políticas de distintas fases de la misma ejecución.
- Validación de despliegue ONNX en hardware embebido: comprobar el rendimiento de inferencia de una política de 61 a 14 dimensiones a 50 Hz en la electrónica del robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento aportado por el autor es cualitativo: la política completó el circuito en las cinco pruebas realizadas. No se proporcionan métricas de recompensa, velocidad, estabilidad ni latencia de inferencia.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamaño del repositorio (0,0 GB) y la dimensionalidad de entrada/salida, la política es extremadamente ligera y probablemente se ejecuta en CPU.
- GPU recomendadas: no aplica; el modelo está pensado para ejecutarse en la electrónica del propio robot microduck.
- Compatibilidad con GPU de consumo: no relevante para su uso previsto; cualquier GPU moderna podría ejecutar la inferencia ONNX sin dificultad.
- Opciones de despliegue: ONNX Runtime sobre el daemon del robot, cargando mediante `robotctl policy load <slot>`.
- Latencia y throughput: no disponibles; el requisito funcional es sostener 50 Hz de control.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otras políticas comparables para el microduck ni para robots cuadrúpedos de la misma categoría con parámetros, contexto y licencia verificables.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial ni la redistribución; conviene contactar con el autor antes de reutilizarlo.
- Checkpoint temprano: corresponde a la iteración 500 de 3000 máximas, por lo que puede ser menos robusto que políticas de fases posteriores.
- Entrenamiento no bit-reproducible: repetir el comando no garantiza pesos idénticos.
- Validación limitada: las cinco pruebas del autor no constituyen una evaluación sistemática de robustez ante perturbaciones, terrenos variados o fallos de hardware.
- Dependencia de la receta de terceros: la marcha se basa en una receta compartida por TheSauceman, lo que puede limitar la comprensión de sus fundamentos.
- Sin información sobre sesgos ni alucinación por no ser un modelo generativo, pero sí existe riesgo de comportamiento inseguro del robot ante observaciones fuera de distribución.
- Específico del hardware microduck: no es transferible a otros robots sin reentrenamiento.
- Sin datos de idiomas ni capacidades lingüísticas por su naturaleza robótica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sprint-2m-sprint-2-k
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack (Microduck Arena): https://www.imundo.ch/quackpack/
