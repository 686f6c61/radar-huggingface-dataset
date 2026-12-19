# cagataydev/microduck-ma-039-tidal-surge

## Resumen

Tidal Surge es un checkpoint de política multiagente para el robot cuadrúpedo MicroDuck de Pollen Robotics, desarrollado por el usuario cagataydev dentro de la colección MicroDuck Multi Agent (posición 39 de 50). No es un modelo de lenguaje: es un controlador de coordinación entrenado con MAPPO (Multi-Agent PPO) que resuelve una tarea coreografiada de cuatro robots ("ducks") que deben avanzar en cuña y retroceder a una línea trasera más ancha, pasando por dos checkpoints (a 6,0 s y 15,6 s) con tolerancia de 8,5 cm por robot.

La relevancia es doble: por un lado, demuestra un pipeline de entrenamiento guiado por planificador (un planificador compartido asigna arco y tiempo de liberación por robot y la política solo aprende ajustes locales de rumbo y ritmo); por otro, publica una evaluación pareada rigurosa sobre 16 semillas reservadas (83100–83115) con controles ablativo (planificador solo, MAPPO de primera pasada, Team Crossing original, dirección independiente). El resultado principal es 16/16 pasadas de equipo frente a 5/16 del checkpoint base.

El repositorio ocupa 0,0 GB y contiene pesos en `.npz`/`.pt`, código fuente y artefactos de evaluación. El modelo base es `cagataydev/microduck-team-crossing`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política actor-crítico MAPPO sobre observaciones locales; actor compartido entre 4 robots, crítico central solo en entrenamiento; capas ocultas heredadas de Team Crossing con cabeza de salida inicializada a cero |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje); ventana de observación: objetivo en marco de ruta local, movimiento propio, posiciones y velocidades relativas de 3 compañeros, vectores de objetivo anunciados y reloj de fase |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | actor en `.npz` (NumPy, cargado con `allow_pickle=False`); crítico en `.pt`; gait VelStand en `velstand.onnx` |

## Arquitectura y entrenamiento

El sistema es un controlador jerárquico en dos niveles. En el nivel superior, un actor a 2,5 Hz ajusta rumbo y ritmo; en el nivel inferior, un rastreador de rumbo y la marcha congelada Pollen VelStand convierten esas decisiones en consignas articulares a 50 Hz. La simulación corre en MuJoCo 4.2 a 200 Hz con retardo de servo y holgura mecánica. El actor comparte parámetros entre los cuatro robots y observa únicamente información local más los vectores de objetivo anunciados por los compañeros; el crítico central ve las cuatro poses, velocidades y metas durante el entrenamiento.

El entrenamiento usa MAPPO con 12 mundos de cuatro robots por actualización. La versión seleccionada ("Guided MAPPO") es una segunda pasada de 14 actualizaciones (se evalúa el update 5 de 14) sobre el checkpoint Team Crossing, con un planificador de rutas compartido que asigna un arco y un tiempo de liberación por robot en cada checkpoint; el actor aprende ajustes locales sobre esa guía. La primera pasada entrenó 24 actualizaciones sin planificador. La recompensa combina progreso de equipo, checkpoints superados, separación y equilibrio. La selección se hizo con 8 semillas de validación independientes, ordenando por pasadas de equipo y desempatando por contactos, estabilidad, llegadas y error con bonus de espaciado.

## Capacidades

- Coordinación multiagente de cuatro robots en una coreografía de cuña con avance y retroceso a línea trasera.
- Navegación a marcas con tolerancia de 8,5 cm en dos checkpoints con plazos fijos (6,0 s y 15,6 s).
- Mantenimiento de estabilidad: el criterio de fallo exige eje vertical muestreado > 0,75 y cero contactos entre robots o con troncos muestreados.
- Generalización a aleatorización física: fricción de suelo 0,80–1,13, tensión de alimentación 7,18–7,82 V, inicio, marcas, rumbo y retardo de motor aleatorizados.
- Ajuste local de rumbo y ritmo a partir de observaciones locales y objetivos anunciados (sin comunicación explícita más allá de los vectores de objetivo).
- No soporta tool calling, agentes de texto, razonamiento simbólico, visión, audio ni capacidades multilingües: es un controlador de simulación.

## Casos de uso

- Investigación en aprendizaje multiagente cooperativo: sirve como referencia reproducible de MAPPO con planificador guiado, ya que publica actor, crítico, código fuente, informe de puntuación y ensayos pareados para comparar variantes de entrenamiento.
- Benchmark de coordinación con restricciones de colisión: el escenario impone cero contactos y plazos estrictos, útil para medir políticas de evitación en espacios reducidos con cuatro agentes.
- Estudio de currículos y planificadores: la comparación planificador-solo (16/16, error medio 4,6 cm) frente a política aprendida permite aislar cuánto aporta el aprendizaje frente a la guía geométrica.
- Validación de robustez a incertidumbre física: la aleatorización de fricción, tensión y retardo de motor lo hace adecuado para probar políticas antes de transferirlas a hardware.
- Base para transferencia sim-to-real en robótica de enjambre: el pipeline MuJoCo + ONNX Runtime con marcha congelada es un punto de partida para políticas de marcha coordinada en cuadrúpedos pequeños.
- Docencia y divulgación: el replay en vídeo a 25 fps, las poses de episodio (`episode.json`) y la coreografía tabulada facilitan explicar coordinación multiagente sin infraestructura pesada.
- Control de formaciones en simulación: el patrón cuña/línea trasera es trasladable a escenarios de inspección o escolta en entornos simulados.

