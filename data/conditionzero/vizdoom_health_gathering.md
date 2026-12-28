# conditionzero/vizdoom_health_gathering

## Resumen

`conditionzero/vizdoom_health_gathering` es un agente de reinforcement learning entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom, una tarea de recoleccion de salud en el juego Doom original. El modelo lo publica el usuario conditionzero como parte de un curso de RL, y se distribuye con el formato de la libreria Sample-Factory 2.0, el framework de RL distribuido desarrollado por Alex Petrenko.

Resuelve un problema acotado de control visual: dado el estado renderizado del juego (observaciones visuales), el agente emite acciones discretas para moverse por el escenario y recoger items de salud maximizando la recompensa acumulada. No es un modelo de lenguaje ni un modelo fundamental; es un checkpoint de politica entrenado especificamente para esa tarea.

Su relevancia es practica y docente: sirve como referencia reproducible de un pipeline completo de RL con Sample-Factory y permite experimentar con inferencia y reentrenamiento en un entorno ligero. El repositorio ocupa 0.3 GB y las descargas y likes registrados son 0. El modelo declara una recompensa media de 13.12 +/- 4.50 en el entorno `doom_health_gathering_supreme`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica y valor para RL visual (APPO, Sample-Factory); detalles exactos de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; observaciones por frame del entorno ViZDoom) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (agente de RL); idiomas del modelo no disponibles |
| Licencia | no disponible |
| Formato de pesos | Checkpoint de Sample-Factory (repo de 0.3 GB); no disponible si usa safetensors u otro formato |
| Algoritmo | APPO |
| Entorno de entrenamiento | `doom_health_gathering_supreme` (ViZDoom) |
| Libreria | sample-factory (Sample-Factory 2.0) |
| Pipeline en Hub | reinforcement-learning |

## Arquitectura y entrenamiento

El modelo es una politica de reinforcement learning entrenada con APPO, el algoritmo de PPO asincrono y desacoplado que implementa Sample-Factory. En esta configuracion el agente recibe observaciones del entorno ViZDoom y produce acciones discretas (movimiento y ataque) para completar la tarea `doom_health_gathering_supreme`, que consiste en desplazarse por el mapa y recoger medkits de salud.

No se dispone de informacion en la model card sobre el numero de pasos de entrenamiento, la composicion del dataset, la arquitectura de red concreta (codificador convolucional para vision), el uso de recompensas conformadas ni la aplicacion de tecnicas de RL como RLHF o DPO (no aplicables a este caso). El unico dato publicado en el model-index es el resultado final de recompensa media en el entorno.

## Capacidades

- Control de un agente en el entorno ViZDoom `doom_health_gathering_supreme` a partir de observaciones del juego.
- Toma de decisiones secuenciales con politica entrenada por reinforcement learning (APPO).
- Navegacion y recoleccion de items de salud en el escenario del juego.
- Ejecucion reproducible con los scripts `enjoy` y `train` de Sample-Factory.
- Reentrenamiento continuado desde el checkpoint mediante `--restart_behavior=resume`.
- Subida de checkpoints al Hub con la flag `--push_to_hub`.
- No se han descrito capacidades de generacion de texto, codigo, matematicas, vision general, tool calling, razonamiento multi-paso ni multilingue.

## Casos de uso

