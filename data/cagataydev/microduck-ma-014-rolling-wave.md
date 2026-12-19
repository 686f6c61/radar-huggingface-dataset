# cagataydev/microduck-ma-014-rolling-wave

## Resumen

MicroDuck MA-014 Rolling Wave es un modelo de control multiagente entrenado con MAPPO (Multi-Agent PPO) para coordinar cuatro robots MicroDuck en una tarea de relevos ("rolling wave") dentro del simulador MuJoCo. Lo desarrolla el usuario cagataydev como parte de una coleccion de politicas multiagente sobre la plataforma MicroDuck de Pollen Robotics, y se presenta como el checkpoint 14 de 50 de dicha coleccion. El modelo parte de la politica previa Team Crossing y anade entradas de intencion de equipo (vectores de objetivo anunciados por los companeros) inicialmente con peso cero.

La tarea consiste en avanzar el rango en tres oleadas desde el borde cercano al lejano, manteniendo a los patos en espera sobre sus marcas mientras sus companeros se desplazan. El modelo resuelve la coordinacion espacio-temporal de un equipo de cuatro robots con un actor compartido por tarea (parametros compartidos entre los cuatro robots) y un critico centralizado que solo se usa durante el entrenamiento. La relevancia es experimental: demuestra una coordinacion multiagente con restricciones duras (sin contactos entre robots, todos los patos deben llegar a su marca en cada plazo) en un simulador fisico con friccion y alimentacion aleatorizadas.

