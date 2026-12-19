# cagataydev/microduck-ma-046-kaleidoscope

## Resumen

Kaleidoscope (identificador `cagataydev/microduck-ma-046-kaleidoscope`) es un controlador multiagente entrenado con aprendizaje por refuerzo para coordinar un equipo de cuatro robots MicroDuck en simulacion MuJoCo. Lo desarrolla el usuario cagataydev como la entrega numero 46 de 50 de la coleccion MicroDuck Multi Agent, y se presenta como la pieza final de la serie. El modelo parte del checkpoint `cagataydev/microduck-team-crossing` y anade un planificador de rutas compartido que asigna un arco y un instante de salida a cada robot en cada punto de control.

La tarea consiste en que los cuatro robots ejecuten una coreografia en tres fases: pasar de una formacion en fila a un cuadrado, rotar el cuadrado y terminar en rombo, todo ello sin colisiones entre robots y manteniendo la verticalidad. El actor es una politica compartida entre los cuatro robots que ajusta rumbo y velocidad a 2,5 Hz, mientras que una marcha congelada (Pollen VelStand) traduce esas decisiones en objetivos articulares a 50 Hz sobre un simulador que corre a 200 Hz.

Su relevancia es acotada pero clara: sirve como referencia reproducible de coordinacion multirobot con MAPPO guiado por planificador, con evaluacion sobre 16 semillas fijas y artefactos publicados (actor, critico, codigo fuente, informes de puntuacion y trazas). No es un modelo de lenguaje ni tiene relacion con tareas de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica actor-critico (MAPPO) con planificador de rutas compartido; actor compartido entre 4 robots, critico centralizado solo en entrenamiento |
| Parametros totales | no disponible (el actor se distribuye como `actor.npz` en NumPy; el critico como `critic.pt`) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; el actor observa el objetivo en un marco de ruta local, su propio movimiento, posiciones y velocidades relativas de tres companeros, sus vectores de objetivo anunciados y un reloj de fase |
| Tipos de cuantizacion | no disponible; el actor se exporta en `.npz` y el runtime usa ONNX Runtime 1.32 |
| Idiomas soportados | no aplica (controlador de robots, no modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `actor.npz` (NumPy, cargado con `allow_pickle=False`), `critic.pt` (PyTorch) y `velstand.onnx` (ONNX Runtime) para la marcha |

## Arquitectura y entrenamiento

El sistema sigue un esquema MAPPO (Multi-Agent PPO) con actor compartido y critico centralizado. Cada robot observa su objetivo en un marco de ruta local, su propio estado de movimiento, las posiciones y velocidades relativas de sus tres companeros, los vectores de objetivo que estos anuncian y el reloj de fase de la coreografia. Durante el entrenamiento, el critico central ve las cuatro poses, velocidades y metas. El actor emite consignas de rumbo y ritmo a 2,5 Hz; un rastreador de rumbo y la marcha congelada Pollen VelStand las convierten en objetivos articulares a 50 Hz, y MuJoCo simula a 200 Hz con retardo de servo y holgura mecanica.

La version seleccionada, denominada Guided MAPPO, se entreno durante 14 actualizaciones con 12 mundos de cuatro robots por actualizacion. El planificador compartido asigna a cada robot un arco y un instante de liberacion en cada punto de control, y el actor aprende ajustes locales de rumbo y ritmo sobre esas trayectorias. La red reutiliza las capas ocultas de Team Crossing con una cabeza de salida inicializada a cero. La seleccion del checkpoint uso ocho semillas de validacion independientes, ordenando primero por equipos que completan la tarea y despues por contactos, estabilidad, llegadas y error. La primera pasada del actor se entreno durante 24 actualizaciones sin planificador y obtuvo 0/16 equipos completados.

La recompensa de entrenamiento combina progreso del equipo, puntos de control superados, separacion entre robots y equilibrio. La aleatorizacion fisica cubre friccion del suelo entre 0,80 y 1,13, tension de alimentacion entre 7,18 y 7,82 V, y variacion aleatoria de posicion inicial, marcas, rumbo y retardo de motor.

## Capacidades

- Coordinacion multiagente de cuatro robots con una unica politica compartida por parametros.
- Ejecucion de coreografias secuenciales con tres puntos de control y plazos temporales (6,8 s, 16,8 s y 22,8 s).
- Mantenimiento de separacion entre robots: un solo contacto entre robots invalida la ejecucion completa.
- Control de estabilidad: el eje vertical muestreado del tronco debe permanecer por encima de 0,75.
- Ajuste local de rumbo y ritmo a 2,5 Hz sobre trayectorias planificadas.
- Observacion de intenciones de companeros mediante vectores de objetivo anunciados.
- Reproduccion determinista de episodios con semilla fija y grabacion de poses.
- No dispone de generacion de texto, codigo, vision, audio, tool calling ni razonamiento simbolico.

## Casos de uso

- Validacion de algoritmos de coordinacion multirobot: el paquete incluye `report.json`, `trials.json` y `episode.json`, de modo que un investigador puede reproducir la comparativa de 16 semillas (83100-83115) y verificar que el planificador guiado supera a la politica original.
- Estudio de planificacion mas aprendizaje: la comparacion entre "Planner alone" (16/16 equipos, 0 contactos, 4,3 cm de error medio peor) y "Guided MAPPO" (15/16, 1 contacto, 4,3 cm) permite analizar cuanto aporta realmente el aprendizaje sobre el planificador, un punto que la propia model card advierte que no debe darse por hecho en caso de empate.
- Formacion de enjambres en simulacion: la coreografia de fila a cuadrado, rotacion y rombo es un banco de pruebas para algoritmos de formacion con restricciones de no colision y plazos.
- Pruebas de robustez frente a aleatorizacion fisica: el rango de friccion y tension y los retardos de motor permiten evaluar politicas bajo incertidumbre de actuacion antes de trasladar nada a hardware.
- Generacion de datos sinteticos de trayectorias: el registro de poses a 25 fps sirve para alimentar aprendices por imitacion o para construir conjuntos de demostraciones multiagente.
- Docencia y divulgacion de RL multiagente: el flujo completo (entrenamiento MAPPO, evaluacion con semillas fijas, artefactos en NumPy y ONNX) es replicable en una maquina sin GPU de gama alta, dado que la simulacion es de robots pequenos.
- Integracion en pipelines de simulacion: el runtime (MuJoCo 4.2, NumPy 2.5.5, ONNX Runtime 1.32) se puede invocar desde Python con `multi_guide.guided_play(Path("."), 46, 1, weights, record=True)` para generar demos automatizadas.

## Benchmarks y rendimiento

Resultados sobre 16 semillas mantenidas fuera del entrenamiento (83100-83115), con aleatorizacion fisica y plazos:

| Controlador | Equipos completados | Ejecuciones con contacto | Verticalidad | Error medio peor |
|---|---:|---:|---:|---:|
| Guided MAPPO | 15/16 | 1 | 16/16 | 4,3 cm |
| Primera pasada MAPPO | 0/16 | 16 | 16/16 | 5,3 cm |
| Solo planificador | 16/16 | 0 | 16/16 | 4,3 cm |
| Team Crossing original | 0/16 | 16 | 16/16 | 7,7 cm |
| Direccionamiento independiente | 5/16 | 11 | 16/16 | 5,3 cm |

El error peor es la mayor distancia de cualquier robot a su marca en el instante del plazo, promediada sobre las ejecuciones. La model card advierte explicitamente de que un empate no demuestra que el entrenamiento haya mejorado el rendimiento, y que la comparativa incluye la alternativa aunque ambas puntuaciones empaten. El episodio de demostracion (semilla 1) dura 22,8 s con los cuatro robots llegando a todos los puntos de control; se observo un fallo de equipo en 1 de las 16 ejecuciones evaluadas.

## Requisitos de hardware

- No se publican requisitos de VRAM. El actor es una red pequena exportada en `.npz` y ejecutable con NumPy y ONNX Runtime, por lo que la inferencia es viable en CPU.
- No se especifican GPU recomendadas; el cuello de botella es la simulacion MuJoCo a 200 Hz, no la politica a 2,5 Hz.
- Cabe en cualquier GPU de consumo e incluso en equipos sin GPU, aunque no hay cifras publicadas de latencia ni de throughput.
- Opciones de despliegue documentadas: Python con NumPy 2.5.5, ONNX Runtime 1.32 y MuJoCo 4.2, cargando `actor.npz` con `allow_pickle=False` y colocando la marcha `velstand.onnx` en el directorio del codigo extraido.
- No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Se advierte de que diferencias de coma flotante entre maquinas pueden alterar los contactos y, por tanto, el resultado de una ejecucion.

## Comparativa con modelos similares

| Modelo | Tipo | Equipos completados (16 semillas) | Contactos | Error medio peor | Licencia |
|---|---|---:|---:|---:|---|
| Kaleidoscope (Guided MAPPO) | Actor MAPPO + planificador | 15/16 | 1 | 4,3 cm | no disponible |
| Primera pasada MAPPO (mismo repo) | Actor MAPPO sin planificador | 0/16 | 16 | 5,3 cm | no disponible |
| Team Crossing original | Actor base | 0/16 | 16 | 7,7 cm | no disponible |
| Solo planificador | Planificador sin aprendizaje | 16/16 | 0 | 4,3 cm | no disponible |
| Direccionamiento independiente | Linea base heuristica | 5/16 | 11 | 5,3 cm | no disponible |

No se dispone de comparacion con controladores multiagente de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Es un coordinador exclusivamente de simulacion: depende de posiciones del simulador, de las intenciones anunciadas por los companeros y de objetivos sincronizados. No hay muestras de Bluetooth, ensayos en hardware ni comandos reales.
- El actor no debe colocarse en una ranura de marcha individual; esta pensado para el rol de coordinacion.
- La licencia no esta disponible, por lo que no puede asumirse permiso de uso comercial sin consultar al autor.
- El planificador por si solo iguala o supera al controlador guiado en la evaluacion (16/16 frente a 15/16, cero contactos frente a uno), de modo que el beneficio del componente aprendido no esta demostrado con estos datos.
- Un solo contacto entre robots o una verticalidad igual o inferior a 0,75 invalida toda la ejecucion, lo que hace el criterio de exito muy estricto y sensible a perturbaciones.
- La reproducibilidad no es exacta entre maquinas por diferencias de coma flotante que pueden cambiar los contactos.
- El entrenamiento es corto (14 actualizaciones, 12 mundos por actualizacion), lo que limita la generalizacion mas alla de las condiciones de aleatorizacion declaradas.
- No hay informacion sobre sesgos, idiomas ni alucinacion porque el modelo no procesa lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-046-kaleidoscope
- Modelo base: https://huggingface.co/cagataydev/microduck-team-crossing
- Coleccion MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Marcha Pollen VelStand: https://huggingface.co/pollen-robotics/microduck-policies
- Reproduccion en video: https://huggingface.co/cagataydev/microduck-ma-046-kaleidoscope/resolve/main/replay.mp4
- Actor: https://huggingface.co/cagataydev/microduck-ma-046-kaleidoscope/blob/main/actor.npz
- Critico: https://huggingface.co/cagataydev/microduck-ma-046-kaleidoscope/blob/main/critic.pt
- Codigo fuente: https://huggingface.co/cagataydev/microduck-ma-046-kaleidoscope/blob/main/source.tar.gz
- Informe de puntuacion: https://huggingface.co/cagataydev/microduck-ma-046-kaleidoscope/blob/main/report.json
- Ensayos emparejados: https://huggingface.co/cagataydev/microduck-ma-046-kaleidoscope/blob/main/trials.json
- Poses del episodio: https://huggingface.co/cagataydev/microduck-ma-046-kaleidoscope/blob/main/episode.json
- Ejecucion original: https://huggingface.co/cagataydev/microduck-ma-046-kaleidoscope/tree/10425fbcfec4ddc9e8fac7f805a0527a1a019011
