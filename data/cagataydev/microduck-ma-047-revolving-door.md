# cagataydev/microduck-ma-047-revolving-door

## Resumen

`cagataydev/microduck-ma-047-revolving-door` es un modelo de control multi-agente entrenado con MAPPO (Multi-Agent PPO) para coordinar a cuatro robots MicroDuck en una tarea de simulacion llamada "Revolving Door". Forma parte de la coleccion MicroDuck Multi Agent del autor y ocupa la posicion 47 de 50, siendo la tarea final de la serie. El objetivo es que cuatro robots crucen por el centro en parejas opuestas y luego giren hacia los carriles siguientes, completando dos checkpoints sin colisionar entre ellos ni volcar.

El modelo no es un LLM ni un modelo generativo de texto: es una politica de control (actor) en formato NumPy (`actor.npz`) que se ejecuta a 2.5 Hz para ajustar rumbo y ritmo, apoyandose en una marcha congelada (Pollen VelStand) que convierte esas decisiones en consignas articulares a 50 Hz dentro de MuJoCo a 200 Hz. Se entrena a partir de `cagataydev/microduck-team-crossing` mediante fine-tuning con un planificador de rutas compartido que asigna un arco y un tiempo de liberacion a cada robot en cada checkpoint.

Su relevancia es acotada pero tecnica: demuestra que un actor compartido entre cuatro robots, con observaciones locales y un critico central durante el entrenamiento, puede resolver una tarea de coordinacion con restricciones duras de contacto (16 de 16 ejecuciones retenidas superadas con cero contactos y 4.2 cm de error medio maximo), superando tanto al planificador solo como a la politica base sin guiado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica actor-critico MAPPO (MLP con capas ocultas heredadas de Team Crossing y cabeza de salida inicializada a cero); actor compartido entre 4 robots |
| Parametros totales | No disponible (pesos en `actor.npz` y critico en `critic.pt`; no se indica el recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; observacion por paso con posiciones, velocidades, intenciones de companeros y reloj de fase) |
| Tipos de cuantizacion | No disponible (pesos NumPy en coma flotante; no se documenta cuantizacion) |
| Idiomas soportados | No aplica (control robótico, sin capacidades linguisticas) |
| Licencia | No disponible |
| Formato de pesos | `actor.npz` (NumPy, cargado con `allow_pickle=False`), `critic.pt` (PyTorch), `source.tar.gz` (codigo fuente) |

## Arquitectura y entrenamiento

El sistema sigue un esquema actor-critico MAPPO. Un unico actor con parametros compartidos entre los cuatro robots recibe, en un marco de ruta local, su objetivo, su movimiento, las posiciones y velocidades relativas de tres companeros, los vectores de objetivo anunciados por estos y el reloj de fase. Durante el entrenamiento, un critico central observa las cuatro poses, velocidades y metas. El actor opera a 2.5 Hz y ajusta rumbo y ritmo; un rastreador de rumbo y la marcha congelada Pollen VelStand traducen esas decisiones en consignas articulares a 50 Hz, con MuJoCo corriendo a 200 Hz con retardo de servo y holgura mecanica.

El entrenamiento parte de `cagataydev/microduck-team-crossing` con las nuevas entradas inicialmente a peso cero. La primera pasada del actor se entreno durante 24 actualizaciones; la alternativa seleccionada ("Guided MAPPO") se entreno 14 actualizaciones con un planificador de rutas compartido que asigna un arco y un tiempo de liberacion por robot en cada checkpoint, usando las capas ocultas de Team Crossing y una cabeza de salida inicializada a cero. Cada actualizacion emplea 12 mundos de cuatro robots. La recompensa combina progreso del equipo, checkpoints superados, separacion y equilibrio. La seleccion del checkpoint final se hizo con ocho semillas de validacion independientes, ordenando por pases de equipo, contactos, estabilidad, llegadas y error con bonus de espaciado. La version elegida corresponde a la actualizacion 10 de 14.

## Capacidades

- Coordinacion multi-agente de cuatro robots en una tarea de cruce con dos checkpoints y plazos temporales (7.2 s y 17.6 s).
- Control de rumbo y ritmo a 2.5 Hz con seguimiento de trayectorias en arcos asignados por un planificador.
- Evitacion de colisiones entre robots y mantenimiento de verticalidad (se falla la ejecucion si hay un solo contacto o si el eje vertical muestreado cae a 0.75 o menos).
- Generalizacion a condiciones aleatorizadas: friccion de suelo 0.80-1.13, tension de alimentacion 7.18-7.82 V, posiciones y rumbo iniciales aleatorios y retardo de motor.
- No dispone de generacion de texto, razonamiento simbolico, codigo, vision, audio, tool calling ni capacidades multilingues.
- No incluye modo de pensamiento ni etiquetas think; es una politica de control pura.

## Casos de uso

