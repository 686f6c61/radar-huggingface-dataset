# cagataydev/microduck-ma-026-shield-escort

## Resumen

`microduck-ma-026-shield-escort` es una política de control multiagente para robots bípedos MicroDuck, desarrollada por el usuario de Hugging Face `cagataydev` como parte de la colección MicroDuck Multi Agent. El modelo resuelve una tarea de coordinación concreta: mantener una formación de cuatro robots en la que tres de ellos escoltan a un cuarto robot central en movimiento, formando un escudo que debe conservarse a lo largo de cambios de rumbo. La política se entrena mediante MAPPO (Multi-Agent Proximal Policy Optimization) en simulación MuJoCo y se evalúa con métricas de error posicional, contactos entre robots y estabilidad.

El modelo no es un modelo de lenguaje ni un modelo fundacional: es un coordinador de simulación con pesos de actor y crítico, con un actor compartido entre los cuatro robots y un crítico centralizado que solo se usa durante el entrenamiento. Su relevancia es de nicho, orientada a investigación en robótica multiagente, aprendizaje por refuerzo y control de formaciones, no a despliegue conversacional. El repositorio tiene un tamaño de 0.0 GB según Hugging Face y no se han publicado descargas ni likes.

La ficha se basa exclusivamente en la información disponible en la model card y los metadatos del repositorio; cualquier dato no presente se indica como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control multiagente MAPPO con actor compartido entre 4 robots y crítico centralizado (solo entrenamiento); no es un transformer ni un modelo de lenguaje |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto; observa estado local, intenciones de compañeros y reloj de fase) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | Actor en `actor.npz` (NumPy, cargado con `allow_pickle=False`); crítico en `critic.pt`; gait VelStand en `velstand.onnx`; archivo fuente en `source.tar.gz` |

## Arquitectura y entrenamiento

La política sigue un esquema MAPPO con un actor compartido entre los cuatro robots y un crítico centralizado que observa las cuatro poses, velocidades y objetivos durante el entrenamiento. Cada robot observa su objetivo en un marco local de ruta, su propio movimiento, las posiciones y velocidades relativas de tres compañeros, los vectores de objetivo anunciados por estos y el reloj de fase. El entrenamiento parte del modelo base `cagataydev/microduck-team-crossing`, con las nuevas entradas inicialmente ponderadas a cero.

El actor opera a 2.5 Hz y ajusta rumbo y ritmo; un rastreador de rumbo y la marcha congelada Pollen VelStand convierten esas decisiones en objetivos articulares a 50 Hz. MuJoCo se ejecuta a 200 Hz con retardo de servo y holgura mecánica. La recompensa combina progreso del equipo, checkpoints superados, separación y equilibrio. El entrenamiento se detuvo en la actualización 6 de 24, con 12 mundos de cuatro robots por actualización. La evaluación se realiza con fricción de suelo entre 0.80 y 1.13, alimentación entre 7.18 y 7.82 V, y aleatorización de inicio, marcas, rumbo y retardo de motor.

## Capacidades

- Coordinación multiagente de cuatro robots en una formación de escudo móvil alrededor de un robot central.
- Mantenimiento de la formación a través de cambios de rumbo, con seguimiento de marcas en checkpoints a lo largo de 5.2 s.
- Control de rumbo y ritmo a 2.5 Hz, convertido a objetivos articulares a 50 Hz mediante la marcha VelStand.
- Observación de intenciones de compañeros (vectores de objetivo anunciados) y del reloj de fase.
- Evaluación con criterios estrictos: error máximo de 8.5 cm por marca, prohibición de contactos entre robots y eje superior del tronco por encima de 0.75.
- No soporta generación de texto, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso en el sentido de un modelo de lenguaje.

## Casos de uso

- Investigación en control de formaciones multiagente: el modelo sirve como referencia reproducible para estudiar cómo un actor compartido con observaciones de intenciones de compañeros mantiene una formación de escudo en simulación MuJoCo.
- Evaluación comparativa de algoritmos MARL: la model card reporta una comparativa con "Original Team Crossing" e "Independent steering" bajo 16 semillas (83100–83115), lo que permite usar el modelo como línea base en experimentos de coordinación.
- Estudio de robustez ante aleatorización física: con fricción 0.80–1.13, alimentación 7.18–7.82 V y retardos de motor aleatorizados, el modelo es adecuado para analizar sensibilidad a perturbaciones de simulación.
- Reproducción de demos y análisis de trayectorias: el repositorio incluye `episode.json` con poses de reproducción y un vídeo `replay.mp4`, útil para inspeccionar el comportamiento de la formación.
- Desarrollo de políticas jerárquicas: el actor a 2.5 Hz sobre una marcha congelada a 50 Hz sirve como ejemplo de descomposición jerárquica de control para robótica bípeda simulada.
- Docencia y formación en RL multiagente: el modelo ilustra MAPPO con crítico centralizado, actor compartido y observaciones de intenciones, con artefactos de evaluación incluidos (`report.json`, `trials.json`).

