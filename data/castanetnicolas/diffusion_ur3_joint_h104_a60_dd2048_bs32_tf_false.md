# castanetnicolas/diffusion_ur3_joint_H104_A60_dd2048_bs32_tf_false

## Resumen

Este repositorio contiene una politica de robotica entrenada con Diffusion Policy, un metodo que trata el control visuomotor como un proceso generativo de difusion. En lugar de predecir una unica accion, el modelo genera trayectorias de accion multimodales y suaves, lo que lo hace especialmente adecuado para tareas de manipulacion con contacto rico. El modelo ha sido entrenado y publicado con LeRobot, la libreria de aprendizaje por imitacion de Hugging Face, y esta asociado a un brazo robotico Universal Robots UR3.

La politica consume el estado articular del robot (vector de 7 dimensiones) y dos flujos de imagen de 240x320 píxeles procedentes de camaras frontal y de muneca, y produce un vector de accion de 7 dimensiones. El entrenamiento se realizo sobre un dataset propio de 100 episodios y 47.701 fotogramas a 30 FPS, con una tarea etiquetada genericamente como "test", lo que sugiere un caracter experimental o de validacion mas que un caso de produccion.

Con 277,9 millones de parametros y un peso de repositorio de 1,1 GB en safetensors, se trata de un modelo de aprendizaje por imitacion de escala moderada, no de un modelo de lenguaje. Su relevancia es acotada: es un artefacto de investigacion reproducible para quien quiera estudiar o replicar flujos de Diffusion Policy con LeRobot sobre un UR3, no una politica generalista lista para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo generativo de difusion para control visuomotor) |
| Parametros totales | 277.900.231 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de robotica; horizonte de accion H104 segun el nombre del repo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | UR3 (Universal Robots) |
| Camaras | front, wrist |
| Entrada observacion.state | STATE, forma (7,) |
| Entrada observation.images.front | VISUAL, forma (3, 240, 320) |
| Entrada observation.images.wrist | VISUAL, forma (3, 240, 320) |
| Salida action | ACTION, forma (7,) |
| Dataset de entrenamiento | castanetnicolas/ur3_50_test_0_joint (100 episodios, 47.701 fotogramas, 30 FPS) |
| Pasos de entrenamiento | 300.000 |
| Batch size | 32 |
| Optimizador | Adam |
| Learning rate | 0,0001 |
| Seed | 1000 |
| Version de LeRobot | 0.6.1 |
| Tamano del repositorio | 1,1 GB |

## Arquitectura y entrenamiento

La arquitectura sigue el planteamiento de Diffusion Policy: un modelo de difusion condicionado por observaciones (estado articular y dos imagenes) que genera secuencias de acciones mediante un proceso iterativo de eliminacion de ruido. El nombre del repositorio codifica hiperparametros del entrenamiento: horizonte de prediccion de 104 pasos (H104), horizonte de accion de 60 (A60), dimension de difusion de 2048 (dd2048), batch size de 32 (bs32) y un indicador de transformacion desactivado (tf_false). El modelo tiene 277,9 millones de parametros, coherente con un codificador visual y un decoder de difusion de tamano medio.

El entrenamiento se realizo con LeRobot 0.6.1 durante 300.000 pasos, con optimizador Adam, learning rate 0,0001 y semilla 1000, sobre un dataset propio de 100 episodios y 47.701 fotogramas grabados a 30 FPS. La tarea esta etiquetada como "test", lo que indica que el dataset corresponde a una prueba de concepto y no a una tarea de manipulacion especifica y bien definida. No se documenta en la model card el uso de RLHF, DPO ni tecnicas de refinamiento posteriores; se trata de aprendizaje por imitacion supervisado puro.

## Capacidades

