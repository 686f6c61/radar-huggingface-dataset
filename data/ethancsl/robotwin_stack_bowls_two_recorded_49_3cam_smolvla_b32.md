# ethanCSL/robotwin_stack_bowls_two_recorded_49_3cam_smolvla_b32

## Resumen

`ethanCSL/robotwin_stack_bowls_two_recorded_49_3cam_smolvla_b32` es un policy de robotica entrenado mediante aprendizaje por imitacion con LeRobot, resultado de un fine-tuning del modelo base `lerobot/smolvla_base` sobre el dataset `ethanCSL/robotwin_stack_bowls_two_recorded_49_3cam`. La tarea aprendida es apilar cuencos: el modelo recibe el estado del brazo robotico y tres vistas de camara (`cam_high`, `cam_left_wrist`, `cam_right_wrist`) y predice un vector de accion de 14 dimensiones.

Se trata de una instancia de SmolVLA, la arquitectura vision-language-action compacta presentada en arXiv:2506.01844, disenada para alcanzar rendimiento competitivo en tareas de manipulacion con un coste computacional reducido y despliegue factible en hardware de consumo. El modelo cuenta con aproximadamente 450 millones de parametros, lo que lo situa en el rango de los VLA ligeros.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de un pipeline completo de entrenamiento de policies de robotica (dataset, hiperparametros y script de rollout documentados) y como ejemplo de adaptacion de un VLA generico a una tarea especifica con un dataset de solo 49 episodios y 15 558 frames.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA), libreria LeRobot |
| Parametros totales | 450 046 176 (~450 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (policy de control, no modelo de lenguaje conversacional) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos en safetensors |
| Idiomas soportados | no disponible (entrada multimodal: imagenes y estado; salida: acciones) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `lerobot`) |

Datos adicionales del repositorio:

