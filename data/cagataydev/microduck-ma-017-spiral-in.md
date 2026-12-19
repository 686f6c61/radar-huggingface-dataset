# cagataydev/microduck-ma-017-spiral-in

## Resumen

`cagataydev/microduck-ma-017-spiral-in` es un controlador de aprendizaje por refuerzo multiagente para el robot cuadrúpedo de bajo coste MicroDuck, desarrollado por el usuario cagataydev dentro de una colección de políticas multiagente. La tarea consiste en que cuatro robots recorran una espiral contractante hasta un cuadrado interior estrecho, manteniendo la separación del grupo en cada giro y llegando a marcas concretas en plazos fijos. Es la tarea 17 de una serie de 50.

El modelo no es un modelo de lenguaje: se trata de una política de control entrenada con MAPPO (Multi-Agent PPO) sobre un actor compartido entre los cuatro robots y un crítico centralizado que solo se usa durante el entrenamiento. Parte del modelo base `cagataydev/microduck-team-crossing` mediante ajuste fino, añadiendo entradas de coordinación (posiciones y velocidades relativas de compañeros, vectores de objetivo anunciados y reloj de fase) inicialmente con peso cero.

Su relevancia es acotada pero interesante como referencia de coordinación multiagente en simulación: el autor publica el actor, el crítico, el informe de evaluación, los ensayos emparejados y las poses de reproducción, lo que permite reproducir la demo con MuJoCo, NumPy y ONNX Runtime. No hay evidencia de transferencia a hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control RL (actor compartido + crítico centralizado, MAPPO) sobre el gait congelado Pollen VelStand |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; observaciones por paso a 2,5 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | `actor.npz` (NumPy), `critic.pt` (PyTorch), `source.tar.gz`; gait en `velstand.onnx` |

## Arquitectura y entrenamiento

La política es un actor compartido entre los cuatro robots: cada pato observa su objetivo en un marco de ruta local, su propio movimiento, las posiciones y velocidades relativas de tres compañeros, los vectores de objetivo anunciados por estos y el reloj de fase. El actor opera a 2,5 Hz y ajusta rumbo y ritmo; un seguidor de rumbo y el gait congelado `pollen-robotics/microduck-policies` (VelStand) convierten esas decisiones en consignas articulares a 50 Hz. El simulador MuJoCo corre a 200 Hz con retardo de servo y holgura mecánica. El crítico centralizado ve las cuatro poses, velocidades y objetivos durante el entrenamiento.

El entrenamiento usa MAPPO con 12 mundos de cuatro robots por actualización; el checkpoint publicado corresponde a la actualización 6 de 24. La recompensa combina progreso del equipo, checkpoints superados, separación y equilibrio. El ajuste fino parte de `microduck-team-crossing` con las nuevas entradas inicialmente a peso cero. La aleatorización física incluye fricción del suelo entre 0,80 y 1,13, tensión de alimentación entre 7,18 y 7,82 V, y variación aleatoria de posición inicial, marcas, rumbo y retardo de motor.

## Capacidades

- Coordinación multiagente de cuatro robots en una coreografía de espiral contractante con tres checkpoints (0,0 s, 4,8 s y 10,8 s).
- Mantenimiento de separación entre agentes: un solo contacto entre patos invalida la ejecución completa.
- Control de equilibrio: un eje vertical muestreado del tronco igual o inferior a 0,75 invalida la ejecución.
- Seguimiento de rumbo y ritmo mediante el gait VelStand congelado.
- Cumplimiento de plazos: cada pato debe estar a menos de 8,5 cm de su marca en cada checkpoint.
- Reproducción determinista de la demo mediante `multi_runtime.play(Path("."), 17, 1, weights, record=True)`.
- No soporta tool calling, agentes de texto, razonamiento simbólico ni capacidades multilingües: es un controlador de simulación.

## Casos de uso

- Investigación en coordinación multiagente: sirve como banco de pruebas reproducible para comparar MAPPO frente a controladores independientes o políticas base, con ensayos emparejados y semillas fijas (83100–83115).
- Estudio de formación y mantenimiento de formación: la tarea de espiral contractante evalúa cómo un grupo reduce su radio sin colisiones, un problema relevante para enjambres de robots.
- Evaluación de robustez a aleatorización física: el rango de fricción (0,80–1,13) y tensión (7,18–7,82 V) permite medir sensibilidad del controlador a variaciones de modelo.
- Referencia para pipelines de RL en MuJoCo: el código fuente, el actor en NumPy y el crítico en PyTorch permiten reutilizar la infraestructura de entrenamiento y evaluación en otras tareas.
- Análisis de coordinación implícita: las entradas de intención anunciada (vectores de objetivo de compañeros) permiten estudiar hasta qué punto la comunicación explícita mejora el rendimiento frente a la observación pura.
- Docencia y divulgación: la demo en vídeo a 25 fps y las poses de reproducción (`episode.json`) facilitan explicar conceptos de MAPPO y crítico centralizado con un caso visual concreto.
- Validación de simuladores: el requisito de reproducir contactos con diferencias de coma flotante entre máquinas lo convierte en un caso útil para probar determinismo de MuJoCo y ONNX Runtime.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 16 semillas retenidas (83100–83115), con aleatorización física y plazos idénticos:

