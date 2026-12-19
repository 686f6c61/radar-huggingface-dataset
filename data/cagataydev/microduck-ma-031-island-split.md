# cagataydev/microduck-ma-031-island-split

## Resumen

`microduck-ma-031-island-split` es un checkpoint de política de control multiagente para robots cuadrúpedos MicroDuck en simulación MuJoCo, desarrollado por el usuario cagataydev dentro de una colección de tareas "MicroDuck Multi Agent". No es un modelo de lenguaje: es un actor de refuerzo (formato `.npz` cargado con NumPy) que coordina a cuatro robots para ejecutar una maniobra coreográfica denominada "Island Split": abrir una columna estrecha alrededor de un obstáculo central, separarse en parejas y volver a formar la formación asignada.

El modelo se entrena con MAPPO (Multi-Agent PPO) sobre un actor compartido entre los cuatro robots y un crítico centralizado que solo se usa durante el entrenamiento. La tarea consta de dos checkpoints y una duración nominal de 12,4 s, con observaciones locales de ruta, posiciones y velocidades relativas de los compañeros, sus vectores de objetivo anunciados y un reloj de fase. La política se ejecuta a 2,5 Hz y delega el control articular en la marcha congelada Pollen VelStand a 50 Hz, con MuJoCo a 200 Hz.

Su relevancia es acotada pero específica: sirve como referencia reproducible de coordinación multiagente con contacto restringido (cualquier contacto entre robots invalida la ejecución) y como punto de partida para experimentos de planificación descentralizada en enjambres de robots pequeños. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño declarado del repo es 0.0 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de control multiagente (actor compartido + crítico centralizado, MAPPO) sobre observaciones locales; no es un transformer |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica; ventana de observación local por paso) |
| Tipos de cuantización | No disponible (pesos en `.npz` para NumPy con `allow_pickle=False`) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | `actor.npz` (NumPy), `critic.pt` (PyTorch), `source.tar.gz` (código) |
| Modelo base | `cagataydev/microduck-team-crossing` (fine-tuning) |
| Frecuencia del actor | 2,5 Hz (decisiones de rumbo y ritmo) |
| Frecuencia de la marcha | 50 Hz (Pollen VelStand congelada, `velstand.onnx`) |
| Frecuencia de simulación | 200 Hz en MuJoCo 4.2 |
| Entorno de ejecución | MuJoCo 4.2, NumPy 2.5.5, ONNX Runtime 1.32 |
| Número de robots | 4 (Cream, Sky, Lavender, Graphite) |
| Checkpoints de la tarea | 2 (a 5,2 s y 12,4 s) |
| Pipeline | `reinforcement-learning` |

## Arquitectura y entrenamiento

La política es un actor único con parámetros compartidos entre los cuatro robots. Cada robot observa su objetivo en un marco de ruta local, su propio movimiento, las posiciones y velocidades relativas de los tres compañeros, los vectores de objetivo anunciados por estos y el reloj de fase. Durante el entrenamiento, un crítico centralizado accede a las cuatro poses, velocidades y metas; en inferencia solo se usa el actor. El entrenamiento parte de `cagataydev/microduck-team-crossing` con las nuevas entradas inicialmente ponderadas a cero, de modo que el punto de partida reproduce la política base antes de aprender la nueva tarea.

El algoritmo es MAPPO con actualizaciones de 12 mundos de cuatro robots por update; el checkpoint publicado corresponde al update 1 de 24. La recompensa combina progreso del equipo, checkpoints superados, separación entre robots y equilibrio. La aleatorización física cubre fricción del suelo entre 0,80 y 1,13, tensión de alimentación entre 7,18 y 7,82 V, y variaciones aleatorias de posición inicial, marcas, orientación y retardo de motor. La simulación incluye retardo de servo y holgura mecánica (backlash).

