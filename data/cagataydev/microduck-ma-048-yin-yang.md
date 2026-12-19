# cagataydev/microduck-ma-048-yin-yang

## Resumen

Yin Yang es un modelo de coordinación multiagente para el robot bípedo MicroDuck, desarrollado por el usuario cagataydev y publicado en Hugging Face. Se trata de una política de control (no de un modelo de lenguaje) entrenada con MAPPO (Multi-Agent Proximal Policy Optimization) sobre MuJoCo 4.2, que coordina a cuatro robots para que recorran una secuencia de tres checkpoints en 17,6 s sin colisionar entre ellos. Es el episodio 48 de una serie de 50 experimentos de la colección MicroDuck Multi Agent y se presenta como el episodio final ("Finale").

El modelo resuelve un problema de coreografía multirobot: intercambiar arcos opuestos, comprimirse hacia el centro y separarse sobre un eje rotado, manteniendo separación física en todo momento. La política se apoya en el gait congelado Pollen VelStand (50 Hz) para traducir las decisiones de alto nivel (rumbo y velocidad a 2,5 Hz) en objetivos articulares, mientras MuJoCo simula a 200 Hz con retardo de servo y holgura mecánica. Su relevancia radica en que demuestra coordinación descentralizada con un actor compartido entre cuatro robots y un crítico centralizado durante el entrenamiento, un patrón estándar en aprendizaje por refuerzo multiagente (CTDE).

El repositorio tiene un tamaño de 0,0 GB y no incluye pesos en formato estándar de Hugging Face, sino un actor en NumPy (`actor.npz`), un crítico en PyTorch (`critic.pt`) y un archivo de código fuente (`source.tar.gz`). No se dispone de licencia ni de idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política actor-crítico (MAPPO) con actor compartido entre 4 robots y crítico centralizado; controlador de rumbo y velocidad a 2,5 Hz sobre gait VelStand a 50 Hz |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; observa estado local, movimiento, posiciones/velocidades de 3 compañeros, vectores objetivo anunciados y reloj de fase) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | actor en NumPy (`.npz`, cargado con `allow_pickle=False`), crítico en PyTorch (`.pt`), código fuente en `.tar.gz`, gait en ONNX (`velstand.onnx`) |
| Modelo base | cagataydev/microduck-team-crossing |
| Pipeline | reinforcement-learning |
| Librería | pytorch |
| Tamaño del repo | 0,0 GB |
| Entorno de simulación | MuJoCo 4.2, NumPy 2.5.5, ONNX Runtime 1.32 |
| Actualización MAPPO | update 6 de 24, 12 mundos de cuatro robots por actualización |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema MAPPO con entrenamiento centralizado y ejecución descentralizada. Un único actor comparte parámetros entre los cuatro robots: cada pato observa su objetivo en un marco de ruta local, su propio movimiento, las posiciones y velocidades relativas de tres compañeros, los vectores objetivo anunciados por estos y el reloj de fase. Durante el entrenamiento, un crítico central ve las cuatro poses, velocidades y metas. El actor opera a 2,5 Hz ajustando rumbo y velocidad; un rastreador de rumbo y el gait congelado Pollen VelStand convierten esas decisiones en objetivos articulares a 50 Hz, mientras MuJoCo simula a 200 Hz con retardo de servo y holgura.

El entrenamiento parte del modelo Team Crossing con las nuevas entradas inicialmente con peso cero, y se ejecuta durante 24 actualizaciones MAPPO (el checkpoint seleccionado es el update 6). La recompensa combina progreso del equipo, checkpoints superados, separación entre robots y equilibrio. La aleatorización física incluye fricción del suelo entre 0,80 y 1,13, suministro entre 7,18 y 7,82 V, y posiciones iniciales, marcas, orientación y retardo de motor aleatorizados. El actor seleccionado tiene SHA-256 `3c7f1f30ab6b78d408c162dbf2f2f58c5c41071ea6464104861b7d71c9a75085`.

## Capacidades

- Coordinación multiagente de cuatro robots bípedos MicroDuck en simulación MuJoCo.
- Ejecución de una coreografía de tres checkpoints en 17,6 s: intercambio de arcos opuestos, compresión hacia el centro y separación sobre un eje rotado.
- Control de rumbo y velocidad a 2,5 Hz con seguimiento de trayectoria mediante un gait congelado (VelStand) a 50 Hz.
- Observación de intenciones de compañeros (vectores objetivo anunciados) y del reloj de fase para sincronización.
- Mantenimiento de separación física: el episodio falla si hay un solo contacto entre patos o si el eje vertical muestreado del tronco cae a 0,75 o menos.
- Tolerancia a aleatorización física (fricción, voltaje, posiciones, orientación y retardo de motor).
- No soporta tool calling, function calling, agentes de lenguaje, razonamiento textual, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Coreografía multirobot en simulación: el modelo coordina cuatro MicroDuck para ejecutar una secuencia de tres checkpoints con separación garantizada, útil para validar algoritmos de planificación multiagente antes de trasladarlos a hardware.
- Investigación en aprendizaje por refuerzo multiagente: sirve como referencia reproducible de MAPPO con actor compartido y crítico centralizado, con seeds, trials y reportes incluidos (`report.json`, `trials.json`, `episode.json`).
- Evaluación de políticas de control con aleatorización de dominio: los rangos de fricción (0,80–1,13), voltaje (7,18–7,82 V) y retardo de motor permiten medir robustez frente a variaciones físicas.
- Reproducción de demos y análisis de trayectorias: el script `multi_runtime.play(Path("."), 48, 1, weights, record=True)` regenera el replay y las poses del episodio para inspección cualitativa.
- Benchmark de coordinación multirobot: la tabla de 16 runs held-out (seeds 83100–83115) con métricas de pases de equipo, contactos, verticalidad y error máximo permite comparar controladores alternativos bajo las mismas condiciones.
- Estudio de transferencia sim-a-real: aunque el modelo no se ha probado en hardware, su dependencia de posiciones de simulador e intenciones sincronizadas lo convierte en un caso de estudio sobre qué información habría que estimar en un robot real.
- Docencia y divulgación: el replay en vídeo (25 fps) y la coreografía tabulada por tiempos y coordenadas facilitan explicar conceptos de control multiagente y sincronización.

