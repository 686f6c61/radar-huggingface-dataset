# cagataydev/microduck-ma-023-center-thread

## Resumen

MicroDuck MA-023 Center Thread es un checkpoint de política multiagente para el simulador MuJoCo, desarrollado por el usuario cagataydev dentro de la colección MicroDuck Multi Agent (posición 23 de 50). No es un modelo de lenguaje: es un controlador de refuerzo (reinforcement learning) que coordina a cuatro robots tipo MicroDuck para intercambiar posiciones entre los carriles centrales mientras los dos caminantes exteriores cubren el movimiento, sin colisiones entre agentes. Se entrenó mediante MAPPO (Multi-Agent PPO) con un actor compartido y un crítico central, partiendo del modelo base `microduck-team-crossing`.

La tarea consiste en que las cuatro unidades recorran una trayectoria nominal de 7,6 segundos entre checkpoints, manteniéndose a menos de 8,5 cm de su marca en cada plazo y sin un solo contacto entre patos ni caída del eje vertical (umbral de 0,75 en el up-axis del tronco). El checkpoint seleccionado, denominado Guided MAPPO, combina un planificador de rutas compartido que asigna arcos y tiempos de liberación con ajustes locales aprendidos de rumbo y ritmo. En 16 semillas retenidas (83100–83115) logra 16/16 pasos de equipo con 0 contactos y un error máximo medio de 4,1 cm, frente a 1/16 y 15 contactos de la versión original de Team Crossing.

