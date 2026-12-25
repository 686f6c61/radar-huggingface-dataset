# 3cda2225/record-ChangeSize_act_policy

## Resumen

`record-ChangeSize_act_policy` es una policy de imitacion para robotica entrenada con LeRobot y publicada en el Hub por el usuario `3cda2225`. Implementa el metodo Action Chunking with Transformers (ACT), descrito en el paper arXiv 2304.13705, que predice fragmentos cortos de acciones (chunks) en lugar de un unico paso de control, lo que reduce el error de acumulacion en tareas de manipulacion. El modelo aprende de datos de teleoperacion recogidos en el dataset `3cda2225/record-ChangeSize_20261225_132705`.

El checkpoint ocupa 0,2 GB y contiene 51.668.614 parametros segun los metadatos del Hub. Es una policy pequena, orientada a control de robots de bajo coste (el ejemplo de la model card usa el brazo `so100_follower`), con licencia Apache 2.0 y formato de pesos safetensors dentro de la libreria `lerobot`.

Su relevancia es practica: permite reproducir de extremo a extremo el flujo de entrenamiento e inferencia de una policy ACT con los comandos `lerobot-train` y `lerobot-record`, sin depender de infraestructura propietaria. La model card no documenta idiomas ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): transformer con codificador visual y decodificador de chunks de accion |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; opera sobre observaciones e historial de la tarea) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un metodo de aprendizaje por imitacion que combina un backbone transformer con un mecanismo de chunking de acciones: en lugar de predecir una accion por paso de control, el modelo emite una secuencia corta de acciones futuras, lo que mejora la estabilidad en tareas de manipulacion con teleoperacion. La arquitectura habitual de ACT incluye un codificador de imagenes (por ejemplo ResNet) para las observaciones visuales y un decodificador transformer con consultas aprendidas para las posiciones de la accion, ademas de una salida auxiliar de deteccion de estilo CVAE. Los detalles concretos de configuracion de este checkpoint (backbone visual, numero de capas, dimension de chunk) no estan disponibles en la informacion proporcionada.

El entrenamiento se realizo con LeRobot a partir del dataset `3cda2225/record-ChangeSize_20261225_132705`, que por el nombre parece corresponder a una tarea de manipulacion de cambio de tamano (`ChangeSize`). No se documenta el numero de episodios, la composicion del dataset, el numero de tokens ni si hubo etapas de RLHF o DPO; en ACT el entrenamiento es supervisado sobre demostraciones teleoperadas. Tampoco se indica si se aplico decodificacion especulativa u otras optimizaciones de inferencia.

## Capacidades

- Generacion de acciones de control para robots manipuladores a partir de observaciones (imagenes y estado del robot).
- Prediccion de chunks de accion, lo que permite control a mayor frecuencia efectiva y menor acumulacion de error.
- Aprendizaje por imitacion a partir de demostraciones teleoperadas.
- Inferencia en tiempo real con el flujo `lerobot-record` sobre robots compatibles, como el `so100_follower` citado en la model card.
- Evaluacion reproducible sobre episodios registrados con prefijo `eval_` en el nombre del dataset.
- Integracion con el ecosistema LeRobot (entrenamiento con `lerobot-train`, checkpoints locales o en el Hub).
- No dispone de capacidades linguisticas, de tool calling, de agentes ni multimodales en el sentido de un LLM.

## Casos de uso

- Manipulacion de objetos con cambio de tamano: la policy puede ejecutar la tarea `ChangeSize` para la que fue entrenada, reproduciendo las trayectorias aprendidas de las demostraciones teleoperadas.
- Control de brazos de bajo coste tipo SO-100: el ejemplo oficial de la model card usa `so100_follower`, por lo que es adecuado para prototipos de robotica educativa o de laboratorio con hardware asequible.
- Reproduccion de experimentos de imitacion: sirve como checkpoint de referencia para comparar configuraciones de ACT entrenadas con LeRobot sobre el mismo dataset.
- Generacion de datos de evaluacion: combinado con `lerobot-record` y el prefijo `eval_`, permite grabar episodios de evaluacion y medir tasas de exito de la policy.
- Base para fine-tuning en tareas similares: al ser un checkpoint Apache 2.0 de 51,7 M de parametros, puede reentrenarse con nuevos datasets de teleoperacion en una sola GPU consumer.
- Prototipado de pipelines de robotica en investigacion: integrado en flujos de LeRobot para validar rapidamente si el chunking de acciones mejora la estabilidad frente a policies paso a paso.
- Demostraciones en entornos controlados: util para presentar el funcionamiento de ACT en talleres o cursos, dado su tamano reducido (0,2 GB) y su licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 51,7 M de parametros en safetensors (0,2 GB de repo), el peso en FP32 ronda los 0,2 GB y en FP16 aproximadamente 0,1 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponibles en la documentacion; el comando de entrenamiento de la model card usa `--policy.device=cuda`, lo que implica una GPU NVIDIA para entrenar. Para inferencia, cualquier GPU con CUDA es suficiente dado el tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU NVIDIA moderna (por ejemplo RTX 3060 o superiores) e incluso en placas integradas con suficiente memoria, aunque no se documentan requisitos minimos.
- Opciones de despliegue: LeRobot (`lerobot-train` y `lerobot-record`) es la via documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de policy.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `3cda2225/record-ChangeSize_act_policy` (ACT) | 51.668.614 | no aplica | sin benchmarks publicados | apache-2.0 | Hub de Hugging Face |
| Otras policies ACT de LeRobot | no disponible | no aplica | no disponible | variable (segun autor) | Hub de Hugging Face |
| Policies basadas en diffusion (por ejemplo Diffusion Policy) | no disponible | no aplica | no disponible | variable | implementaciones en LeRobot y otros repos |
| Policies VLA (por ejemplo OpenVLA) | no disponible | no aplica | no disponible | variable | Hub de Hugging Face |

No se dispone de datos comparativos de rendimiento en la informacion proporcionada; la comparativa se limita a categoria y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse con un dataset concreto de teleoperacion, la policy hereda las distribuciones y posibles sesgos de ese dataset (por ejemplo, condiciones de iluminacion o posiciones de objetos).
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de generalizacion pobre fuera de la distribucion de las demostraciones, con acciones incorrectas o inestables en escenarios no vistos.
- Limitaciones de contexto o idioma: el modelo no procesa lenguaje; no hay informacion sobre el rango de observaciones o el historial que maneja.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones con atribucion y conservacion de avisos; no se documentan restricciones adicionales.
- Caveats para produccion: el checkpoint se publico el 25 de diciembre de 2026 con 0 descargas y 0 likes, y no incluye informes de evaluacion ni tasas de exito; antes de usarlo en produccion conviene validarlo en el entorno real y revisar el dataset de entrenamiento. La model card no detalla la configuracion de la arquitectura ni los hiperparametros.
- El ejemplo de inferencia depende del hardware `so100_follower`; usar otro robot requiere adaptar la configuracion y probablemente reentrenar.

## Enlaces

- Hugging Face: https://huggingface.co/3cda2225/record-ChangeSize_act_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/3cda2225/record-ChangeSize_20261225_132705
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de entrenamiento de policies: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
