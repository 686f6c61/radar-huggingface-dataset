# cagataydev/microduck-ma-035-split-switch

## Resumen

Split Switch es un controlador de coordinación multiagente entrenado para el robot bípedo MicroDuck de Pollen Robotics. Forma parte de la colección MicroDuck Multi Agent del autor cagataydev (posición 35 de 50) y se especializa en una tarea coreográfica concreta: cuatro robots deben separarse en parejas, intercambiar el liderazgo de cada lado y volver a una formación asignada, pasando por dos checkpoints en 15,2 segundos sin colisiones ni caídas.

El modelo se entrena mediante MAPPO (Multi-Agent PPO) con un actor compartido entre los cuatro robots y un crítico centralizado que solo interviene durante el entrenamiento. La versión seleccionada, Guided MAPPO, combina un planificador de rutas compartido que asigna un arco y un instante de liberación a cada robot en cada checkpoint con un ajuste local aprendido de rumbo y cadencia a 2,5 Hz, apoyado en la marcha congelada VelStand de Pollen Robotics que traduce esas decisiones a consignas articulares a 50 Hz.

Su relevancia es metodológica: documenta de forma reproducible una comparación controlada entre una política aprendida, una política guiada por planificador y varios controles (planificador puro, política original de Team Crossing y dirección independiente) sobre los mismos 16 seeds con aleatorización física, lo que permite evaluar si el aprendizaje aporta algo más allá del planificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política actor-crítico MAPPO (actor compartido entre 4 robots, crítico centralizado en entrenamiento); red oculta heredada de Team Crossing con cabeza de salida inicializada a cero |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; observaciones por paso a 2,5 Hz) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (controlador robótico, sin entrada ni salida de texto) |
| Licencia | No disponible |
| Formato de pesos | `actor.npz` (NumPy, cargar con `allow_pickle=False`), `critic.pt` (PyTorch), `velstand.onnx` (gait externo), `source.tar.gz` |

## Arquitectura y entrenamiento

El sistema es un controlador jerárquico de dos niveles. El actor opera a 2,5 Hz y ajusta rumbo y cadencia de cada robot; un rastreador de rumbo junto con la marcha congelada Pollen VelStand convierte esas decisiones en objetivos articulares a 50 Hz, mientras MuJoCo simula a 200 Hz con retardo de servo y holgura mecánica. Cada pato observa su objetivo en un marco de ruta local, su propio movimiento, las posiciones y velocidades relativas de sus tres compañeros, los vectores de objetivo anunciados por estos y el reloj de fase. El crítico central ve las cuatro poses, velocidades y metas durante el entrenamiento.

El entrenamiento parte de la política de Team Crossing con las nuevas entradas inicialmente a peso cero. La primera pasada del actor se entrenó durante 24 actualizaciones; la alternativa guiada se entrenó durante 14 actualizaciones con un planificador de rutas compartido que asigna un arco y un instante de liberación por pato en cada checkpoint, usando las capas ocultas de Team Crossing y una cabeza de salida inicializada a cero. La versión seleccionada (Guided MAPPO) corresponde a la actualización 5 de 14, con 12 mundos de cuatro robots por actualización. La selección se hizo con ocho seeds de validación separados, ordenando por pases de equipo y después por contactos, estabilidad, llegadas y error con bonificación de espaciado. La recompensa combina progreso del equipo, checkpoints superados, separación y equilibrio.

## Capacidades

- Coordinación multiagente de cuatro robots bípedos en simulación MuJoCo con un único actor compartido por parámetros.
- Ejecución de coreografías con checkpoints temporizados: separación en parejas, intercambio de líder y recuperación de formación.
- Ajuste local de rumbo y cadencia a 2,5 Hz sobre una marcha congelada preentrenada (Pollen VelStand).
- Tolerancia a aleatorización física: fricción del suelo 0,80–1,13, tensión de alimentación 7,18–7,82 V, posición inicial, marcas, rumbo y retardo de motor aleatorizados.
- Observación de intenciones de compañeros (vectores de objetivo anunciados) y reloj de fase compartido.
- No incluye visión, audio, generación de texto, tool calling ni razonamiento multi-paso en el sentido de un LLM.
- No está diseñado para ocupar una ranura individual de marcha: es un coordinador de equipo.

## Casos de uso

- Investigación en aprendizaje por refuerzo multiagente: el repositorio incluye `report.json`, `trials.json` y `episode.json` para reproducir la comparación entre Guided MAPPO, el primer pase de MAPPO, el planificador solo, Team Crossing original y dirección independiente sobre los seeds 83100–83115.
- Estudio de planificador más política residual: sirve como caso de referencia para medir cuánto aporta el ajuste aprendido cuando ya existe un planificador de rutas que asigna arcos y tiempos de liberación.
- Evaluación de robustez física en simulación: los rangos de fricción, tensión y retardo de motor permiten probar políticas bajo incertidumbre de contacto antes de transferir a hardware.
- Coreografía de espectáculo robótico: la tabla de posiciones nominales por tiempo (0,0 s, 4,4 s y 15,2 s) define una secuencia reproducible con tolerancia de 8,5 cm por marca.
- Benchmark de coordinación con evitación de colisiones: el criterio de fallo (un solo contacto entre patos o eje vertical del tronco ≤ 0,75) lo convierte en una prueba estricta de separación espacial.
- Reproducción de demos: `multi_guide.guided_play(Path("."), 35, 1, weights, record=True)` regenera el replay de 15,2 s a 25 fps con el seed 1, útil para validar instalaciones de MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32.