La ejecución en dos niveles es la innovación práctica: el actor decide rumbo y ritmo a 2,5 Hz, un rastreador de rumbo y la marcha congelada Pollen VelStand generan objetivos articulares a 50 Hz, y MuJoCo integra a 200 Hz. La tarea exige que cada pato esté a menos de 8,5 cm de su marca en cada plazo; un solo contacto entre patos o un eje vertical del tronco muestreado a 0,75 o menos invalida toda la ejecución, y la simulación no se reinicia entre checkpoints.

## Capacidades

- Coordinación multiagente de cuatro robots con política compartida y observaciones parciales.
- Ejecución de coreografías con checkpoints temporizados: división en parejas alrededor de un obstáculo central y recomposición de la formación.
- Control de rumbo y ritmo a 2,5 Hz sobre una marcha congelada de 50 Hz.
- Mantenimiento de separación sin contacto físico entre robots (restricción dura de la tarea).
- Robustez a aleatorización física: fricción, tensión de alimentación, posiciones iniciales, marcas, orientación y retardo de motor.
- Reproducción determinista de la demo mediante `multi_runtime.play(Path("."), 31, 1, weights, record=True)` con la semilla 1.
- No soporta tool calling, function calling, agentes de texto, razonamiento simbólico, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en coordinación multiagente: banco de pruebas reproducible para comparar MAPPO frente a controladores independientes o políticas base en una tarea con restricción dura de no contacto y plazos estrictos.
- Planificación de trayectorias en enjambres de robots pequeños: el actor sirve como política de referencia para estudiar cómo dividir una columna y recomponer formación con observaciones locales y vectores de intención anunciados.
- Evaluación de robustez física en simulación: los rangos de fricción (0,80–1,13) y tensión (7,18–7,82 V) permiten medir degradación de la política bajo incertidumbre de actuación y de contacto.
- Estudio de contacto y seguridad en robótica de enjambre: la tarea penaliza con fallo total cualquier contacto entre robots, por lo que es útil para validar márgenes de separación y políticas conservadoras.
- Línea base para fine-tuning en tareas de formación: al partir de `microduck-team-crossing` con entradas nuevas a cero, el checkpoint sirve como inicialización para variantes de coreografía con más checkpoints o más robots.
- Validación de pipelines de simulación a dos niveles: permite comprobar la integración entre un planificador de baja frecuencia (2,5 Hz), una marcha preentrenada (50 Hz) y un simulador físico (200 Hz) con retardo de servo y holgura.
- Docencia y reproducción de experimentos: el paquete incluye `report.json`, `trials.json`, `episode.json`, `replay.mp4` y el código fuente, lo que facilita replicar la evaluación con las 16 semillas publicadas (83100–83115).

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a 16 ejecuciones retenidas (semillas 83100–83115) con aleatorización física y plazos idénticos para los tres controladores:

| Controlador | Equipo superado | Ejecuciones con contacto | Erguido | Error máximo medio |
|---|---:|---:|---:|---:|
| MAPPO | 16/16 | 0 | 16/16 | 5,3 cm |
| Original Team Crossing | 16/16 | 0 | 16/16 | 5,2 cm |
| Independent steering | 16/16 | 0 | 16/16 | 5,1 cm |

