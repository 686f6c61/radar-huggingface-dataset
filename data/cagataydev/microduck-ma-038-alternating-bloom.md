# cagataydev/microduck-ma-038-alternating-bloom

## Resumen

Alternating Bloom es un checkpoint de política multiagente para el robot cuadrúpedo MicroDuck, desarrollado por el usuario cagataydev dentro de la colección MicroDuck Multi Agent (posición 38 de 50). No es un modelo de lenguaje: es un actor de control entrenado con MAPPO (Multi-Agent Proximal Policy Optimization) que coordina a cuatro robots para que alternen sus posiciones entre un anillo interior y uno exterior, alcanzando marcas concretas en plazos sincronizados mediante un reloj compartido.

El modelo parte del checkpoint Team Crossing y añade un planificador de rutas compartido que asigna a cada pato un arco y un instante de liberación en cada checkpoint; después, cada actor aprende ajustes locales de rumbo y velocidad. La evaluación sobre 16 semillas retenidas (83100–83115) con aleatorización física y plazos muestra 12/16 episodios de equipo superados, sin contactos entre robots y con un error máximo medio de 5,7 cm.

Su relevancia es acotada pero clara: sirve como referencia reproducible de coordinación multiagente en simulación MuJoCo para robótica de enjambre, con artefactos de evaluación completos (informe de puntuación, ensayos emparejados, poses de reproducción) y pesos exportados en NPZ y PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor-crítico MAPPO con planificador de rutas compartido; actor por tarea con parámetros compartidos entre 4 robots |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; observa estado local, tres compañeros, vectores objetivo y reloj de fase) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de control robótico) |
| Licencia | no disponible |
| Formato de pesos | actor.npz (NumPy, cargado con allow_pickle=False), critic.pt (PyTorch), source.tar.gz |

## Arquitectura y entrenamiento

Se trata de un sistema de aprendizaje por refuerzo multiagente con arquitectura actor-crítico. Un único actor comparte parámetros entre los cuatro robots; cada pato observa su objetivo en un marco de ruta local, su propio movimiento, las posiciones y velocidades relativas de tres compañeros, los vectores objetivo anunciados por estos y el reloj de fase. El crítico central ve las cuatro poses, velocidades y metas durante el entrenamiento. La primera pasada partió de Team Crossing con las entradas nuevas inicializadas a peso cero; la segunda pasada entrenó 14 actualizaciones con un planificador compartido que asigna arco y tiempo de liberación por pato en cada checkpoint, usando las capas ocultas de Team Crossing y una cabeza de salida inicializada a cero. Cada actor aprende después ajustes locales de rumbo y velocidad.

El bucle de control opera en tres frecuencias: el actor decide a 2,5 Hz, un rastreador de rumbo y la marcha congelada Pollen VelStand traducen esas decisiones a objetivos articulares a 50 Hz, y MuJoCo simula a 200 Hz con retardo de servo y holgura mecánica. El entrenamiento recompensa el progreso del equipo, los checkpoints superados, la separación entre robots y el equilibrio. La aleatorización física incluye fricción de suelo 0,80–1,13, tensión de alimentación 7,18–7,82 V, y variación de posición inicial, marcas, rumbo y retardo de motor. Cada actualización emplea 12 mundos de cuatro robots. Las dependencias de ejecución son MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32.

## Capacidades

- Coordinación multiagente de cuatro robots con un actor de parámetros compartidos.
- Navegación hacia marcas objetivo con plazos sincronizados (checkpoints a 4,0 s y 12,4 s).
- Mantenimiento de separación entre robots: el criterio de fallo penaliza cualquier contacto entre patos.
- Control de rumbo y velocidad a 2,5 Hz sobre una marcha congelada (Pollen VelStand) a 50 Hz.
- Estabilidad postural: se exige eje vertical del tronco por encima de 0,75 en todo momento.
- Observación de intenciones de compañeros (vectores objetivo anunciados) y reloj de fase compartido.
- Reproducción determinista de episodios con semilla fija (por ejemplo, semilla 1) y grabación de poses.
- No soporta tool calling, agentes de texto, visión, audio ni capacidades multilingües: es una política de control, no un modelo generativo.

## Casos de uso

- Investigación en coordinación multiagente: el checkpoint sirve como línea base reproducible para comparar algoritmos MAPPO frente a planificadores puros, gracias a sus 16 semillas fijas y a los ensayos emparejados publicados.
- Evaluación de planificadores de rutas: la comparación entre Guided MAPPO y "Planner alone" (ambos 12/16) permite medir cuánto aporta el aprendizaje frente a la asignación geométrica de arcos y tiempos de liberación.
- Formación de enjambres robóticos en simulación: el patrón de alternancia entre anillo interior y exterior es aplicable a tareas de relevo de posiciones con reloj compartido, como patrullas o cobertura de puntos de vigilancia.
- Estudio de robustez a incertidumbre física: la aleatorización de fricción, tensión y retardo de motor permite analizar la degradación de la política ante variaciones de hardware antes de trasladarla a plataformas reales.
- Benchmark de contacto y seguridad: al fallar el episodio completo ante un solo contacto entre robots, el modelo sirve para evaluar políticas de evitación de colisiones en espacios reducidos.
- Reproducción y auditoría de experimentos: los archivos report.json, trials.json y episode.json permiten inspeccionar fallos individuales (4 de 16 episodios fallaron) y verificar la selección del checkpoint con semillas de validación separadas.
- Integración en pipelines de simulación: el actor.npz se carga con NumPy y se ejecuta mediante multi_guide.guided_play, lo que facilita incorporarlo a entornos de evaluación automatizados.

