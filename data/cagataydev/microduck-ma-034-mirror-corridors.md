# cagataydev/microduck-ma-034-mirror-corridors

## Resumen

`cagataydev/microduck-ma-034-mirror-corridors` es un modelo de control multiagente para cuatro robots MicroDuck en simulacion MuJoCo, entrenado con MAPPO (multi-agent PPO) dentro de la coleccion MicroDuck Multi Agent del autor. Resuelve una tarea de coreografia cooperativa: cada uno de los cuatro robots debe cruzar un par de pasillos paralelos en sentido contrario a su pareja, separarse en parejas y recuperar la formacion asignada en dos checkpoints (a los 4,4 s y a los 12,4 s), sin contactos entre robots y manteniendo la verticalidad.

El modelo es un coordinador de simulacion, no un modelo de lenguaje: un actor compartido entre los cuatro robots que ajusta rumbo y ritmo a 2,5 Hz, apoyado en un tracker de heading y en la marcha congelada Pollen VelStand que convierte esas decisiones en consignas articulares a 50 Hz. La version seleccionada es "Guided MAPPO", que combina el actor heredado de `microduck-team-crossing` con un planificador de rutas compartido que asigna un arco y un instante de liberacion a cada robot en cada checkpoint.

Su relevancia es acotada pero clara para investigacion en robotica multiagente: documenta de forma reproducible (semillas, hashes, ficheros de evaluacion y controles ablated) como un planificador guiado mas ajustes locales aprendidos supera a un controlador MAPPO puro y a la politica base en una tarea de cruce con restricciones de colision estrictas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor-critic MAPPO con actor compartido entre 4 robots; entradas locales (objetivo en marco de ruta, movimiento propio, posiciones y velocidades relativas de 3 companeros, vectores de objetivo anunciados, reloj de fase) y critico centralizado durante entrenamiento |
| Parametros totales | no disponible (el repositorio ocupa 0,0 GB; no se publica el recuento de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observacion por paso de control a 2,5 Hz |
| Tipos de cuantizacion | no disponible; el actor se distribuye en `actor.npz` (NumPy, `allow_pickle=False`) y el critico en `critic.pt` |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | NPZ (actor), PyTorch `.pt` (critico), ONNX Runtime para la marcha VelStand (`velstand.onnx`) |

## Arquitectura y entrenamiento

El sistema es un controlador jerarquico. En el nivel superior, un actor con parametros compartidos entre los cuatro robots observa, en un marco local de ruta, su objetivo, su propio movimiento, las posiciones y velocidades relativas de los tres companeros, los vectores de objetivo que estos anuncian y el reloj de fase; emite ajustes de rumbo y ritmo a 2,5 Hz. Un critico central ve las cuatro poses, velocidades y metas durante el entrenamiento. En el nivel inferior, un tracker de heading y la marcha congelada Pollen VelStand traducen esas decisiones en consignas articulares a 50 Hz, y MuJoCo simula a 200 Hz con retardo de servo y holgura mecanica.

El entrenamiento parte de `microduck-team-crossing` con las entradas nuevas inicialmente a peso cero. La primera pasada (actor original) se entreno durante 24 actualizaciones; la alternativa "Guided MAPPO" se entreno durante 14 actualizaciones con 12 mundos de cuatro robots por actualizacion, usando las capas ocultas de Team Crossing y una cabeza de salida inicializada a cero. En esta segunda pasada un planificador de rutas compartido asigna a cada robot un arco y un instante de liberacion en cada checkpoint, y el actor aprende ajustes locales de rumbo y ritmo sobre esos arcos. La recompensa combina progreso del equipo, checkpoints superados, separacion y equilibrio. La seleccion entre variantes se hizo con ocho semillas de validacion separadas, ordenando por pases de equipo, contactos, estabilidad, llegadas y error con bonus de espaciado.

## Capacidades

- Coordinacion multiagente de cuatro robots en una tarea de cruce con dos pasillos paralelos y dos checkpoints con plazo fijo.
- Generacion de consignas de rumbo y ritmo a 2,5 Hz, convertidas a consignas articulares a 50 Hz mediante la marcha VelStand.
- Planificacion de rutas guiada: asignacion de arco y tiempo de liberacion por robot y por checkpoint, con ajustes locales aprendidos.
- Control de separacion y evitacion de contactos entre robots y con troncos muestreados.
- Mantenimiento de verticalidad (eje up del tronco por encima de 0,75 en todo momento).
- Reproduccion determinista de demos mediante `multi_guide.guided_play(Path("."), 34, 1, weights, record=True)`.
- No soporta tool calling, agentes de proposito general, razonamiento textual ni capacidades multilingues: es un controlador de simulacion.

## Casos de uso

- Investigacion en coordinacion multiagente: banco de pruebas reproducible para comparar MAPPO puro, planificador solo y controladores guiados en una tarea con restricciones de colision medibles (16 semillas fijas, 83100-83115).
- Estudio de planificacion jerarquica en robotica: permite aislar la contribucion del planificador de rutas frente al aprendizaje local, ya que el control "Planner alone" sigue los mismos arcos con ajustes aprendidos a cero.
- Validacion de politicas de locomocion: el actor se apoya en la marcha congelada Pollen VelStand, de modo que sirve para evaluar como una politica de navegacion superior interactua con una marcha preentrenada a 50 Hz.
- Analisis de robustez a perturbaciones fisicas: la evaluacion aplica aleatorizacion de friccion del suelo (0,80-1,13), tension de alimentacion (7,18-7,82 V), posicion inicial, marcas, heading y retardo de motor.
- Docencia y divulgacion en aprendizaje por refuerzo multiagente: el repositorio incluye video de replay, poses del episodio (`episode.json`), informe de puntuacion y ensayos emparejados, lo que facilita explicar el ciclo entrenamiento-evaluacion.
- Referencia para diseno de tareas de coreografia: la tabla de coreografia con coordenadas nominales en centimetros y tolerancia de 8,5 cm por marca sirve como plantilla para definir tareas equivalentes en otros simuladores.
- No es adecuado para despliegue en hardware real: el propio autor indica que no hay muestras de Bluetooth, ensayos en mundo real ni comandos de hardware, y que el actor no debe usarse en un slot de marcha individual.

## Benchmarks y rendimiento

Evaluacion sobre 16 semillas retenidas (83100-83115) con aleatorizacion fisica y plazos:

| Controlador | Pases de equipo | Ejecuciones con contacto | Verticalidad | Error maximo medio |
|---|---:|---:|---:|---:|
| Guided MAPPO (seleccionado) | 16/16 | 0 | 16/16 | 4,1 cm |
| Primera pasada MAPPO | 0/16 | 16 | 16/16 | 5,8 cm |
| Planner alone | 16/16 | 0 | 16/16 | 4,1 cm |
| Team Crossing original | 0/16 | 16 | 16/16 | 5,4 cm |
| Independent steering | 0/16 | 16 | 16/16 | 67,6 cm |

El error maximo es la mayor distancia de cualquier robot a su marca en el momento del plazo, promediada sobre las ejecuciones. El autor advierte explicitamente que un empate no demuestra mejora por entrenamiento: Guided MAPPO y Planner alone obtienen los mismos resultados en esta evaluacion, y la comparacion incluye la alternativa aunque las puntuaciones empaten.

## Requisitos de hardware

- No se publican requisitos de VRAM ni de GPU en la informacion disponible; el repositorio ocupa 0,0 GB y el actor se carga con NumPy, por lo que la inferencia es de CPU.
- El cuello de botella es la simulacion fisica: MuJoCo 4.2 a 200 Hz con cuatro robots y un solver de contacto compartido, no la red neuronal.
- Entorno de ejecucion indicado por el autor: MuJoCo 4.2, NumPy 2.5.5, ONNX Runtime 1.32 y la marcha VelStand fijada en `velstand.onnx` dentro del directorio extraido del codigo fuente.
- No se indican GPU recomendadas, ni latencia o throughput medidos. El replay de referencia se graba a 25 fps y el episodio dura 12,4 s.
- Opciones de despliegue: ejecucion local del archivo `source.tar.gz` con el script `multi_guide.guided_play`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Advertencia del autor: las diferencias de coma flotante entre maquinas pueden cambiar los contactos y, por tanto, el resultado de la evaluacion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-ma-034-mirror-corridors (Guided MAPPO) | Actor MAPPO + planificador de rutas | no disponible | no aplica | 16/16 pases, 0 contactos, 4,1 cm | no disponible | Hugging Face, repo de 0,0 GB |
| microduck-team-crossing | Politica base MAPPO | no disponible | no aplica | 0/16 pases, 16/16 con contacto, 5,4 cm | no disponible | Hugging Face (modelo base) |
| Planner alone | Planificador de rutas sin ajustes aprendidos | 0 (sin red) | no aplica | 16/16 pases, 0 contactos, 4,1 cm | no disponible | Incluido como control en la evaluacion |
| Independent steering | Controlador de referencia sin coordinacion | no disponible | no aplica | 0/16 pases, 16/16 con contacto, 67,6 cm | no disponible | Control de evaluacion |

No se dispone de comparacion con controladores multiagente de otros autores dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Es un coordinador de simulacion: depende de posiciones del simulador, intenciones de los companeros y objetivos sincronizados; no hay validacion en hardware real ni comandos de robot.
- El actor no debe colocarse en un slot de marcha individual; su funcion es de nivel superior sobre la marcha VelStand.
- El resultado de la evaluacion no demuestra que el aprendizaje aporte mejora sobre el planificador solo: ambos empatan a 16/16 con 0 contactos y 4,1 cm.
- Las diferencias de coma flotante entre maquinas pueden alterar los contactos y cambiar el veredicto de una ejecucion.
- La tarea es muy especifica (dos pasillos, cuatro robots, dos checkpoints, tolerancia de 8,5 cm y umbral de verticalidad 0,75); no hay evidencia de generalizacion a otras geometrias, numeros de robots o plazos.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial ni la redistribucion de pesos y codigo.
- No se publican parametros totales, datos de sesgo, ni evaluacion de robustez fuera del rango de aleatorizacion indicado (friccion 0,80-1,13, tension 7,18-7,82 V).
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que limita la evidencia externa de uso y mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-034-mirror-corridors
- Modelo base: https://huggingface.co/cagataydev/microduck-team-crossing
- Coleccion MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Marcha Pollen VelStand: https://huggingface.co/pollen-robotics/microduck-policies
- Replay de la demo: https://huggingface.co/cagataydev/microduck-ma-034-mirror-corridors/resolve/main/replay.mp4
- Poster del replay: https://huggingface.co/cagataydev/microduck-ma-034-mirror-corridors/resolve/main/poster.jpg
- Actor seleccionado: https://huggingface.co/cagataydev/microduck-ma-034-mirror-corridors/blob/main/actor.npz
- Critico central: https://huggingface.co/cagataydev/microduck-ma-034-mirror-corridors/blob/main/critic.pt
- Codigo fuente: https://huggingface.co/cagataydev/microduck-ma-034-mirror-corridors/blob/main/source.tar.gz
- Informe de puntuacion: https://huggingface.co/cagataydev/microduck-ma-034-mirror-corridors/blob/main/report.json
- Ensayos emparejados: https://huggingface.co/cagataydev/microduck-ma-034-mirror-corridors/blob/main/trials.json
- Poses del episodio: https://huggingface.co/cagataydev/microduck-ma-034-mirror-corridors/blob/main/episode.json
- Ejecucion original: https://huggingface.co/cagataydev/microduck-ma-034-mirror-corridors/tree/454a7969ad802d380eb935ae1d013a72f1a1ac83