- Docencia e investigacion en reinforcement learning: usar el checkpoint como punto de partida para explicar el flujo completo de Sample-Factory (entrenamiento, evaluacion con `enjoy`, subida al Hub) en un entorno visual ligero.
- Reproduccion de experimentos APPO: ejecutar la evaluacion del agente y comprobar la recompensa media declarada (13.12 +/- 4.50) como referencia de linea base en un curso.
- Comparacion de algoritmos de RL: sustituir el algoritmo en el mismo entorno para contrastar PPO frente a APPO u otros metodos sin reescribir el entorno.
- Ajuste fino continuado: reanudar el entrenamiento con `--restart_behavior=resume` y un `--train_for_env_steps` elevado para estudiar curvas de aprendizaje y escalado de pasos.
- Investigacion en vision para RL: analizar como afectan distintas codificaciones del frame de ViZDoom a la politica resultante, partiendo de este checkpoint como baseline.
- Demostracion de pipelines MLOps en RL: automatizar la carga desde el Hub con `sample_factory.huggingface.load_from_hub`, la evaluacion y la publicacion de resultados en TensorBoard.
- Punto de partida para curriculum learning en ViZDoom: usar el agente en `health_gathering_supreme` como inicializacion para variantes mas complejas del escenario.
- Validacion de infraestructura de entrenamiento distribuido: emplear este modelo para probar configuraciones de workers y sincronizacion en Sample-Factory antes de lanzar experimentos costosos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Algoritmo | Tarea | Entorno / dataset | Metrica | Valor |
|---|---|---|---|---|
| APPO | reinforcement-learning | doom_health_gathering_supreme | mean_reward | 13.12 +/- 4.50 |

No se han publicado otros resultados de benchmarks en la informacion disponible. No hay comparativas con otros modelos en el model-index.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 0.3 GB, por lo que el checkpoint podria cargarse en GPUs de consumo, aunque no se especifica el tamano exacto de la red.
- GPU recomendadas: no disponible; se puede ejecutar en CPU para evaluacion con `enjoy`, aunque para entrenamiento se recomienda GPU (sin modelo concreto indicado por el autor).
- Cabe en consumer GPU: probablemente en GPUs con al menos unos pocos GB de VRAM (no confirmado); no disponible un modelo especifico.
- Opciones de despliegue: Sample-Factory 2.0 (scripts `enjoy` y `train`), TensorBoard para registro de metricas, carga desde el Hub con `sample_factory.huggingface.load_from_hub`. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un agente de RL).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables publicados en la model card. Como contexto, la familia de agentes de referencia para ViZDoom en Sample-Factory incluye checkpoints entrenados con APPO sobre otros entornos (por ejemplo, `doom_battle`, `doom_deathmatch` o `doom_health_gathering`), pero no se han proporcionado datos de comparacion.

| Modelo | Algoritmo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| conditionzero/vizdoom_health_gathering | APPO | doom_health_gathering_supreme | 13.12 +/- 4.50 | no disponible | Hugging Face (sample-factory) |
| Otros checkpoints de ViZDoom en Sample-Factory | APPO | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier aplicacion productiva.
- Sesgos conocidos: no disponibles, aunque al entrenarse en un unico escenario de ViZDoom, el agente esta especializado y no generaliza fuera de ese entorno.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje; el agente puede fallar en estados no vistos durante el entrenamiento.
- Resultados no verificados: la recompensa media (13.12 +/- 4.50) esta marcada como `verified: false` en el model-index.
- Idiomas: no aplica; no hay capacidades linguisticas.
- Contexto: no hay ventana de contexto; la politica depende de las observaciones del entorno y de la configuracion de memoria/RNN de Sample-Factory, que no se detalla.
- Reproducibilidad: el comando de carga del README usa `conditionzero/rl_course_vizdoom_health_gathering_supreme`, distinto del ID del repo (`conditionzero/vizdoom_health_gathering`), por lo que puede requerir ajuste.
- Caveat de produccion: no es un modelo para despliegue generalista; su uso se limita a evaluacion, investigacion o reentrenamiento en ViZDoom con Sample-Factory.

## Enlaces

- Hugging Face: https://huggingface.co/conditionzero/vizdoom_health_gathering
- Repositorio de Sample-Factory: https://github.com/alex-petrenko/sample-factory
- Documentacion de Sample-Factory: https://www.samplefactory.dev/
- Guia de integracion con Hugging Face de Sample-Factory: https://www.samplefactory.dev/10-huggingface/huggingface/
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
