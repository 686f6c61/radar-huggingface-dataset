# GinDuck/microduck-hill-climb-1m5-hill-2-i

## Resumen

microduck-hill-climb-1m5-hill-2-i es una política de control entrenada por refuerzo (reinforcement learning) para el robot cuadrúpedo de bajo coste microduck, desarrollado por Pollen Robotics. No es un modelo de lenguaje: es un checkpoint de una política de locomoción que permite al robot subir una rampa de 1,5 metros de altura. El autor del modelo es el usuario GinDuck, que lo publica como parte de sus experimentos en la competición Microduck Arena.

El modelo se distribuye como un fichero ONNX autocontenido (`policy.onnx`) con el normalizador de observaciones ya integrado, acompañado de un `manifest.json` que sigue el esquema 2 del manifiesto de políticas de microduck. La política es de tipo "perpetuo": una vez cargada en una ranura del daemon `robotctl`, ejecuta una marcha de forma continua hasta que se le indique lo contrario, a 50 Hz.

Su relevancia es acotada y muy específica: sirve como ejemplo reproducible de entrenamiento de locomoción con refuerzo en simulación (entorno Mjlab) y como política lista para desplegar en hardware real del microduck. El repositorio ocupa 0.0 GB (esencialmente el ONNX y el manifiesto), tiene 29 descargas y ningún "like", lo que sitúa el modelo en el ámbito de los experimentos comunitarios más que en el de un artefacto de producción consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control entrenada por reinforcement learning (red neuronal exportada a ONNX); arquitectura interna no especificada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (observación de 61 dimensiones por paso) |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX, sin variantes de cuantización publicadas) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red (número de capas, anchura, tipo de capa). Lo que sí se especifica es la interfaz: la política consume una observación de 61 dimensiones y produce 14 acciones, ejecutándose a 50 Hz. El normalizador de observaciones está "horneado" dentro de `policy.onnx`, de modo que la política recibe observaciones en crudo. Es una política perpetua, pensada para ejecutarse de forma continua como una marcha cargada en una ranura de política del daemon.

El entrenamiento se realizó con el entorno `Mjlab-HillClimb1m5-MicroDuck`, del repositorio `pollen-robotics/microduck-challenges` (rama `race-2`, commit `b44f7ffc9`), sobre la base `mjlab-microduck 0.1.0 @ 1efd853be`. Se usaron 4096 entornos en paralelo, hasta 3000 iteraciones del agente y semilla 1, con registro en TensorBoard y nombre de ejecución `hill-2`. El checkpoint publicado es el 250, correspondiente a una fase temprana del entrenamiento. El autor advierte que el entrenamiento con RL en GPU no es bit-reproducible entre máquinas: repetir el mismo comando con la misma semilla produce una política comparable, no los mismos pesos. La receta de entrenamiento es compartida con el usuario TheSauceman.

## Capacidades

- Locomoción cuadrúpeda: ejecuta una marcha que permite al robot subir una rampa de 1,5 metros de altura; según el autor, alcanzó la cima en las cinco pruebas realizadas.
- Control continuo a 50 Hz con 14 acciones de salida y 61 dimensiones de observación.
- Política perpetua: se ejecuta de forma indefinida hasta que se le ordena detenerse, sin episodios ni reinicios implícitos.
- Integración con el daemon de microduck mediante `robotctl policy load <slot>`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades multilingües: es exclusivamente un controlador motor.

## Casos de uso

- Demostración de escalada en rampa: cargar la política en una ranura del robot y dejar que suba una rampa de 1,5 m; es el escenario para el que fue entrenada y validada en cinco pruebas.
- Reproducción de experimentos de RL: sirve como referencia para comparar recetas de entrenamiento en el entorno `Mjlab-HillClimb1m5-MicroDuck` con la misma configuración (4096 entornos, semilla 1, 3000 iteraciones).
- Punto de partida para ajuste fino: al ser un checkpoint temprano (iteración 250), puede usarse como inicialización para continuar el entrenamiento hacia políticas más robustas.
- Docencia y divulgación en robótica: ejemplo concreto de pipeline completo simulación-a-realidad (entrenamiento en Mjlab, exportación a ONNX, despliegue en hardware) para cursos o talleres.
- Pruebas de integración del daemon: validar el flujo de carga de políticas, el esquema 2 del manifiesto y el manejo del normalizador embebido en `policy.onnx`.
- Participación en la Microduck Arena: usar la política como entrada para comparar resultados y recompensas frente a otras políticas de la competición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es cualitativo: la política alcanzó la cima de la rampa en las cinco pruebas realizadas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0.0 GB y la política se ejecuta en el propio robot, por lo que el requisito de cómputo es mínimo.
- GPU recomendadas: no aplica para inferencia en el robot; para reentrenar, la receta usa 4096 entornos en paralelo, lo que requiere una GPU de gama alta (modelo concreto no especificado en la model card).
- ¿Cabe en GPU de consumo? La inferencia se ejecuta en el hardware del microduck, no en una GPU. El entrenamiento con 4096 entornos paralelos probablemente no cabe en GPU de consumo, aunque no se aporta el dato.
- Opciones de despliegue: runtime ONNX en el robot, cargado mediante `robotctl policy load <slot>`; para entrenamiento, el pipeline `uv` del repositorio `microduck-challenges`.
- Latencia y throughput: la política se ejecuta a 50 Hz (periodo de 20 ms por paso); no se publican cifras de latencia adicionales.

## Comparativa con modelos similares

No se dispone de información sobre otras políticas de la misma categoría (microduck, escalada de rampa) en la información proporcionada. El autor menciona una receta compartida con TheSauceman y la existencia de una competición (Microduck Arena) con múltiples políticas, pero no se aportan datos comparativos de parámetros, contexto ni rendimiento.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-hill-climb-1m5-hill-2-i | no disponible | no aplica (obs. 61-D) | 5/5 subidas exitosas (autor) | no disponible | Hugging Face |
| Alternativas de la Microduck Arena | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un checkpoint temprano (iteración 250 de 3000): su robustez fuera de las condiciones de prueba no está documentada.
- Entrenado para una tarea concreta (subir una rampa de 1,5 m); no se garantiza su comportamiento en terrenos, pendientes o cargas distintas.
- La validación se limita a cinco pruebas del propio autor; no hay evaluación independiente.
- El entrenamiento no es bit-reproducible: los pesos publicados no pueden regenerarse exactamente.
- Licencia no disponible: no se puede confirmar si se permite uso comercial o modificación; conviene contactar con el autor antes de usarla en producción.
- No hay información sobre sesgos, alucinaciones ni limitaciones de idioma porque el modelo no procesa lenguaje.
- Depende del daemon y del esquema 2 del manifiesto de políticas de microduck; cambios de versión del daemon podrían romper la compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-hill-climb-1m5-hill-2-i
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Proyecto microduck: https://github.com/pollen-robotics/microduck
- Microduck Arena (app QuackPack, de iMundo): https://www.imundo.ch/quackpack/
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa)
