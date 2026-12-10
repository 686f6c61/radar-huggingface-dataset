# GinDuck/microduck-roller-sprint-2m-roller-2-l

## Resumen

roller-sprint-2m-roller-2-l es un checkpoint de política de control para el robot cuadrúpedo microduck de Pollen Robotics, entrenado mediante aprendizaje por refuerzo en simulación con el framework mjlab. No es un modelo de lenguaje: se trata de una política neuronal que genera comandos de actuación a 50 Hz a partir de una observación de 61 dimensiones y produce 14 acciones, orientada a que el robot se desplace sobre ruedas (rollers) a máxima velocidad. Según el autor, completa el recorrido en aproximadamente 1,5 a 1,6 segundos en sus propias pruebas.

El checkpoint pertenece a la segunda tanda de experimentos del autor ("roller-2") y abandona el patrón de patinaje de iteraciones anteriores para priorizar la velocidad, siguiendo una receta compartida por el usuario TheSauceman. Se distribuye en formato ONNX con el normalizador de observaciones embebido en el propio grafo, de modo que la política consume observaciones en crudo sin preprocesado externo.

Su relevancia es acotada pero concreta: forma parte del ecosistema microduck-challenges y de la Microduck Arena, un entorno de competición donde distintas políticas compiten por tiempo de recorrido. Es un artefacto de investigación en robótica con refuerzo, no un modelo de propósito general, y su utilidad práctica se limita al despliegue en el robot físico o en réplicas simuladas del mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal para control robótico (aprendizaje por refuerzo, PPO sobre mjlab); topología de red no especificada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible; se distribuye en ONNX (FP32 presumiblemente) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas microduck) |
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Tamano del repo | 0,0 GB (red de pequena escala) |

## Arquitectura y entrenamiento

La política se entrena con aprendizaje por refuerzo en simulación usando mjlab (entorno de entrenamiento basado en MuJoCo) sobre la tarea `Mjlab-RollerSprint2m-MicroDuck`, en la rama `race-2` del repositorio microduck-challenges (commit `b44f7ffc9`). El entrenamiento partió de la base `mjlab-microduck 0.1.0 @ 1efd853be`, con checkpoint 3750, semilla 1 y 2048 entornos paralelos durante un máximo de 6000 iteraciones del agente. La fecha de inicio registrada es 2026-11-02.

El autor advierte explícitamente que el entrenamiento no es reproducible bit a bit entre máquinas: repetir el comando con el mismo `uv.lock`, la misma semilla y el mismo código produce una política comparable, pero no idéntica. El normalizador de observaciones está integrado en `policy.onnx`, lo que simplifica el despliegue al eliminar la necesidad de replicar el pipeline de normalización en el lado del robot. No se detalla en la información disponible la topología exacta de la red (capas, activaciones, número de parámetros) ni la composición del dataset, que en este caso es generado por el propio simulador.

## Capacidades

- Locomoción sobre ruedas: política perpetua que ejecuta un patrón de marcha (gait) de sprint sobre rollers, activa hasta que se le indique lo contrario.
- Control a 50 Hz con observación de 61 dimensiones y 14 acciones, adaptado a la morfología concreta del microduck.
- Desplazamiento de velocidad: el autor reporta tiempos de recorrido de 1,5 a 1,6 segundos en sus pruebas.
- Carga en una ranura de política del daemon del robot mediante `robotctl policy load`.
- Consumo de observaciones en crudo gracias al normalizador embebido en el ONNX.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Competición en la Microduck Arena: la política puede inscribirse en las pruebas de velocidad de la arena y compararse con otros checkpoints del leaderboard, ya que está entrenada específicamente para minimizar el tiempo de recorrido.
- Despliegue en robot físico para pruebas de sprint: cargar la política en una ranura mediante `robotctl` permite evaluar el rendimiento real sobre rollers y contrastarlo con el simulado.
- Benchmark de recetas de entrenamiento: al compartir receta con TheSauceman y documentar commit, semilla y comando, sirve como referencia reproducible (no bit a bit) para comparar variantes de hiperparámetros.
- Base para fine-tuning de políticas de locomoción: al ser un checkpoint de una tanda mayor, puede servir de inicialización para experimentos posteriores sobre la misma tarea.
- Validación de pipelines de despliegue ONNX en robótica: el manifiesto schema 2 y el normalizador embebido lo convierten en un caso de prueba útil para verificar la integración entre entrenamiento y daemon.
- Demostraciones y visualización: la integración con QuackPack permite reproducir la ejecución en 3D en iPhone e iPad, útil para divulgación o revisión de resultados sin acceso al robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la información disponible. El único dato de rendimiento aportado por el autor es el tiempo de recorrido en sus propias pruebas: aproximadamente 1,5 a 1,6 segundos. No se especifica la longitud del circuito ni las condiciones de medida, por lo que el dato no es directamente comparable con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,0 GB) y la naturaleza de la política (observación de 61 dimensiones, 14 acciones), se trata de una red de muy pequeña escala que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; para inferencia en tiempo real a 50 Hz cualquier GPU moderna es suficiente, y es plausible que la CPU del propio robot baste.
- Cabe en GPU consumer: sí, con margen amplio, dado el reducido tamaño del modelo.
- Opciones de despliegue: ONNX Runtime (formato nativo del checkpoint) y el daemon microduck mediante `robotctl policy load <slot>`.
- Latencia y throughput estimados: no disponibles; el requisito funcional es sostener 50 Hz de control, pero no se publican cifras de latencia por inferencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints de la misma tarea con datos comparables (tiempos, parámetros o condiciones de evaluación), por lo que no es posible establecer una comparativa rigurosa con alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones en lenguaje natural; cualquier uso fuera del control del microduck carece de sentido.
- Específico de hardware: la política está entrenada para la morfología y los rollers del microduck; no es transferible a otros robots sin reentrenamiento.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- Reproducibilidad limitada: el propio autor advierte que el reentrenamiento no produce los mismos pesos, solo una política comparable.
- Rendimiento reportado sin protocolo: el tiempo de 1,5 a 1,6 segundos no especifica longitud de circuito ni condiciones, por lo que no debe tomarse como benchmark formal.
- Riesgo de fallo fuera de distribución: al ser una política de refuerzo entrenada en simulación, puede degradarse ante condiciones no vistas (superficies distintas, cargas, desgaste de rollers).
- Sin datos de sesgos, alucinación o multilingüismo: no aplican en el sentido habitual, pero tampoco se documenta el comportamiento en escenarios adversos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-roller-sprint-2m-roller-2-l
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio microduck-challenges: https://github.com/pollen-robotics/microduck-challenges
- Microduck Arena / QuackPack (iMundo): https://www.imundo.ch/quackpack/
