# Montalvo55/rl_course_vizdoom_health_gathering_supreme

## Resumen

Este repositorio contiene un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom. Lo publica el usuario Montalvo55 en Hugging Face, presumiblemente como material de un curso de reinforcement learning, y se apoya en la libreria Sample-Factory 2.0 para el entrenamiento y la carga del modelo. No es un modelo de lenguaje: es una politica neuronal entrenada para jugar un escenario concreto de un videojuego en primera persona.

El objetivo del entorno es que el agente aprenda a recoger paquetes de salud repartidos por un mapa de Doom mientras esquiva o elimina enemigos, una tarea que exige navegacion, gestion de recursos y decision en tiempo real. El modelo reporta una recompensa media de 6,74 +/- 1,58 en la tarea declarada, un resultado modesto que refleja un entrenamiento parcial o de demostracion, no un agente de referencia del estado del arte.

Su relevancia es fundamentalmente didactica: sirve como ejemplo reproducible de como entrenar, subir y recuperar un agente de RL con Sample-Factory y el Hub de Hugging Face. No esta pensado para despliegue en produccion ni para tareas generales, y su model card no aporta informacion sobre arquitectura de red, hiperparametros ni datos de entrenamiento mas alla del algoritmo y el entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica neuronal de RL entrenada con APPO; la model card no detalla la red) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones del entorno ViZDoom) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (checkpoint de Sample-Factory, gestionado por la libreria `sample-factory`) |

## Arquitectura y entrenamiento

El agente se entrena con APPO, una variante asincrona de PPO implementada en Sample-Factory que desacopla la recoleccion de experiencia (workers) del calculo de gradientes (learner). La red neuronal concreta, el numero de capas, el tamano de las capas y los hiperparametros de entrenamiento no se especifican en la model card; Sample-Factory aplica por defecto una red convolucional para observaciones visuales y una red recurrente (LSTM) para la memoria, pero no hay confirmacion explicita en la informacion proporcionada.

El entorno `doom_health_gathering_supreme` pertenece a ViZDoom y plantea una tarea de recogida de salud con recompensa densa por cada paquete recogido y penalizacion por muerte. La model card no indica el numero de pasos de entorno, la composicion del dataset (aqui generado por la propia simulacion), ni si se aplico alguna tecnica adicional de regularizacion o curriculum. El resultado declarado de recompensa media (6,74 +/- 1,58) sugiere un entrenamiento que no ha alcanzado la convergencia tipica de los agentes de referencia de Sample-Factory en este entorno.

## Capacidades

- Control de un agente en el entorno ViZDoom `doom_health_gathering_supreme` mediante observaciones visuales y acciones discretas del juego.
- Navegacion y recogida de objetos (paquetes de salud) en un mapa 3D en primera persona.
- Toma de decisiones en tiempo real bajo recompensa densa.
- Reanudacion del entrenamiento desde el checkpoint publicado (flag `--restart_behavior=resume`).
- Carga y publicacion en el Hub de Hugging Face a traves de las utilidades de Sample-Factory.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision general, tool calling, agentes multi-paso ni capacidades multilingues.

## Casos de uso

- Docencia en cursos de reinforcement learning: el repositorio sirve como ejemplo reproducible para que los alumnos carguen un agente entrenado con Sample-Factory y ejecuten el script `enjoy` sobre el entorno, observando el comportamiento de la politica.
- Practica de reanudacion de entrenamiento: permite demostrar como continuar un experimento desde un checkpoint con `--restart_behavior=resume`, util para explicar el ciclo de vida de un entrenamiento de RL.
- Experimentos de comparacion de algoritmos: sirve como punto de partida para contrastar APPO con PPO u otros algoritmos sobre el mismo entorno, midiendo la recompensa media alcanzada.
- Integracion con TensorBoard: los tags del repositorio incluyen `tensorboard`, de modo que el agente puede usarse para ilustrar el analisis de curvas de aprendizaje y diagnosticos de entrenamiento.
- Demostracion de publicacion en el Hub: el flujo `load_from_hub` y `--push_to_hub` permite ensenar el ciclo completo de subida y descarga de checkpoints de RL.
- Pruebas de infraestructura de simulacion: el agente puede emplearse para validar pipelines de ViZDoom y Sample-Factory en un entorno controlado antes de escalar a experimentos mayores.
- No es adecuado para atencion al cliente, generacion de codigo, analisis de documentos ni ninguna tarea de NLP.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (metrica `mean_reward`, no verificada):

| Algoritmo | Entorno | Metrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 6,74 +/- 1,58 |

No se han publicado otros resultados de benchmarks en la informacion disponible, ni comparaciones con agentes de referencia del entorno.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0,1 GB, lo que sugiere un checkpoint pequeno que probablemente cabe en cualquier GPU consumer, pero no se confirma la arquitectura ni el consumo real.
- GPU recomendadas: no disponibles. Para entrenamiento, Sample-Factory se beneficia de GPU con soporte CUDA; para inferencia de un agente de este tamano, una GPU modesta seria suficiente, aunque no hay datos oficiales.
- Cabe en GPU consumer: probablemente si, dado el tamano del repositorio, pero no confirmado en la informacion proporcionada.
- Opciones de despliegue: Sample-Factory 2.0 (scripts `enjoy` y `train`), con soporte de carga desde el Hub mediante `python -m sample_factory.huggingface.load_from_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros agentes comparables en el mismo entorno ni referencias a checkpoints de Sample-Factory para `doom_health_gathering_supreme`.

## Limitaciones y advertencias

- El agente esta especializado exclusivamente en el entorno `doom_health_gathering_supreme`; no generaliza a otras tareas ni entornos.
- La recompensa media de 6,74 +/- 1,58 es modesta y el autor no la ha verificado (`verified: false`), por lo que no debe tomarse como referencia de rendimiento del estado del arte.
- La model card no documenta arquitectura, hiperparametros, numero de pasos de entrenamiento ni semillas, lo que dificulta la reproducibilidad exacta.
- No se especifica licencia, por lo que el uso comercial queda sin autorizacion explicita y debe consultarse con el autor.
- No se declaran sesgos, pero al ser un agente de RL sobre un videojuego, su comportamiento esta limitado a la dinamica del simulador y no tiene implicaciones eticas fuera de ese contexto.
- Riesgo de alucinacion: no aplica, al no ser un modelo generativo de lenguaje.
- No dispone de soporte multilingue ni de contexto textual; cualquier uso fuera de ViZDoom requerira reentrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Montalvo55/rl_course_vizdoom_health_gathering_supreme
- Repositorio de Sample-Factory: https://github.com/alex-petrenko/sample-factory
- Documentacion de Sample-Factory: https://www.samplefactory.dev/
- Documentacion de integracion con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
