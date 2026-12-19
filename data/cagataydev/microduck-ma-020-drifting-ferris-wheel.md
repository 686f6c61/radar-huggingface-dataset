# cagataydev/microduck-ma-020-drifting-ferris-wheel

## Resumen

`cagataydev/microduck-ma-020-drifting-ferris-wheel` es una política de control multiagente entrenada por el usuario cagataydev dentro de la colección MicroDuck Multi Agent. El modelo resuelve una tarea de coreografía cooperativa en simulación: cuatro robots cuadrúpedos MicroDuck deben rotar como un cuadrado mientras su centro se desplaza por el suelo, manteniendo la separación del grupo en cada giro y llegando a dos checkpoints en 14,8 segundos.

Es un modelo de refuerzo (pipeline `reinforcement-learning`) entrenado con MAPPO (Multi-Agent PPO) sobre MuJoCo, con un actor compartido entre los cuatro robots y un crítico centralizado durante el entrenamiento. No es un modelo de lenguaje ni de visión: es un coordinador de simulación de robótica. Su relevancia es metodológica, ya que ilustra el entrenamiento de políticas multiagente con parámetros compartidos y observaciones locales en un entorno físico simulado con fricción y retardo de motor aleatorizados.

El repositorio ocupa 0,0 GB, tiene 0 descargas y 0 likes, y la licencia no está declarada. El modelo base es `cagataydev/microduck-team-crossing`, del que parte el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control multiagente (MAPPO): actor compartido por 4 robots + crítico centralizado; salida a 2,5 Hz sobre un gait congelado VelStand a 50 Hz |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; pesos en `actor.npz` (NumPy, `allow_pickle=False`) y crítico en `critic.pt` |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `actor.npz` (NumPy) y `critic.pt` (PyTorch); el gait `velstand.onnx` se distribuye aparte |

## Arquitectura y entrenamiento

El sistema es un controlador jerárquico multiagente. Un único actor con parámetros compartidos entre los cuatro robots observa, para cada pato, su objetivo en un marco de ruta local, su movimiento, las posiciones y velocidades relativas de tres compañeros, los vectores de objetivo anunciados por estos y el reloj de fase. Durante el entrenamiento, un crítico centralizado ve las cuatro poses, velocidades y metas. El actor inicial parte de `microduck-team-crossing` con las nuevas entradas inicialmente a peso cero.

El actor de 2,5 Hz ajusta rumbo y ritmo; un rastreador de rumbo y el gait congelado Pollen VelStand convierten esas decisiones en objetivos articulares a 50 Hz. MuJoCo se ejecuta a 200 Hz con retardo de servo y holgura mecánica. El entrenamiento usa MAPPO con 24 actualizaciones de 24, 12 mundos de cuatro robots por actualización, y recompensa el progreso del equipo, los checkpoints superados, la separación y el equilibrio. La aleatorización cubre fricción del suelo (0,80–1,13), tensión de alimentación (7,18–7,82 V), inicio, marcas, rumbo y retardo de motor.

## Capacidades

- Coordinación multiagente de cuatro robots en una tarea de formación y desplazamiento (rotación de un cuadrado mientras el centro se traslada).
- Control de rumbo y ritmo a 2,5 Hz con seguimiento de trayectoria mediante el gait VelStand a 50 Hz.
- Observación de intenciones de compañeros (vectores de objetivo anunciados) y reloj de fase para sincronización.
- Mantenimiento de separación y equilibrio: la métrica de éxito penaliza contactos entre patos y una inclinación del eje vertical del tronco igual o inferior a 0,75.
- Cumplimiento de plazos: cada pato debe estar a menos de 8,5 cm de su marca en cada checkpoint.
- Ejecución en simulación MuJoCo 4.2 con NumPy 2.5.5 y ONNX Runtime 1.32.
- No dispone de generación de texto, visión, tool calling ni capacidades de lenguaje.

## Casos de uso

- Coreografía de robots de bajo coste en simulación: usar la política para generar trayectorias de formación en cuadrado con traslación del centro, útil como referencia para diseñar rutinas de exhibición o demostraciones con robots MicroDuck.
- Investigación en aprendizaje por refuerzo multiagente: sirve como caso reproducible de MAPPO con actor compartido y crítico centralizado, con seeds, informe de puntuación y ensayos emparejados incluidos en el repositorio.
- Evaluación de robustez a aleatorización física: el modelo se ha probado con fricción, tensión y retardo de motor variables, por lo que es útil para estudiar sensibilidad de políticas a perturbaciones de dinámica.
- Línea base para comparación de controladores: el repositorio incluye comparativas frente a "Original Team Crossing" e "Independent steering" con los mismos 16 seeds, lo que permite usarlo como referencia en experimentos de coordinación.
- Estudio de sincronización por intenciones anunciadas: el actor consume los vectores de objetivo de los compañeros, lo que lo hace adecuado para investigar comunicación implícita en equipos de robots.
- Validación de pipelines de simulación a hardware: aunque no incluye comandos de hardware, la política puede servir para prototipar en MuJoCo antes de trasladar el comportamiento a un gait real con VelStand.
- Generación de datos de demostración: el script `multi_runtime.play` con `record=True` permite grabar repeticiones para análisis o para entrenar políticas posteriores.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 16 seeds held-out (83100–83115) con aleatorización física y plazos:

