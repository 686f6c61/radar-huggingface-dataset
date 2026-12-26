# felsager/smolvla_joint_pick_cube_rel_acts_double_lr_longer_warmup

## Resumen
`felsager/smolvla_joint_pick_cube_rel_acts_double_lr_longer_warmup` es un ajuste fino (fine-tune) del modelo fundacional de robotica SmolVLA, publicado por el usuario `felsager` sobre el checkpoint base `lerobot/smolvla_base`. Se trata de un modelo de vision-lenguaje-accion (VLA) compacto, de arquitectura transformer-accion combinada con un encoder de vision y un modulo de lenguaje, con 450.046.176 parametros totales segun los metadatos del Hub. El objetivo es resolver una tarea concreta de manipulacion: recoger cubos de cuatro colores distintos ("pick up the blue/yellow/green/red cube") con un robot UR5e equipado con mano `hand_e`.

El caracter diferenciador de este checkpoint no es el modelo base, sino los detalles de entrenamiento (doble learning rate, warmup mas largo, acciones relativas, entrenamiento conjunto). Se entreno sobre el dataset `felsager/vla_cubes_v4` (1.000 episodios, 239.640 frames a 30 FPS) durante 80.000 pasos con batch 128, optimizador AdamW y learning rate 0,002. La relevancia practica reside en que SmolVLA esta disenado para ejecutarse en hardware de consumo, y este repo sirve como punto de partida reutilizable para quien quiera replicar o comparar hiperparametros en una tarea de picking relativamente sencilla.

El modelo esta protegido bajo licencia Apache-2.0 (permite uso comercial), con libreria `lerobot` y formato de pesos safetensors; el repositorio pesa aproximadamente 10,6 GB. La model card no reporta resultados de evaluacion real en robot para esta variante.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | transformer VLA (vision-lenguaje-accion) sobre SmolVLA base; encoder de imagenes + encoder de lenguaje + head de acciones (detalles internos no disponibles en la model card) |
| Parametros totales | 450.046.176 (metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE, segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo opera con instrucciones de tarea en ingles, p. ej. "pick up the blue cube.") |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 10,6 GB) |

## Arquitectura y entrenamiento
SmolVLA es un modelo VLA compacto desarrollado en el ecosistema de LeRobot (Hugging Face) que combina observaciones multimodales (imagenes de camaras y estado propioceptivo del robot) con una instruccion textual para producir vectores de accion. En este Checkpoint, las entradas son `observation.state` con shape (10,), tres camaras de 480x640 (`top`, `wrist` y `empty_camera_0`) y la tarea textual; la salida es un vector `action` de shape (10,). El nombre del checkpoint indica que se usaron acciones relativas ("rel_acts") y un esquema de "joint" training con el doble de learning rate y un warmup mas prolongado, aunque la model card no describe en detalle el esquema de optimizacion.

El fine-tune se ejecuto con LeRobot 0.6.2 durante 80.000 pasos, batch 128, semilla 0, AdamW y learning rate 0,002. El dataset `felsager/vla_cubes_v4` contiene 1.000 episodios y 239.640 frames a 30 FPS, con cuatro tareas de pickup de cubos. El robot objetivo es `ur5e_hand_e`. No hay informacion sobre RLHF, DPO u otros metodos de alineacion en la model card, ni sobre el numero de tokens de entrenamiento.

## Capacidades
- Ejecucion de politicas de manipulacion (picking): genera secuencias de accion para un brazo UR5e con mano `hand_e` a partir de las observaciones de camaras y del estado.
- Control condicionado por lenguaje: acepta instrucciones textuales del tipo "pick up the blue cube.", "pick up the yellow cube.", "pick up the green cube." y "pick up the red cube.".
- Fusion multimodal: combina tres vistas de camara (`top`, `wrist`, `empty_camera_0`) con el estado del robot (vector de dimension 10).
- Generacion de acciones en tiempo real a 30 FPS (frecuencia del dataset de entrenamiento).
- Integracion nativa con el ecosistema LeRobot (comandos `lerobot-rollout` y `lerobot-train`).
- No se han documentado capacidades de tool calling, agentes multi-paso, razonamiento general, vision abierta ni audio en la informacion disponible.

