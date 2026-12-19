# cagataydev/microduck-ma-028-dogleg

## Resumen

MicroDuck MA-028 Dogleg es una política de coordinación multiagente entrenada con MAPPO (Multi-Agent Proximal Policy Optimization) para un equipo de cuatro robots tipo MicroDuck en simulación MuJoCo. Forma parte de la colección MicroDuck Multi Agent del autor cagataydev y es la tarea número 28 de 50, denominada "Escort": el equipo debe recorrer una línea oblicua alrededor de un punto de control intermedio y regresar al carril manteniendo la formación ante cambios de rumbo.

El modelo no es un modelo de lenguaje, sino un controlador de refuerzo que produce consignas de rumbo y velocidad a 2,5 Hz, delegando la locomoción a una marcha congelada (VelStand de Pollen Robotics) que convierte esas consignas en objetivos articulares a 50 Hz. La simulación física corre a 200 Hz con retardo de servo y holgura mecánica. El interés actual reside en que demuestra coordinación multiagente con observaciones locales y un crítico centralizado, con 16 de 16 ejecuciones de validación superadas en la tarea.

El repositorio tiene un tamaño de 0,0 GB (solo pesos del actor en NPZ, crítico en PT y archivo fuente), lo que refleja que se trata de un artefacto de investigación pequeño y no de un modelo de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política actor-crítico MAPPO (red neuronal pequeña, detalles de capas no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (observaciones por paso, sin ventana de contexto) |
| Tipos de cuantizacion | No disponible (pesos en NPZ y PT; no se documenta cuantización) |
| Idiomas soportados | No aplica (modelo de control, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | NPZ (actor, cargado con NumPy y `allow_pickle=False`) y PT (crítico central) |

## Arquitectura y entrenamiento

El controlador sigue un esquema actor-crítico centralizado con ejecución descentralizada (CTDE) mediante MAPPO. Un único actor comparte parámetros entre los cuatro robots; cada pato observa su objetivo en un marco de ruta local, su propio movimiento, las posiciones y velocidades relativas de tres compañeros, los vectores de objetivo anunciados por estos y el reloj de fase. Durante el entrenamiento, un crítico central ve las cuatro poses, velocidades y metas. El actor opera a 2,5 Hz y ajusta rumbo y ritmo; un rastreador de rumbo y la marcha congelada Pollen VelStand traducen esas decisiones en objetivos articulares a 50 Hz, mientras MuJoCo simula a 200 Hz con retardo de servo y holgura.

El entrenamiento parte del modelo base `cagataydev/microduck-team-crossing`, con las nuevas entradas inicialmente con peso cero. Se ejecutó la actualización 18 de 24 de MAPPO, con 12 mundos de cuatro robots por actualización. La recompensa combina progreso del equipo, checkpoints superados, separación y equilibrio. La evaluación usa 16 semillas retenidas (83100–83115) con aleatorización física (fricción del suelo 0,80–1,13, suministro 7,18–7,82 V, inicio, marcas, rumbo y retardo de motor aleatorizados). El actor seleccionado tiene SHA-256 `d8e0bdb7e659d9ead73ec8ca20fe109d1388ed268ca30b57c2d253511ebc4463`.

## Capacidades

- Coordinación de formación de cuatro robots en una trayectoria oblicua con checkpoint intermedio y retorno al carril.
- Control de rumbo y velocidad a 2,5 Hz con seguimiento de rumbo y locomoción delegada a la marcha VelStand a 50 Hz.
- Observación local de compañeros (posiciones y velocidades relativas) y de sus vectores de objetivo anunciados.
- Sincronización mediante reloj de fase para cumplir plazos por checkpoint.
- Mantenimiento de separación y equilibrio (criterio de fallo si hay contacto entre patos o si el eje vertical muestreado del tronco cae a 0,75 o menos).
- Ejecución reproducible en MuJoCo 4.2 con NumPy 2.5.5 y ONNX Runtime 1.32.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades multilingües.

## Casos de uso

- Investigación en aprendizaje por refuerzo multiagente: servir como referencia reproducible de MAPPO con crítico centralizado y actor compartido para estudiar coordinación con observaciones locales.
- Evaluación de políticas de formación en robótica de enjambre simulado: comparar el rendimiento de Dogleg frente a controladores alternativos (Team Crossing original, dirección independiente) bajo las mismas semillas y aleatorización física.
- Desarrollo de controladores jerárquicos: usar el actor de 2,5 Hz como capa de planificación de rumbo y ritmo sobre una marcha congelada de 50 Hz, patrón extensible a otros robots con locomoción preentrenada.
- Pruebas de robustez a perturbaciones físicas: validar el comportamiento ante variaciones de fricción (0,80–1,13), tensión de suministro (7,18–7,82 V) y retardo de motor, útiles para diseñar protocolos de sim-a-real.
- Generación de datos de demostración y repeticiones: el runtime permite grabar vídeos (`record=True`) y exportar poses de reproducción (`episode.json`) para análisis de trayectorias y depuración de formación.
- Benchmarking de algoritmos de RL multiagente: emplear las métricas de "team passes", "runs with contact", "upright" y "mean worst error" como criterios cuantitativos para comparar nuevos algoritmos.
- Educación y divulgación: reproducir la tarea Dogleg con el runtime incluido para ilustrar conceptos de CTDE, reloj de fase y checkpoints con plazos.

## Benchmarks y rendimiento

Resultados de la evaluación con 16 semillas retenidas (83100–83115), aleatorización física y plazos:

| Controlador | Team passes | Runs with contact | Upright | Mean worst error |
|---|---:|---:|---:|---:|
| MAPPO (Dogleg) | 16/16 | 0 | 16/16 | 5,2 cm |
| Original Team Crossing | 16/16 | 0 | 16/16 | 5,2 cm |
| Independent steering | 16/16 | 0 | 16/16 | 5,1 cm |

El propio autor advierte que un empate no demuestra que el entrenamiento haya mejorado el rendimiento. El error peor se define como la mayor distancia de cualquier marca en su plazo, promediada entre ejecuciones. Tarea: 4 patos, 2 checkpoints, 12,4 s, con un único solver de contacto compartido.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y los pesos son un NPZ pequeño más un crítico PT, por lo que la inferencia cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican; al ser una política pequeña con MuJoCo a 200 Hz, una GPU consumer (por ejemplo RTX 3060 o superior) es más que suficiente, y la ejecución en CPU es viable.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: runtime propio `multi_runtime.play(Path("."), 28, 1, weights, record=True)` sobre MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32; la marcha VelStand se carga como `velstand.onnx` desde el directorio fuente extraído. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles; se indica que la simulación corre a 200 Hz, el actor a 2,5 Hz y la marcha a 50 Hz, y que la repetición se grabó a 25 fps.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento en Dogleg | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MicroDuck MA-028 Dogleg (MAPPO) | Política RL multiagente | No disponible | No aplica | 16/16, 0 contactos, 5,2 cm | No disponible | Hugging Face (cagataydev) |
| Original Team Crossing | Política RL base | No disponible | No aplica | 16/16, 0 contactos, 5,2 cm | No disponible | Hugging Face (cagataydev) |
| Independent steering | Controlador de referencia | No disponible | No aplica | 16/16, 0 contactos, 5,1 cm | No disponible | Incluido en la evaluación |

No se dispone de comparativas con otros modelos de la misma categoría fuera de la colección MicroDuck Multi Agent.

## Limitaciones y advertencias

- Es un coordinador de simulación: depende de posiciones del simulador, intenciones de compañeros y objetivos sincronizados; no hay muestras de Bluetooth, pruebas en mundo real ni comandos de hardware.
- El actor no debe usarse en un slot individual de marcha (no es un controlador de locomoción por robot).
- Las diferencias de coma flotante entre máquinas pueden alterar los contactos y, por tanto, el resultado de la ejecución.
- La evaluación muestra empate con los controladores de referencia (16/16 y 5,2 cm frente a 5,1 cm de dirección independiente), por lo que no hay evidencia de mejora de rendimiento por el entrenamiento.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque no es un modelo de lenguaje.
- Requiere versiones concretas de dependencias (MuJoCo 4.2, NumPy 2.5.5, ONNX Runtime 1.32) y la marcha VelStand fijada como `velstand.onnx`; versiones distintas pueden romper la reproducibilidad.
- El repositorio no incluye datos de parámetros totales ni detalles de capas, lo que dificulta auditar el tamaño real de la red.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-ma-028-dogleg
- Modelo base: https://huggingface.co/cagataydev/microduck-team-crossing
- Colección MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Marcha Pollen VelStand: https://huggingface.co/pollen-robotics/microduck-policies
- Repetición (vídeo): https://huggingface.co/cagataydev/microduck-ma-028-dogleg/resolve/main/replay.mp4
- Póster: https://huggingface.co/cagataydev/microduck-ma-028-dogleg/resolve/main/poster.jpg
- Actor (NPZ): https://huggingface.co/cagataydev/microduck-ma-028-dogleg/resolve/main/actor.npz
- Crítico central (PT): https://huggingface.co/cagataydev/microduck-ma-028-dogleg/resolve/main/critic.pt
- Archivo fuente: https://huggingface.co/cagataydev/microduck-ma-028-dogleg/resolve/main/source.tar.gz
- Informe de puntuación: https://huggingface.co/cagataydev/microduck-ma-028-dogleg/resolve/main/report.json
- Ensayos emparejados: https://huggingface.co/cagataydev/microduck-ma-028-dogleg/resolve/main/trials.json
- Poses de reproducción: https://huggingface.co/cagataydev/microduck-ma-028-dogleg/resolve/main/episode.json
