# matheshpitchai/act_so101_cube_in_box

## Resumen

`matheshpitchai/act_so101_cube_in_box` es una politica de aprendizaje por imitacion basada en ACT (Action Chunking with Transformers) entrenada con LeRobot para el robot `so_follower` (SO-101). El modelo resuelve una tarea concreta de manipulacion: "Put the white cube in the black box" (introducir un cubo blanco en una caja negra). No es un modelo de lenguaje ni un modelo generativo de proposito general, sino un controlador visomotor que mapea observaciones (estado de las articulaciones e imagenes de dos camaras) a acciones de 6 dimensiones.

ACT predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulacion y permite ejecutar politicas con alta frecuencia. La arquitectura combina un codificador visual, un transformer y un decodificador de acciones, y se entrena exclusivamente con datos de teleoperacion. El modelo tiene 51.668.614 parametros y un tamano de repositorio de 0,2 GB.

Es relevante como ejemplo reproducible de un pipeline completo de robotica de imitacion con hardware asequible (SO-101), util para investigadores y desarrolladores que quieran replicar el flujo de LeRobot, adaptar la politica a su propio entorno o usarla como linea base en tareas de pick-and-place. La licencia Apache 2.0 facilita su reutilizacion comercial y su modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), politica visomotora de imitacion |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; politica de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria LeRobot) |
| Tipo de robot | `so_follower` (SO-101) |
| Camaras de entrada | `external` y `wrist`, RGB 3x480x640 |
| Entrada de estado | `observation.state`, vector de 6 dimensiones |
| Salida | `action`, vector de 6 dimensiones |
| Frecuencia de datos | 30 FPS |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un metodo de aprendizaje por imitacion que predice secuencias cortas de acciones (chunks) mediante un transformer condicionado por observaciones visuales y de estado. El modelo consume dos flujos de imagen (camara externa y camara de muneca) junto con el estado articular de 6 dimensiones, y produce un vector de accion de 6 dimensiones. La prediccion por chunks mitiga el problema de compounding error tipico de las politicas paso a paso y permite un control mas suave y estable.

El entrenamiento se realizo con LeRobot 0.6.1 sobre el dataset `matheshpitchai/so101_cube_in_box`, compuesto por 50 episodios y 18.122 fotogramas a 30 FPS (aproximadamente 10 minutos de teleoperacion). Se ejecutaron 100.000 pasos de entrenamiento con batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documentan tecnicas de RLHF, DPO ni aumentacion de datos; se trata de aprendizaje supervisado puro a partir de demostraciones humanas.

## Capacidades

- Control visomotor de un robot SO-101 para la tarea especifica de colocar un cubo blanco en una caja negra.
- Percepcion multimodal: fusiona estado articular (6 dimensiones) con dos imagenes RGB de 480x640 (camara externa y de muneca).
- Prediccion de chunks de acciones de 6 dimensiones, lo que permite ejecucion fluida a 30 FPS.
- Aprendizaje por imitacion a partir de teleoperacion, sin necesidad de recompensas ni simulacion.
- No dispone de tool calling, function calling ni capacidades de agente multi-paso.
- No tiene capacidades linguisticas, de razonamiento simbolico, codigo, matematicas, vision general, audio ni modo thinking.
- No soporta instrucciones en lenguaje natural; la tarea esta fijada en el entrenamiento.

## Casos de uso

- Replicacion de un pipeline completo de robotica de imitacion: sirve como referencia para montar el flujo grabacion de datos, entrenamiento con `lerobot-train` y despliegue con `lerobot-rollout` sobre un SO-101 real, verificando cada etapa con un caso conocido.
- Linea base para tareas de pick-and-place: util para comparar el rendimiento de nuevas politicas (por ejemplo, Diffusion Policy o VQ-BeT) frente a ACT en la misma tarea y con el mismo dataset de 50 episodios.
- Docencia y formacion en robotica: el modelo y su dataset permiten ilustrar conceptos de aprendizaje por imitacion, action chunking y evaluacion en robot real con hardware de bajo coste.
- Pruebas de integracion de LeRobot: valida la compatibilidad de versiones de la libreria, el formato de observaciones y la configuracion de camaras antes de entrenar politicas propias.
- Adaptacion a variantes de la tarea: partiendo de estos pesos, se puede hacer fine-tuning con nuevos episodios para posiciones de objeto, iluminacion o distracciones distintas, reduciendo el coste frente a entrenar desde cero.
- Demostraciones en vivo: la politica puede ejecutarse durante 60 segundos con `--duration=60` en ferias, laboratorios o presentaciones para mostrar manipulacion robotica aprendida de humanos.
- Investigacion en robustez visual: al depender de dos camaras, permite estudiar como afectan oclusiones o cambios de punto de vista al exito de la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que aun no se han proporcionado resultados de evaluacion en robot real (tabla de trials, exitos y tasa de exito vacia).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 millones de parametros los pesos en precision completa ocupan aproximadamente 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer moderna (8 GB o mas).
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA es suficiente; una RTX 3060, RTX 4060 o superior es mas que adecuada. No se requiere A100 ni H100.
- Cabe en GPU consumer: si, practicamente en cualquier modelo con 6-8 GB de VRAM.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=matheshpitchai/act_so101_cube_in_box`), integrable en scripts Python propios mediante la API de LeRobot. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: no disponibles. El control opera a 30 FPS, frecuencia a la que se grabaron los datos, pero no se publican mediciones de latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_so101_cube_in_box | ACT (LeRobot) | 51,7 M | no aplica | Apache 2.0 | Hugging Face |
| Diffusion Policy (referencia) | Politica por difusion | no disponible | no aplica | no disponible | Implementacion en LeRobot |
| VQ-BeT (referencia) | Politica con tokenizacion de acciones | no disponible | no aplica | no disponible | Implementacion en LeRobot |
| Otros checkpoints ACT en LeRobot Hub | ACT | variable | no aplica | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas politicas en la informacion proporcionada; la comparacion se limita a categoria y disponibilidad.

## Limitaciones y advertencias

- Modelo altamente especializado: solo resuelve la tarea "Put the white cube in the black box" en un SO-101; no generaliza a otras tareas, objetos ni robots sin reentrenamiento.
- Sin resultados de evaluacion publicados: no hay tasa de exito medida en robot real, por lo que se desconoce su fiabilidad en produccion.
- Dataset pequeno: 50 episodios y 18.122 fotogramas son insuficientes para una robustez alta frente a cambios de iluminacion, posiciones de objeto o distracciones.
- Dependencia de la configuracion de camaras: los nombres y la geometria de las camaras (`external`, `wrist`) deben coincidir con los del entrenamiento; cualquier cambio degrada el rendimiento.
- Riesgo de sobreajuste al entorno de grabacion y al robot concreto; no se documenta validacion cruzada ni evaluacion en otros robots del mismo tipo.
- Sin capacidades linguisticas ni de razonamiento: no puede interpretar instrucciones nuevas ni adaptarse dinamicamente a tareas descritas en texto.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero no se ofrece garantia alguna sobre el comportamiento del modelo.
- Posibles sesgos derivados de la teleoperacion humana (estilo, velocidad y trayectorias del operador), no documentados.
- No apta para entornos de seguridad critica sin supervision y sin un mecanismo de parada de emergencia independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matheshpitchai/act_so101_cube_in_box
- Dataset de entrenamiento: https://huggingface.co/datasets/matheshpitchai/so101_cube_in_box
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=matheshpitchai/so101_cube_in_box
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
