# cagataydev/microduck-ma-045-satellite-slalom

## Resumen

Satellite Slalom es un controlador multiagente entrenado con MAPPO (Multi-Agent PPO) para coordinar a cuatro robots MicroDuck en un entorno de simulacion MuJoCo. El modelo resuelve un problema de coreografia: guiar a dos "runners" entre un par de postes fijos mientras los otros dos robots mantienen posiciones ancla, con dos checkpoints sincronizados a lo largo de 12,4 segundos. Lo desarrolla el usuario cagataydev como parte de la coleccion MicroDuck Multi Agent (pieza 45 de 50, etiquetada como "Pivot").

El modelo parte del checkpoint `cagataydev/microduck-team-crossing` y aplica un segundo pase de entrenamiento (14 actualizaciones) con un planificador de rutas compartido que asigna un arco y un tiempo de liberacion a cada robot. La politica resultante, denominada Guided MAPPO, combina ese planificador con ajustes locales aprendidos de rumbo y ritmo. Es relevante porque demuestra que un planificador geometrico combinado con una politica neuronal ligera puede superar a un controlador puramente aprendido en tareas de coordinacion con restricciones de contacto estrictas: 16 de 16 episodios de validacion superados frente a 1 de 16 del primer pase MAPPO.

Es un modelo de reinforcement learning para simulacion, no un modelo de lenguaje: no procesa texto ni imagenes, y sus entradas son observaciones vectoriales del simulador (posiciones, velocidades, objetivos y reloj de fase).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica actor-critico (MAPPO) con planificador de rutas compartido; actor por tarea con parametros compartidos entre 4 robots |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; observaciones por paso a 2,5 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `actor.npz` (NumPy), `critic.pt` (PyTorch), `source.tar.gz` |

Datos adicionales de la model card: 4 robots (Cream, Sky, Lavender, Graphite), 2 checkpoints, duracion de episodio 12,4 s, actor a 2,5 Hz, tracker de rumbo y marcha VelStand congelada a 50 Hz, MuJoCo a 200 Hz. SHA-256 del actor: `79608555937da0c8109ae8943c22cae879e825fa0909a444ad20c220d4100920`.

## Arquitectura y entrenamiento

El sistema usa MAPPO con un actor compartido entre los cuatro robots y un critico centralizado que durante el entrenamiento observa las cuatro poses, velocidades y objetivos. Cada robot observa su objetivo en un marco de ruta local, su propio movimiento, las posiciones y velocidades relativas de tres companeros, los vectores de objetivo anunciados por estos y el reloj de fase. El actor emite ajustes de rumbo y ritmo a 2,5 Hz; un tracker de rumbo y la marcha VelStand congelada de Pollen Robotics los convierten en objetivos articulares a 50 Hz, y MuJoCo simula a 200 Hz con retardo de servo y holgura mecanica.

El entrenamiento consta de dos pases. El primero entreno el actor durante 24 actualizaciones partiendo de Team Crossing con las nuevas entradas inicializadas a cero. El segundo entreno 14 actualizaciones con un planificador de rutas compartido que asigna un arco y un tiempo de liberacion por robot en cada checkpoint, reutilizando las capas ocultas de Team Crossing y una cabeza de salida inicializada a cero; cada actor aprende ajustes locales sobre esa ruta. La version seleccionada es Guided MAPPO (actualizacion 10 de 14, 12 mundos de cuatro robots por actualizacion). La recompensa combina progreso del equipo, checkpoints superados, separacion y equilibrio. La seleccion se hizo con ocho semillas de validacion separadas, priorizando pases de equipo y despues contactos, estabilidad, llegadas y error. La aleatorizacion incluye friccion del suelo 0,80-1,13, suministro 7,18-7,82 V, y variacion de inicio, marcas, rumbo y retardo de motor.

## Capacidades

- Coordinacion multiagente de cuatro robots en simulacion con un actor compartido.
- Seguimiento de rutas con planificador de arcos y tiempos de liberacion por robot.
- Control de rumbo y ritmo a 2,5 Hz con conversion a objetivos articulares a 50 Hz mediante marcha VelStand.
- Mantenimiento de posiciones ancla mientras otros robots rotan entre postes.
- Cumplimiento de restricciones duras: cada robot a menos de 8,5 cm de su marca en cada deadline, sin contactos entre robots y con eje vertical del tronco por encima de 0,75.
- No soporta tool calling, agentes de texto, razonamiento simbolico ni capacidades multilingues: es un controlador de simulacion.

## Casos de uso

- Coreografia de robots de simulacion: el modelo coordina cuatro MicroDuck en una secuencia de dos checkpoints en 12,4 s, util como banco de pruebas para validar controladores antes de transferir a hardware.
- Investigacion en aprendizaje por refuerzo multiagente: sirve como referencia reproducible de MAPPO con critico centralizado y planificador hibrido, con seeds, informe de puntuaciones y trials emparejados publicados.
- Evaluacion de planificadores geometricos frente a politicas aprendidas: la comparativa incluye un control "planner alone" que permite medir cuanto aporta el ajuste neuronal sobre la ruta fija.
- Generacion de datos sinteticos de trayectorias: el replay a 25 fps y el fichero `episode.json` con poses de reproduccion permiten extraer trayectorias etiquetadas para entrenar otros modelos.
- Pruebas de robustez frente a perturbaciones fisicas: la aleatorizacion de friccion, voltaje, rumbo y retardo de motor permite evaluar sensibilidad del controlador a variaciones de simulacion.
- Docencia y demostraciones: el video de replay y la tabla de coreografia con coordenadas nominales en centimetros facilitan explicar conceptos de coordinacion y sincronizacion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 16 semillas held-out (83100-83115) con aleatorizacion fisica y deadlines:

| Controlador | Pases de equipo | Runs con contacto | Erguido | Error maximo medio |
|---|---:|---:|---:|---:|
| Guided MAPPO | 16/16 | 0 | 16/16 | 4,0 cm |
| Primer pase MAPPO | 1/16 | 15 | 16/16 | 4,8 cm |
| Planner alone | 16/16 | 0 | 16/16 | 4,2 cm |
| Team Crossing original | 0/16 | 16 | 16/16 | 5,1 cm |
| Direccion independiente | 0/16 | 16 | 16/16 | 5,1 cm |

El error maximo es la mayor distancia de cualquier robot a su marca cuando vence el plazo, promediada sobre los episodios. La propia model card advierte que un empate no demuestra mejora de rendimiento; Guided MAPPO y Planner alone empatan en pases y contactos, con 0,2 cm de diferencia en error.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el actor se carga como `actor.npz` con NumPy, por lo que el requisito de memoria es minimo (unos pocos MB), aunque el coste real lo domina el simulador MuJoCo.
- GPU recomendadas: no disponible; el controlador puede ejecutarse en CPU. El entrenamiento con 12 mundos de cuatro robots por actualizacion se beneficia de GPU, pero no se especifica modelo.
- Cabe en GPU consumer: si, practicamente en cualquier equipo, dado que la inferencia del actor es una red pequeña en NumPy.
- Opciones de despliegue: MuJoCo 4.2, NumPy 2.5.5, ONNX Runtime 1.32 y la marcha VelStand fijada (`velstand.onnx` en el directorio de codigo extraido). Reproduccion con `multi_guide.guided_play(Path("."), 45, 1, weights, record=True)`.
- Latencia y throughput: actor a 2,5 Hz, tracker a 50 Hz, simulacion a 200 Hz; no se publican cifras de latencia ni throughput en hardware concreto.

## Comparativa con modelos similares

| Modelo | Tipo | Robots | Pases de equipo | Contactos | Licencia |
|---|---|---:|---:|---:|---|
| microduck-ma-045-satellite-slalom | MAPPO + planificador | 4 | 16/16 | 0 | no disponible |
| microduck-team-crossing | MAPPO (base) | 4 | 0/16 | 16 | no disponible |
| Planner alone (control interno) | Planificador geometrico | 4 | 16/16 | 0 | no disponible |
| Pollen VelStand | Marcha congelada | 1 | no disponible | no disponible | no disponible |

No se dispone de datos de modelos externos comparables en la informacion proporcionada. La comparativa se limita a los controles internos publicados en la model card.

## Limitaciones y advertencias

- Es un coordinador de simulacion: depende de posiciones del simulador, intenciones de companeros y objetivos sincronizados. No usa muestras Bluetooth, ni pruebas en mundo real, ni comandos de hardware.
- El actor no debe colocarse en un slot de marcha individual; es un controlador de nivel de tarea, no un generador de paso.
- Las diferencias de coma flotante entre maquinas pueden cambiar los contactos y, por tanto, el resultado de los episodios.
- La evaluacion se limita a 16 semillas held-out y a una tarea concreta; no hay datos de generalizacion a otras coreografias.
- Riesgo de sobreajuste al planificador: Guided MAPPO y Planner alone empatan en pases y contactos, de modo que la mejora atribuible al aprendizaje es marginal en esta tarea.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribucion.
- No es un modelo de lenguaje: no tiene capacidades de texto, vision, tool calling ni multilingues; no aplicar expectativas de LLM.
- No se especifican sesgos, idiomas ni contexto porque no aplican a este tipo de modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-045-satellite-slalom
- Modelo base (Team Crossing): https://huggingface.co/cagataydev/microduck-team-crossing
- Coleccion MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Replay de demostracion: https://huggingface.co/cagataydev/microduck-ma-045-satellite-slalom/resolve/main/replay.mp4
- Poster del replay: https://huggingface.co/cagataydev/microduck-ma-045-satellite-slalom/resolve/main/poster.jpg
- Actor: https://huggingface.co/cagataydev/microduck-ma-045-satellite-slalom/blob/main/actor.npz
- Critico central: https://huggingface.co/cagataydev/microduck-ma-045-satellite-slalom/blob/main/critic.pt
- Codigo fuente: https://huggingface.co/cagataydev/microduck-ma-045-satellite-slalom/blob/main/source.tar.gz
- Informe de puntuaciones: https://huggingface.co/cagataydev/microduck-ma-045-satellite-slalom/blob/main/report.json
- Trials emparejados: https://huggingface.co/cagataydev/microduck-ma-045-satellite-slalom/blob/main/trials.json
- Poses de reproduccion: https://huggingface.co/cagataydev/microduck-ma-045-satellite-slalom/blob/main/episode.json
- Run original (rama alternativa): https://huggingface.co/cagataydev/microduck-ma-045-satellite-slalom/tree/aaefd48c469550c1e7db6a777e2ccb6669c84451
- Politicas MicroDuck de Pollen Robotics (marcha VelStand): https://huggingface.co/pollen-robotics/microduck-policies
