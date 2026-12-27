# Chaenn/act_policy_so101_onecube_sim_drphysv2_high_450_real_50

## Resumen

`Chaenn/act_policy_so101_onecube_sim_drphysv2_high_450_real_50` es una politica de robotica entrenada con el metodo ACT (Action Chunking with Transformers) y empaquetada con la libreria LeRobot de Hugging Face. No es un modelo de lenguaje: es un modelo de imitacion visuomotora que recibe el estado articular de un brazo `so_follower` mas dos imagenes de camara (`side` y `wrist`, 480x640) y predice un vector de 6 acciones de control.

ACT predice "trozos" de acciones (chunks) en lugar de pasos individuales, lo que reduce el error de compuesto y permite ejecutar politicas de alta frecuencia con un coste de inferencia bajo. El modelo tiene 51.668.614 parametros y un repositorio de 0,2 GB, por lo que la inferencia cabe en GPU de consumo e incluso en CPU para frecuencias de 30 FPS.

La tarea concreta es "Pick up the red cube and place it inside the black boundary" sobre un SO-101. El conjunto de entrenamiento mezcla simulacion y realidad (450 episodios simulados y 50 reales, segun el identificador), una practica habitual para reducir la brecha sim-a-real en manipulacion. Es relevante ahora porque ejemplifica el flujo completo de LeRobot: datos teleoperados, entrenamiento de ACT y despliegue en robot fisico con un unico comando `lerobot-rollout`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica como contexto de texto; ventana de observacion de 2 imagenes 480x640 mas estado de 6 dimensiones |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | no disponibles (modelo de robotica sin capacidad de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Tipo de robot | `so_follower` (SO-101) |
| Camaras | `side`, `wrist` |
| Entrada `observation.state` | tensor `(6,)` |
| Entradas visuales | `observation.images.side` y `observation.images.wrist`, `(3, 480, 640)` |
| Salida `action` | tensor `(6,)` |
| Tamano del repositorio | 0,2 GB |
| Dataset de entrenamiento | 500 episodios, 219.278 frames, 30 FPS |
| Pasos de entrenamiento | 170.000 |
| Batch size | 8 |
| Optimizador | AdamW |
| Learning rate | 1e-05 |
| Semilla | 1000 |
| Version de LeRobot | 0.6.2 |

## Arquitectura y entrenamiento

ACT es un metodo de aprendizaje por imitacion presentado en el paper arXiv:2304.13705. Un backbone transformer procesa las observaciones (dos imagenes RGB y el estado articular) y un decodificador genera un chunk de acciones futuras en lugar de una sola accion; el chunk se ejecuta de forma abierta o con agregacion temporal, lo que suaviza la politica y reduce la acumulacion de errores. El modelo incluye el codificador visual dentro de los 51,7 millones de parametros reportados.

El entrenamiento se realizo con LeRobot 0.6.2 sobre el dataset `Chaenn/so101_onecube_sim_drphysv2_high_450_real_50`: 500 episodios y 219.278 frames a 30 FPS, con 170.000 pasos, batch size 8, AdamW y tasa de aprendizaje 1e-05. El nombre del dataset sugiere 450 episodios de simulacion con dominio aleatorizado (`drphysv2_high`) y 50 episodios reales; la model card no detalla la composicion exacta ni el esquema de aumento de datos. No se documenta RLHF, DPO ni entrenamiento por refuerzo: es imitacion supervisada pura sobre datos teleoperados.

## Capacidades

- Prediccion de chunks de accion de 6 dimensiones para un brazo SO-101 (`so_follower`).
- Fusion multimodal de estado articular (`observation.state`) y dos vistas RGB (`side` y `wrist`) a 480x640.
- Ejecucion de una tarea de manipulacion concreta: coger un cubo rojo y depositarlo dentro de un limite negro.
- Control a 30 FPS compatible con el bucle de control de LeRobot.
- Integracion con el CLI de LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para reentrenamiento).
- No soporta tool calling, agentes, razonamiento multi-paso, lenguaje natural ni generacion de texto.
- No dispone de modo de vision abierto ni de capacidades de audio.

## Casos de uso