- Generacion de trayectorias de accion multimodales y suaves para control visuomotor, gracias al proceso generativo de difusion.
- Control de un brazo UR3 a partir de su estado articular de 7 dimensiones.
- Percepcion visual mediante dos camaras (frontal y de muneca) a 240x320 píxeles.
- Ejecucion de politicas de manipulacion con contacto rico, el escenario para el que Diffusion Policy esta disenado.
- Integracion con el ecosistema LeRobot para rollout, entrenamiento y evaluacion.
- No dispone de tool calling, function calling, razonamiento multi-paso simbolico ni capacidades multilingues: no es un modelo de lenguaje.
- No se documentan capacidades de vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Replicacion de experimentos de Diffusion Policy: el modelo sirve como referencia reproducible para estudiar como se comporta una politica de difusion con horizonte 104 y dimension 2048 sobre un UR3, usando los comandos de rollout de LeRobot.
- Evaluacion comparativa de metodos de aprendizaje por imitacion: al estar entrenado sobre un dataset pequeno y etiquetado como "test", es util como linea base frente a otras politicas (ACT, VQ-BeT, etc.) en el mismo dataset.
- Docencia y formacion en robotica: permite demostrar el flujo completo de LeRobot (grabacion, entrenamiento, rollout) con un caso real y pesos publicos.
- Pruebas de integracion de hardware UR3: el comando de rollout documentado permite validar la conexion del robot, la calibracion de camaras y la sincronizacion a 30 FPS antes de entrenar una politica propia.
- Desarrollo de pipelines de manipulacion con contacto: la naturaleza generativa del modelo produce trayectorias suaves utiles para tareas de ensamblaje o insercion, aunque requiere reentrenamiento sobre la tarea concreta.
- Punto de partida para fine-tuning: al ser apache-2.0 y estar en safetensors, puede reutilizarse como inicializacion para entrenar una politica sobre un dataset propio de manipulacion con UR3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: con 277,9 millones de parametros en fp32, los pesos ocupan aproximadamente 1,1 GB; en fp16, unos 0,56 GB. A esto hay que sumar las activaciones de los dos flujos de imagen de 240x320 y el proceso iterativo de difusion, por lo que se recomienda al menos 4-8 GB de VRAM en funcion del numero de pasos de difusion y del horizonte.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente para inferencia; para entrenamiento con batch size 32 y 300.000 pasos se recomienda RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, en la mayoria de GPU con 8 GB o mas, dado el tamano moderado del modelo.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con backend PyTorch y CUDA; no se documentan exportaciones a ONNX, TensorRT ni llama.cpp (no aplica a este tipo de modelo).
- Latencia y throughput estimados: no disponibles. La politica opera a 30 FPS en el dataset, pero no se documenta la latencia real de inferencia ni el numero de pasos de difusion empleado en rollout.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| castanetnicolas/diffusion_ur3_joint_H104_A60_dd2048_bs32_tf_false | 277,9 M | H104 / A60 | sin evaluacion publicada | apache-2.0 | Hugging Face |
| ACT (Action Chunking Transformer, LeRobot) | no disponible | no disponible | no disponible | apache-2.0 (implementacion LeRobot) | Hugging Face / GitHub |
| VQ-BeT (LeRobot) | no disponible | no disponible | no disponible | apache-2.0 (implementacion LeRobot) | Hugging Face / GitHub |
| Diffusion Policy original (Chi et al., 2023) | no disponible | no disponible | resultados en paper, no en este repo | codigo de investigacion | GitHub / paper |

No se dispone de datos de rendimiento comparables en la informacion proporcionada; la comparativa se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias

- No hay resultados de evaluacion publicados: se desconoce la tasa de exito real de la politica en el robot.
- La tarea esta etiquetada como "test" y el dataset se llama "ur3_50_test_0_joint", lo que sugiere un caracter experimental sin tarea de manipulacion bien definida; no debe tratarse como una politica lista para produccion.
- Entrenada sobre un unico robot UR3 y una configuracion concreta de camaras (front, wrist); no se garantiza transferencia a otro hardware, iluminacion o posiciones de objeto.
- Riesgo de sobreajuste al dataset de 100 episodios y 47.701 fotogramas, relativamente pequeno para aprendizaje por imitacion robusto.
- No es un modelo de lenguaje: no soporta instrucciones en lenguaje natural, tool calling ni razonamiento simbolico.
- Sesgos conocidos: no documentados; en aprendizaje por imitacion es habitual el sesgo hacia las trayectorias y condiciones de la demostracion.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el usuario asume el riesgo de despliegue.
- La fecha de creacion del repositorio (2026-12-07) y la ausencia de descargas y likes indican que es un artefacto reciente y sin validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/castanetnicolas/diffusion_ur3_joint_H104_A60_dd2048_bs32_tf_false
- Dataset de entrenamiento: https://huggingface.co/datasets/castanetnicolas/ur3_50_test_0_joint
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=castanetnicolas/ur3_50_test_0_joint
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