## Benchmarks y rendimiento

Resultados de 16 runs held-out (seeds 83100–83115) con aleatorización física y plazos, según la model card:

| Controlador | Pases de equipo | Runs con contacto | Vertical | Error máximo medio |
|---|---:|---:|---:|---:|
| MAPPO | 16/16 | 0 | 16/16 | 5,3 cm |
| Original Team Crossing | 16/16 | 0 | 16/16 | 5,3 cm |
| Independent steering | 16/16 | 0 | 16/16 | 5,2 cm |

El autor advierte explícitamente de que un empate no demuestra que el entrenamiento haya mejorado el rendimiento. El error máximo se define como la mayor distancia de cualquier marca en su plazo, promediada entre runs.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el actor es un archivo NumPy pequeño (`actor.npz`) y el crítico PyTorch (`critic.pt`) solo se usa en entrenamiento, por lo que la inferencia es ligera.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU. La ejecución principal es CPU con MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32.
- Cabe en GPU consumer: sí, previsiblemente cualquier GPU consumer o incluso CPU, dado el tamaño del actor y del gait ONNX; no se publican cifras concretas.
- Opciones de despliegue: el runtime propio `multi_runtime` sobre MuJoCo 4.2 con ONNX Runtime para el gait VelStand (`velstand.onnx` debe colocarse en el directorio fuente extraído). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible; la model card indica 25 fps para el replay y frecuencias de control de 2,5 Hz (actor), 50 Hz (gait) y 200 Hz (simulación).
- Nota: diferencias de punto flotante entre máquinas pueden alterar los contactos durante la reproducción.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Yin Yang (cagataydev/microduck-ma-048-yin-yang) | Política MAPPO multiagente para MicroDuck | no disponible | no aplica | 16/16 pases, 0 contactos, error máximo 5,3 cm | no disponible | Hugging Face, repo 0,0 GB |
| Team Crossing (cagataydev/microduck-team-crossing) | Política multiagente base | no disponible | no aplica | 16/16 pases, 0 contactos, error máximo 5,3 cm | no disponible | Hugging Face |
| Pollen VelStand (pollen-robotics/microduck-policies) | Gait de locomoción congelado | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Independent steering | Controlador de referencia (no aprendido) | no disponible | no aplica | 16/16 pases, 0 contactos, error máximo 5,2 cm | no disponible | Referencia en la model card |

No se dispone de otros modelos comparables en la información proporcionada. Cabe señalar que, en los 16 runs held-out, Yin Yang, Team Crossing e Independent steering empatan en pases y contactos, con diferencias de 0,1 cm en error máximo a favor de Independent steering.

## Limitaciones y advertencias

- Es un coordinador de simulación: depende de posiciones del simulador, intenciones de compañeros y objetivos sincronizados; no hay muestras de Bluetooth, pruebas en mundo real ni comandos de hardware.
- El actor no debe usarse en un slot de marcha individual: está diseñado para coordinación de equipo.
- Un solo contacto entre patos o un eje vertical del tronco a 0,75 o menos falla todo el run; el margen físico es estricto.
- La simulación no se reinicia entre checkpoints, por lo que los errores se acumulan a lo largo de la secuencia.
- Diferencias de punto flotante entre máquinas pueden cambiar los contactos al reproducir el episodio.
- El autor advierte de que el empate con los controladores de referencia no demuestra mejora por entrenamiento.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- No se publican parámetros, requisitos de hardware ni datos de latencia; la reproducibilidad depende de versiones fijadas (MuJoCo 4.2, NumPy 2.5.5, ONNX Runtime 1.32) y del gait `velstand.onnx`.
- Sesgos conocidos y riesgo de alucinación: no aplica como modelo de lenguaje; el riesgo equivalente es la falta de generalización fuera de las condiciones de aleatorización entrenadas.
- El modelo se entrenó solo 6 de 24 actualizaciones MAPPO desde Team Crossing, con 12 mundos de cuatro robots por actualización, lo que limita la evidencia de ganancia frente al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-048-yin-yang
- Colección MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Modelo base Team Crossing: https://huggingface.co/cagataydev/microduck-team-crossing
- Gait Pollen VelStand: https://huggingface.co/pollen-robotics/microduck-policies
- Actor seleccionado: https://huggingface.co/cagataydev/microduck-ma-048-yin-yang/resolve/main/actor.npz
- Crítico central: https://huggingface.co/cagataydev/microduck-ma-048-yin-yang/resolve/main/critic.pt
- Código fuente: https://huggingface.co/cagataydev/microduck-ma-048-yin-yang/resolve/main/source.tar.gz
- Informe de puntuación: https://huggingface.co/cagataydev/microduck-ma-048-yin-yang/resolve/main/report.json
- Trials emparejados: https://huggingface.co/cagataydev/microduck-ma-048-yin-yang/resolve/main/trials.json
- Poses del episodio: https://huggingface.co/cagataydev/microduck-ma-048-yin-yang/resolve/main/episode.json
- Replay en vídeo: https://huggingface.co/cagataydev/microduck-ma-048-yin-yang/resolve/main/replay.mp4
- Póster del replay: https://huggingface.co/cagataydev/microduck-ma-048-yin-yang/resolve/main/poster.jpg
