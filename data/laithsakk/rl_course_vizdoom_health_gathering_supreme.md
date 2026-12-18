# LaithSakk/rl_course_vizdoom_health_gathering_supreme

## Resumen

`LaithSakk/rl_course_vizdoom_health_gathering_supreme` es un agente de aprendizaje por refuerzo profundo (deep reinforcement learning) entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom, un escenario de videojuego en primera persona donde el agente debe recolectar botiquines evitando morir. Lo publica el usuario LaithSakk en Hugging Face como parte de un curso de RL, y se distribuye en el formato nativo de la libreria Sample-Factory 2.0.

No es un modelo de lenguaje ni un modelo generativo de proposito general: es una politica neuronal (policy network) que mapea observaciones visuales del juego a acciones discretas. Su relevancia es practica para quien quiera reproducir o continuar un entrenamiento de RL en ViZDoom, cargar una politica preentrenada para evaluacion o usar el pipeline de Sample-Factory como referencia docente.

El repositorio ocupa aproximadamente 0,1 GB y no declara licencia, idiomas ni parametros del modelo en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal de aprendizaje por refuerzo (algoritmo APPO) sobre observaciones de ViZDoom; arquitectura interna de la red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | Pesos y checkpoints de Sample-Factory (libreria `sample-factory`); formato exacto de fichero no disponible |
| Algoritmo | APPO (Asynchronous Proximal Policy Optimization) |
| Entorno | `doom_health_gathering_supreme` (ViZDoom) |
| Tamano del repositorio | 0,1 GB |
| Libreria | sample-factory (Sample-Factory 2.0) |
| Pipeline | reinforcement-learning |

## Arquitectura y entrenamiento

El agente se entrena con APPO, una variante asincrona de PPO implementada en Sample-Factory 2.0 (https://github.com/alex-petrenko/sample-factory). APPO combina actores que recolectan experiencia en paralelo con aprendices que actualizan la politica, lo que permite escalar el entrenamiento en entornos como ViZDoom. La politica procesa observaciones del entorno (en ViZDoom, tipicamente fotogramas de imagen) y produce una distribucion sobre las acciones disponibles.

La model card no detalla la arquitectura concreta de la red (capas convolucionales, tamaños, numero de parametros), ni el numero de pasos de entorno, ni la composicion de datos, ni si se aplicaron tecnicas adicionales como reward shaping o curricula. Solo se indica que el modelo fue entrenado con Sample-Factory 2.0 sobre el entorno `doom_health_gathering_supreme` y que puede reanudarse el entrenamiento con el script `train` y `--restart_behavior=resume`. No hay informacion sobre innovaciones tecnicas especificas mas alla del propio algoritmo APPO.

## Capacidades

- Control de un agente en el entorno ViZDoom `doom_health_gathering_supreme`: seleccion de acciones discretas a partir de observaciones del juego.
- Recoleccion de botiquines (health gathering) como tarea principal del escenario.
- Evaluacion de politicas preentrenadas mediante el script `enjoy` de Sample-Factory.
- Reanudacion del entrenamiento desde el checkpoint publicado (`--restart_behavior=resume`).
- Carga directa desde Hugging Face con `python -m sample_factory.huggingface.load_from_hub`.
- Subida de nuevos checkpoints al Hub con el flag `--push_to_hub`.
- No soporta generacion de texto, codigo, matematicas, vision general, tool calling, agentes multi-paso ni capacidades multilingues: es un agente de RL especifico de un entorno.

## Casos de uso

- Reproduccion docente de un entrenamiento de RL: el checkpoint permite cargar una politica ya entrenada y ejecutar el script `enjoy` para observar el comportamiento del agente en ViZDoom sin repetir el coste de entrenamiento.
- Continuacion de entrenamientos: con `--restart_behavior=resume` y un `--train_for_env_steps` alto se puede seguir entrenando el agente desde el estado guardado, util para experimentos de curriculum o ajuste de hiperparametros.
- Linea base de comparacion: sirve como referencia de rendimiento (mean_reward 12,70 +/- 5,94) frente a nuevas variantes de algoritmo o de arquitectura en el mismo entorno.
- Investigacion en algoritmos asincronos: el checkpoint permite estudiar el comportamiento de APPO en un entorno con observaciones visuales y recompensa dispersa.
- Integracion en pipelines de evaluacion de Sample-Factory: el modelo se descarga y evalua con los scripts oficiales, lo que facilita incluirlo en pruebas automatizadas de regresion de algoritmos.
- Material de curso o tutorial: el repositorio forma parte de un curso de RL, por lo que es adecuado como ejemplo practico de publicacion de modelos en el Hub con `model-index` y metadatos de Sample-Factory.
- Analisis de robustez del agente: al ser un entorno con componente aleatorio, permite medir la varianza de la recompensa (la desviacion de 5,94 es considerable) y estudiar estabilidad de la politica.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Algoritmo | Entorno / dataset | Metrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 12,70 +/- 5,94 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. La metrica `mean_reward` no esta marcada como verificada (`verified: false`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,1 GB, lo que sugiere un checkpoint pequeno, pero no se detalla el tamano de la red ni el consumo en GPU.
- GPU recomendadas: no disponible. Al tratarse de un entorno ViZDoom con observaciones visuales, se espera que una GPU consumer sea suficiente para inferencia, pero no hay datos confirmados.
- Cabe en GPU consumer: probablemente si, dado el tamano del repositorio (0,1 GB), aunque no se especifica.
- Opciones de despliegue: Sample-Factory 2.0 (scripts `enjoy` y `train`), carga desde el Hub con `sample_factory.huggingface.load_from_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia generica de la misma categoria (agentes APPO en entornos ViZDoom publicados en Sample-Factory), no hay datos en esta ficha para establecer una comparativa cuantitativa; se indica "no disponible".

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LaithSakk/rl_course_vizdoom_health_gathering_supreme | no disponible | no aplica | mean_reward 12,70 +/- 5,94 | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un agente de RL en un entorno de juego, su comportamiento esta limitado al escenario `doom_health_gathering_supreme` y no generaliza a otras tareas.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero la politica puede adoptar comportamientos suboptimos o erraticos dada la varianza observada en la recompensa (desviacion de 5,94 sobre una media de 12,70).
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni lenguaje natural.
- Restricciones de licencia: la licencia no esta declarada en la informacion disponible, por lo que no se puede confirmar el uso comercial. Conviene contactar con el autor antes de reutilizarlo en produccion.
- Caveat para produccion: el resultado del benchmark no esta verificado (`verified: false`) y el modelo esta orientado a un curso, no a despliegue en produccion. La model card no documenta hiperparametros, numero de pasos de entrenamiento ni configuracion de la red.
- Dependencia fuerte de la version de Sample-Factory y del entorno ViZDoom; cambios de version pueden romper la carga o la evaluacion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/LaithSakk/rl_course_vizdoom_health_gathering_supreme
- Sample-Factory (repositorio): https://github.com/alex-petrenko/sample-factory
- Documentacion de Sample-Factory: https://www.samplefactory.dev/
- Documentacion de integracion con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