Su relevancia es metodológica: demuestra que un planificador explícito acoplado a un actor ligero (14 actualizaciones de entrenamiento, 12 mundos de cuatro robots por actualización) supera a un actor puramente aprendido en una tarea de coordinación con restricciones de seguridad estrictas, y publica artefactos reproducibles (actor, crítico, informe de puntuación, ensayos emparejados y poses de reproducción).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor-crítico MAPPO con actor compartido por robot (redes ocultas heredadas de Team Crossing y cabeza de salida inicializada a cero) más planificador de rutas compartido; controlador de rumbo y marcha VelStand congelado |
| Parametros totales | No disponible (el actor se distribuye como `actor.npz` en NumPy; el crítico como `critic.pt`; no se publica el recuento de parámetros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; ventana de observación local por agente (objetivo en marco de ruta local, movimiento propio, posiciones y velocidades relativas de tres compañeros, vectores de objetivo anunciados y reloj de fase) |
| Tipos de cuantizacion | No disponible; artefactos en punto flotante (`.npz`, `.pt`, ONNX Runtime para la marcha VelStand) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | `actor.npz` (NumPy, cargado con `allow_pickle=False`), `critic.pt` (PyTorch), `velstand.onnx` (ONNX Runtime), más `source.tar.gz`, `report.json`, `trials.json` y `episode.json` |

## Arquitectura y entrenamiento

El sistema es un controlador jerárquico de dos niveles. En el nivel superior, un actor a 2,5 Hz ajusta rumbo y ritmo de cada pato; sus observaciones incluyen el objetivo en un marco de ruta local, el movimiento propio, las posiciones y velocidades relativas de los tres compañeros, los vectores de objetivo anunciados por estos y el reloj de fase. Durante el entrenamiento, un crítico central observa las cuatro poses, velocidades y metas. En el nivel inferior, un rastreador de rumbo y la marcha congelada Pollen VelStand convierten esas decisiones en consignas articulares a 50 Hz, mientras MuJoCo simula a 200 Hz con retardo de servo y holgura mecánica.

El entrenamiento se realizó en dos pasadas. La primera entrenó el actor durante 24 actualizaciones partiendo de `microduck-team-crossing`, con las nuevas entradas inicialmente a peso cero. La segunda (14 actualizaciones, 12 mundos de cuatro robots por actualización) introduce un planificador de rutas compartido que asigna a cada pato un arco y un tiempo de liberación en cada checkpoint, y el actor aprende ajustes locales de rumbo y marcha sobre esa guía. La función de recompensa combina progreso del equipo, checkpoints superados, separación entre agentes y equilibrio. La selección del checkpoint se hizo con ocho semillas de validación independientes, ordenando por pasos de equipo, contactos, estabilidad, llegadas y error, con bonificación por espaciado. La aleatorización física cubre fricción del suelo (0,80–1,13), tensión de alimentación (7,18–7,82 V), posición inicial, marcas, rumbo y retardo motor.

## Capacidades

- Coordinación multiagente de cuatro robots en una tarea de intercambio de carriles con restricciones de seguridad estrictas (cero contactos, sin vuelcos).
- Planificación de trayectorias con arcos y tiempos de liberación asignados por un planificador compartido, más ajuste local aprendido de rumbo y ritmo.
- Control a dos frecuencias: decisiones de alto nivel a 2,5 Hz y consignas articulares a 50 Hz mediante la marcha VelStand.
- Observación parcial por agente con anuncio explícito de intenciones (vectores de objetivo) entre compañeros.
- Ejecución determinista reproducible a partir de semilla (`multi_guide.guided_play(Path("."), 23, 1, weights, record=True)`).
- Evaluación emparejada con controles: planificador solo, primer pase MAPPO, Team Crossing original y dirección independiente.
- No soporta tool calling, razonamiento simbólico, visión, audio ni capacidades multilingües: es un coordinador de simulación.

## Casos de uso

- Investigación en aprendizaje por refuerzo multiagente: sirve como banco de pruebas reproducible para comparar MAPPO con y sin planificador explícito, usando las 16 semillas emparejadas y el informe `report.json` como referencia.
- Estudio de seguridad en enjambres: la restricción de cero contactos y el umbral de vuelco (0,75 en el up-axis) permiten medir tasas de fallo en tareas de cruce con tráfico cruzado, un escenario habitual en robótica de almacén.
- Validación de currículos y reinicializaciones: el checkpoint parte de `microduck-team-crossing` con entradas nuevas a peso cero, por lo que es un caso de estudio de transferencia entre tareas de coordinación.
- Diseño de planificadores híbridos: comparar el planificador solo (16/16, 3,9 cm de error) con Guided MAPPO (16/16, 4,1 cm) permite aislar cuánto aporta el aprendizaje frente a la guía geométrica.
- Generación de datos de demostración para robótica: `episode.json` y el vídeo de reproducción a 25 fps proporcionan trayectorias etiquetadas para entrenar o evaluar otros controladores.
- Docencia y divulgación: la tarea de 7,6 segundos con cuatro agentes y coreografía tabulada es un ejemplo compacto de coordinación con plazos y restricciones duras para cursos de RL multiagente.
- Integración en pipelines de simulación: el runtime (MuJoCo 4.2, NumPy 2.5.5, ONNX Runtime 1.32) permite ejecutar el actor dentro de bucles de evaluación automatizados en CI, siempre que se fije la marcha `velstand.onnx`.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 16 semillas retenidas (83100–83115) con aleatorización física y plazos idénticos:

| Controlador | Pasos de equipo | Ejecuciones con contacto | Erguidos | Error máximo medio |
|---|---:|---:|---:|---:|
| Guided MAPPO (seleccionado) | 16/16 | 0 | 16/16 | 4,1 cm |
| Primer pase MAPPO | 16/16 | 0 | 16/16 | 5,1 cm |
| Planificador solo | 16/16 | 0 | 16/16 | 3,9 cm |
| Team Crossing original | 1/16 | 15 | 16/16 | 5,2 cm |
| Dirección independiente | 0/16 | 16 | 14/16 | 5,0 cm |

El error máximo se define como la mayor distancia de cualquier marca en su plazo, promediada sobre las ejecuciones. La model card advierte explícitamente de que un empate no demuestra mejora por entrenamiento: el planificador solo iguala en pasos y contactos a Guided MAPPO y obtiene un error ligeramente menor (3,9 frente a 4,1 cm). No hay benchmarks de lenguaje ni de visión porque el modelo no es de ese tipo.

## Requisitos de hardware

- VRAM: no disponible. El actor es un `.npz` de tamaño reducido y el crítico un `.pt`; el repositorio ocupa 0,0 GB según Hugging Face, por lo que la inferencia cabe en CPU.
- GPU recomendadas: no se especifican; el cuello de botella es la simulación física en MuJoCo a 200 Hz, no la red neuronal. Cualquier GPU consumer (por ejemplo, RTX 4090) o incluso CPU multinúcleo es suficiente para ejecutar el actor.
- GPU consumer: sí, con margen amplio; el coste dominante es el paso de simulación y la marcha ONNX.
- Despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI. El runtime documentado es MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32, con la marcha `velstand.onnx` colocada en el directorio de código extraído.
- Latencia y throughput: la reproducción se publica a 25 fps y la tarea dura 7,6 s; no se publican medidas de latencia por paso ni throughput de entrenamiento. La model card advierte de que diferencias de coma flotante entre máquinas pueden alterar los contactos.

## Comparativa con modelos similares

| Modelo | Tipo | Agentes | Pasos de equipo | Contactos | Error máximo medio | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| microduck-ma-023-center-thread (Guided MAPPO) | Coordinador MAPPO + planificador | 4 | 16/16 | 0 | 4,1 cm | No disponible | Hugging Face, repo de 0,0 GB |
| microduck-team-crossing (base) | Política MAPPO previa | 4 | 1/16 | 15 | 5,2 cm | No disponible | Hugging Face |
| Planificador solo (control interno) | Planificación geométrica sin aprendizaje | 4 | 16/16 | 0 | 3,9 cm | No disponible | Incluido en el código fuente |
| Pollen VelStand | Marcha de bajo nivel congelada | 1 | No aplica | No aplica | No aplica | No disponible | Hugging Face (`pollen-robotics/microduck-policies`) |

La comparación con modelos de lenguaje de la misma categoría no aplica. Frente a Team Crossing, la mejora en pasos de equipo (de 1/16 a 16/16) y en contactos (de 15 a 0) es el dato diferencial; frente al planificador solo, el aprendizaje no aporta ventaja medible en esta evaluación.

## Limitaciones y advertencias

- Es un coordinador de simulación: depende de posiciones del simulador, intenciones de los compañeros y objetivos sincronizados. No hay muestras de Bluetooth, pruebas en hardware real ni comandos para robots físicos.
- El actor no debe usarse en un slot de marcha individual: está entrenado para la tarea conjunta de cuatro agentes.
- El planificador solo iguala o supera al checkpoint aprendido en las métricas publicadas (3,9 cm frente a 4,1 cm de error), por lo que no hay evidencia de que el aprendizaje aporte mejora en esta tarea.
- Las diferencias de coma flotante entre máquinas pueden cambiar los contactos, de modo que la reproducibilidad exacta no está garantizada.
- La licencia no está disponible, lo que impide confirmar si se permite uso comercial o redistribución.
- La evaluación se limita a 16 semillas retenidas y a una única tarea de 7,6 s; no se publican resultados fuera de esa distribución ni con más de cuatro agentes.
- No se publican recuentos de parámetros, latencias ni requisitos de hardware, lo que dificulta estimar costes de integración.
- No hay información sobre sesgos, alucinación o multilingüismo porque el modelo no genera texto ni procesa lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-023-center-thread
- Colección MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Modelo base Team Crossing: https://huggingface.co/cagataydev/microduck-team-crossing
- Políticas MicroDuck de Pollen Robotics (marcha VelStand): https://huggingface.co/pollen-robotics/microduck-policies
- Reproducción en vídeo: https://huggingface.co/cagataydev/microduck-ma-023-center-thread/resolve/main/replay.mp4
- Póster de la reproducción: https://huggingface.co/cagataydev/microduck-ma-023-center-thread/resolve/main/poster.jpg
- Actor seleccionado: https://huggingface.co/cagataydev/microduck-ma-023-center-thread/blob/main/actor.npz
- Crítico central: https://huggingface.co/cagataydev/microduck-ma-023-center-thread/blob/main/critic.pt
- Código fuente: https://huggingface.co/cagataydev/microduck-ma-023-center-thread/blob/main/source.tar.gz
- Informe de puntuación: https://huggingface.co/cagataydev/microduck-ma-023-center-thread/blob/main/report.json
- Ensayos emparejados: https://huggingface.co/cagataydev/microduck-ma-023-center-thread/blob/main/trials.json
- Poses de reproducción: https://huggingface.co/cagataydev/microduck-ma-023-center-thread/blob/main/episode.json
- Ejecución original (revisión previa): https://huggingface.co/cagataydev/microduck-ma-023-center-thread/tree/0c69966d02095d6ad382de07c53c6ee349fd25e2