- Recogida y colocacion industrial ligera: usar la politica como controlador de una tarea pick-and-place sobre SO-101 en una celda de pruebas, con la ventana de observacion de dos camaras y estado de 6 articulaciones.
- Banco de pruebas de sim-a-real: validar cuanto transfiere una politica entrenada con 450 episodios simulados y 50 reales a un robot fisico antes de escalar la recogida de datos.
- Generacion de datos autonomos: ejecutar la politica con `lerobot-rollout --strategy.type=base` para grabar rollouts y aumentar el dataset con trayectorias adicionales.
- Linea base de comparacion: servir de referencia para medir el efecto de cambiar el numero de episodios reales frente a simulados en el mismo SO-101.
- Prototipado de politicas ACT en LeRobot: partir de este checkpoint y reentrenar con `lerobot-train --policy.type=act` sobre una tarea nueva para comparar convergencia con los 170.000 pasos de referencia.
- Docencia y demostracion de imitacion: mostrar el flujo completo teleoperacion, entrenamiento, despliegue y evaluacion en un robot de bajo coste con inferencia en GPU de consumo.
- Inspeccion de errores de manipulacion: analizar los 219.278 frames del dataset y los fallos de la politica para localizar puntos de la trayectoria donde el agarre pierde precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultados de evaluacion para esta politica ("No evaluation results have been provided for this policy yet"), sin tabla de exito por tarea ni numero de ensayos.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 0,2 GB en safetensors; con 51,7 millones de parametros, la inferencia en precision nativa requiere menos de 1 GB de VRAM, incluyendo los buffers de las dos imagenes de entrada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3050 o superior es suficiente. Para entrenamiento se recomienda RTX 4090, A100 o H100 si se aumentan el batch size y la resolucion, aunque el batch configurado es 8.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU NVIDIA de los ultimos anos, y es plausible en CPU a 30 FPS por el reducido tamano del modelo.
- Opciones de despliegue: `lerobot-rollout` con `--policy.path=Chaenn/act_policy_so101_onecube_sim_drphysv2_high_450_real_50` y `--robot.type=so_follower`; el entrenamiento se lanza con `lerobot-train --policy.type=act`. No se documenta soporte para vLLM, TGI, llama.cpp ni Ollama, que no aplican a un modelo de robotica.
- Latencia y throughput estimados: no disponibles de forma explicita; el dataset y el bucle de control estan a 30 FPS, lo que fija el requisito temporal en unos 33 ms por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Chaenn/act_policy_so101_onecube_sim_drphysv2_high_450_real_50` | 51,67 M | 2 imagenes 480x640 + estado (6,) | ACT (imitacion con chunks) | apache-2.0 | Hugging Face, libreria lerobot |
| ACT original (arXiv:2304.13705) | no disponible | observaciones ALOHA (multiples camaras) | ACT | no disponible en la informacion | paper y repositorio del paper |
| Politicas LeRobot del catalogo (p. ej. `lerobot/act_*`, `lerobot/diffusion_*`) | no disponible | no disponible | ACT o diffusion policy | no disponible en la informacion | Hugging Face |
| Diffusion Policy (referencia clasica de imitacion) | no disponible | no disponible | difusion de acciones | no disponible en la informacion | no disponible en la informacion |

No se dispone de datos de rendimiento comparativo del checkpoint frente a otras politicas del catalogo LeRobot; la comparativa se limita a arquitectura, licencia y disponibilidad.

## Limitaciones y advertencias

- Sin resultados de evaluacion: no hay tasa de exito publicada en robot fisico, por lo que no se puede estimar fiabilidad en produccion.
- Tarea unica: la politica esta entrenada solo para "Pick up the red cube and place it inside the black boundary"; cualquier otra tarea, objeto o posicion de destino queda fuera de su distribucion.
- Dependencia del hardware: las entradas estan fijadas a `so_follower` con camaras `side` y `wrist` a 480x640 y 30 FPS; cambiar nombres de camara, resolucion o tipo de robot rompe la inferencia.
- Brecha sim-a-real: 450 de los 500 episodios son simulados; no se documenta el nivel de dominio aleatorizado ni si la politica generaliza a iluminacion, fondos u objetos distintos.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe el riesgo de ejecutar acciones plausibles pero incorrectas ante observaciones fuera de distribucion, sin senal de confianza.
- Licencia apache-2.0: permite uso comercial sin restricciones relevantes, pero conviene revisar las licencias del dataset asociado y de LeRobot antes de redistribuir.
- Sin cuantizaciones documentadas ni informacion de idiomas, al no ser un modelo de lenguaje.
- Repositorio recien creado (27 de diciembre de 2026), con 0 descargas y 0 likes: no hay evidencia de la comunidad sobre su funcionamiento.
- No se documenta la composicion exacta del dataset ni el reparto entre episodios simulados y reales; el identificador del checkpoint sugiere 450/50 pero no esta confirmado en texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chaenn/act_policy_so101_onecube_sim_drphysv2_high_450_real_50
- Dataset de entrenamiento: https://huggingface.co/datasets/Chaenn/so101_onecube_sim_drphysv2_high_450_real_50
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Chaenn/so101_onecube_sim_drphysv2_high_450_real_50
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- Guia de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