## Benchmarks y rendimiento

Evaluación sobre 16 semillas reservadas (83100–83115) con aleatorización física y plazos idénticos para todas las filas:

| Controller | Team passes | Runs with contact | Upright | Mean worst error |
|---|---:|---:|---:|---:|
| Guided MAPPO | 16/16 | 0 | 16/16 | 4,6 cm |
| First MAPPO pass | 5/16 | 0 | 16/16 | 9,5 cm |
| Planner alone | 16/16 | 0 | 16/16 | 4,6 cm |
| Original Team Crossing | 5/16 | 0 | 16/16 | 9,9 cm |
| Independent steering | 11/16 | 0 | 16/16 | 7,1 cm |

El propio autor advierte de que el empate entre Guided MAPPO y Planner alone no demuestra mejora por entrenamiento: el planificador por sí solo iguala el resultado en estas 16 semillas. El error peor es la mayor distancia de cualquier robot a su marca en el momento del plazo, promediada sobre las ejecuciones.

## Requisitos de hardware

- No requiere GPU: la inferencia es un actor pequeño en NumPy/ONNX Runtime a 2,5 Hz, más la marcha VelStand a 50 Hz y MuJoCo a 200 Hz.
- Entorno de ejecución declarado: MuJoCo 4.2, NumPy 2.5.5, ONNX Runtime 1.32 y el gait `velstand.onnx` en el directorio de código extraído.
- Cualquier CPU moderna sirve para reproducir el replay; el cuello de botella es la simulación física a 200 Hz, no la política.
- VRAM estimada: no disponible (no se publican requisitos de GPU; el entrenamiento usó 12 mundos de cuatro robots por actualización, sin detallar hardware).
- Opciones de despliegue: script Python del propio repositorio (`multi_guide.guided_play(Path("."), 39, 1, weights, record=True)`); no hay integración con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; el replay de referencia dura 15,6 s a 25 fps.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (16 semillas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-ma-039-tidal-surge | Coordinador multiagente MAPPO | no disponible | no aplica | 16/16 pasadas, 4,6 cm | no disponible | Hugging Face, 0 descargas |
| microduck-team-crossing | Política base multiagente | no disponible | no aplica | 5/16 pasadas, 9,9 cm | no disponible | Hugging Face (base_model) |
| Planner alone (control) | Planificador geométrico sin aprendizaje | no aplica | no aplica | 16/16 pasadas, 4,6 cm | no disponible | Incluido en el repositorio |
| Independent steering (control) | Dirección independiente por robot | no aplica | no aplica | 11/16 pasadas, 7,1 cm | no disponible | Incluido en el repositorio |

No se dispone de comparación con políticas de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Es un coordinador de simulación: depende de posiciones del simulador, intenciones de compañeros y objetivos sincronizados; no hay muestras de Bluetooth, pruebas en hardware real ni comandos de hardware.
- El actor no debe usarse en un slot de marcha individual: está entrenado para la tarea de equipo, no para locomoción aislada.
- El empate con el planificador solo (16/16 y 4,6 cm en ambos) cuestiona que el aprendizaje aporte mejora medible en este checkpoint.
- Diferencias de coma flotante entre máquinas pueden alterar los contactos y, por tanto, el resultado de la evaluación.
- Requiere la marcha congelada `velstand.onnx` de Pollen VelStand colocada en el directorio de código; sin ella no se reproduce el comportamiento.
- La licencia no está declarada en la información disponible, por lo que el uso comercial queda sin garantía legal.
- No hay datos de sesgos, alucinación ni multilingüismo porque no es un modelo de lenguaje; esas categorías no aplican.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-039-tidal-surge
- Colección MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Modelo base Team Crossing: https://huggingface.co/cagataydev/microduck-team-crossing
- Políticas MicroDuck de Pollen Robotics (gait VelStand): https://huggingface.co/pollen-robotics/microduck-policies
- Replay de demostración: https://huggingface.co/cagataydev/microduck-ma-039-tidal-surge/resolve/main/replay.mp4
- Póster del replay: https://huggingface.co/cagataydev/microduck-ma-039-tidal-surge/resolve/main/poster.jpg
- Actor seleccionado: https://huggingface.co/cagataydev/microduck-ma-039-tidal-surge/blob/main/actor.npz
- Crítico central: https://huggingface.co/cagataydev/microduck-ma-039-tidal-surge/blob/main/critic.pt
- Código fuente: https://huggingface.co/cagataydev/microduck-ma-039-tidal-surge/blob/main/source.tar.gz
- Informe de puntuación: https://huggingface.co/cagataydev/microduck-ma-039-tidal-surge/blob/main/report.json
- Ensayos pareados: https://huggingface.co/cagataydev/microduck-ma-039-tidal-surge/blob/main/trials.json
- Poses del episodio: https://huggingface.co/cagataydev/microduck-ma-039-tidal-surge/blob/main/episode.json
- Ejecución original del checkpoint: https://huggingface.co/cagataydev/microduck-ma-039-tidal-surge/tree/0976b52c1d7290d3059005092d7b9814de2ac87c
