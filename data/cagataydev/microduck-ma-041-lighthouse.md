# cagataydev/microduck-ma-041-lighthouse

## Resumen

Lighthouse es un modelo de control multiagente para robots MicroDuck en simulacion MuJoCo, desarrollado por el usuario cagataydev y publicado en Hugging Face. Forma parte de la coleccion MicroDuck Multi Agent y ocupa la posicion 41 de 50 en la serie. El modelo resuelve una tarea de coordinacion concreta: mantener un faro central mientras tres patos rotan entre estaciones exteriores, protegiendo las posiciones ancla durante la rotacion.

Tecnicamente es un controlador MAPPO (Multi-Agent Proximal Policy Optimization) con un actor compartido entre cuatro robots y un critico central que solo se usa durante el entrenamiento. El actor opera a 2,5 Hz y ajusta rumbo y ritmo; un rastreador de rumbo y la marcha congelada Pollen VelStand traducen esas decisiones a objetivos articulares a 50 Hz dentro de MuJoCo, que corre a 200 Hz con retardo de servo y holgura mecanica.

Su relevancia es experimental: demuestra que un planificador de rutas compartido combinado con ajustes locales aprendidos (Guided MAPPO) supera tanto al entrenamiento MAPPO inicial como a un planificador sin aprendizaje en una tarea de coordinacion con restricciones de contacto. No es un modelo de lenguaje ni de vision, sino una politica de control para simulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica actor-critico MAPPO (actor compartido por 4 robots, critico central solo en entrenamiento) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (observaciones por paso con reloj de fase; no es un modelo de secuencia) |
| Tipos de cuantizacion | no disponible (pesos en NPZ para el actor y PT para el critico) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | actor.npz (NumPy, cargado con allow_pickle=False), critic.pt (PyTorch), velstand.onnx (marcha congelada) |

## Arquitectura y entrenamiento

El sistema es un controlador jerarquico. Un actor por tarea comparte parametros entre los cuatro robots: cada pato observa su objetivo en un marco de ruta local, su propio movimiento, las posiciones y velocidades relativas de sus tres companeros, los vectores de objetivo anunciados por estos y el reloj de fase. Durante el entrenamiento, un critico central ve las cuatro poses, velocidades y metas. El actor se ejecuta a 2,5 Hz y emite ajustes de rumbo y ritmo; un rastreador de rumbo y la marcha Pollen VelStand los convierten en objetivos articulares a 50 Hz, con MuJoCo a 200 Hz incluyendo retardo de servo y holgura.

El entrenamiento parte de Team Crossing con nuevas entradas inicialmente a peso cero. La primera pasada entreno el actor durante 24 actualizaciones. La segunda pasada (Guided MAPPO) entreno 14 actualizaciones con un planificador de rutas compartido que asigna un arco y un tiempo de liberacion por pato en cada checkpoint, usando las capas ocultas de Team Crossing y una cabeza de salida inicializada a cero; cada actor aprende ajustes locales de rumbo y ritmo. La seleccion se hizo con ocho semillas de validacion separadas, priorizando pases de equipo, contactos, estabilidad, llegadas y error. La recompensa combina progreso del equipo, checkpoints superados, separacion y equilibrio. El entrenamiento usa 12 mundos de cuatro robots por actualizacion, con friccion de suelo 0,80-1,13, suministro 7,18-7,82 V y aleatorizacion de inicio, marcas, rumbo y retardo de motor.

## Capacidades

- Coordinacion multiagente de cuatro robots en una tarea de rotacion con posiciones ancla.
- Seguimiento de rutas con planificador de arcos y tiempos de liberacion por checkpoint.
- Ajuste local aprendido de rumbo y ritmo sobre la ruta asignada.
- Control de contacto: la tarea falla si hay un solo contacto entre patos o si el eje vertical muestreado del tronco cae a 0,75 o menos.
- Observacion de intenciones de companeros (vectores de objetivo anunciados) y reloj de fase sincronizado.
- Ejecucion en simulacion MuJoCo 4.2 con NumPy 2.5.5 y ONNX Runtime 1.32.
- No soporta tool calling, agentes de texto, razonamiento simbolico, vision, audio ni capacidades multilingues.

## Casos de uso

- Investigacion en aprendizaje por refuerzo multiagente: banco de pruebas reproducible para comparar MAPPO guiado frente a MAPPO estandar y planificadores sin aprendizaje en una tarea con restricciones de contacto y plazos.
- Evaluacion de planificadores de rutas: el control "Planner alone" permite aislar el efecto del planificador frente al del aprendizaje, util para estudiar cuanto aporta cada componente.
- Estudio de robustez a aleatorizacion fisica: las variaciones de friccion, voltaje, rumbo inicial y retardo de motor permiten medir sensibilidad del controlador a incertidumbre de simulacion.
- Docencia en robotica multiagente: la coreografia nominal en coordenadas (0,0), (47,0), (-24,41), (-24,-41) y los plazos de 7,2 s sirven como ejemplo concreto de coordinacion con marcas y ventanas temporales.
- Generacion de datos de demostracion: la reproduccion con `multi_guide.guided_play(Path("."), 41, 1, weights, record=True)` produce videos y poses de episodio utiles para analisis cualitativo o como datos de imitacion.
- Validacion de pipelines de simulacion: sirve para verificar que un entorno MuJoCo con servo lag, backlash y solver de contacto compartido se comporta de forma consistente entre maquinas (el autor advierte que diferencias de coma flotante pueden cambiar los contactos).

