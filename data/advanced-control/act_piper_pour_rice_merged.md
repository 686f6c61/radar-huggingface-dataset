# advanced-control/act_piper_pour_rice_merged

## Resumen

ACT (Action Chunking with Transformers) es un metodo de aprendizaje por imitacion disenado para control robotico de manipulacion. Este repositorio concreto, `advanced-control/act_piper_pour_rice_merged`, es una politica entrenada con LeRobot que aprende a ejecutar una tarea especifica de vertido de arroz sobre un robot Piper, a partir de 99 episodios de teleoperacion. El modelo consume tres flujos de camara (mano, pecho y vista superior) junto con el estado articular de 8 dimensiones, y produce comandos de accion de 7 dimensiones.

La relevancia de este artefacto es practica: demuestra el flujo completo de LeRobot para entrenar una politica visomotora de extremo a extremo con solo 129.293 frames a 15 FPS, sin modelado explicito del entorno ni planificacion simbolica. Con 51,7 millones de parametros, es un modelo ligero que puede ejecutarse en hardware de consumo y sirve como referencia para pipelines de imitacion en robotica de bajo coste.

No es un modelo de lenguaje: no procesa texto libre ni genera respuestas conversacionales. Su unica funcion es mapear observaciones sensoriales (imagenes y estado) a acciones motoras, por lo que su evaluacion debe hacerse en terminos de tasa de exito en la tarea fisica, no con benchmarks de NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer condicionado por observaciones |
| Parametros totales | 51.671.687 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica visomotora; ventana de accion por chunk, valor no disponible) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio de 0,2 GB) |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder que predice "chunks" de acciones (secuencias cortas de comandos futuros) en lugar de un unico paso, lo que reduce el error de acumulacion y mejora la estabilidad en tareas de manipulacion. La politica recibe como entrada el estado articular (`observation.state`, 8 dimensiones) y tres imagenes RGB de 360x640 desde las camaras `camera_hand`, `camera_chest` y `camera_top`, y emite un vector de accion de 7 dimensiones. La arquitectura incorpora un mecanismo de estilo CVAE para modelar la multimodalidad de las demostraciones humanas.

El entrenamiento se realizo con LeRobot 0.6.1 sobre el dataset `advanced-control/piper_pour_rice_merged`: 99 episodios, 129.293 frames a 15 FPS, con la etiqueta de tarea "task". La configuracion reportada es 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta en la model card el uso de RLHF, DPO ni tecnicas de refinamiento posteriores; se trata de aprendizaje por imitacion supervisado puro.

## Capacidades

- Control visomotor de manipulacion robotica: genera comandos de 7 dimensiones a partir de imagenes y estado articular.
- Prediccion de chunks de accion, lo que permite ejecutar secuencias cortas de movimiento con mayor coherencia que politicas paso a paso.
- Fusion multimodal de tres camaras (mano, pecho, superior) para percepcion espacial del entorno.
- Aprendizaje por imitacion a partir de teleoperacion, sin necesidad de recompensas ni simulador.
- Integracion nativa con LeRobot para rollout y reentrenamiento mediante CLI (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbolico ni capacidades multilingues.

## Casos de uso

- Vertido de arroz en robot Piper: la politica esta entrenada especificamente para esta tarea y puede desplegarse directamente con `lerobot-rollout` sobre el robot objetivo, usando las tres camaras configuradas.
- Base para fine-tuning en tareas de vertido similares: al estar entrenada sobre 99 episodios de una tarea concreta, sirve como inicializacion para variantes (otros granos, recipientes o posiciones) con pocos episodios adicionales.
- Referencia de pipeline de imitacion end-to-end: util para equipos que quieran replicar el flujo completo de LeRobot (grabacion, entrenamiento, despliegue) en robotica de bajo coste.
- Prototipado rapido en laboratorio: con 51,7 M de parametros y pesos de 0,2 GB, se puede iterar en una estacion de trabajo con GPU de consumo sin infraestructura dedicada.
- Evaluacion de robustez visomotora: permite estudiar como afectan cambios de iluminacion, posicion de objetos o distracciones a una politica ACT entrenada con datos limitados.
- Docencia y divulgacion en robotica: ejemplo compacto y reproducible de aprendizaje por imitacion con arquitectura transformer y dataset publico en el Hub.
- Investigacion en chunking de acciones: comparar el efecto del tamano de chunk y de la fusion de camaras sobre la tasa de exito en tareas de manipulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que aun no se han proporcionado resultados de evaluacion en robot real para esta politica (ni tasa de exito, ni numero de ensayos, ni condiciones de dificultad).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamano de pesos (0,2 GB) y la resolucion de entrada (tres imagenes de 360x640); el cuello de botella real es el preprocesado de imagen, no el modelo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque las GPU de gama alta no aportan ventaja significativa por el reducido tamano del modelo.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna e incluso en CPU para inferencia a baja frecuencia (15 FPS es el ritmo del dataset).
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), con soporte para CUDA o CPU; no se documentan exportaciones a ONNX, TensorRT ni llama.cpp (no aplica).
- Latencia y throughput estimados: no disponibles; el dataset se grabo a 15 FPS, lo que sugiere que la politica debe operar al menos a esa frecuencia, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_piper_pour_rice_merged (este) | 51,7 M | 3 imagenes 360x640 + estado 8D | accion 7D | apache-2.0 | Hugging Face (LeRobot) |
| Otras politicas ACT en LeRobot Hub | variable (tipicamente 10-80 M) | variable segun robot | variable | variable (mayoria apache-2.0) | Hugging Face |
| Diffusion Policy (referencia metodologica) | no disponible | imagenes + estado | acciones | no disponible | repositorios de investigacion |
| VQ-BeT / otras politicas de imitacion | no disponible | imagenes + estado | acciones | no disponible | Hugging Face / repositorios |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada; la comparacion se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- Entrenada para una unica tarea ("task") y un robot concreto (Piper); no generaliza a otras tareas ni morfologias sin reentrenamiento.
- Dataset pequeno (99 episodios, 129.293 frames), lo que aumenta el riesgo de sobreajuste y de baja robustez ante cambios de iluminacion, posicion de objetos o distracciones.
- Sin resultados de evaluacion publicados: no se conoce la tasa de exito real ni las condiciones en las que falla.
- Dependencia estricta de la configuracion de camaras: los nombres y la geometria (`camera_hand`, `camera_chest`, `camera_top`) deben coincidir con los del entrenamiento; un montaje distinto invalida la politica.
- No procesa lenguaje ni instrucciones textuales; la etiqueta de tarea es fija ("task").
- Riesgo de acumulacion de error en ejecuciones largas pese al chunking de acciones; se recomienda supervision humana durante el despliegue.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad de validacion en produccion recae en el integrador.
- No se documentan sesgos de datos mas alla de los inherentes a la teleoperacion humana (estilos de movimiento del operador, condiciones del laboratorio de grabacion).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_pour_rice_merged
- Dataset de entrenamiento: https://huggingface.co/datasets/advanced-control/piper_pour_rice_merged
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_pour_rice_merged
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Guia de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout/inferencia: https://huggingface.co/docs/lerobot/main/en/inference