## Benchmarks y rendimiento

Evaluación sobre 16 seeds retenidos (83100–83115), con aleatorización física y plazos idénticos. El error peor es la mayor distancia a cualquier marca en su instante de vencimiento, promediada entre ejecuciones.

| Controlador | Pases de equipo | Ejecuciones con contacto | Erguidos | Error peor medio |
|---|---:|---:|---:|---:|
| Guided MAPPO | 16/16 | 0 | 16/16 | 4,4 cm |
| Primer pase de MAPPO | 3/16 | 13 | 15/16 | 6,9 cm |
| Planificador solo | 16/16 | 0 | 16/16 | 4,3 cm |
| Team Crossing original | 0/16 | 16 | 16/16 | 9,8 cm |
| Dirección independiente | 0/16 | 16 | 16/16 | 5,2 cm |

El autor advierte explícitamente de que un empate no demuestra que el entrenamiento haya mejorado el rendimiento: el planificador solo iguala a Guided MAPPO en pases (16/16) y obtiene un error peor medio ligeramente inferior (4,3 cm frente a 4,4 cm). No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- No requiere GPU para inferencia: el actor se carga como `actor.npz` con NumPy y el despliegue usa ONNX Runtime 1.32 para la marcha VelStand.
- El cuello de botella es la simulación MuJoCo a 200 Hz con cuatro robots, no la red neuronal; el actor solo se evalúa a 2,5 Hz.
- GPU recomendadas: no disponible. Cualquier CPU moderna es suficiente para la inferencia; el entrenamiento MAPPO con 12 mundos de cuatro robots por actualización se beneficia de GPU, pero no se especifica modelo.
- Cabe en cualquier equipo de consumo, incluidos portátiles sin GPU dedicada.
- Opciones de despliegue: script Python del archivo `source.tar.gz` con MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32; no hay soporte para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponible. El replay de referencia se graba a 25 fps y el episodio dura 15,2 s.
- Requisito operativo: colocar `velstand.onnx` en el directorio extraído del código fuente.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Split Switch (Guided MAPPO) | Coordinador multiagente MAPPO | No disponible | No aplica | 16/16 pases, 0 contactos, 4,4 cm | No disponible | Hugging Face, repo de 0,0 GB |
| Team Crossing original | Coordinador multiagente base | No disponible | No aplica | 0/16 pases, 16 contactos, 9,8 cm | No disponible | Hugging Face (modelo base) |
| Planificador solo | Planificador de rutas sin aprendizaje | No aplica | No aplica | 16/16 pases, 0 contactos, 4,3 cm | No disponible | Incluido como control en la evaluación |
| Pollen VelStand | Política de marcha bípeda congelada | No disponible | No aplica | No evaluado en esta tarea | No disponible | Hugging Face (pollen-robotics/microduck-policies) |

La comparación relevante no es frente a otros modelos de lenguaje, sino frente a los controles del propio autor: el planificador solo iguala en pases al controlador aprendido, mientras que la política base sin guía falla por completo (0/16) y la dirección independiente también (0/16) con contacto en todas las ejecuciones.

## Limitaciones y advertencias

- Es un coordinador de simulación: depende de posiciones del simulador, intenciones anunciadas por los compañeros y objetivos sincronizados. No hay muestras de Bluetooth, pruebas en mundo real ni comandos de hardware.
- El actor no debe usarse en una ranura individual de marcha; está entrenado para la tarea de equipo de cuatro robots.
- Las diferencias de coma flotante entre máquinas pueden cambiar los contactos y, por tanto, el resultado de una ejecución.
- El planificador solo obtiene los mismos 16/16 pases y un error peor medio menor (4,3 cm frente a 4,4 cm), por lo que la contribución del aprendizaje en esta tarea no está demostrada de forma concluyente.
- La evaluación se limita a 16 seeds retenidos y a una única coreografía; no hay datos de generalización a otras formaciones, números de robots o terrenos.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- El repositorio ocupa 0,0 GB según Hugging Face, pero el código fuente y los artefactos de evaluación están en archivos separados (`source.tar.gz`, `report.json`, `trials.json`, `episode.json`) que deben descargarse aparte.
- Sin datos de sesgos, alucinación o cobertura lingüística porque no es un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-035-split-switch
- Colección MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Modelo base Team Crossing: https://huggingface.co/cagataydev/microduck-team-crossing
- Políticas MicroDuck de Pollen Robotics: https://huggingface.co/pollen-robotics/microduck-policies
- Replay de la demo: https://huggingface.co/cagataydev/microduck-ma-035-split-switch/resolve/main/replay.mp4
- Póster del replay: https://huggingface.co/cagataydev/microduck-ma-035-split-switch/resolve/main/poster.jpg
- Árbol de la ejecución original: https://huggingface.co/cagataydev/microduck-ma-035-split-switch/tree/41c3141a784f9c9a39d275e9cc2dbeb35bd6684b