## Benchmarks y rendimiento

Resultados sobre 16 semillas retenidas (83100-83115) con aleatorizacion fisica y plazos:

| Controlador | Pases de equipo | Ejecuciones con contacto | Erguidos | Error peor medio |
|---|---:|---:|---:|---:|
| Guided MAPPO | 16/16 | 0 | 16/16 | 3,9 cm |
| Primera pasada MAPPO | 6/16 | 10 | 16/16 | 4,8 cm |
| Solo planificador | 16/16 | 0 | 16/16 | 4,0 cm |
| Team Crossing original | 0/16 | 16 | 14/16 | 31,0 cm |
| Direccionamiento independiente | 16/16 | 0 | 16/16 | 4,8 cm |

El error peor es la mayor distancia de cualquier marca cuando vence su plazo, promediada entre ejecuciones. El autor advierte que un empate no demuestra mejora por entrenamiento: Guided MAPPO y el planificador solo empatan en pases y contactos, con 0,1 cm de diferencia en error. La version seleccionada es Guided MAPPO, actualizacion 10 de 14, con 12 mundos de cuatro robots por actualizacion. SHA-256 del actor: `630b8444bd30f0e786a1ada3639d510bab79b0e40288c9a0288938a2bf910a14`.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y los pesos son un actor en NPZ y un critico en PT, por lo que la huella en memoria es minima.
- GPU recomendadas: no disponible; el runtime descrito (MuJoCo 4.2, NumPy 2.5.5, ONNX Runtime 1.32) puede ejecutarse en CPU, aunque no se especifican requisitos.
- Cabida en GPU consumer: no disponible; por el tamano del repositorio es previsible que quepa en cualquier GPU consumer, pero el autor no lo documenta.
- Opciones de despliegue: ejecucion directa con Python, NumPy y ONNX Runtime segun las instrucciones de la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; la simulacion corre a 200 Hz, el controlador a 2,5 Hz y el rastreador de rumbo a 50 Hz, pero no se publican tiempos de pared ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Pases de equipo (16 semillas) | Contactos | Licencia |
|---|---|---|---:|---:|---|
| Lighthouse (Guided MAPPO) | MAPPO multiagente | Faro central con rotacion | 16/16 | 0 | no disponible |
| Team Crossing (modelo base) | MAPPO multiagente | Cruce de equipo | 0/16 | 16 | no disponible |
| Planner alone (control interno) | Planificador sin aprendizaje | Faro central con rotacion | 16/16 | 0 | no disponible |
| Independent steering (control interno) | Direccionamiento independiente | Faro central con rotacion | 16/16 | 0 | no disponible |

No se dispone de modelos externos comparables en la informacion proporcionada. La unica referencia directa es Team Crossing, del mismo autor y usado como inicializacion, que falla por completo en esta tarea (0/16 pases y contacto en las 16 ejecuciones).

## Limitaciones y advertencias

- Es un coordinador de simulacion: depende de posiciones del simulador, intenciones de companeros y objetivos sincronizados. No hay muestras de Bluetooth, pruebas en mundo real ni comandos de hardware.
- El actor no debe usarse como politica de marcha individual; el autor indica explicitamente que no pertenece a una ranura de caminata individual.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Riesgo de alucinacion no aplica (no es un modelo generativo), pero si existe fragilidad numerica: diferencias de coma flotante entre maquinas pueden cambiar los contactos y, por tanto, el resultado de una ejecucion.
- El empate con el planificador solo y con el direccionamiento independiente en pases y contactos cuestiona que el aprendizaje aporte mejora sustancial en esta tarea; la unica ventaja medida es de 0,1 cm en error peor medio.
- Requiere el archivo `velstand.onnx` colocado en el directorio de codigo extraido; sin el, la reproduccion falla.
- Dependencias fijadas a versiones concretas (MuJoCo 4.2, NumPy 2.5.5, ONNX Runtime 1.32); cambios de version pueden alterar el comportamiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- Los datos de la model card son afirmaciones del autor; no hay publicacion revisada por pares asociada en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-041-lighthouse
- Coleccion MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Modelo base Team Crossing: https://huggingface.co/cagataydev/microduck-team-crossing
- Politicas Pollen VelStand: https://huggingface.co/pollen-robotics/microduck-policies
- Replay de la tarea: https://huggingface.co/cagataydev/microduck-ma-041-lighthouse/resolve/main/replay.mp4
- Poster del replay: https://huggingface.co/cagataydev/microduck-ma-041-lighthouse/resolve/main/poster.jpg
- Ejecucion original (rama): https://huggingface.co/cagataydev/microduck-ma-041-lighthouse/tree/b96b5645ee26f189529b0d7cd4804685209b48c1
- Archivos del repositorio: actor.npz, critic.pt, source.tar.gz, report.json, trials.json, episode.json (en la raiz del repositorio del modelo)
