# cagataydev/microduck-ma-030-pincer-escort

## Resumen

Pincer Escort es un controlador multiagente de refuerzo (MAPPO) para cuatro robots MicroDuck en simulacion MuJoCo, desarrollado por el usuario cagataydev como parte de la coleccion MicroDuck Multi Agent (puesto 30 de 50). El modelo coordina una formacion en la que dos escoltas laterales se aproximan desde los flancos mientras la pareja central avanza, manteniendo la formacion cohesionada a traves de cambios de rumbo. No es un modelo de lenguaje: es una politica de control (actor) que genera consignas de rumbo y velocidad para un gait preentrenado.

El actor comparte parametros entre los cuatro robots y se entrena con MAPPO (Multi-Agent PPO) sobre un critico central que observa las poses, velocidades y objetivos de todo el equipo durante el entrenamiento. La evaluacion del autor reporta 16 de 16 ejecuciones retenidas superadas, con un error medio maximo de 5,3 cm, sin contactos entre robots y manteniendo la verticalidad en todas las ejecuciones.

Es relevante como ejemplo de coordinacion multiagente en robotica simulada con objetivos sincronizados y restricciones fisicas estrictas (contacto y vuelco como fallo), y como politica ligera desplegable en tiempo real (actor a 2,5 Hz sobre un gait congelado a 50 Hz).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de control multiagente (actor compartido MAPPO + critico central) sobre gait congelado Pollen VelStand |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje); observacion por agente con objetivo local, movimiento, posiciones y velocidades de 3 companeros, vectores de objetivo anunciados y reloj de fase |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | actor.npz (NumPy, cargado con `allow_pickle=False`), critic.pt (PyTorch), gait en ONNX (`velstand.onnx`) |

## Arquitectura y entrenamiento

El modelo es un controlador jerarquico: un actor MAPPO compartido entre los cuatro robots emite consignas de rumbo y ritmo a 2,5 Hz, y un rastreador de rumbo junto con el gait congelado Pollen VelStand las convierte en objetivos articulares a 50 Hz. La simulacion MuJoCo corre a 200 Hz con retardo de servo y holgura mecanica. Durante el entrenamiento, un critico central observa las cuatro poses, velocidades y objetivos; el actor solo dispone de observaciones locales (objetivo en marco de ruta local, su propio movimiento, posiciones y velocidades relativas de tres companeros, sus vectores de objetivo anunciados y el reloj de fase).

El entrenamiento parte del modelo base `cagataydev/microduck-team-crossing`, con las nuevas entradas inicialmente con peso cero. Se ejecutan 24 actualizaciones MAPPO, con 12 mundos de cuatro robots por actualizacion. La recompensa combina progreso del equipo, checkpoints superados, separacion y equilibrio. La aleatorizacion fisica incluye friccion de suelo 0,80-1,13, suministro 7,18-7,82 V, y posiciones, marcas, rumbo y retardo de motor aleatorizados.

## Capacidades

- Coordinacion multiagente de cuatro robots con un actor de parametros compartidos.
- Generacion de consignas de rumbo y velocidad a 2,5 Hz para un gait fisico a 50 Hz.
- Mantenimiento de formacion en pincer con dos escoltas laterales y pareja central en avance.
- Cumplimiento de checkpoints con tolerancia de 8,5 cm por marca y por deadline (5,2 s y 11,2 s).
- Evitacion de contacto entre robots y mantenimiento de verticalidad (eje superior del tronco > 0,75) como restricciones duras.
- Observacion de intenciones anunciadas de los companeros (vectores de objetivo) y sincronizacion por reloj de fase.
- No dispone de capacidades de lenguaje, vision, audio, tool calling ni razonamiento simbolico.

## Casos de uso

- Investigacion en coordinacion multiagente: punto de partida para estudiar politicas MAPPO con actor compartido y critico central en tareas de formacion con restricciones fisicas.
- Benchmark de control con restricciones duras: evaluar algoritmos de RL comparando tasas de exito, contactos y error de posicion bajo las mismas 16 semillas y aleatorizacion fisica.
- Simulacion de escolta y formaciones: reproducir maniobras de pincer con dos escoltas laterales y pareja central en un entorno MuJoCo con fisica realista.
- Desarrollo de controladores jerarquicos: usar el actor a 2,5 Hz como capa de planificacion sobre gaits congelados (VelStand) para validar arquitecturas de dos niveles.
- Validacion de robustez a perturbaciones: probar el controlador bajo variaciones de friccion, voltaje y retardo de motor para medir degradacion de la formacion.
- Reproduccion de experimentos: regenerar la demo con `multi_runtime.play(Path("."), 30, 1, weights, record=True)` y comparar poses registradas en `episode.json`.
- Generacion de datos sinteticos de trayectorias: extraer poses y consignas de las ejecuciones para entrenar o evaluar otros controladores.

