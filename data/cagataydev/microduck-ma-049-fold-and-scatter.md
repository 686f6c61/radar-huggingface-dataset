# cagataydev/microduck-ma-049-fold-and-scatter

## Resumen

Fold and Scatter es un modelo de coordinación multi-agente para robots MicroDuck, desarrollado por el usuario cagataydev y publicado en Hugging Face como parte de la colección MicroDuck Multi Agent (posición 49 de 50). El modelo resuelve una tarea de navegación cooperativa en simulación MuJoCo: cuatro robots deben formar una columna estrecha, cruzar sus carriles centrales y volver a dispersarse, completando cada tramo de la secuencia sin colisionar entre ellos. La tarea se ejecuta en 17,2 s con tres checkpoints intermedios.

Técnicamente es un actor de política compartida entrenado con MAPPO (Multi-Agent PPO) guiado por un planificador de rutas. Cada robot observa su objetivo en un marco local, su movimiento, las posiciones y velocidades relativas de sus tres compañeros, sus vectores objetivo anunciados y un reloj de fase. Un crítico central ve las cuatro poses, velocidades y metas durante el entrenamiento. El actor de 2,5 Hz ajusta rumbo y ritmo, y un seguidor de rumbo junto con la marcha congelada Pollen VelStand los convierte en consignas articulares a 50 Hz.

El modelo es relevante como ejemplo de entrenamiento multi-agente guiado por planificador en robótica simulada: la versión seleccionada (Guided MAPPO) logra 15 de 16 episodios de equipo en semillas retenidas, frente a 5 de 16 del modelo base Team Crossing. No obstante, es un coordinador exclusivamente de simulación que depende de posiciones del simulador y objetivos sincronizados, sin implicación de hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política actor-crítico MAPPO con planificador de rutas compartido; actor de 2,5 Hz sobre marcha congelada Pollen VelStand a 50 Hz |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | actor.npz (NumPy), critic.pt (PyTorch); marcha velstand.onnx (ONNX Runtime) |

## Arquitectura y entrenamiento

El modelo es un coordinador multi-agente de tipo actor-crítico. Un único actor con parámetros compartidos se aplica a los cuatro robots; cada robot recibe como observación su objetivo en un marco de ruta local, su propio movimiento, las posiciones y velocidades relativas de los tres compañeros, los vectores objetivo anunciados por estos y el reloj de fase. Durante el entrenamiento, un crítico central observa las cuatro poses, velocidades y metas. El actor opera a 2,5 Hz y ajusta rumbo y ritmo; un seguidor de rumbo y la marcha congelada Pollen VelStand (de pollen-robotics/microduck-policies) generan consignas articulares a 50 Hz. MuJoCo se ejecuta a 200 Hz con retardo de servo y holgura mecánica.

El entrenamiento parte del modelo base cagataydev/microduck-team-crossing con nuevas entradas inicialmente a peso cero. La primera pasada del actor se entrenó durante 24 actualizaciones; la alternativa (Guided MAPPO) se entrenó durante 14 actualizaciones con un planificador de rutas compartido que asigna un arco y un tiempo de liberación por pato en cada checkpoint, usando las capas ocultas de Team Crossing y una cabeza de salida inicializada a cero. Cada actor aprende después ajustes locales de rumbo y ritmo. La versión seleccionada es Guided MAPPO, elegida con ocho semillas de validación separadas, ordenando primero por pases de equipo y después por contactos, estabilidad, llegadas y error con bonificación de espaciado. El actor seleccionado corresponde a la actualización 5 de 14, con 12 mundos de cuatro robots por actualización. La recompensa incluye progreso del equipo, checkpoints superados, separación y equilibrio.

## Capacidades

- Coordinación multi-agente de cuatro robots MicroDuck en simulación MuJoCo.
- Navegación cooperativa con formación de columna, cruce de carriles y dispersión final.
- Seguimiento de checkpoints con plazos definidos (tres checkpoints en 17,2 s).
- Evitación de colisiones entre robots (criterio de fallo: cualquier contacto entre patos).
- Mantenimiento de estabilidad (criterio de fallo: eje vertical muestreado del tronco ≤ 0,75).
- Ajuste de rumbo y ritmo a 2,5 Hz sobre marcha congelada a 50 Hz.
- Planificación de rutas con asignación de arcos y tiempos de liberación por robot.
- No incluye capacidades de lenguaje, visión, audio, tool calling ni razonamiento multi-paso en sentido de modelos fundacionales.

## Casos de uso

- Investigación en aprendizaje por refuerzo multi-agente: el modelo sirve como referencia reproducible para estudiar MAPPO con planificador guiado en tareas de formación y cruce, comparando Guided MAPPO frente a MAPPO puro, planificador solo y control independiente.
- Evaluación de políticas de coordinación en simulación: permite medir pases de equipo, contactos, estabilidad y error máximo en semillas retenidas (83100–83115) con aleatorización física y plazos, útil para validar metodologías de evaluación.
- Desarrollo de controladores jerárquicos para robótica: el esquema actor de 2,5 Hz más marcha congelada a 50 Hz y MuJoCo a 200 Hz sirve de plantilla para pipelines de control por capas con retardo de servo y holgura.
- Benchmarking de planificadores de rutas: la comparación entre Guided MAPPO, planificador solo y control independiente permite aislar cuánto aporta el aprendizaje frente a la planificación geométrica.
- Reproducción de demos y análisis de fallos: el repositorio incluye replay, informe de puntuación, ensayos emparejados y poses de episodio, útiles para auditar episodios fallidos (1 de 16 en la evaluación).
- Estudio de robustez a aleatorización física: con fricción de suelo 0,80–1,13, tensión 7,18–7,82 V y retardo de motor aleatorio, el modelo sirve para analizar sensibilidad a perturbaciones en simulación.
- Docencia en robótica y RL: como caso compacto (4 robots, 3 checkpoints, 17,2 s) resulta adecuado para ilustrar coordinación multi-agente con observaciones compartidas y crítico central.

