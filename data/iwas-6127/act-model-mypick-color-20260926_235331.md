# Iwas-6127/act-model-mypick-color-20260926_235331

## Resumen

ACT (Action Chunking with Transformers) es un metodo de aprendizaje por imitacion para control robotico que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales. Este repositorio concreto, publicado por el usuario Iwas-6127, contiene una politica ACT entrenada con LeRobot sobre un robot de tipo `so_follower` (variante de bajo coste del ecosistema SO-100/SO-101) equipado con dos camaras: `overview` y `handcamera`. El modelo aprende una tarea de recogida de objetos coloreados a partir de 30 episodios de teleoperacion (6750 fotogramas a 15 FPS).

El modelo tiene 51,7 millones de parametros y se distribuye en formato safetensors dentro de un repositorio de 0,4 GB. No es un modelo de lenguaje: consume estado articular de 6 dimensiones e imagenes RGB de 480x640, y produce un vector de accion de 6 dimensiones. Su relevancia es practica para quien quiera reproducir o adaptar un pipeline de imitacion end-to-end con LeRobot en robotica de sobremesa.

La ficha refleja un artefacto experimental de un autor individual, sin evaluacion publicada ni datos de rendimiento en robot real. Cualquier uso en produccion debe acompanarse de una validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observacion definida por la configuracion de ACT en LeRobot) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original; LeRobot no documenta cuantizaciones para este artefacto) |
| Idiomas soportados | no disponible (no procesa lenguaje natural como entrada principal; el campo `task` esta vacio) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio LeRobot) |

## Arquitectura y entrenamiento

ACT combina un backbone visual (resnet preentrenado en ImageNet, segun el paper original) que procesa las dos camaras, un encoder de estado que proyecta el vector de 6 dimensiones y un transformer encoder-decoder que genera un chunk de acciones futuras. La prediccion por chunks reduce el error de compounding y suaviza el control, a costa de una latencia de reaccion mayor ante cambios bruscos del entorno. El modelo incluye el mecanismo de CVAE del paper original para modelar la variabilidad de las demostraciones humanas.

El entrenamiento se realizo con LeRobot 0.6.2 durante 20000 pasos, batch de 8, optimizador AdamW con learning rate 1e-5 y semilla 1000. El dataset contiene 30 episodios y 6750 fotogramas a 15 FPS, capturados con el robot `so_follower` y las camaras `overview` y `handcamera`. No se documenta aumentacion de datos, numero de tokens (no aplica), ni fases de RLHF o DPO; es aprendizaje supervisado por imitacion puro sobre teleoperacion. El campo de tarea del dataset esta vacio, lo que impide condicionar el modelo por instruccion textual.

## Capacidades

- Generacion de comandos de accion de 6 dimensiones (tipicamente posicion articular o delta de efector final) a partir de estado e imagenes.
- Percepcion visual con dos camaras simultaneas a 480x640, incluida una camara en la mano del robot.
- Aprendizaje por imitacion de tareas de manipulacion tipo pick-and-place sobre objetos coloreados.
- Prediccion de chunks de acciones para control suave y estable.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni planificacion simbolica.
- No tiene capacidades multilingues ni procesamiento de lenguaje natural.
- No dispone de modo thinking, vision generativa, audio ni otras capacidades multimodales mas alla de la percepcion visual para control.

## Casos de uso

- Recogida de objetos coloreados en laboratorio: el modelo esta entrenado especificamente para esta tarea sobre el robot `so_follower`; sirve como base para experimentos de pick-and-place con objetos de color similar a los del dataset.
- Reproduccion de un pipeline de imitacion con LeRobot: util para validar la instalacion, el flujo de `lerobot-rollout` y la integracion de camaras antes de entrenar politicas propias.
- Punto de partida para fine-tuning: al ser un checkpoint ACT pequeno (51,7 M de parametros), se puede reentrenar con un dataset propio de 30-50 episodios en una GPU de consumo.
- Docencia y divulgacion en robotica: ejemplo completo y ligero de aprendizaje por imitacion visual con dos camaras y estado articular.
- Pruebas de robustez ante iluminacion y posiciones: permite medir como degrada una politica ACT entrenada con pocos episodios cuando cambian las condiciones del entorno.
- Benchmark interno de latencia y throughput: sirve para medir el coste de inferencia de ACT en el hardware disponible antes de escalar a tareas mas complejas.
- Base para comparativas entre variantes de ACT (con y sin camara en la mano, distintos numeros de episodios) en un mismo robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion en robot real para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para 51,7 M de parametros; en la practica, el cuello de botella es el procesamiento de dos flujos de imagen a 480x640, no los pesos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. Una GPU integrada moderna puede ser suficiente para inferencia a baja frecuencia.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU dedicada de los ultimos ocho anos, e incluso en CPU para inferencia a baja frecuencia.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path`), con soporte de PyTorch y CUDA; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. El control se ejecuta a la frecuencia del bucle de rollout, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT (este repositorio) | 51,7 M | Imitacion, transformer con chunks | Estado 6D + 2 imagenes 480x640 | apache-2.0 | Hugging Face (LeRobot) |
| Diffusion Policy | no disponible en esta busqueda | Imitacion, difusion | Estado + imagenes | variable segun implementacion | Implementado en LeRobot |
| VQ-BeT | no disponible en esta busqueda | Imitacion, cuantizacion vectorial | Estado + imagenes | variable segun implementacion | Implementado en LeRobot |
| SmolVLA | no disponible en esta busqueda | Vision-language-action | Estado + imagenes + instruccion | variable segun checkpoint | Hugging Face (LeRobot) |

La comparacion cuantitativa de rendimiento entre estas politicas no esta disponible en la informacion proporcionada. ACT destaca por su simplicidad y bajo coste computacional; Diffusion Policy suele requerir mas pasos de inferencia, y SmolVLA anade condicionamiento por lenguaje a costa de un mayor tamano.

## Limitaciones y advertencias

- Entrenado con solo 30 episodios y 6750 fotogramas: alta probabilidad de sobreajuste al entorno, posiciones e iluminacion del dataset original.
- Sin resultados de evaluacion publicados: no hay evidencia cuantitativa de tasa de exito en robot real.
- El campo de tarea del dataset esta vacio, por lo que el modelo no esta condicionado por instruccion y solo ejecuta la tarea aprendida.
- Especifico para el robot `so_follower` y las camaras `overview` y `handcamera`; usarlo con otra configuracion requiere recalibracion y probablemente reentrenamiento.
- Sensible a cambios de color, iluminacion y posicion de los objetos, dado el caracter de la tarea ("mypick-color").
- Riesgo de alucinacion en el sentido de acciones plausibles pero incorrectas cuando la escena difiere de la distribucion de entrenamiento; no hay mecanismo de verificacion interno.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad de validacion recae en el usuario.
- No apto para entornos de seguridad critica sin capas externas de monitorizacion y parada de emergencia.
- Sin documentacion de sesgos mas alla de los derivados de la distribucion de demostraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Iwas-6127/act-model-mypick-color-20260926_235331
- Dataset de entrenamiento: https://huggingface.co/datasets/Iwas-6127/my_pick_test_color_20260926_221126
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Iwas-6127/my_pick_test_color_20260926_221126
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