## Benchmarks y rendimiento

Resultados de evaluacion del autor sobre 16 semillas retenidas (83100-83115) con aleatorizacion fisica y deadlines:

| Controlador | Equipos superados | Ejecuciones con contacto | Verticalidad | Error medio maximo |
| --- | ---: | ---: | ---: | ---: |
| MAPPO (este modelo) | 16/16 | 0 | 16/16 | 5,3 cm |
| Original Team Crossing | 16/16 | 0 | 16/16 | 5,2 cm |
| Independent steering | 16/16 | 0 | 16/16 | 5,1 cm |

El autor advierte que un empate no demuestra que el entrenamiento haya mejorado el rendimiento. El error maximo se define como la mayor distancia de cualquier marca en su deadline, promediada entre ejecuciones.

## Requisitos de hardware

- VRAM estimada: no disponible (el actor es un archivo `.npz` ligero y el critico un `.pt`; el coste dominante es la simulacion MuJoCo, no la inferencia).
- GPU recomendadas: no disponible; la evaluacion se ejecuta con MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32, sin requisitos de GPU especificados.
- Cabe en GPU consumer: no disponible; el cuello de botella es la simulacion fisica a 200 Hz, no el modelo.
- Opciones de despliegue: runtime propio `multi_runtime.play` con MuJoCo 4.2, NumPy y ONNX Runtime; gait `velstand.onnx` en el directorio extraido del codigo fuente.
- Latencia y throughput: actor a 2,5 Hz, gait a 50 Hz, simulacion a 200 Hz; reproduccion de la demo a 25 fps. Duracion de la coreografia: 11,2 s con 2 checkpoints.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Pincer Escort (este) | Actor MAPPO multiagente | no disponible | no aplica | 16/16, error 5,3 cm | no disponible | Hugging Face |
| Original Team Crossing | Controlador base | no disponible | no aplica | 16/16, error 5,2 cm | no disponible | Hugging Face |
| Independent steering | Controlador independiente | no disponible | no aplica | 16/16, error 5,1 cm | no disponible | no disponible |

## Limitaciones y advertencias

- Es un coordinador de simulacion: depende de posiciones del simulador, intenciones de companeros y objetivos sincronizados.
- No incluye muestras de Bluetooth, pruebas en mundo real ni comandos de hardware.
- El actor no debe usarse en un slot individual de caminata.
- Diferencias de punto flotante entre maquinas pueden alterar los contactos y, por tanto, el resultado de la evaluacion.
- Un empate con los controladores base no demuestra mejora del entrenamiento.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Riesgo de alucinacion no aplica (no es un modelo de lenguaje); el riesgo relevante es el fallo fisico de la formacion (contacto o vuelco).
- Requiere versiones fijadas (MuJoCo 4.2, NumPy 2.5.5, ONNX Runtime 1.32) y el gait `velstand.onnx` para reproducir resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-030-pincer-escort
- Modelo base Team Crossing: https://huggingface.co/cagataydev/microduck-team-crossing
- Coleccion MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Gait Pollen VelStand: https://huggingface.co/pollen-robotics/microduck-policies
- Replay de la demo: https://huggingface.co/cagataydev/microduck-ma-030-pincer-escort/resolve/main/replay.mp4
- Poster de la demo: https://huggingface.co/cagataydev/microduck-ma-030-pincer-escort/resolve/main/poster.jpg
- Actor: https://huggingface.co/cagataydev/microduck-ma-030-pincer-escort/blob/main/actor.npz
- Critico central: https://huggingface.co/cagataydev/microduck-ma-030-pincer-escort/blob/main/critic.pt
- Codigo fuente: https://huggingface.co/cagataydev/microduck-ma-030-pincer-escort/blob/main/source.tar.gz
- Informe de puntuacion: https://huggingface.co/cagataydev/microduck-ma-030-pincer-escort/blob/main/report.json
- Ensayos emparejados: https://huggingface.co/cagataydev/microduck-ma-030-pincer-escort/blob/main/trials.json
- Poses de reproduccion: https://huggingface.co/cagataydev/microduck-ma-030-pincer-escort/blob/main/episode.json