La arquitectura no es un transformer de lenguaje: es una politica de aprendizaje por refuerzo con actor-critico, observaciones locales por robot y un planificador de alto nivel a 2.5 Hz que se traduce en objetivos articulares a 50 Hz mediante una marcha congelada (Pollen VelStand) y un simulador a 200 Hz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor-critico MAPPO (politica de control, no transformer de lenguaje) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; observaciones por paso, no ventana de texto) |
| Tipos de cuantizacion | no disponible (pesos en actor.npz y critic.pt; sin cuantizacion documentada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | NumPy `.npz` (actor, cargado con `allow_pickle=False`) y PyTorch `.pt` (critico); archivo `source.tar.gz` con el codigo |

## Arquitectura y entrenamiento

El modelo es una politica de control multiagente con un actor unico compartido entre los cuatro robots y un critico centralizado que observa las cuatro poses, velocidades y objetivos durante el entrenamiento. Cada pato observa su objetivo en un marco de ruta local, su propio movimiento, las posiciones y velocidades relativas de tres companeros, los vectores de objetivo anunciados por los companeros y el reloj de fase. El actor opera a 2.5 Hz y ajusta rumbo y ritmo; un rastreador de rumbo y la marcha congelada Pollen VelStand convierten esas decisiones en objetivos articulares a 50 Hz, mientras MuJoCo simula a 200 Hz con retardo de servo y holgura mecanica (backlash).

El entrenamiento usa MAPPO con 24 actualizaciones, de las cuales este checkpoint corresponde a la actualizacion 6, con 12 mundos de cuatro robots por actualizacion. La recompensa combina progreso del equipo, checkpoints superados, separacion y equilibrio. El modelo parte de la politica Team Crossing y las nuevas entradas se inicializan con peso cero, de modo que el punto de partida reproduce el comportamiento anterior. La evaluacion se realiza con 16 semillas retenidas (83100-83115), aleatorizacion fisica (friccion del suelo 0.80-1.13, suministro 7.18-7.82 V, inicio, marcas, rumbo y retardo de motor aleatorizados) y plazos estrictos: cada pato debe estar a menos de 8.5 cm de su marca en cada plazo, y un solo contacto entre patos o un eje vertical muestreado igual o inferior a 0.75 hace fallar toda la ejecucion. La simulacion no se reinicia entre checkpoints.

## Capacidades

- Coordinacion multiagente de cuatro robots en una tarea de relevos con tres checkpoints y 25.6 s de duracion.
- Control de rumbo y ritmo a 2.5 Hz con seguimiento de marcha a 50 Hz sobre la marcha congelada Pollen VelStand.
- Observacion de intenciones de equipo: cada robot recibe los vectores de objetivo anunciados por sus companeros.
- Mantenimiento de posicion ("espera en marca") mientras otros miembros del equipo se desplazan.
- Evitacion de contactos entre robots como restriccion dura de la tarea.
- Robustez a aleatorizacion fisica (friccion, tension, retardo de motor, rumbo y marcas iniciales).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso en el sentido de un LLM.

## Casos de uso

- Investigacion en aprendizaje por refuerzo multiagente: el modelo sirve como referencia reproducible para estudiar coordinacion con actor compartido y critico centralizado en MAPPO, con evaluacion apareada por semillas y metricas de error maximo por marca.
- Planificacion de trayectorias de equipos de robots en simulacion: se puede usar como planificador de alto nivel a 2.5 Hz que delega el control articular en una marcha congelada, util para comparar esquemas de planificacion jerarquica.
- Estudio de restricciones duras en RL: la tarea impone cero contactos y plazos estrictos, lo que permite analizar como las politicas aprenden a mantener separacion y temporizacion bajo penalizacion.
- Benchmark de robustez a aleatorizacion fisica: las variaciones de friccion, tension y retardo de motor permiten evaluar la sensibilidad de politicas de control a incertidumbre de simulacion.
- Base para entrenamiento posterior (curriculum): al ser el checkpoint 14 de 50 y partir de Team Crossing, sirve como inicializacion para tareas mas complejas de la coleccion MicroDuck Multi Agent.
- Reproduccion de demos y analisis de trayectorias: el archivo `episode.json` con poses de reproduccion y el script `multi_runtime.play(...)` permiten regenerar la demo y analizar el comportamiento cuadro a cuadro.
- Docencia y divulgacion: el material incluye video de replay, coreografia nominal por tiempos y marcas, lo que facilita explicar coordinacion multiagente con un caso concreto y verificable.

## Benchmarks y rendimiento

Resultados de evaluacion con 16 semillas retenidas (83100-83115), aleatorizacion fisica y plazos:

| Controlador | Equipos que pasan | Ejecuciones con contacto | Erguidos | Error maximo medio |
|---|---:|---:|---:|---:|
| MAPPO | 16/16 | 0 | 16/16 | 5.2 cm |
| Team Crossing original | 16/16 | 0 | 16/16 | 5.2 cm |
| Direccion independiente | 16/16 | 0 | 16/16 | 5.0 cm |

El autor advierte explicitamente que un empate no demuestra que el entrenamiento haya mejorado el rendimiento. No se han publicado otros resultados de benchmarks (tipo MMLU, HumanEval o GSM8K) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0.0 GB y los pesos son un actor en `.npz` y un critico en `.pt`, por lo que la huella es minima (orden de kilobytes a pocos megabytes).
- GPU recomendadas: no se especifican; la inferencia del actor puede ejecutarse en CPU con NumPy. El runtime menciona ONNX Runtime 1.32 y MuJoCo 4.2.
- Cabe en cualquier GPU consumer y en CPU; el cuello de botella es la simulacion MuJoCo a 200 Hz, no la red neuronal.
- Opciones de despliegue: runtime propio (`multi_runtime.play(Path("."), 14, 1, weights, record=True)`), MuJoCo 4.2, NumPy 2.5.5, ONNX Runtime 1.32 y la marcha `velstand.onnx` de Pollen Robotics colocada en el directorio extraido del codigo fuente. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: la demo se reproduce a 25 fps; no se publican cifras de latencia del actor ni de throughput de simulacion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MicroDuck MA-014 Rolling Wave | Politica RL multiagente (MAPPO) | no disponible | no aplica | 16/16 equipos, 0 contactos, error maximo 5.2 cm | no disponible | Hugging Face (cagataydev) |
| MicroDuck Team Crossing | Politica RL multiagente (modelo base) | no disponible | no aplica | 16/16 equipos, 0 contactos, error maximo 5.2 cm | no disponible | Hugging Face (cagataydev) |
| Direccion independiente (baseline) | Controlador heuristico | no aplica | no aplica | 16/16 equipos, 0 contactos, error maximo 5.0 cm | no disponible | Referencia en la model card |
| Pollen VelStand | Marcha congelada (control articular) | no disponible | no aplica | No evaluado en esta tarea | no disponible | Hugging Face (pollen-robotics) |

No se dispone de comparativas con modelos de lenguaje u otras familias de politicas fuera de la coleccion MicroDuck Multi Agent.

## Limitaciones y advertencias

- Es un coordinador de simulacion: depende de posiciones del simulador, intenciones de companeros y objetivos sincronizados. No se han realizado pruebas con Bluetooth, ensayos en el mundo real ni comandos de hardware.
- El actor no debe usarse como politica de marcha individual (no pertenece a un slot de caminata individual).
- Las diferencias de coma flotante entre maquinas pueden alterar los contactos en la simulacion, lo que afecta a la reproducibilidad exacta.
- La evaluacion muestra empate con el modelo base y con el baseline de direccion independiente; no hay evidencia de mejora por el entrenamiento adicional en esta tarea.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribucion.
- Sesgos conocidos y riesgo de alucinacion: no aplican en el sentido de un modelo de lenguaje, pero si existe riesgo de sobreajuste a las condiciones de simulacion (friccion, tension, retardo) dentro de los rangos aleatorizados.
- Limitaciones de idioma y contexto: no aplican; no es un modelo de texto.
- Caveat para produccion: el checkpoint corresponde a la actualizacion 6 de 24 y al elemento 14 de 50 de la coleccion; el autor no lo presenta como modelo final ni validado en hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-014-rolling-wave
- Coleccion MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Modelo base Team Crossing: https://huggingface.co/cagataydev/microduck-team-crossing
- Marcha Pollen VelStand (MicroDuck policies): https://huggingface.co/pollen-robotics/microduck-policies
- Replay de la demo: https://huggingface.co/cagataydev/microduck-ma-014-rolling-wave/resolve/main/replay.mp4
- Poster de la demo: https://huggingface.co/cagataydev/microduck-ma-014-rolling-wave/resolve/main/poster.jpg
- Actor seleccionado: https://huggingface.co/cagataydev/microduck-ma-014-rolling-wave/resolve/main/actor.npz
- Critico central: https://huggingface.co/cagataydev/microduck-ma-014-rolling-wave/resolve/main/critic.pt
- Codigo fuente: https://huggingface.co/cagataydev/microduck-ma-014-rolling-wave/resolve/main/source.tar.gz
- Informe de puntuacion: https://huggingface.co/cagataydev/microduck-ma-014-rolling-wave/resolve/main/report.json
- Ensayos apareados: https://huggingface.co/cagataydev/microduck-ma-014-rolling-wave/resolve/main/trials.json
- Poses de reproduccion: https://huggingface.co/cagataydev/microduck-ma-014-rolling-wave/resolve/main/episode.json
