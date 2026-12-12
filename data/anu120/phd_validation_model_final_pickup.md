# Anu120/PhD_Validation_Model_FINAL_PICKUP

## Resumen

PhD_Validation_Model_FINAL_PICKUP es un modelo de politica vision-lenguaje-accion (VLA) afinado a partir de `lerobot/smolvla_base`, el modelo compacto de Hugging Face para control robotic. Lo publica el usuario Anu120 dentro del ecosistema LeRobot y esta especializado en una tarea concreta de manipulacion: recoger objetos (pickup), entrenado sobre el dataset `Anu120/FINAL_pickup_merged`. No es un modelo de lenguaje general, sino un checkpoint de control que recibe observaciones visuales y estado del robot y emite acciones motoras.

Con 450.046.176 parametros (unos 450 millones) y un repositorio de 0,9 GB en safetensors, hereda la filosofia de SmolVLA: conseguir un rendimiento competitivo en tareas de robotica con un coste computacional reducido, de modo que pueda desplegarse en hardware de consumo. La relevancia actual esta en que permite validar rapidamente pipelines de imitacion end-to-end en brazos roboticos de bajo coste como el SO-100/SO-101 sin necesidad de infraestructura de gran escala.

Se trata de un modelo muy reciente (publicado en diciembre de 2026), sin descargas ni likes en el momento de la consulta, y orientado a validacion experimental mas que a uso en produccion. Su licencia Apache 2.0 facilita la reutilizacion, pero su naturaleza de checkpoint de tarea unica limita su aplicabilidad fuera del escenario de pickup para el que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (SmolVLA), basada en transformer con encoder visual y de lenguaje |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base`, un VLA compacto descrito en el paper SmolVLA (arXiv:2506.01844). La arquitectura combina un backbone de vision-lenguaje con un cabezal de accion que produce comandos motores a partir de observaciones visuales y del estado del robot. SmolVLA esta disenado explicitamente para reducir el coste computacional frente a VLA de mayor tamano, manteniendo un rendimiento competitivo y permitiendo inferencia en hardware de consumo.

El afinamiento se ha realizado sobre el dataset `Anu120/FINAL_pickup_merged`, un conjunto agregado de episodios de demostracion para la tarea de recoger objetos. El entrenamiento se ha llevado a cabo con LeRobot (flujo `lerobot-train`), lo que implica aprendizaje por imitacion supervisado sobre trayectorias teleoperadas. No se dispone de informacion sobre el numero de tokens, la composicion exacta del dataset, ni sobre si se aplicaron tecnicas de RLHF/DPO (no aplicables habitualmente en este tipo de politicas). Tampoco se documentan innovaciones adicionales mas alla de las propias de SmolVLA.

## Capacidades

- Control robotic vision-lenguaje-accion: genera acciones motoras a partir de imagenes de camara y estado del robot.
- Ejecucion de tareas de manipulacion: especializado en la tarea de pickup (recoger objetos).
- Aprendizaje por imitacion: reproduce comportamientos aprendidos de demostraciones teleoperadas.
- Integracion con LeRobot: compatible con los flujos `lerobot-train` y `lerobot-record`.
- Despliegue en hardware de consumo: hereda la eficiencia de SmolVLA para ejecutarse en equipos modestos.
- Soporte para robots tipo SO-100/SO-101: el ejemplo de evaluacion de la model card usa `so100_follower`.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingueismo ni modos de razonamiento explicito.

## Casos de uso

- Validacion de pipelines de imitacion: sirve como checkpoint de referencia para comprobar que el flujo de entrenamiento y evaluacion de LeRobot funciona de extremo a extremo antes de escalar a otros datasets.
- Prototipado de tareas de recogida: permite probar rapidamente una politica de pickup en un brazo SO-100/SO-101 y evaluar la calidad de las demostraciones recogidas.
- Benchmark interno de datasets: al estar entrenado sobre `FINAL_pickup_merged`, se puede usar para comparar el rendimiento de distintas estrategias de agregacion de episodios.
- Docencia e investigacion en robotica: su tamano reducido y licencia Apache 2.0 lo hacen adecuado para laboratorios que quieran experimentar con VLA sin grandes recursos.
- Pruebas de despliegue en hardware de consumo: valida la viabilidad de ejecutar politicas VLA en GPUs de gama media dentro de un montaje robotico de bajo coste.
- Base para nuevo afinamiento: punto de partida para fine-tuning en tareas relacionadas con manipulacion de objetos, reutilizando el conocimiento del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 450 millones de parametros, en precision FP16 el modelo ocupa aproximadamente 0,9 GB; en FP32, alrededor de 1,8 GB. La VRAM total dependera del encoder visual y de los buffers de inferencia, pero deberia mantenerse por debajo de 4-6 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias pero funcionarian.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`) es el flujo documentado; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de accion robotic.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhD_Validation_Model_FINAL_PICKUP | 450 M | no disponible | Pickup (SO-100/SO-101) | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA general | Apache 2.0 | Hugging Face |
| lerobot/act (ACT) | no disponible | no disponible | Imitacion robotica | Apache 2.0 | Hugging Face |
| OpenVLA | ~7 B | no disponible | VLA general | no disponible | Hugging Face |

La comparacion con OpenVLA es orientativa: este checkpoint es mucho mas pequeno y esta especializado en una unica tarea, mientras que OpenVLA es un VLA general de mayor tamano. No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: entrenado solo para la tarea de pickup; no generaliza a otras tareas de manipulacion sin nuevo afinamiento.
- Sin datos de evaluacion publicados: no hay benchmarks que respalden su rendimiento, por lo que su calidad real es desconocida.
- Modelo sin traccion: cero descargas y cero likes en el momento de la consulta; no ha sido validado por la comunidad.
- Dependencia del dataset: el comportamiento esta fuertemente condicionado por la calidad y composicion de `FINAL_pickup_merged`, no documentadas.
- Riesgo de sobreajuste: al ser un checkpoint de validacion sobre un dataset agregado, puede no transferir bien a entornos fisicos distintos de los de entrenamiento.
- Sin informacion sobre sesgos: no se documentan sesgos conocidos, pero al tratarse de un modelo visual pueden aparecer sesgos heredados de los datos de demostracion.
- Limitaciones de idioma: no aplica en el sentido habitual; las instrucciones en lenguaje natural dependen del modelo base y no estan documentadas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Caveat para produccion: no recomendado como componente critico sin una evaluacion exhaustiva previa en el entorno robotico objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anu120/PhD_Validation_Model_FINAL_PICKUP
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/Anu120/FINAL_pickup_merged
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
