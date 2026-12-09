# GinDuck/microduck-roller-sprint-2m-roller-2-o

## Resumen

roller-sprint-2m-roller-2-o es un checkpoint de política de control para el robot cuadrúpedo de bajo coste microduck, desarrollado por el usuario GinDuck en el contexto de los retos de robótica de Pollen Robotics. No es un modelo de lenguaje ni un modelo generativo de propósito general: es una política de refuerzo (reinforcement learning) entrenada para producir una marcha de tipo sprint sobre ruedas (rollers), con una frecuencia de control de 50 Hz y un espacio de observación de 61 dimensiones frente a 14 acciones de control.

El modelo se distribuye como un artefacto ONNX autocontenido dentro de un repositorio con manifiesto de política (schema 2 del manifiesto microduck), pensado para cargarse directamente en una ranura de política del demonio robotctl de un robot físico. Según la model card, completa el recorrido en aproximadamente 1,5 a 1,6 segundos en las pruebas del autor, lo que lo sitúa como una variante orientada a velocidad pura, abandonando el patinaje de ejecuciones anteriores.

Su relevancia es acotada pero clara: ejemplifica el flujo completo de entrenamiento reproducible de políticas de locomoción para hardware abierto, desde la definición de la tarea en mjlab hasta el despliegue en el robot mediante un único comando. El repositorio es de tamaño prácticamente nulo (0.0 GB reportados), coherente con una política neuronal pequeña exportada a ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning exportada a ONNX (red neuronal de control; topología interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye como policy.onnx) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) + manifest.json (schema 2 del manifiesto de políticas microduck) |

Especificaciones adicionales de la interfaz de control, según la model card:

| Parametro | Valor |
|---|---|
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Tipo de política | perpetua (se ejecuta hasta recibir orden de parada) |
| Normalizador de observaciones | integrado en policy.onnx (se alimentan observaciones en crudo) |
| Tarea de entrenamiento | Mjlab-RollerSprint2m-MicroDuck |
| Checkpoint | 3250 |
| Semilla | 1 |
| Entornos paralelos de entrenamiento | 2048 |
| Iteraciones maximas | 6000 |

## Arquitectura y entrenamiento

La política se entrena con aprendizaje por refuerzo en simulación usando mjlab (base mjlab-microduck 0.1.0, commit 1efd853be), sobre la rama race-2 del repositorio microduck-challenges en el commit b44f7ffc9. La receta de entrenamiento es compartida por el usuario TheSauceman, según indica el autor. El entrenamiento emplea 2048 entornos paralelos, un máximo de 6000 iteraciones, semilla 1 y registro en TensorBoard bajo el nombre de ejecución roller-2. La tarea se identifica como Mjlab-RollerSprint2m-MicroDuck y el checkpoint publicado corresponde al paso 3250.

La topología exacta de la red (número de capas, anchura, función de activación) no se detalla en la información disponible. Lo que sí se especifica es el contrato de interfaz: la política consume un vector de observación de 61 dimensiones y emite 14 acciones a 50 Hz, con el normalizador de observaciones embebido en el propio grafo ONNX, de modo que el consumidor debe entregar observaciones sin normalizar. El entrenamiento no es bit-reproducible entre máquinas, tal como advierte el autor: repetir la receta con el mismo código, uv.lock, comando y semilla produce una política comparable, no idéntica.

## Capacidades

- Locomoción sobre ruedas (rollers) para el robot microduck, con una marcha de sprint orientada a velocidad.
- Política perpetua: mantiene la marcha de forma continua hasta que se le indica lo contrario, sin horizonte de episodio fijo.
- Control a 50 Hz con 14 acciones, adecuado para el bucle de control de bajo nivel del robot.
- Normalización de observaciones integrada en el artefacto ONNX, lo que simplifica la integración en el demonio.
- Carga directa en una ranura de política mediante robotctl.
- No dispone de tool calling, function calling, razonamiento multi-paso, capacidades multilingües, visión, audio ni modo de pensamiento: es exclusivamente una política motora.

## Casos de uso

- Despliegue directo en robot físico: cargar la política en una ranura con `sudo robotctl policy load <slot> GinDuck/microduck-roller-sprint-2m-roller-2-o` y ejecutar la marcha de sprint sobre rollers para pruebas de velocidad en pista.
- Benchmarking de locomoción: usar el tiempo de recorrido de 1,5 a 1,6 segundos reportado por el autor como referencia comparativa frente a otras políticas del mismo reto en la Microduck Arena.
- Investigación en aprendizaje por refuerzo sim-a-real: servir como caso de estudio de una receta reproducible (mjlab, 2048 entornos, 6000 iteraciones) para analizar la variabilidad entre ejecuciones con la misma semilla.
- Base para fine-tuning o continuación de entrenamiento: partir del checkpoint 3250 y de la rama race-2 para explorar variantes de recompensa orientadas a velocidad o estabilidad.
- Docencia y divulgación en robótica de bajo coste: demostrar el ciclo completo de entrenamiento y despliegue en un cuadrúpedo asequible con hardware abierto.
- Validación de infraestructura de políticas: comprobar el funcionamiento del cargador de manifiestos schema 2 y del pipeline ONNX del demonio robotctl antes de desplegar políticas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento aportado por el autor es el tiempo de finalización de aproximadamente 1,5 a 1,6 segundos en sus propias pruebas, sin especificar la longitud ni las condiciones exactas del recorrido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio reporta 0.0 GB y se trata de una política ONNX pequeña, por lo que la huella de memoria debería ser mínima, pero no se confirma en la información.
- GPU recomendadas: no disponibles para inferencia; para reentrenar, el autor emplea entrenamiento con GPU (2048 entornos paralelos) sin especificar modelo.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del artefacto es plausible, pero no hay dato que lo respalde.
- Opciones de despliegue: ONNX Runtime a través del demonio robotctl del robot microduck; otras opciones no disponibles.
- Latencia y throughput: frecuencia de control de 50 Hz (periodo de 20 ms); latencia real y throughput no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas del reto microduck ni datos comparativos de parámetros, contexto o rendimiento frente a alternativas.

## Limitaciones y advertencias

- Es una política específica para el robot microduck sobre rollers; no es transferible a otros robots ni a otras configuraciones de locomoción sin reentrenamiento.
- No es un modelo de lenguaje: no procesa texto, no responde a instrucciones en lenguaje natural y no tiene capacidades cognitivas.
- Licencia no disponible: no puede asumirse permiso de uso comercial sin consultar al autor.
- Idiomas no disponibles: sin relevancia para esta categoría de modelo.
- El entrenamiento no es bit-reproducible entre máquinas; los pesos publicados no pueden regenerarse de forma idéntica.
- El rendimiento reportado (1,5 a 1,6 segundos) procede de las pruebas del propio autor, sin protocolo de evaluación independiente ni condiciones documentadas.
- El repositorio presenta 31 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- Al ser una política perpetua, requiere un mecanismo externo de parada; un fallo en el bucle de control puede mantener la marcha activa de forma indefinida.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual de modelos generativos; el riesgo equivalente es un comportamiento fuera de distribución ante observaciones no vistas durante el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-roller-sprint-2m-roller-2-o
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack (Microduck Arena): https://www.imundo.ch/quackpack/