## Benchmarks y rendimiento

Evaluación sobre 16 semillas retenidas (83100–83115) con aleatorización física y plazos:

| Controlador | Éxitos de equipo | Ejecuciones con contacto | Erguidos | Error máximo medio |
|---|---:|---:|---:|---:|
| Guided MAPPO (seleccionado) | 12/16 | 0 | 16/16 | 5,7 cm |
| Primera pasada MAPPO | 1/16 | 1 | 16/16 | 9,7 cm |
| Solo planificador | 12/16 | 0 | 16/16 | 5,7 cm |
| Team Crossing original | 3/16 | 0 | 16/16 | 9,2 cm |
| Dirección independiente | 3/16 | 3 | 16/16 | 9,2 cm |

El error máximo se define como la mayor distancia de cualquier marca en su plazo, promediada sobre las ejecuciones. El autor advierte que el empate entre Guided MAPPO y el planificador solo no demuestra mejora por entrenamiento. La selección del checkpoint usó ocho semillas de validación separadas, ordenando por éxitos de equipo y después por contactos, estabilidad, llegadas y error con una bonificación de separación. En la reproducción con semilla 1, los cuatro robots llegaron a todos los checkpoints a 25 fps; la duración del episodio es de 12,4 s con dos checkpoints.

## Requisitos de hardware

- No requiere GPU: la inferencia es una política pequeña en NumPy/ONNX Runtime a 2,5 Hz de decisión, con simulación MuJoCo a 200 Hz.
- El coste computacional dominante es la simulación física de cuatro robots en MuJoCo, no la red neuronal; cualquier CPU moderna es suficiente para ejecutar un episodio.
- Para entrenamiento (12 mundos de cuatro robots por actualización, 14–24 actualizaciones) se recomienda una GPU consumer o una CPU multinúcleo; no se publican cifras de VRAM.
- Despliegue: ejecución local con MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32; la marcha VelStand debe colocarse como velstand.onnx en el directorio extraído del código fuente.
- Latencia y throughput estimados: no disponibles. El autor indica que diferencias de coma flotante entre máquinas pueden alterar los contactos.

## Comparativa con modelos similares

| Modelo | Tipo | Éxitos de equipo (16 semillas) | Contactos | Error máximo medio | Licencia |
|---|---|---:|---:|---:|---|
| Alternating Bloom (Guided MAPPO) | Política MAPPO + planificador | 12/16 | 0 | 5,7 cm | no disponible |
| Team Crossing original | Política MAPPO base | 3/16 | 0 | 9,2 cm | no disponible |
| Solo planificador | Planificador geométrico sin aprendizaje | 12/16 | 0 | 5,7 cm | no disponible |
| Dirección independiente | Control heurístico por robot | 3/16 | 3 | 9,2 cm | no disponible |

Los tres comparadores pertenecen al mismo ecosistema MicroDuck y se evaluaron con las mismas 16 semillas, aleatorización física y plazos. No se dispone de comparación con políticas de otros proyectos.

## Limitaciones y advertencias

- Es un coordinador de simulación: depende de posiciones del simulador, intenciones de compañeros y objetivos sincronizados; no hay ensayos en hardware real, muestras de Bluetooth ni comandos físicos.
- El actor no debe usarse como controlador individual de marcha; está diseñado para el rol de coordinación dentro del equipo.
- El empate con el planificador solo (12/16 y 5,7 cm en ambos) cuestiona la contribución del aprendizaje en esta tarea concreta.
- Cuatro de los 16 episodios de equipo fallaron; el replay mostrado corresponde a un inicio adicional, no a uno de los fallos.
- Un solo contacto entre robots o un eje vertical del tronco igual o inferior a 0,75 invalida el episodio completo.
- Diferencias de coma flotante entre máquinas pueden modificar los contactos y, por tanto, el resultado de la evaluación.
- La licencia no está declarada en la información disponible, por lo que no puede asumirse uso comercial.
- No se publican parámetros totales, requisitos de VRAM ni cifras de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-038-alternating-bloom
- Colección MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Modelo base Team Crossing: https://huggingface.co/cagataydev/microduck-team-crossing
- Políticas MicroDuck de Pollen Robotics (marcha VelStand): https://huggingface.co/pollen-robotics/microduck-policies
- Replay del episodio: https://huggingface.co/cagataydev/microduck-ma-038-alternating-bloom/resolve/main/replay.mp4
- Póster del replay: https://huggingface.co/cagataydev/microduck-ma-038-alternating-bloom/resolve/main/poster.jpg
- Actor seleccionado: https://huggingface.co/cagataydev/microduck-ma-038-alternating-bloom/blob/main/actor.npz
- Crítico central: https://huggingface.co/cagataydev/microduck-ma-038-alternating-bloom/blob/main/critic.pt
- Código fuente: https://huggingface.co/cagataydev/microduck-ma-038-alternating-bloom/blob/main/source.tar.gz
- Informe de puntuación: https://huggingface.co/cagataydev/microduck-ma-038-alternating-bloom/blob/main/report.json
- Ensayos emparejados: https://huggingface.co/cagataydev/microduck-ma-038-alternating-bloom/blob/main/trials.json
- Poses del episodio: https://huggingface.co/cagataydev/microduck-ma-038-alternating-bloom/blob/main/episode.json
- Ejecución original (revisión previa): https://huggingface.co/cagataydev/microduck-ma-038-alternating-bloom/tree/8e7f59ba17f65d19955033b064b80b1a7ee1a284