- Simulacion de coordinacion multi-robot en MuJoCo: reproducir la tarea "Revolving Door" con `multi_guide.guided_play(Path("."), 47, 1, weights, record=True)` para generar replays y validar el comportamiento del enjambre antes de portar la logica a otro simulador.
- Investigacion en aprendizaje por refuerzo multi-agente: usar el par actor/critico como linea base para estudiar el efecto de un planificador de rutas compartido frente a politicas puramente aprendidas en tareas con restricciones duras de contacto.
- Evaluacion de tecnicas de guiado (guided RL): comparar "Guided MAPPO" con "Planner alone" y "First MAPPO pass" sobre las mismas 16 semillas (83100-83115) para medir la contribucion del aprendizaje local frente al planificador.
- Benchmark de robustez a perturbaciones fisicas: someter la politica a los rangos de friccion y tension documentados para analizar la sensibilidad del control a variaciones de dinamica.
- Generacion de datos sinteticos de trayectorias: registrar poses (`episode.json`) para entrenar modelos de prediccion de trayectorias o para validar planificadores alternativos.
- Docencia y divulgacion en robotica: el replay a 25 fps y la coreografia nominal por colores (Cream, Sky, Lavender, Graphite) sirven como material didactico para explicar coordinacion multi-agente y plazos temporales.

## Benchmarks y rendimiento

Resultados sobre 16 semillas retenidas (83100-83115) con randomizacion fisica y plazos identicos:

| Controlador | Pases de equipo | Ejecuciones con contacto | Vertical | Error maximo medio |
|---|---:|---:|---:|---:|
| Guided MAPPO (seleccionado) | 16/16 | 0 | 16/16 | 4.2 cm |
| First MAPPO pass | 0/16 | 16 | 14/16 | 42.3 cm |
| Planner alone | 14/16 | 2 | 16/16 | 4.3 cm |
| Original Team Crossing | 0/16 | 16 | 15/16 | 48.2 cm |
| Independent steering | 0/16 | 16 | 14/16 | 53.4 cm |

El error maximo se define como la mayor distancia de cualquier robot a su marca cuando vence el plazo, promediada entre ejecuciones. El autor advierte que un empate no demuestra mejora por entrenamiento; por eso la comparativa incluye la alternativa aunque las puntuaciones empaten.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los pesos del actor son un fichero NumPy pequeno y el critico solo se usa en entrenamiento, por lo que la inferencia es ligera.
- GPU recomendadas: no se especifican; la ejecucion documentada usa MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32, y puede correr en CPU.
- Cabe en GPU de consumo: si, aunque no se documenta un requisito minimo; el cuello de botella es la simulacion fisica MuJoCo a 200 Hz, no la red neuronal.
- Opciones de despliegue: script Python del propio repositorio (`multi_guide.guided_play`), con `actor.npz` cargado via NumPy (`allow_pickle=False`) y la marcha `velstand.onnx` colocada en el directorio extraido del codigo fuente.
- Latencia y throughput: no disponibles; se documenta que diferencias de coma flotante entre maquinas pueden alterar los contactos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (16 semillas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-ma-047-revolving-door (Guided MAPPO) | Actor MAPPO multi-agente | No disponible | No aplica | 16/16 pases, 0 contactos, 4.2 cm | No disponible | Hugging Face |
| microduck-team-crossing (base) | Actor MAPPO multi-agente | No disponible | No aplica | 0/16 pases, 16 contactos, 48.2 cm | No disponible | Hugging Face |
| Planner alone (control interno) | Planificador de rutas sin aprendizaje | No aplica | No aplica | 14/16 pases, 2 contactos, 4.3 cm | No disponible | Incluido en el codigo fuente |
| Independent steering (control interno) | Direccionamiento independiente | No aplica | No aplica | 0/16 pases, 16 contactos, 53.4 cm | No disponible | Incluido en el codigo fuente |

No se dispone de comparativas con otros modelos publicados fuera de la coleccion MicroDuck Multi Agent.

## Limitaciones y advertencias

- Es un coordinador de simulacion: depende de posiciones del simulador, intenciones de companeros y objetivos sincronizados; no hay muestras de Bluetooth, pruebas en hardware real ni comandos fisicos.
- El actor no debe usarse en un slot de marcha individual; esta disenado para el control coordinado de cuatro robots.
- La evaluacion se limita a 16 semillas y a una unica tarea; no hay garantia de generalizacion a otras coreografias o densidades de robots.
- Diferencias de coma flotante entre maquinas pueden cambiar los contactos y, por tanto, el resultado de una ejecucion.
- El modelo falla la ejecucion completa ante un solo contacto o si el eje vertical muestreado cae a 0.75 o menos; no hay recuperacion tras colision.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- No se documentan sesgos ni riesgos de alucinacion por no ser un modelo linguistico, pero tampoco se documenta el recuento de parametros ni el coste de entrenamiento.
- El repositorio ocupa 0.0 GB segun Hugging Face y no se indica si los ficheros de replay y poses estan completos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-047-revolving-door
- Coleccion MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Modelo base Team Crossing: https://huggingface.co/cagataydev/microduck-team-crossing
- Politicas MicroDuck de Pollen Robotics (marcha VelStand): https://huggingface.co/pollen-robotics/microduck-policies
- Replay de la tarea: https://huggingface.co/cagataydev/microduck-ma-047-revolving-door/resolve/main/replay.mp4
- Poster del replay: https://huggingface.co/cagataydev/microduck-ma-047-revolving-door/resolve/main/poster.jpg
- Ejecucion original (revision): https://huggingface.co/cagataydev/microduck-ma-047-revolving-door/tree/663f48c690b2626a5261383ad382d67a9873d019