El error máximo se define como la mayor distancia de cualquier pato a su marca en el momento del plazo, promediada sobre las ejecuciones. La propia model card advierte de que el empate no demuestra mejora de rendimiento por el entrenamiento, y que las diferencias de coma flotante entre máquinas pueden alterar los contactos. No se publican métricas de recompensa, curvas de entrenamiento ni comparaciones con otros algoritmos de RL.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es 0.0 GB y los pesos son un `actor.npz` de tamaño no especificado, por lo que la inferencia es probablemente viable en CPU.
- GPU recomendadas: no se especifican; el runtime usa MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32, todos con soporte de CPU.
- Cabe en GPU de consumo: no disponible como dato publicado; por la naturaleza de la política y del simulador, no se espera que sea un cuello de botella de memoria.
- Opciones de despliegue: ejecución directa con el código incluido en `source.tar.gz` mediante `multi_runtime.play(...)`; requiere colocar `velstand.onnx` en el directorio extraído. No hay integración documentada con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la model card indica 25 fps para la reproducción de la demo y una duración nominal de 12,4 s para la tarea completa.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `microduck-ma-031-island-split` | Política RL multiagente (MAPPO) | No disponible | No aplica | 16/16 en 16 semillas; error máximo medio 5,3 cm | No disponible | Hugging Face, 0 descargas |
| `cagataydev/microduck-team-crossing` | Política RL multiagente (modelo base) | No disponible | No aplica | 16/16 en la misma evaluación; 5,2 cm | No disponible | Hugging Face |
| Independent steering | Controlador de referencia (no aprendido) | No aplica | No aplica | 16/16; 5,1 cm | No disponible | Incluido en la evaluación del autor |
| `pollen-robotics/microduck-policies` (VelStand) | Marcha congelada de bajo nivel | No disponible | No aplica | No disponible | No disponible | Hugging Face |

La comparación relevante no es frente a modelos de lenguaje, sino frente a los otros controladores de la misma tarea: en las 16 semillas publicadas los tres empatan en éxito y el controlador independiente obtiene el menor error máximo medio (5,1 cm frente a 5,3 cm de MAPPO), por lo que el checkpoint no demuestra una ventaja cuantitativa sobre la línea base en esta evaluación.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documentan sesgos de datos ni de comportamiento más allá de los derivados de la aleatorización física.
- Riesgo de alucinación: no aplica como modelo generativo; el riesgo equivalente es la divergencia entre la trayectoria simulada y la real por diferencias de coma flotante, que la model card reconoce explícitamente.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni tiene ventana de contexto. Su "contexto" es la observación local por paso más el reloj de fase.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no puede asumirse uso comercial sin consultar al autor.
- Alcance estrictamente simulado: la model card indica que no hay muestras de Bluetooth, ensayos en mundo real ni comandos de hardware; el actor depende de posiciones del simulador, intenciones de los compañeros y objetivos sincronizados.
- El actor no debe colocarse en un slot de marcha individual: está diseñado como coordinador de equipo, no como controlador de un solo robot.
- Evaluación limitada: solo 16 semillas retenidas y un único checkpoint publicado (update 1 de 24), sin curvas de entrenamiento ni comparación con otros algoritmos.
- Fragilidad de la tarea: un solo contacto entre patos o un eje vertical del tronco a 0,75 o menos invalida la ejecución completa, y la simulación no se reinicia entre checkpoints.
- Repositorio sin tracción: 0 descargas y 0 likes, sin señales de mantenimiento más allá de la creación y actualización del 19 de diciembre de 2026.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-ma-031-island-split
- Colección MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Modelo base Team Crossing: https://huggingface.co/cagataydev/microduck-team-crossing
- Marcha Pollen VelStand: https://huggingface.co/pollen-robotics/microduck-policies
- Reproducción de la demo (vídeo): https://huggingface.co/cagataydev/microduck-ma-031-island-split/resolve/main/replay.mp4
- Póster de la demo: https://huggingface.co/cagataydev/microduck-ma-031-island-split/resolve/main/poster.jpg
- Actor: https://huggingface.co/cagataydev/microduck-ma-031-island-split/blob/main/actor.npz
- Crítico central: https://huggingface.co/cagataydev/microduck-ma-031-island-split/blob/main/critic.pt
- Código fuente: https://huggingface.co/cagataydev/microduck-ma-031-island-split/blob/main/source.tar.gz
- Informe de puntuación: https://huggingface.co/cagataydev/microduck-ma-031-island-split/blob/main/report.json
- Ensayos emparejados: https://huggingface.co/cagataydev/microduck-ma-031-island-split/blob/main/trials.json
- Poses de reproducción: https://huggingface.co/cagataydev/microduck-ma-031-island-split/blob/main/episode.json
