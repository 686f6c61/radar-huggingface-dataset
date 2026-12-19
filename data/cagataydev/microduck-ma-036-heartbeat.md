# cagataydev/microduck-ma-036-heartbeat

## Resumen

`microduck-ma-036-heartbeat` es un checkpoint de política de control multiagente entrenado con MAPPO (Multi-Agent PPO) para coordinar a cuatro robots MicroDuck en un entorno simulado en MuJoCo. Lo publica el usuario `cagataydev` dentro de la colección "MicroDuck Multi Agent" y deriva por fine-tuning de `cagataydev/microduck-team-crossing`. La tarea, denominada "Heartbeat", consiste en que los cuatro robots contraigan su formación hacia un cuadrado compacto, la expandan y vuelvan a una distancia intermedia, moviéndose entre marcas interiores y exteriores sobre un reloj compartido de 20 segundos con tres checkpoints.

El modelo no es un LLM: es un actor de control con observaciones locales (posición y velocidad propias, de tres compañeros, vectores objetivo anunciados y reloj de fase) que emite consignas de rumbo y ritmo a 2,5 Hz. Esas consignas se traducen a objetivos articulares a 50 Hz mediante la marcha congelada Pollen VelStand, y la simulación física corre a 200 Hz. Su relevancia radica en que documenta de forma reproducible un caso de coordinación multiagente con planificador compartido y métricas de evaluación abiertas, algo poco habitual en repositorios de robótica simulada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política actor-crítico MAPPO; actor compartido entre 4 robots, crítico centralizado solo en entrenamiento |
| Parametros totales | No disponible (se distribuye `actor.npz` y `critic.pt` sin recuento de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje); ventana de observación local + reloj de fase de 20,0 s |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica |
| Licencia | No disponible |
| Formato de pesos | NumPy `.npz` (actor) y PyTorch `.pt` (crítico); marcha VelStand en ONNX (`velstand.onnx`) |

## Arquitectura y entrenamiento

La política sigue el esquema MAPPO con parámetros compartidos: un único actor se aplica a los cuatro robots, cada uno con observaciones en un marco de ruta local (objetivo propio, movimiento propio, posiciones y velocidades relativas de tres compañeros, vectores objetivo anunciados y reloj de fase). Durante el entrenamiento, un crítico centralizado observa las cuatro poses, velocidades y metas. El actor emite ajustes de rumbo y ritmo a 2,5 Hz; un rastreador de rumbo y la marcha congelada Pollen VelStand los convierten en objetivos articulares a 50 Hz, con simulación MuJoCo a 200 Hz incluyendo retardo de servo y holgura mecánica. La recompensa combina progreso del equipo, checkpoints superados, separación y equilibrio.

La versión seleccionada, "Guided MAPPO", se entrenó durante 14 actualizaciones con 12 mundos de cuatro robots por actualización, partiendo de las capas ocultas de Team Crossing y una cabeza de salida inicializada a cero. Un planificador de ruta compartido asigna a cada robot un arco y un instante de salida en cada checkpoint, y el actor aprende ajustes locales sobre esa ruta. La primera pasada del actor se entrenó 24 actualizaciones sin planificador. La selección se hizo con ocho semillas de validación independientes, priorizando pases de equipo y luego contactos, estabilidad, llegadas y error. La aleatorización física cubre fricción del suelo 0,80–1,13, tensión de alimentación 7,18–7,82 V, y posiciones, marcas, rumbo y retardo de motor aleatorizados.

## Capacidades

- Coordinación multiagente de cuatro robots en formación cuadrada con tres checkpoints y ventana de 20,0 s.
- Control de rumbo y ritmo a 2,5 Hz sobre una marcha congelada a 50 Hz.
- Observación de intenciones de compañeros (vectores objetivo anunciados) y sincronización mediante reloj de fase.
- Ejecución de rutas guiadas por planificador con ajustes locales aprendidos.
- Evaluación reproducible con semillas fijas (83100–83115), aleatorización física y plazos.
- Reproducción de la demo mediante `multi_guide.guided_play(Path("."), 36, 1, weights, record=True)`.
- No soporta tool calling, agentes conversacionales, visión, audio ni capacidades multilingües: es un controlador de simulación.

## Casos de uso

- Investigación en coordinación multiagente: el checkpoint sirve como referencia reproducible para comparar MAPPO guiado por planificador frente a MAPPO puro, planificador solo o control independiente bajo las mismas 16 semillas y condiciones físicas.
- Estudio de planificación y control jerárquico: permite analizar cómo un planificador de arcos y tiempos de salida reduce contactos (0 frente a 1 en MAPPO de primera pasada y 11 en Team Crossing) y mejora el error máximo medio (4,6 cm frente a 7,6 y 7,9 cm).
- Benchmark de robustez física: la aleatorización de fricción, tensión, rumbo y retardo de motor permite medir sensibilidad del controlador a perturbaciones antes de trasladar políticas a hardware.
- Formación de robots de bajo coste en simulación: la tarea de contraer, expandir y volver a distancia intermedia es un patrón útil para ensayar coreografías de enjambre con plazos estrictos (tolerancia de 8,5 cm por marca).
- Validación de marchas congeladas: el checkpoint se apoya en VelStand y puede emplearse para evaluar la compatibilidad de una marcha ONNX concreta con políticas de alto nivel a 2,5 Hz.
- Docencia y divulgación en aprendizaje por refuerzo: los archivos `report.json`, `trials.json` y `episode.json` permiten reproducir métricas y visualizaciones sin reentrenar.
- Línea base para extensiones: al compartir arquitectura con Team Crossing, sirve como punto de partida para nuevas tareas multiagente con entradas adicionales inicializadas a cero.