| Controlador | Equipos superados | Ejecuciones con contacto | Erguidos | Error máximo medio |
| --- | ---: | ---: | ---: | ---: |
| MAPPO | 16/16 | 0 | 16/16 | 5,3 cm |
| Original Team Crossing | 16/16 | 0 | 16/16 | 5,3 cm |
| Independent steering | 16/16 | 0 | 16/16 | 5,2 cm |

El propio autor advierte de que un empate no demuestra que el entrenamiento haya mejorado el rendimiento. En la demo publicada (semilla 1) los cuatro robots llegan a todos los checkpoints en 10,8 s.

## Requisitos de hardware

- No requiere GPU para la inferencia del actor: el actor se carga con NumPy (`allow_pickle=False`) y el gait con ONNX Runtime, por lo que puede ejecutarse en CPU.
- El entrenamiento (MAPPO con 12 mundos de cuatro robots a 200 Hz en MuJoCo) se beneficia de GPU, pero no se publican requisitos concretos.
- No cabe hablar de VRAM por cuantización: no hay pesos en formato GGUF ni cuantizaciones publicadas.
- Despliegue: MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32; el gait `velstand.onnx` debe colocarse en el directorio extraído del código fuente.
- Latencia y throughput: no disponibles. La política se ejecuta a 2,5 Hz, el gait a 50 Hz y la simulación a 200 Hz.
- No hay soporte para vLLM, llama.cpp, Ollama ni TGI: no es un modelo de lenguaje.

## Comparativa con modelos similares

| Modelo | Tipo | Robots | Tarea | Resultado publicado | Licencia |
| --- | --- | ---: | --- | --- | --- |
| microduck-ma-017-spiral-in | MAPPO, actor compartido | 4 | Espiral contractante | 16/16, error 5,3 cm | no disponible |
| microduck-team-crossing | Política base multiagente | 4 | Cruce de equipo | 16/16, error 5,3 cm | no disponible |
| Independent steering | Controlador independiente | 4 | Espiral contractante | 16/16, error 5,2 cm | no disponible |
| pollen-robotics/microduck-policies (VelStand) | Gait de marcha | 1 | Locomoción individual | no disponible | no disponible |

La comparación es limitada: los tres controladores empatan en la evaluación publicada, y no hay datos de otros modelos multiagente de MicroDuck en la información disponible.

## Limitaciones y advertencias

- Es un coordinador de simulación: depende de posiciones del simulador, intenciones de compañeros y objetivos sincronizados. No hay muestras de Bluetooth, pruebas en mundo real ni comandos de hardware.
- El actor no debe usarse en un slot de marcha individual: está diseñado para la tarea de equipo.
- Las diferencias de coma flotante entre máquinas pueden cambiar los contactos y, con ellos, el resultado de la ejecución.
- Un solo contacto entre patos o un eje vertical del tronco igual o inferior a 0,75 invalida la ejecución completa; el margen de tolerancia es estrecho.
- El empate con los controladores de referencia (16/16 y errores de 5,2–5,3 cm) impide afirmar que el ajuste fino aporte mejora medible.
- La licencia no está disponible, por lo que no puede confirmarse el uso comercial ni la redistribución.
- El repositorio ocupa 0,0 GB y tiene 0 descargas y 0 likes: es un artefacto de investigación sin adopción registrada.
- No se publican parámetros totales, composición del dataset de entrenamiento ni detalles del crítico más allá de su existencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-017-spiral-in
- Modelo base: https://huggingface.co/cagataydev/microduck-team-crossing
- Colección MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Políticas MicroDuck de Pollen Robotics: https://huggingface.co/pollen-robotics/microduck-policies
- Replay de la demo: https://huggingface.co/cagataydev/microduck-ma-017-spiral-in/resolve/main/replay.mp4
- Actor: https://huggingface.co/cagataydev/microduck-ma-017-spiral-in/blob/main/actor.npz
- Crítico: https://huggingface.co/cagataydev/microduck-ma-017-spiral-in/blob/main/critic.pt
- Código fuente: https://huggingface.co/cagataydev/microduck-ma-017-spiral-in/blob/main/source.tar.gz
- Informe de evaluación: https://huggingface.co/cagataydev/microduck-ma-017-spiral-in/blob/main/report.json
- Ensayos emparejados: https://huggingface.co/cagataydev/microduck-ma-017-spiral-in/blob/main/trials.json
- Poses de reproducción: https://huggingface.co/cagataydev/microduck-ma-017-spiral-in/blob/main/episode.json