| Controlador | Equipo superado | Runs con contacto | Erguido | Error máximo medio |
|---|---:|---:|---:|---:|
| MAPPO | 16/16 | 0 | 16/16 | 5,2 cm |
| Original Team Crossing | 16/16 | 0 | 16/16 | 5,2 cm |
| Independent steering | 16/16 | 0 | 16/16 | 5,2 cm |

El autor advierte explícitamente de que el empate no demuestra que el entrenamiento haya mejorado el rendimiento. El error máximo se define como la mayor distancia de cualquier marca en su plazo, promediada sobre las ejecuciones. La repetición de demostración usa el seed 1, a 25 fps, con los cuatro patos llegando a todos los checkpoints.

## Requisitos de hardware

- No se especifican requisitos de VRAM ni de GPU en la información disponible; es una política de control pequeña ejecutada en CPU con MuJoCo y ONNX Runtime.
- Entorno de ejecución declarado: MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32, con el gait `velstand.onnx` colocado en el directorio de código extraído.
- No se indican GPU recomendadas ni latencia o throughput medidos; la cadencia de control es de 2,5 Hz para el actor y 50 Hz para el gait, con simulación a 200 Hz.
- No hay opciones de despliegue tipo vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- El autor advierte de que las diferencias de coma flotante entre máquinas pueden alterar los contactos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-ma-020-drifting-ferris-wheel | Política MAPPO multiagente (4 robots) | no disponible | no aplica | 16/16 en 16 seeds; error máximo medio 5,2 cm | no disponible | Hugging Face, repo de 0,0 GB |
| microduck-team-crossing | Política base multiagente | no disponible | no aplica | 16/16 en la misma evaluación | no disponible | Hugging Face (modelo base) |
| Independent steering | Controlador de referencia | no disponible | no aplica | 16/16 en la misma evaluación | no disponible | Incluido en la comparativa del repositorio |
| Pollen VelStand | Gait congelado para MicroDuck | no disponible | no aplica | no disponible | no disponible | Hugging Face (`pollen-robotics/microduck-policies`) |

## Limitaciones y advertencias

- Es un coordinador de simulación: depende de posiciones del simulador, intenciones de compañeros y objetivos sincronizados; no incluye muestras de Bluetooth, pruebas en el mundo real ni comandos de hardware.
- El actor no debe usarse en un slot de marcha individual; está diseñado para el control compartido de los cuatro robots.
- La evaluación no muestra mejora frente a los controladores de referencia (empate 16/16 y mismo error de 5,2 cm), por lo que no hay evidencia de ventaja de rendimiento.
- El éxito es frágil: un solo contacto entre patos o un eje vertical del tronco igual o inferior a 0,75 hace fallar toda la ejecución.
- Las diferencias de coma flotante entre máquinas pueden cambiar los contactos y, por tanto, el resultado.
- Licencia no declarada, lo que impide confirmar condiciones de uso comercial.
- No hay información sobre sesgos, alucinación ni cobertura idiomática porque no es un modelo de lenguaje.
- El repositorio no incluye el gait `velstand.onnx`; hay que descargarlo por separado y colocarlo en el directorio del código.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-020-drifting-ferris-wheel
- Colección MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Modelo base Team Crossing: https://huggingface.co/cagataydev/microduck-team-crossing
- Políticas Pollen MicroDuck (gait VelStand): https://huggingface.co/pollen-robotics/microduck-policies
- Repetición de demostración: https://huggingface.co/cagataydev/microduck-ma-020-drifting-ferris-wheel/resolve/main/replay.mp4
- Póster de la repetición: https://huggingface.co/cagataydev/microduck-ma-020-drifting-ferris-wheel/resolve/main/poster.jpg
- Actor seleccionado: https://huggingface.co/cagataydev/microduck-ma-020-drifting-ferris-wheel/blob/main/actor.npz
- Crítico central: https://huggingface.co/cagataydev/microduck-ma-020-drifting-ferris-wheel/blob/main/critic.pt
- Archivo de código fuente: https://huggingface.co/cagataydev/microduck-ma-020-drifting-ferris-wheel/blob/main/source.tar.gz
- Informe de puntuación: https://huggingface.co/cagataydev/microduck-ma-020-drifting-ferris-wheel/blob/main/report.json
- Ensayos emparejados: https://huggingface.co/cagataydev/microduck-ma-020-drifting-ferris-wheel/blob/main/trials.json
- Poses de la repetición: https://huggingface.co/cagataydev/microduck-ma-020-drifting-ferris-wheel/blob/main/episode.json