## Casos de uso
- Recogida automatizada de cubos de color en un banco de trabajo: el modelo identifica el cubo del color solicitado mediante las camaras `top` y `wrist` y produce las acciones para agarrarlo con la mano `hand_e`. Apropiado porque fue entrenado especificamente para esas cuatro tareas.
- Replicacion y comparacion de hiperparametros: util como punto de referencia frente a otros fine-tunes de `smolvla_base` con distinto learning rate y warmup, para medir el efecto sobre la tasa de exito en tareas simples.
- Base para fine-tunes mas complejos: al estar entrenado en una tarea restringida, puede servir como checkpoint intermedio antes de adaptarlo a objetos nuevos o posiciones diferentes.
- Demostracion e investigacion en VLA de bajo coste: con 450M de parametros y despliegue en hardware de consumo, es adecuado para prototipos universitarios y pruebas de laboratorio sin clusters de GPU caros.
- Prototipado de pipelines de aprendizaje por imitacion: el comando `lerobot-rollout` permite ejecutar la politica en un robot real y verificar el flujo completo de datos (camara + estado -> accion) antes de escalar.
- Pruebas de generalizacion controladas: comparar el comportamiento con distinta iluminacion, distractores o posiciones de cubo (la model card recomienda registrar estos factores en evaluacion).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultados de evaluacion en robot para esta politica.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma exacta. Con 450M de parametros, la inferencia en fp16/bf16 se situa aproximadamente en 1-2 GB de pesos, mas memoria para los encoders de vision (3 camaras de 480x640) y overhead; en cuantizacion int8 o int4 seria inferior, aunque no hay datos publicados para este checkpoint.
- GPU recomendadas: no disponibles. SmolVLA se describe en la model card como desplegable en hardware de consumo, sin listado de modelos concretos.
- Cabe en GPU de consumo: si, segun la descripcion general de SmolVLA ("can be deployed on consumer-grade hardware"), aunque no se indica un modelo concreto.
- Opciones de despliegue: LeRobot (`lerobot-rollout --strategy.type=base --policy.path=felsager/smolvla_joint_pick_cube_rel_acts_double_lr_longer_warmup`), con control del robot y camaras via OpenCV. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) para este checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| felsager/smolvla_joint_pick_cube_rel_acts_double_lr_longer_warmup | 450.046.176 | VLA (fine-tune) | Apache-2.0 | Hugging Face (10 descargas) | Fine-tune para UR5e + hand_e, 4 tareas de picking |
| lerobot/smolvla_base | no disponible | VLA base | no disponible en la informacion | Hugging Face | Modelo fundacional desde el que se ajusto este checkpoint |
| no disponible | - | - | - | - | - |

## Limitaciones y advertencias
- Dominio muy restringido: solo entrenado para recoger cubos de cuatro colores con robot `ur5e_hand_e`; no se espera que generalice a otros objetos, robots o tareas.
- Sin evaluacion publicada: no hay tasa de exito ni pruebas de generalizacion (posiciones, iluminacion, distractores) en la model card.
- Dependencia del hardware de entrada: las camaras deben exponerse con los nombres y dimensiones exactos (`top`, `wrist`, `empty_camera_0`, 480x640) y el estado con dimension 10; cualquier desviacion puede degradar o invalidar la politica.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion en acciones: como toda politica de imitacion, puede producir trayectorias fuera de distribucion ante escenas distintas a las de entrenamiento; requiere supervision humana y parada de emergencia en robot real.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las atribuciones requeridas del modelo base y de LeRobot.
- Idiomas: no disponible; las instrucciones de tarea parecen estar solo en ingles.
- Datos de cuantizacion y contexto no publicados, lo que dificulta planificar despliegues con requisitos de memoria ajustados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/felsager/smolvla_joint_pick_cube_rel_acts_double_lr_longer_warmup
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/felsager/vla_cubes_v4
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=felsager/vla_cubes_v4
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Flujo de aprendizaje por imitacion: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Imagen de arquitectura: https://cdn-uploads.huggingface.co/production/uploads/640e21ef3c82bd463ee5a76d/aooU0a3DMtYmy_1IWMaIM.png
