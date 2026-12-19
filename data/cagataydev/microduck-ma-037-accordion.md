# cagataydev/microduck-ma-037-accordion

## Resumen

Accordion es un controlador de coordinacion multi-agente entrenado con MAPPO (Multi-Agent PPO) para un equipo de cuatro robots MicroDuck en simulacion MuJoCo. Forma parte de la coleccion MicroDuck Multi Agent del autor cagataydev y ocupa la posicion 37 de 50 de dicha coleccion. Su tarea consiste en ejecutar una coreografia de "acordeon": estirar un eje mientras el otro se contrae y despues restaurar la formacion cuadrada, pasando por marcas interiores y exteriores sincronizadas con un reloj compartido.

El modelo es un actor compartido entre los cuatro robots (politica parametrizada de forma comun) que ajusta rumbo y ritmo a 2,5 Hz, apoyandose en una marcha congelada (Pollen VelStand) que traduce esas decisiones a consignas articulares a 50 Hz dentro de MuJoCo a 200 Hz. Se inicializa desde el modelo Team Crossing y se refina en una segunda pasada con un planificador de rutas compartido que asigna arcos y tiempos de liberacion a cada robot.

Su relevancia es acotada pero clara: demuestra que un coordinador aprendido puede superar a la politica base en tareas de formacion con restricciones de contacto y plazos estrictos (16/16 ejecuciones superadas frente a 4/16 de Team Crossing), aunque se trata de un artefacto de investigacion en simulacion, sin validacion en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica actor-critico MAPPO (actor compartido entre 4 robots; critic central solo en entrenamiento) |
| Parametros totales | no disponible (pesos en `actor.npz` y `critic.pt`; el repositorio ocupa 0.0 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (observaciones por paso; ventana temporal no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | NumPy `.npz` (actor) y PyTorch `.pt` (critic); runtime con ONNX Runtime para la marcha VelStand |

## Arquitectura y entrenamiento

El sistema es un controlador jerarquico de dos niveles. En el nivel superior, un actor MAPPO compartido observa, para cada robot, su objetivo en un marco de ruta local, su propio movimiento, las posiciones y velocidades relativas de tres companeros, los vectores de objetivo anunciados por estos y el reloj de fase; emite ajustes de rumbo y ritmo a 2,5 Hz. Un critico central ve las cuatro poses, velocidades y metas durante el entrenamiento. En el nivel inferior, un rastreador de rumbo y la marcha congelada Pollen VelStand convierten esas decisiones en consignas articulares a 50 Hz, mientras MuJoCo simula a 200 Hz con retardo de servo y holgura mecanica.

El entrenamiento consta de dos pasadas. La primera entrena el actor durante 24 actualizaciones partiendo de Team Crossing, con nuevas entradas inicialmente a peso cero. La segunda entrena 14 actualizaciones con un planificador de rutas compartido que asigna un arco y un tiempo de liberacion por robot en cada checkpoint, reutilizando las capas ocultas de Team Crossing y una cabeza de salida inicializada a cero; cada actor aprende ajustes locales de rumbo y ritmo. La seleccion entre versiones usa ocho semillas de validacion independientes, ordenando por pases de equipo, contactos, estabilidad, llegadas y error con bonificacion de espaciado. Cada actualizacion emplea 12 mundos de cuatro robots con friccion de suelo 0,80-1,13, suministro 7,18-7,82 V y aleatorizacion de inicio, marcas, rumbo y retardo de motor.

## Capacidades

- Coordinacion de formacion para cuatro robots en simulacion MuJoCo, con coreografia de estiramiento y contraccion de ejes.
- Seguimiento de checkpoints con plazos estrictos: cada robot debe estar a menos de 8,5 cm de su marca en el instante debido.
- Evitacion de contacto entre robots: un solo contacto o una inclinacion del eje vertical del tronco igual o inferior a 0,75 hace fallar la ejecucion completa.
- Observacion de intenciones de companeros (vectores de objetivo anunciados) y sincronizacion mediante reloj de fase compartido.
- Ajuste local de rumbo y ritmo sobre una marcha congelada, sin aprendizaje de la locomocion en si.
- No soporta tool calling, agentes conversacionales, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Investigacion en aprendizaje por refuerzo multi-agente: banco de pruebas reproducible para comparar MAPPO guiado con planificador frente a politicas sin planificador, con 16 semillas fijas (83100-83115) y metricas de pases, contactos, estabilidad y error.
- Estudio de coordinacion con intenciones comunicadas: el modelo consume los vectores de objetivo anunciados por los companeros, lo que permite analizar como la comunicacion explicita de metas afecta a la evitacion de colisiones.
- Validacion de planificadores jerarquicos: la comparacion entre "Guided MAPPO" y "Planner alone" (ambos 16/16 y 4,6 cm de error medio peor) sirve para medir cuanto aporta el aprendizaje frente a una planificacion pura de arcos y tiempos.
- Formacion de enjambres en simulacion: la coreografia de cuatro robots con marcas interiores y exteriores es un caso de estudio para tareas de reconfiguracion geometrica con restricciones de seguridad.
- Benchmark de robustez a aleatorizacion fisica: el entrenamiento con friccion, tension y retardos variables permite evaluar la sensibilidad de controladores a perturbaciones de dominio.
- Reproduccion de demos y analisis de trayectorias: el script `multi_guide.guided_play(Path("."), 37, 1, weights, record=True)` genera la reproduccion de la coreografia y las poses del episodio para inspeccion visual.

## Benchmarks y rendimiento

Resultados en 16 ejecuciones retenidas (semillas 83100-83115, con aleatorizacion fisica y plazos):

| Controlador | Pases de equipo | Ejecuciones con contacto | Erguido | Error medio peor |
|---|---:|---:|---:|---:|
| Guided MAPPO | 16/16 | 0 | 16/16 | 4,6 cm |
| First MAPPO pass | 16/16 | 0 | 16/16 | 5,4 cm |
| Planner alone | 16/16 | 0 | 16/16 | 4,6 cm |
| Original Team Crossing | 4/16 | 1 | 16/16 | 10,8 cm |
| Independent steering | 15/16 | 0 | 16/16 | 5,7 cm |

El error peor se define como la mayor distancia de cualquier robot a su marca en el instante debido, promediada sobre las ejecuciones. El autor advierte de que un empate no demuestra que el entrenamiento haya mejorado el rendimiento, y que diferencias de coma flotante entre maquinas pueden alterar los contactos.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y los pesos son un `actor.npz` y un `critic.pt` de red pequena, por lo que la inferencia es viable en CPU.
- GPU recomendadas: no se especifican; el runtime declarado (MuJoCo 4.2, NumPy 2.5.5, ONNX Runtime 1.32) no exige GPU.
- GPU de consumo: si, cualquier equipo capaz de ejecutar MuJoCo y ONNX Runtime en CPU.
- Opciones de despliegue: script Python con `multi_guide.guided_play`, MuJoCo 4.2 para la simulacion y ONNX Runtime 1.32 para la marcha VelStand (`velstand.onnx` debe colocarse en el directorio extraido del codigo fuente).
- Latencia y throughput: la reproduccion de la coreografia dura 20,8 s a 25 fps; no se publican cifras de latencia por paso ni de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Pases de equipo (16 semillas) | Contactos | Error medio peor | Licencia |
|---|---|---:|---:|---:|---|
| Accordion (Guided MAPPO) | Coordinador MAPPO + planificador | 16/16 | 0 | 4,6 cm | no disponible |
| First MAPPO pass (misma tarea) | MAPPO sin planificador | 16/16 | 0 | 5,4 cm | no disponible |
| Planner alone | Planificador de arcos sin aprendizaje | 16/16 | 0 | 4,6 cm | no disponible |
| Original Team Crossing | Politica base de la que se parte | 4/16 | 1 | 10,8 cm | no disponible |
| Independent steering | Direccionamiento independiente por robot | 15/16 | 0 | 5,7 cm | no disponible |

## Limitaciones y advertencias

- Es un coordinador exclusivamente de simulacion: depende de posiciones del simulador, intenciones de companeros y objetivos sincronizados; no hay muestras de Bluetooth, pruebas en mundo real ni comandos de hardware.
- El actor no debe usarse en un slot de marcha individual: esta disenado para la coordinacion del equipo, no para la locomocion de un robot aislado.
- Requiere la marcha congelada Pollen VelStand (`velstand.onnx`) y versiones fijadas de MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32; diferencias de coma flotante entre maquinas pueden cambiar los contactos y, por tanto, el resultado de una ejecucion.
- La licencia no esta declarada, por lo que no se puede asumir uso comercial sin consultar al autor.
- La seleccion de la version final usa solo ocho semillas de validacion, y el propio autor senala que un empate con el planificador puro no demuestra mejora por aprendizaje.
- No hay datos de sesgo, alucinacion ni cobertura idiomatica porque no es un modelo de lenguaje; las limitaciones relevantes son de dominio (simulacion, cuatro robots, coreografia concreta).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-037-accordion
- Modelo base (Team Crossing): https://huggingface.co/cagataydev/microduck-team-crossing
- Coleccion MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Reproduccion de la demo: https://huggingface.co/cagataydev/microduck-ma-037-accordion/resolve/main/replay.mp4
- Marcha Pollen VelStand: https://huggingface.co/pollen-robotics/microduck-policies
- Run original (revision): https://huggingface.co/cagataydev/microduck-ma-037-accordion/tree/1caa25d31fadd8cdb9010e388525260fbba6dfab
