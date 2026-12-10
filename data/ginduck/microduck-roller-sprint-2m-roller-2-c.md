# GinDuck/microduck-roller-sprint-2m-roller-2-c

## Resumen

roller-sprint-2m-roller-2-c es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. No es un modelo de lenguaje ni un modelo fundacional: es un checkpoint intermedio de un entrenamiento de locomoción sobre ruedas (rollers) que produce una marcha de tipo sprint, es decir, el robot se desplaza a máxima velocidad dejando atrás el patrón de patinaje de iteraciones anteriores. La política se ejecuta a 50 Hz sobre una observación de 61 dimensiones y emite 14 acciones de control.

El modelo lo publica el usuario GinDuck bajo el paraguas de microduck-challenges, el repositorio de retos de la comunidad de Pollen Robotics, en la rama race-2. Se trata de un artefacto de investigación y competición: el objetivo declarado es completar cada carrera en aproximadamente 1,5 segundos. Al estar empaquetado como ONNX con el normalizador de observaciones embebido, está pensado para cargarse directamente en una ranura de política del demonio robotctl y ejecutarse en hardware real sin preprocesado adicional.

Su relevancia es acotada pero clara para quien trabaja en robótica de bajo coste y RL aplicado: demuestra un flujo completo de entrenamiento en simulación (mjlab, 2048 entornos paralelos, 6000 iteraciones) hasta despliegue en robot con un formato de manifiesto versionado. No hay información pública sobre arquitectura de red, número de parámetros ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de política para RL; se distribuye como ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto; ventana de observación de 61 dimensiones por paso) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX, presumiblemente FP32) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` con esquema 2 del manifiesto de políticas de microduck |

Parámetros adicionales relevantes:

| Parametro | Valor |
|---|---|
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Tipo de politica | perpetua (se ejecuta hasta que se detiene) |
| Entorno de entrenamiento | mjlab-microduck 0.1.0 @ 1efd853be |
| Task ID | Mjlab-RollerSprint2m-MicroDuck |
| Checkpoint | 5500 |
| Semilla | 1 |
| Commit de entrenamiento | b44f7ffc9 (rama race-2) |
| Fecha de inicio del entrenamiento | 2026-11-02T16:41:43Z |

## Arquitectura y entrenamiento

La información disponible no detalla la topología de la red neuronal de la política (número de capas, anchura, activaciones ni si hay memoria recurrente). Lo que sí se documenta es el pipeline de entrenamiento: se usa mjlab, un entorno de simulación física orientado a RL, con 2048 entornos ejecutados en paralelo y un máximo de 6000 iteraciones del agente. La tarea se denomina Mjlab-RollerSprint2m-MicroDuck y pertenece a la rama race-2 del repositorio microduck-challenges. El checkpoint publicado corresponde a la iteración 5500, es decir, un modelo que no llegó al límite de 6000 iteraciones.

El autor advierte explícitamente de que el entrenamiento no es bit-reproducible entre máquinas: repetir el comando con el mismo `uv.lock`, la misma semilla y el mismo commit produce una política comparable, no los mismos pesos. Esto es habitual en RL con GPU por no determinismo de las operaciones en paralelo. La receta de recompensa es compartida por el usuario TheSauceman, aunque no se publican los términos concretos de la función de recompensa. El normalizador de observaciones está integrado dentro del propio `policy.onnx`, de modo que la política consume observaciones en bruto y no requiere una etapa de normalización externa en el robot.

## Capacidades

- Locomoción sobre ruedas del microduck a 50 Hz con 14 acciones de control.
- Política perpetua: mantiene la marcha indefinidamente hasta recibir una orden de parada.
- Marcha de sprint orientada a velocidad, con finalización de carrera en torno a 1,5 segundos según el autor.
- Consumo de observaciones en bruto gracias al normalizador embebido en el ONNX.
- Carga en una ranura de política mediante `robotctl policy load <slot> <repo>`.
- Compatible con el manifiesto de políticas de microduck en su esquema 2.
- Reproducibilidad de la receta de entrenamiento (código, lockfile, comando y semilla documentados), con la salvedad de pesos no idénticos.
- No soporta tool calling, agentes, razonamiento multi-paso, multilingüismo, visión ni audio: es un controlador motor, no un modelo generativo.

## Casos de uso

- Carreras y competiciones de la Microduck Arena: la política está entrenada específicamente para la tarea de sprint en rollers y puede cargarse en un slot para competir en la categoría correspondiente de la rama race-2.
- Despliegue en robot real para validación sim-to-real: sirve para comprobar cómo se transfiere una marcha entrenada en mjlab al microduck físico con rollers, midiendo desviaciones respecto a la simulación.
- Referencia base para ablaciones de recompensa: al compartir receta con TheSauceman, permite comparar variantes de función de recompensa manteniendo el resto del pipeline fijo.
- Punto de partida para fine-tuning o continuación del entrenamiento: el checkpoint 5500 y el comando documentado permiten reanudar o extender el entrenamiento hacia iteraciones superiores.
- Docencia y divulgación en RL aplicado a robótica: el flujo completo (entorno, paralelización, checkpoint, manifiesto, despliegue) es un ejemplo reproducible de extremo a extremo con hardware de bajo coste.
- Pruebas de integración del demonio robotctl: útil para verificar la carga de políticas desde Hugging Face, el manejo de slots y la compatibilidad con el esquema 2 del manifiesto en pipelines de CI del propio daemon.
- Benchmarking interno de velocidad de marcha: al ser un sprint de aproximadamente 1,5 segundos por carrera, sirve como línea base cuantitativa frente a otras políticas de la misma familia roller.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento aportado por el autor es cualitativo y aproximado: cada carrera se completa en torno a 1,5 segundos. No hay tablas de recompensa, velocidad media, tasa de caídas ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB, lo que sugiere un modelo muy pequeño, probablemente de pocos miles de parámetros, ejecutable en CPU.
- GPU recomendadas para entrenamiento: no especificadas por el autor; el entrenamiento usa 2048 entornos en paralelo, lo que en la práctica exige una GPU de gama alta (A100, H100 o similar) para completar 6000 iteraciones en un tiempo razonable.
- GPU para inferencia: no necesaria en principio; una política de este tamaño debería ejecutarse en CPU a 50 Hz sin problema, aunque no se publican latencias medidas.
- Cabe en GPU de consumo: sí, con alta probabilidad, dado el tamaño del artefacto, pero es una inferencia y no un dato confirmado.
- Opciones de despliegue: el demonio robotctl de microduck (carga vía `robotctl policy load`); el formato ONNX permite además ejecución con ONNX Runtime en otros entornos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas de la familia roller-sprint ni checkpoints comparables de la rama race-2 con los que establecer una comparación de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Es un checkpoint intermedio (iteración 5500 de un máximo de 6000), no el modelo final de la ejecución; el autor lo describe como una versión anterior de su segundo run de roller.
- La licencia no está disponible, lo que impide confirmar si el uso comercial está permitido; conviene contactar con el autor antes de integrarlo en un producto.
- El entrenamiento no es bit-reproducible: los pesos publicados no pueden regenerarse de forma idéntica, solo aproximada.
- Política específica de una tarea y un hardware: solo tiene sentido sobre el microduck con rollers y en la configuración de observación y acción documentada (61 dimensiones, 14 acciones, 50 Hz).
- Sin información sobre sesgos, alucinación o comportamiento fuera de distribución; en robótica el riesgo equivalente es la caída o el comportamiento errático ante observaciones no vistas en simulación.
- No se documentan métricas de robustez sim-to-real, tasa de éxito ni condiciones de iluminación, fricción o desgaste de los rollers.
- El repositorio tiene un tamaño declarado de 0,0 GB y 20 descargas, lo que sugiere un artefacto mínimo y poca validación externa por parte de la comunidad.
- No procesa lenguaje ni admite instrucciones en texto: cualquier expectativa de uso como modelo conversacional es incorrecta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-roller-sprint-2m-roller-2-c
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack (Microduck Arena): https://www.imundo.ch/quackpack/