## Benchmarks y rendimiento

Evaluación sobre 16 semillas retenidas (83100–83115) con aleatorización física y plazos idénticos:

| Controlador | Pases de equipo | Ejecuciones con contacto | Erguidos | Error máximo medio |
|---|---:|---:|---:|---:|
| Guided MAPPO | 16/16 | 0 | 16/16 | 4,6 cm |
| Primera pasada MAPPO | 9/16 | 1 | 16/16 | 7,6 cm |
| Planificador solo | 16/16 | 0 | 16/16 | 4,6 cm |
| Team Crossing original | 5/16 | 11 | 16/16 | 7,9 cm |
| Dirección independiente | 10/16 | 6 | 16/16 | 5,4 cm |

El error máximo es la mayor distancia de cualquier robot a su marca en el instante debido, promediada sobre ejecuciones. El autor advierte explícitamente de que el empate entre Guided MAPPO y el planificador solo no demuestra que el entrenamiento mejore el rendimiento. Un solo contacto entre robots o un eje vertical muestreado del tronco igual o inferior a 0,75 falla la ejecución completa; la simulación no se reinicia entre checkpoints.

## Requisitos de hardware

- No se publican requisitos de VRAM ni de GPU; el actor es un `.npz` pequeño y el crítico un `.pt` usado solo en entrenamiento.
- La carga principal es la simulación MuJoCo a 200 Hz con cuatro robots, ejecutable en CPU; el autor no indica throughput ni latencia medidos.
- Entorno de ejecución declarado: MuJoCo 4.2, NumPy 2.5.5, ONNX Runtime 1.32 y la marcha fijada VelStand (`velstand.onnx` en el directorio de código extraído).
- Carga del actor con NumPy y `allow_pickle=False`; SHA-256 del actor: `1e77310c261e585684519ccc1a9378358d16f2e84f76065c5e12e3f39b4e398f`.
- No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI: no es un modelo de lenguaje.
- El autor advierte de que diferencias de coma flotante entre máquinas pueden alterar los contactos.

## Comparativa con modelos similares

| Modelo | Tipo | Coordinación | Pases (16 semillas) | Contactos | Error máximo medio | Licencia |
|---|---|---|---:|---:|---:|---|
| microduck-ma-036-heartbeat (Guided MAPPO) | Actor MAPPO + planificador | 4 robots, 3 checkpoints, 20 s | 16/16 | 0 | 4,6 cm | No disponible |
| microduck-team-crossing (base) | Actor MAPPO | Tarea previa de cruce de equipo | 5/16 | 11 | 7,9 cm | No disponible |
| Planificador solo (control interno) | Planificador sin ajustes aprendidos | Misma tarea Heartbeat | 16/16 | 0 | 4,6 cm | No disponible |
| Dirección independiente (control interno) | Control reactivo sin coordinación | Misma tarea Heartbeat | 10/16 | 6 | 5,4 cm | No disponible |

No se dispone de comparación con políticas de terceros fuera de la colección del autor.

## Limitaciones y advertencias

- Es un coordinador de simulación: depende de posiciones del simulador, intenciones de compañeros y objetivos sincronizados; no hay muestras de Bluetooth, pruebas en mundo real ni comandos de hardware.
- El actor no debe usarse como política individual de marcha; el autor indica que no pertenece a un slot de caminata individual.
- El empate con el planificador solo (16/16, 0 contactos, 4,6 cm) impide atribuir la mejora al aprendizaje; parte del rendimiento proviene del planificador de arcos y tiempos.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Diferencias de coma flotante entre máquinas pueden cambiar los contactos y, por tanto, el resultado de una ejecución.
- La evaluación se limita a 16 semillas retenidas y a una única tarea; no hay datos de generalización a otras formaciones, número de robots o condiciones físicas fuera del rango aleatorizado.
- El repositorio figura con 0,0 GB y 0 descargas: los artefactos pueden no estar completos o verificados por terceros.
- No se documentan sesgos ni riesgos de alucinación por no tratarse de un modelo generativo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-036-heartbeat
- Colección MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Modelo base Team Crossing: https://huggingface.co/cagataydev/microduck-team-crossing
- Marcha Pollen VelStand: https://huggingface.co/pollen-robotics/microduck-policies
- Replay de la demo: https://huggingface.co/cagataydev/microduck-ma-036-heartbeat/resolve/main/replay.mp4
- Póster de la demo: https://huggingface.co/cagataydev/microduck-ma-036-heartbeat/resolve/main/poster.jpg
- Actor (`actor.npz`): https://huggingface.co/cagataydev/microduck-ma-036-heartbeat/blob/main/actor.npz
- Crítico (`critic.pt`): https://huggingface.co/cagataydev/microduck-ma-036-heartbeat/blob/main/critic.pt
- Código fuente (`source.tar.gz`): https://huggingface.co/cagataydev/microduck-ma-036-heartbeat/blob/main/source.tar.gz
- Informe de puntuaciones (`report.json`): https://huggingface.co/cagataydev/microduck-ma-036-heartbeat/blob/main/report.json
- Ensayos emparejados (`trials.json`): https://huggingface.co/cagataydev/microduck-ma-036-heartbeat/blob/main/trials.json
- Poses de reproducción (`episode.json`): https://huggingface.co/cagataydev/microduck-ma-036-heartbeat/blob/main/episode.json
- Ejecución original (revisión `e74b889`): https://huggingface.co/cagataydev/microduck-ma-036-heartbeat/tree/e74b88928223ae6bf4ae7bb88dc3d552d3422be7