## Benchmarks y rendimiento

La model card reporta resultados de evaluación en 16 semillas retenidas (83100–83115) con aleatorización física y plazos:

| Controller | Team passes | Runs with contact | Upright | Mean worst error |
| --- | ---: | ---: | ---: | ---: |
| MAPPO | 16/16 | 0 | 16/16 | 5.1 cm |
| Original Team Crossing | 16/16 | 0 | 16/16 | 5.1 cm |
| Independent steering | 16/16 | 0 | 16/16 | 5.0 cm |

La propia model card advierte de que un empate no demuestra que el entrenamiento haya mejorado el rendimiento. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no se trata de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y los artefactos son un actor en `actor.npz`, un crítico en `critic.pt` y un gait en `velstand.onnx`, por lo que el consumo de memoria es reducido.
- GPU recomendadas: no disponible; la model card no especifica GPU. El entorno de ejecución declarado es MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32, que pueden ejecutarse en CPU.
- Cabe en GPU de consumo: no disponible de forma explícita; por el tamaño de los artefactos es plausible, pero no se confirma en la documentación.
- Opciones de despliegue: ejecución mediante el runtime propio del repositorio (`multi_runtime.play(Path("."), 26, 1, weights, record=True)`), con MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la simulación corre a 200 Hz, el actor a 2.5 Hz y el control articular a 50 Hz, pero no se reportan latencias de inferencia ni throughput medido.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `microduck-ma-026-shield-escort` | Política MAPPO multiagente (4 robots) | No disponible | No aplica | 16/16 team passes, 0 contactos, 5.1 cm error medio peor | No disponible | Hugging Face (0 descargas, 0 likes) |
| `cagataydev/microduck-team-crossing` | Política base de cruce en equipo | No disponible | No aplica | 16/16 team passes, 0 contactos, 5.1 cm | No disponible | Hugging Face |
| Independent steering (línea base) | Control independiente | No disponible | No aplica | 16/16 team passes, 0 contactos, 5.0 cm | No disponible | Referencia en la model card |
| Pollen VelStand (`pollen-robotics/microduck-policies`) | Marcha congelada para MicroDuck | No disponible | No aplica | No disponible | No disponible | Hugging Face |

No se dispone de comparativas con modelos de otras familias (por ejemplo, políticas de robótica multiagente de otros autores) en la información proporcionada.

## Limitaciones y advertencias

- Es un coordinador de simulación: depende de posiciones del simulador, intenciones de compañeros y objetivos sincronizados; no se han realizado pruebas con Bluetooth, ensayos en el mundo real ni comandos de hardware.
- El actor no debe colocarse en una ranura de marcha individual; está diseñado para la tarea de escolta en formación.
- Las diferencias de punto flotante entre máquinas pueden cambiar los contactos en la simulación, según advierte la model card.
- El entrenamiento se detuvo en la actualización 6 de 24, y la propia model card señala que el empate con las líneas base no demuestra mejora por entrenamiento.
- Los criterios de evaluación son estrictos (error máximo 8.5 cm, prohibición de contactos, eje superior del tronco > 0.75), pero solo se han validado en 16 semillas.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, visión, audio ni tool calling; no aplican sesgos lingüísticos ni riesgo de alucinación en el sentido habitual.
- El runtime requiere versiones específicas (MuJoCo 4.2, NumPy 2.5.5, ONNX Runtime 1.32) y el gait `velstand.onnx` colocado en el directorio extraído del código fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-026-shield-escort
- Colección MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Modelo base Team Crossing: https://huggingface.co/cagataydev/microduck-team-crossing
- Políticas MicroDuck de Pollen Robotics: https://huggingface.co/pollen-robotics/microduck-policies
- Vídeo de reproducción: https://huggingface.co/cagataydev/microduck-ma-026-shield-escort/resolve/main/replay.mp4
- Póster del vídeo: https://huggingface.co/cagataydev/microduck-ma-026-shield-escort/resolve/main/poster.jpg
- Actor (pesos): https://huggingface.co/cagataydev/microduck-ma-026-shield-escort/blob/main/actor.npz
- Crítico: https://huggingface.co/cagataydev/microduck-ma-026-shield-escort/blob/main/critic.pt
- Código fuente: https://huggingface.co/cagataydev/microduck-ma-026-shield-escort/blob/main/source.tar.gz
- Informe de puntuación: https://huggingface.co/cagataydev/microduck-ma-026-shield-escort/blob/main/report.json
- Ensayos emparejados: https://huggingface.co/cagataydev/microduck-ma-026-shield-escort/blob/main/trials.json
- Poses de reproducción: https://huggingface.co/cagataydev/microduck-ma-026-shield-escort/blob/main/episode.json