| Campo | Valor |
|---|---|
| Modelo base | `lerobot/smolvla_base` |
| Pipeline | robotics |
| Tamano del repo | 0,9 GB |
| Tipo de robot | `arm` |
| Camaras | `cam_high`, `cam_left_wrist`, `cam_right_wrist` |
| Entrada `observation.state` | shape `(6,)` |
| Entradas visuales | 3 imagenes de shape `(3, 256, 256)` |
| Salida `action` | shape `(14,)` |
| Dataset | `ethanCSL/robotwin_stack_bowls_two_recorded_49_3cam` |
| Episodios | 49 |
| Frames | 15 558 |
| Frame rate | 30 FPS |
| Pasos de entrenamiento | 20 000 |
| Batch size | 32 |
| Optimizador | AdamW |
| Learning rate | 1e-4 |
| Semilla | 1000 |
| Version de LeRobot | 0.6.2 |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-28 |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base`, un VLA compacto de la familia SmolVLA (paper arXiv:2506.01844) que combina un codificador visual, un modulo de lenguaje compacto y un cabezal de prediccion de acciones. La policy consume una observacion de estado de 6 dimensiones junto con tres imagenes RGB de 256x256 píxeles y emite un vector de accion de 14 dimensiones. No se dispone en la informacion facilitada de detalles sobre el backbone concreto, el numero de capas ni la composicion exacta del dataset de preentrenamiento de la base.

El fine-tuning se realizo con `lerobot-train` sobre 49 episodios y 15 558 frames a 30 FPS del dataset propio, correspondiente a la tarea "Pick up the medium-sized bowl for holding food and set the medium-sized bowl for holding food on it". Se ejecutaron 20 000 pasos con batch size 32, optimizador AdamW, learning rate 0.0001 y semilla 1000, usando LeRobot 0.6.2. No se documenta en la model card si hubo augmentacion de datos, RLHF/DPO ni tecnicas de decodificacion especulativa o atencion lineal; esos datos figuran como no disponibles.

## Capacidades

- Control robotico por imitacion: genera acciones continuas de 14 dimensiones a partir de estado y vision.
- Fusion multimodal de tres camaras (vista alta y dos munecas) con resolucion de 256x256.
- Ejecucion de una unica tarea de manipulacion especifica: coger un cuenco mediano y colocarlo sobre otro.
- Integracion nativa con el ecosistema LeRobot (`lerobot-rollout` para ejecucion, `lerobot-train` para reentrenamiento).
- Soporte de rollout en tiempo real a traves de CLI con camaras OpenCV a 30 FPS.
- No dispone de capacidad de generacion de texto, razonamiento simbolico, codigo, matematicas, tool calling, comportamiento de agente multi-paso, ni procesamiento de audio.
- Capacidad multilingue: no aplicable ni disponible, ya que la salida es un vector de accion y la entrada no es texto libre (la tarea se pasa como cadena fija).

## Casos de uso

- **Apilado de cuencos en un brazo robotico de laboratorio**: el caso de uso directo. Se ejecuta con `lerobot-rollout` sobre un brazo `arm` provisto de tres camaras y el estado articular de 6 dimensiones, usando la tarea textual fija con la que fue entrenado.
- **Punto de partida para fine-tuning en tareas de pick-and-place**: al estar construido sobre `lerobot/smolvla_base` y documentarse el comando completo de `lerobot-train`, sirve de plantilla reproducible para entrenar policies propias con datasets pequenos (decenas de episodios).
- **Validacion de pipelines de adquisicion de datos**: el dataset asociado (49 episodios, 15 558 frames, 30 FPS) y el enlace al visualizador de LeRobot permiten verificar el formato de observaciones (`observation.state`, `observation.images.camera1-3`) y acciones antes de escalar la recogida de datos.
- **Benchmarking interno de hardware de consumo para VLA**: con ~450 M de parametros y un repo de 0,9 GB, permite medir latencia de inferencia y consumo en GPUs consumer dentro de un flujo de robotica real, no simulado.
- **Integracion en Gemelo digital / bucle de evaluacion en simulacion**: la policy puede conectarse a un entorno RobotWin-like para comparar el exito de la tarea antes de desplegar en banco fisico, dado que el dataset proviene de una tarea de RobotWin.
- **Reproducibilidad de experimentos de imitacion**: al estar fijados seed (1000), pasos (20 000), batch (32), learning rate (1e-4) y version de LeRobot (0.6.2), es util como referencia controlada para comparar estrategias de entrenamiento de VLA pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion real en robot para esta policy.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia por tamano, un modelo de ~450 M de parametros en safetensors (fp32/bf16) ocupa aproximadamente 1,8 GB en fp32 y ~0,9 GB en bf16, a lo que hay que sumar el codificador visual y los buffers de las tres imagenes de 256x256.
- GPU recomendadas: no disponibles en la informacion. La model card de SmolVLA indica que puede desplegarse en hardware de consumo, sin detallar modelos concretos.
- Compatibilidad con GPU consumer: segun la descripcion generica de SmolVLA, si es desplegable en hardware de consumo; no se especifican modelos concretos (RTX 4090, etc.) en la documentacion disponible.
- Opciones de despliegue: `lerobot-rollout` con `--strategy.type=base` y `--policy.path=ethanCSL/robotwin_stack_bowls_two_recorded_49_3cam_smolvla_b32`. El entrenamiento se ejecuta con `lerobot-train` y `--policy.device=cuda`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este tipo de policy.
- Latencia y throughput: no disponibles. El dataset y las camaras operan a 30 FPS, y el script de rollout admite `--duration=60` segundos, pero no se publican valores medidos de latencia ni de frames por segundo de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `ethanCSL/robotwin_stack_bowls_two_recorded_49_3cam_smolvla_b32` | ~450 M | Estado (6,) + 3 imagenes 256x256; salida accion (14,) | apache-2.0 | Hugging Face, 0 descargas | Fine-tune de tarea unica para apilar cuencos |
| `lerobot/smolvla_base` | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face | Modelo base del que parte este fine-tune; arquitectura SmolVLA |
| Otros VLA de la familia LeRobot | no disponible | no disponible | no disponible | Hugging Face | No se han proporcionado datos comparables |

No se dispone de metricas de rendimiento publicadas para ninguno de los modelos comparados en la informacion suministrada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- **Sin evaluacion publicada**: la model card declara que no hay resultados de exito en robot; no se conoce la tasa de acierto real de la policy.
- **Tarea unica y sobreajustada**: entrenada exclusivamente para "Pick up the medium-sized bowl for holding food and set the medium-sized bowl for holding food on it" con 49 episodios. No se espera generalizacion a otras tareas, objetos o posiciones fuera de la distribucion del dataset.
- **Dependencia estricta de la configuracion de sensores**: el modelo espera exactamente `observation.state` de 6 dimensiones y tres camaras de 256x256. Cambiar el numero de camaras, la resolucion o el orden de las observaciones invalidara la policy.
- **Riesgo de alucinacion**: no aplica en el sentido de generacion de texto; el riesgo equivalente es la prediccion de acciones incoherentes o inestables ante observaciones fuera de distribucion (iluminacion, distractores, nueva posicion de los cuencos).
- **Licencia**: apache-2.0, permisiva y compatible con uso comercial, siempre que se conserve el aviso de licencia. La licencia del modelo base no se detalla en la informacion proporcionada y conviene verificarla antes de uso comercial.
- **Sesgos**: no hay informacion sobre sesgos del modelo base ni sobre la diversidad de condiciones del dataset de entrenamiento.
- **Idiomas**: no aplica; las entradas son visuales y de estado, y la tarea se pasa como cadena fija.
- **Caveat para produccion**: 0 descargas y 0 likes en el Hub, creado y actualizado el mismo dia, sin evaluacion ni demo publicada; debe tratarse como un experimento reproducible, no como un artefacto validado para produccion.
- **Version de dependencia**: el entrenamiento usó LeRobot 0.6.2; versiones distintas pueden no reproducir exactamente el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ethanCSL/robotwin_stack_bowls_two_recorded_49_3cam_smolvla_b32
- Dataset de entrenamiento: https://huggingface.co/datasets/ethanCSL/robotwin_stack_bowls_two_recorded_49_3cam
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ethanCSL/robotwin_stack_bowls_two_recorded_49_3cam
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Guia de entrenamiento y ejecucion de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Aprendizaje por imitacion (grabacion y entrenamiento): https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Imagen de arquitectura citada en la model card: https://cdn-uploads.huggingface.co/production/uploads/640e21ef3c82bd463ee5a76d/aooU0a3DMtYmy_1IWMaIM.png
