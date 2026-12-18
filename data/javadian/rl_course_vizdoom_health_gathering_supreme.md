# javadian/rl_course_vizdoom_health_gathering_supreme

## Resumen

`javadian/rl_course_vizdoom_health_gathering_supreme` es un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom, un escenario de FPS en primera persona donde el agente debe recoger botellas de salud mientras sobrevive a los ataques de enemigos. Lo desarrolla el usuario `javadian` como material de un curso de reinforcement learning, y se publica en Hugging Face Hub con la libreria Sample-Factory 2.0.

No es un modelo de lenguaje ni un modelo fundacional: es una politica neuronal entrenada para una tarea concreta de control visual en un entorno especifico. Su relevancia es educativa y de investigacion: sirve como ejemplo reproducible de un pipeline completo de RL (entrenamiento, evaluacion, carga desde el Hub y reanudacion del entrenamiento) con una recompensa media declarada de 9,58 +/- 4,30 en el entorno objetivo.

El repositorio ocupa aproximadamente 0,2 GB y contiene los pesos y artefactos de entrenamiento necesarios para ejecutar el agente con los scripts de `sf_examples.vizdoom`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal de deep reinforcement learning (algoritmo APPO) sobre observaciones visuales de ViZDoom; arquitectura exacta de la red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; el agente opera sobre observaciones por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | artefactos de Sample-Factory (checkpoint del entrenamiento); formato exacto de fichero no disponible |

## Arquitectura y entrenamiento

El agente se entrena con APPO, una variante asincrona de PPO implementada en Sample-Factory 2.0. APPO combina actores y learners desacoplados con politicas de importancia truncadas para estabilizar el entrenamiento en entornos con alta varianza de recompensa. La politica procesa observaciones visuales del entorno ViZDoom (`doom_health_gathering_supreme`), un escenario de tipo FPS donde el agente debe navegar, recoger objetos de salud y evitar dano.

No se dispone de informacion sobre el numero de pasos de entrenamiento, la composicion del dataset (en RL no hay dataset en el sentido supervisado, sino interaccion con el entorno), el numero de entornos paralelos ni hiperparametros concretos. Tampoco se documenta si se aplicaron tecnicas adicionales como reward shaping, curriculum learning o normalizacion de observaciones. El unico dato de rendimiento declarado es la recompensa media de evaluacion: 9,58 +/- 4,30.

## Capacidades

- Control de un agente en el entorno ViZDoom `doom_health_gathering_supreme` mediante politica entrenada con APPO.
- Toma de decisiones secuenciales a partir de observaciones visuales del entorno.
- Carga directa desde Hugging Face Hub con `sample_factory.huggingface.load_from_hub`.
- Evaluacion con el script `sf_examples.vizdoom.enjoy_vizdoom`.
- Reanudacion del entrenamiento con `sf_examples.vizdoom.train_vizdoom` y `--restart_behavior=resume`.
- No soporta generacion de texto, codigo, vision general, tool calling ni agentes multi-paso fuera de su entorno de entrenamiento.

## Casos de uso

- Docencia en cursos de reinforcement learning: el modelo sirve como ejemplo reproducible para que estudiantes carguen un agente entrenado, ejecuten la politica y comparen resultados con sus propios entrenamientos.
- Evaluacion de algoritmos APPO: permite reproducir la recompensa declarada (9,58 +/- 4,30) y usarla como linea base al comparar variantes de hiperparametros o algoritmos.
- Reanudacion de entrenamientos: el checkpoint puede usarse para continuar el entrenamiento con `--restart_behavior=resume`, util en experimentos de curriculum o ajuste fino.
- Investigacion en entornos ViZDoom: sirve como punto de partida para estudiar transferencia entre escenarios de ViZDoom o para analizar politicas aprendidas en tareas de recogida de objetos.
- Benchmarking de infraestructura de RL: al ser un modelo pequeno (0,2 GB), es adecuado para validar pipelines de entrenamiento distribuido con Sample-Factory antes de escalar a entornos mas costosos.
- Demostraciones de integracion con Hugging Face Hub: ilustra el flujo completo de publicacion, descarga y ejecucion de un agente RL usando el Hub como registro de modelos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Algoritmo | Entorno | Metrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 9,58 +/- 4,30 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,2 GB y la politica es pequena, por lo que es probable que quepa en GPU consumer, pero no se documenta el consumo exacto.
- GPU recomendadas: no disponible; al tratarse de un agente ViZDoom, cualquier GPU con soporte CUDA es suficiente en la practica, aunque no hay datos oficiales.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del checkpoint, pero no confirmado en la documentacion.
- Opciones de despliegue: Sample-Factory 2.0 (scripts `enjoy_vizdoom` y `train_vizdoom`); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia generica de la misma categoria (agentes APPO en ViZDoom publicados en Hugging Face), existirian otros checkpoints de Sample-Factory para escenarios ViZDoom, pero no se han incluido datos de comparacion en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| javadian/rl_course_vizdoom_health_gathering_supreme | no disponible | no aplica | mean_reward 9,58 +/- 4,30 | no disponible | Hugging Face Hub |
| Alternativas APPO en ViZDoom | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en el entorno `doom_health_gathering_supreme`; no generaliza a otras tareas ni a otros escenarios sin reentrenamiento.
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, codigo, vision general ni tool calling.
- La licencia no esta disponible, por lo que no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de cualquier uso productivo.
- La metrica declarada (9,58 +/- 4,30) no esta verificada (`verified: false` en el model-index) y presenta una desviacion estandar alta, lo que indica variabilidad considerable entre episodios.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque no aplican a este tipo de modelo, pero tampoco se documenta robustez frente a perturbaciones del entorno.
- Para produccion, el uso previsto es educativo o de investigacion; no hay garantias de estabilidad ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/javadian/rl_course_vizdoom_health_gathering_supreme
- Repositorio Sample-Factory: https://github.com/alex-petrenko/sample-factory
- Documentacion de Sample-Factory: https://www.samplefactory.dev/
- Documentacion de integracion con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