## Benchmarks y rendimiento

Resultados en 16 semillas retenidas (83100–83115) con aleatorización física y plazos, según la model card:

| Controlador | Pases de equipo | Ejecuciones con contacto | Erguidos | Error máximo medio |
|---|---:|---:|---:|---:|
| Guided MAPPO | 15/16 | 0 | 16/16 | 6,5 cm |
| Primera pasada MAPPO | 12/16 | 0 | 16/16 | 7,0 cm |
| Planificador solo | 14/16 | 0 | 16/16 | 6,4 cm |
| Team Crossing original | 5/16 | 9 | 16/16 | 6,7 cm |
| Dirección independiente | 0/16 | 16 | 13/16 | 8,8 cm |

El error máximo se define como la mayor distancia de cualquier pato a su marca cuando vence el plazo, promediada entre ejecuciones. La model card advierte que un empate no demuestra mejora de rendimiento y que la comparación incluye la alternativa aunque las puntuaciones empaten. El replay ilustra un inicio adicional distinto de los 16 episodios evaluados; 1 de los 16 episodios de equipo falló.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el modelo es una política pequeña de robótica simulada; no se publican requisitos de memoria).
- GPU recomendadas: no disponible. La inferencia se ejecuta con MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32, por lo que puede correr en CPU.
- Cabe en GPU de consumo: no disponible como dato explícito; por el tamaño del repositorio (0,0 GB) y el stack de ejecución, es viable en CPU y en cualquier GPU de consumo.
- Opciones de despliegue: ejecución local con MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32; carga de actor.npz con NumPy (`allow_pickle=False`) y ejecución de `multi_guide.guided_play(Path("."), 49, 1, weights, record=True)` para reproducir la demo. La marcha velstand.onnx debe colocarse en el directorio extraído del código fuente. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles. La model card indica que las diferencias de coma flotante entre máquinas pueden cambiar los contactos.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Pases de equipo (16 semillas) | Contactos | Erguidos | Error máximo medio | Licencia |
|---|---|---|---:|---:|---:|---:|---|
| microduck-ma-049-fold-and-scatter (Guided MAPPO) | Actor MAPPO guiado por planificador | Fold and Scatter (4 patos, 3 checkpoints) | 15/16 | 0 | 16/16 | 6,5 cm | no disponible |
| microduck-team-crossing | MAPPO base | Team Crossing | 5/16 | 9 | 16/16 | 6,7 cm | no disponible |
| Planificador solo (control) | Planificador geométrico sin aprendizaje | Fold and Scatter | 14/16 | 0 | 16/16 | 6,4 cm | no disponible |
| Dirección independiente (control) | Control sin coordinación | Fold and Scatter | 0/16 | 16 | 13/16 | 8,8 cm | no disponible |

No se dispone de comparativas con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un coordinador exclusivamente de simulación: depende de posiciones del simulador, intenciones de los compañeros y objetivos sincronizados.
- No se han realizado pruebas con Bluetooth, hardware real ni comandos de hardware.
- El actor no debe usarse en un slot de marcha individual.
- Criterio de fallo estricto: un solo contacto entre patos o un eje vertical del tronco ≤ 0,75 invalida toda la ejecución; la simulación no se reinicia entre checkpoints.
- Las diferencias de coma flotante entre máquinas pueden alterar los contactos observados.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- El modelo base Team Crossing original muestra un rendimiento notablemente inferior (5/16 pases, 9 contactos), lo que evidencia la dependencia de la guía del planificador.
- Un empate en la comparación no demuestra mejora de rendimiento; la selección se hizo con ocho semillas de validación separadas.
- No se publican parámetros totales, contexto, idiomas ni cuantizaciones aplicables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-049-fold-and-scatter
- Colección MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Modelo base Team Crossing: https://huggingface.co/cagataydev/microduck-team-crossing
- Políticas MicroDuck de Pollen Robotics (marcha VelStand): https://huggingface.co/pollen-robotics/microduck-policies
- Replay de la demo: https://huggingface.co/cagataydev/microduck-ma-049-fold-and-scatter/resolve/main/replay.mp4
- Póster de la demo: https://huggingface.co/cagataydev/microduck-ma-049-fold-and-scatter/resolve/main/poster.jpg
- Actor seleccionado: https://huggingface.co/cagataydev/microduck-ma-049-fold-and-scatter/blob/main/actor.npz
- Crítico central: https://huggingface.co/cagataydev/microduck-ma-049-fold-and-scatter/blob/main/critic.pt
- Código fuente: https://huggingface.co/cagataydev/microduck-ma-049-fold-and-scatter/blob/main/source.tar.gz
- Informe de puntuación: https://huggingface.co/cagataydev/microduck-ma-049-fold-and-scatter/blob/main/report.json
- Ensayos emparejados: https://huggingface.co/cagataydev/microduck-ma-049-fold-and-scatter/blob/main/trials.json
- Poses de episodio: https://huggingface.co/cagataydev/microduck-ma-049-fold-and-scatter/blob/main/episode.json
- Ejecución original: https://huggingface.co/cagataydev/microduck-ma-049-fold-and-scatter/tree/9275f981e1e680e6c422404642857f936ba140bf
