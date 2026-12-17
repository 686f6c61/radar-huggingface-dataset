# little-tiger/smolvla_fmbsim_part02_v2_repaired_76epi_ft_size16

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, presentado en el articulo arXiv 2506.01844. Esta ficha corresponde a un ajuste fino concreto del modelo base `lerobot/smolvla_base`, realizado por el usuario little-tiger sobre el conjunto de datos `little-tiger/fmbsim_part02_v2`, una tarea de manipulacion robotica en simulacion (agarrar la pieza Part02 e insertarla en el tablero Board01).

El modelo consume observaciones multimodales (estado del robot de 6 dimensiones y tres imagenes de camara de 256x256) y produce una accion de 6 dimensiones, siguiendo el paradigma de aprendizaje por imitacion propio de LeRobot. Con 450 millones de parametros y licencia Apache 2.0, su interes radica en que un VLA de este tamano puede ejecutarse en hardware de consumo, lo que lo hace accesible para laboratorios y desarrolladores que trabajan con brazos roboticos de bajo coste como el SO-101.

Se trata de un ajuste fino especifico para una unica tarea y un unico robot (`so101_follower`), no de un modelo generalista: su utilidad fuera de ese escenario es limitada y debe evaluarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en SmolVLA; detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (politica de imitacion por paso, no un LLM conversacional) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo no es de generacion de texto libre) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

SmolVLA es un modelo de vision-lenguaje-accion disenado para ser compacto y eficiente, con el objetivo de alcanzar rendimiento competitivo en tareas roboticas a un coste computacional reducido y poder desplegarse en hardware de consumo. La arquitectura concreta (tipo de encoder visual, backbone de lenguaje, mecanismo de fusion de modalidades y cabeza de accion) no se detalla en la informacion proporcionada; se remite al articulo arXiv 2506.01844.

Este ajuste fino parte de `lerobot/smolvla_base` y se entrena sobre el dataset `little-tiger/fmbsim_part02_v2`: 76 episodios, 71.848 fotogramas a 30 FPS, con la tarea "Grasp Part02 and insert it into Board01.". La configuracion de entrenamiento registrada es de 30.000 pasos, batch size 16, optimizador AdamW, learning rate 1e-4, semilla 1000 y LeRobot 0.6.1. No se indica en la informacion disponible si hubo etapas de RLHF, DPO u otras tecnicas de ajuste adicionales.

Las entradas del modelo son `observation.state` (vector de 6), tres imagenes `observation.images.camera1`, `camera2` y `camera3` de forma (3, 256, 256), y la salida es `action` de forma (6,). El robot objetivo es `so101_follower` con camaras denominadas `front`, `wrist`, `zed_left` y `zed_right` en la descripcion del autor.

## Capacidades

- Generacion de acciones de control roboticas (vector de 6 dimensiones) a partir de observaciones visuales y de estado.
- Control de un brazo robotico `so101_follower` para la tarea especifica de agarre e insercion de una pieza en un tablero.
- Procesamiento multimodal: fusiona estado propioceptivo con tres vistas de camara a 256x256.
- Ejecucion de politicas de imitacion en bucle cerrado mediante el comando `lerobot-rollout`.
- No dispone de generacion de texto, razonamiento conversacional, tool calling ni capacidades de agentes en el sentido de un LLM.
- No se documentan capacidades multilingues ni modos especiales como thinking, vision general o audio.

## Casos de uso

- Manipulacion robotica en simulacion: ejecutar la politica en un entorno simulado con el brazo SO-101 para reproducir la tarea de agarre e insercion de Part02 en Board01, aprovechando que el entrenamiento se hizo sobre datos de simulacion.
- Investigacion en aprendizaje por imitacion: usar el modelo como punto de partida o referencia para comparar tecnicas de ajuste fino de VLA compactos sobre tareas de insercion precisa.
- Prototipado de bajo coste en laboratorio: desplegar la politica en hardware de consumo con LeRobot y el brazo SO-101 para validar el flujo completo de grabacion de datos, entrenamiento y rollout.
- Generacion de datos sinteticos de politica: ejecutar el modelo en simulacion para producir trayectorias adicionales que alimenten un dataset mayor antes de reentrenar.
- Evaluacion de robustez de politicas VLA: someter el modelo a variaciones de posicion de objeto, iluminacion o distractores en simulacion para medir su degradacion, dado que la model card no reporta resultados de exito.
- Integracion en pipelines de robotica educativa: servir como ejemplo didactico de un flujo LeRobot completo (dataset, entrenamiento con `lerobot-train`, despliegue con `lerobot-rollout`) en cursos y talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros, la inferencia en precision completa (fp32) rondaria los 1,8 GB de pesos, y en fp16/bf16 unos 0,9 GB, a lo que habria que sumar el coste de los encoders visuales y del estado intermedio.
- GPU recomendadas: no se especifican en la informacion proporcionada; el articulo describe el modelo como desplegable en hardware de consumo.
- Compatibilidad con GPU de consumo: plausible por tamano (450 M de parametros), aunque no se confirma con datos de la model card.
- Opciones de despliegue: LeRobot con `lerobot-rollout` (estrategia `base`) y entrenamiento con `lerobot-train` en dispositivo `cuda`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| little-tiger/smolvla_fmbsim_part02_v2_repaired_76epi_ft_size16 | 450 M | no aplica (politica por paso) | sin resultados publicados | Apache 2.0 | Hugging Face, libreria lerobot |
| lerobot/smolvla_base | no disponible en la informacion | no aplica | no disponible | Apache 2.0 (segun el modelo base referenciado) | Hugging Face, libreria lerobot |
| Otros VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es con el modelo base del que deriva, `lerobot/smolvla_base`, que es el punto de partida del ajuste fino. No se han proporcionado datos de otros modelos VLA de la misma categoria.

## Limitaciones y advertencias

- Modelo especializado en una unica tarea ("Grasp Part02 and insert it into Board01.") y un unico tipo de robot (`so101_follower`); no generaliza a otras tareas sin reentrenamiento.
- No se han publicado resultados de evaluacion ni tasas de exito, por lo que no hay evidencia cuantitativa de su rendimiento real.
- Entrenado sobre datos de simulacion (`fmbsim_part02_v2`); la transferencia a robot fisico no esta verificada en la informacion disponible.
- Requiere que los nombres e indices de camara coincidan exactamente con las claves de observacion usadas en entrenamiento (`front`, `wrist`, `zed_left`, `zed_right`), lo que limita su portabilidad a otros montajes.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso, y no tiene capacidades multilingues.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de origen deben verificarse por separado antes de un despliegue comercial.
- El repositorio ocupa 39,6 GB, lo que sugiere la presencia de checkpoints o artefactos adicionales; conviene revisar que se descarga antes de integrarlo en produccion.
- Riesgo de alucinacion en el sentido de acciones incorrectas o inseguras: como toda politica de imitacion, puede producir comandos de accion fuera de distribucion ante entradas no vistas.

## Enlaces

- Hugging Face: https://huggingface.co/little-tiger/smolvla_fmbsim_part02_v2_repaired_76epi_ft_size16
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset: https://huggingface.co/datasets/little-tiger/fmbsim_part02_v2
- Articulo SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout/inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=little-tiger/fmbsim_part02_v2
