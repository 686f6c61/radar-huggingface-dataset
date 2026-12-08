# learner1119/gr00t-n1.7-posco-tray-dart-mujoco

## Resumen

gr00t-n1.7-posco-tray-dart-mujoco es un ajuste fino del modelo fundacional de robotica GR00T N1.7 (nvidia/GR00T-N1.7-3B) realizado por el usuario learner1119. El modelo esta especializado en dos tareas de manipulacion bimanual sobre una mesa: la mano derecha coloca un saggar cuadrado en la bandeja derecha y la mano izquierda coloca un cilindro gris en la bandeja izquierda. El escenario corresponde al robot ROBOTIS FFW SH5 dentro de un entorno simulado MuJoCo.

Se trata de un modelo vision-language-action (VLA) de aproximadamente 3.000 millones de parametros que combina un backbone VLM (Cosmos-Reason2-2B) con un cabezal de accion tipo flow matching para generar trayectorias de articulaciones. El ajuste se realizo con 50.000 pasos, batch 32, learning rate 1e-4 con warmup 0.05 y scheduler coseno, congelando el VLM y el codificador de vision, y con un action chunk de 30 pasos.

Su relevancia es acotada: es un experimento de investigacion reproducible (seed 42, checkpoints cada 10.000 pasos) que demuestra el pipeline de adaptacion de GR00T N1.7 a un nuevo embodiment mediante la etiqueta NEW_EMBODIMENT y datos sinteticos generados con MuJoCo y DART. No es un modelo de proposito general ni esta pensado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en GR00T N1.7; backbone VLM Cosmos-Reason2-2B con cabezal de accion |
| Parametros totales | ~3B (modelo base GR00T-N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (instrucciones de tarea en lenguaje natural; el autor no especifica idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (un directorio por checkpoint) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GR00T N1.7: un backbone VLM (Cosmos-Reason2-2B) que procesa observaciones visuales de tres camaras (cam_head, cam_wrist_left, cam_wrist_right) junto con la instruccion de tarea en lenguaje natural, y un cabezal de accion que predice chunks de 30 pasos de posiciones articulares absolutas. El espacio de estado y accion cubre 54 dimensiones: brazo izquierdo (7), brazo derecho (7), mano izquierda (20) y mano derecha (20), tomadas de los indices 0-53 de las 57 dimensiones del dataset.

El ajuste fino se realizo sobre el dataset learner1119/posco_square_cylinder_tray_mp_dart_mujoco, compuesto por 100 episodios sinteticos generados en MuJoCo con planeamiento estilo DART sobre los layouts del dataset posco_square_cylinder_tray_mp_mujoco. Se entrenaron 50.000 pasos con batch 32, learning rate 1e-4 (warmup 0.05, coseno), seed 42 y checkpoints cada 10.000 pasos. El VLM y el codificador de vision permanecieron congelados, y se registro un nuevo embodiment mediante la etiqueta NEW_EMBODIMENT. Los checkpoints contienen solo el modelo, sin estado del optimizador.

## Capacidades

- Manipulacion bimanual de objetos sobre bandejas en el entorno simulado descrito (saggar cuadrado y cilindro gris).
- Generacion de trayectorias de accion en chunks de 30 pasos a partir de observaciones de tres camaras.
- Condicionamiento por instruccion de tarea en lenguaje natural.
- Control de dos brazos de 7 grados de libertad y dos manos de 20 grados de libertad cada una (54 dimensiones de accion).
- Ajuste a un embodiment nuevo mediante la etiqueta NEW_EMBODIMENT del framework GR00T.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo thinking.

## Casos de uso

- Investigacion en aprendizaje por imitacion: sirve como referencia reproducible para adaptar GR00T N1.7 a un robot bimanual nuevo con datos sinteticos de MuJoCo.
- Evaluacion de generalizacion sim-to-real: el modelo puede probarse en el ROBOTIS FFW SH5 real para medir la brecha entre el entrenamiento en MuJoCo y el despliegue fisico.
- Generacion de datos sinteticos: los checkpoints permiten comparar el efecto de distintos pasos de entrenamiento (10k, 20k, 30k, 40k, 50k) sobre la calidad de las trayectorias.
- Estudio de planeamiento DART: al entrenarse sobre episodios off-path generados con DART, permite analizar como el ruido de planeamiento afecta a la politica aprendida.
- Benchmark de manipulacion bimanual: las dos tareas de bandeja constituyen un test acotado y repetible para comparar variantes de GR00T N1.7.
- Base para ajustes posteriores: el pipeline (config de modalidad, modality.json, congelacion del VLM) puede reutilizarse para otras tareas del mismo robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 12,6 GB, pero contiene multiples checkpoints (cada 10.000 pasos). Un unico checkpoint de un modelo de ~3B en safetensors ocupa aproximadamente 6 GB en fp16.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion con batch completo; una RTX 4090 (24 GB) es suficiente para inferencia de un checkpoint en fp16.
- Cabe en GPU de consumo: si, en RTX 3090, 4090 o equivalentes con 24 GB para inferencia de un solo checkpoint.
- Opciones de despliegue: el autor no documenta integracion con vLLM, llama.cpp, Ollama ni TGI; el modelo se usa a traves del framework GR00T de NVIDIA. Requiere ajustar config.json y processor_config.json para apuntar a nvidia/Cosmos-Reason2-2B o a una copia local.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| gr00t-n1.7-posco-tray-dart-mujoco | ~3B | no disponible | no disponible | VLA bimanual, tareas de bandeja, datos MuJoCo/DART |
| nvidia/GR00T-N1.7-3B | ~3B | no disponible | no disponible | VLA fundacional de proposito general |
| gr00t-n1.7-posco-tray-mujoco | ~3B | no disponible | no disponible | Mismo autor, mismas tareas, datos sin planeamiento DART |

La comparativa se limita a variantes del mismo linaje, ya que el autor no publica metricas que permitan contrastar con otros VLA (OpenVLA, pi0, RDT). Los datos de contexto y licencia del modelo base no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: solo maneja las dos tareas de bandeja descritas; no es un modelo de proposito general.
- Entrenado exclusivamente en simulacion (MuJoCo); el rendimiento en el robot real no esta validado.
- Solo 100 episodios de entrenamiento, lo que limita la robustez ante variaciones de posicion, iluminacion o textura.
- El autor advierte de que config.json y processor_config.json referencian el backbone por una ruta de servidor; es necesario corregirla antes de usar el modelo.
- Los checkpoints no incluyen estado del optimizador, por lo que no permiten reanudar el entrenamiento tal cual.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor y la licencia del modelo base GR00T N1.7.
- Riesgo de alucinacion en la interpretacion de instrucciones de tarea fuera del dominio entrenado.
- Sin datos de benchmarks, sesgos conocidos ni evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-tray-dart-mujoco
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/posco_square_cylinder_tray_mp_dart_mujoco
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Backbone VLM: https://huggingface.co/nvidia/Cosmos-Reason2-2B
