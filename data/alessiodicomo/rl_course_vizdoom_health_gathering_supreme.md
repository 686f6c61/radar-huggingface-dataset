# alessiodicomo/rl_course_vizdoom_health_gathering_supreme

## Resumen

`alessiodicomo/rl_course_vizdoom_health_gathering_supreme` es un checkpoint de aprendizaje por refuerzo profundo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom. Lo publica el usuario alessiodicomo como parte de un curso de RL, utilizando Sample-Factory 2.0 como framework de entrenamiento. No es un modelo de lenguaje: es una política neuronal que controla un agente en un escenario 3D de Doom con el objetivo de recoger botiquines de salud.

El entorno `health_gathering_supreme` es un benchmark clasico de ViZDoom en el que el agente debe navegar por una habitacion, recoger objetos de salud y evitar morir por dano acumulado; la recompensa media obtenida es de 10,29 +/- 4,66. El repositorio ocupa aproximadamente 0,1 GB y contiene los pesos y artefactos necesarios para reanudar entrenamiento o ejecutar la politica con las herramientas de Sample-Factory.

Su relevancia es limitada fuera del ambito docente: se trata de un artefacto de curso, sin licencia declarada, sin descargas ni likes, y con una unica metrica reportada por el autor (no verificada). Es util como referencia para reproducir pipelines de RL con Sample-Factory y para comparar configuraciones de APPO en ViZDoom.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica y valor para RL profundo (APPO, Sample-Factory 2.0); topologia concreta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; observaciones por paso del entorno) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | artefactos de Sample-Factory (checkpoint del framework); formatos concretos no disponibles |
| Algoritmo | APPO |
| Entorno | doom_health_gathering_supreme (ViZDoom) |
| Framework | Sample-Factory 2.0 |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

El modelo se entrena con APPO, una variante asincrona de PPO implementada en Sample-Factory que combina actores y learners desacoplados, con truncamiento de importancia y clipping para estabilizar la actualizacion de la politica. La politica procesa observaciones visuales del entorno ViZDoom (frames de imagen) y produce acciones discretas del agente; la arquitectura exacta de las torres convolucionales y las capas recurrentes no se detalla en la informacion disponible.

Los datos de entrenamiento no son un corpus de texto, sino rollouts generados por interaccion con el entorno `doom_health_gathering_supreme`. No se especifican el numero total de pasos de entorno, la composicion de episodios ni si se aplicaron tecnicas adicionales como recompensas conformadas o curricula. La model card indica que el entrenamiento se realizo con Sample-Factory 2.0 y que el checkpoint puede reanudarse con `--restart_behavior=resume`, lo que sugiere que el autor conserva el estado del optimizador y los contadores de pasos.

## Capacidades

- Control de agente en el entorno ViZDoom `doom_health_gathering_supreme`: seleccion de acciones discretas a partir de observaciones visuales.
- Aprendizaje por refuerzo con APPO: politica y funcion de valor entrenadas de forma conjunta.
- Reanudacion de entrenamiento: el checkpoint permite continuar el entrenamiento desde el estado guardado.
- Evaluacion reproducible: ejecucion mediante el script `enjoy` de Sample-Factory.
- Carga desde Hugging Face Hub mediante `sample_factory.huggingface.load_from_hub`.
- No soporta generacion de texto, codigo, matematicas, vision general, tool calling, agentes multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Docencia en aprendizaje por refuerzo: usar el checkpoint como punto de partida en un curso para que el alumnado ejecute la politica con `enjoy` y observe el comportamiento del agente en ViZDoom sin entrenar desde cero.
- Reproduccion de experimentos APPO: cargar el modelo y comparar curvas de recompensa con TensorBoard frente a otras ejecuciones del mismo entorno.
- Fine-tuning y continuacion de entrenamiento: reanudar con `--restart_behavior=resume` para estudiar el efecto de hiperparametros adicionales (learning rate, numero de actores, clipping) sobre la recompensa media.
- Evaluacion de robustez en ViZDoom: medir la varianza de recompensa (10,29 +/- 4,66) en distintas semillas para analizar la estabilidad de la politica entrenada.
- Integracion en pipelines de Sample-Factory: servir como ejemplo de publicacion y carga de checkpoints desde el Hugging Face Hub con `--push_to_hub`.
- Benchmark interno de algoritmos: usar la recompensa media como linea base al comparar APPO con PPO u otros algoritmos en el mismo entorno.
- Demostracion de agentes en entornos 3D: ilustrar en charlas o talleres como una politica neuronal basada en imagenes resuelve una tarea de navegacion y recoleccion.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Algoritmo | Entorno | Metrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 10,29 +/- 4,66 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio (~0,1 GB) sugiere un checkpoint pequeno que probablemente quepa en cualquier GPU consumer, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible. Para ejecutar ViZDoom con renderizado se recomienda una GPU con soporte grafico, aunque el entorno tambien puede ejecutarse en CPU con menor rendimiento.
- Cabe en GPU consumer: probablemente si, dado el tamano del checkpoint, aunque no hay datos confirmados.
- Opciones de despliegue: Sample-Factory 2.0 (`enjoy` y `train`), carga desde Hugging Face Hub con `load_from_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia generica de la misma categoria (politicas APPO en ViZDoom publicadas en el Hub de Sample-Factory), no se han identificado alternativas concretas con datos verificables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alessiodicomo/rl_course_vizdoom_health_gathering_supreme | no disponible | no aplica | mean_reward 10,29 +/- 4,66 | no disponible | Hugging Face Hub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un artefacto de curso: no hay evidencia de validacion externa ni de verificacion de la metrica reportada (`verified: false`).
- Licencia no declarada: no se puede asumir uso comercial ni redistribucion sin consultar al autor.
- Sin descargas ni likes: no hay senal de adopcion ni de mantenimiento.
- Especifico del entorno `doom_health_gathering_supreme`: la politica no generaliza a otras tareas ni entornos sin reentrenamiento.
- Varianza alta en la recompensa (desviacion de 4,66 sobre media de 10,29), lo que indica comportamiento irregular entre episodios.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de NLP ni usarse para generacion de texto.
- La arquitectura exacta, el numero de parametros y los hiperparametros de entrenamiento no estan documentados en la informacion disponible.
- Riesgo de sobreajuste al entorno y a la configuracion de Sample-Factory empleada; la reproducibilidad depende de la version del framework y del entorno ViZDoom.

## Enlaces

- Hugging Face: https://huggingface.co/alessiodicomo/rl_course_vizdoom_health_gathering_supreme
- Repositorio Sample-Factory: https://github.com/alex-petrenko/sample-factory
- Documentacion Sample-Factory: https://www.samplefactory.dev/
- Documentacion de integracion con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
