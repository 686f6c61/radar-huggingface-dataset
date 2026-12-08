# learner1119/gr00t-n1.7-posco-tray-mujoco-20k

## Resumen

gr00t-n1.7-posco-tray-mujoco-20k es un ajuste fino (fine-tuning) del modelo fundacional de robotica GR00T N1.7-3B de NVIDIA, publicado por el usuario learner1119 en Hugging Face. El modelo esta especializado en una tarea concreta de manipulacion bimanual: colocar un saggar cuadrado en la bandeja derecha con la mano derecha y un cilindro gris en la bandeja izquierda con la mano izquierda, dentro del escenario industrial POSCO (FFW SH5). Se trata, por tanto, de un modelo de politica visuomotora (vision-language-action, VLA) para control de robots, no de un modelo de lenguaje general.

El entrenamiento se realizo sobre el dataset `learner1119/posco_square_cylinder_tray_mp_mujoco`, compuesto por 100 episodios de imagenes MuJoCo a 10 fps generadas mediante planificacion de movimiento (motion planning). El ajuste se llevo a cabo durante 20.000 pasos sobre una unica GPU NVIDIA B200, con el codificador visual y el VLM congelados, y produce checkpoints cada 5.000 pasos.

Es relevante como ejemplo de adaptacion de un modelo fundacional VLA de gran tamano a una tarea industrial especifica mediante un dataset sintetico pequeno y planificacion de movimiento, un flujo de trabajo cada vez mas comun para prototipado rapido en robotica. El repositorio ocupa 12,6 GB e incluye unicamente los pesos del modelo, sin estado del optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en GR00T N1.7-3B; backbone VLM Cosmos-Reason2-2B |
| Parametros totales | aproximadamente 3B (heredados de GR00T N1.7-3B; no se especifica el recuento exacto del ajuste) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de accion de 30 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Entradas | 3 camaras: cam_head, cam_wrist_left, cam_wrist_right |
| Estado/accion | 54 articulaciones (ambos brazos y ambas manos), valores absolutos |
| Tag de embodiment | NEW_EMBODIMENT |

## Arquitectura y entrenamiento

El modelo parte de GR00T N1.7-3B, un modelo fundacional de robotica de tipo vision-language-action que combina un backbone de vision-lenguaje (en este caso Cosmos-Reason2-2B, segun indican los ficheros `config.json` y `processor_config.json`) con un cabezal de accion que genera comandos motores a partir de observaciones visuales y del estado del robot. En este ajuste, tanto el VLM como el codificador visual permanecen congelados; solo se entrenan las partes correspondientes a la politica de accion.

El entrenamiento se realizo durante 20.000 pasos con semilla 42, tasa de aprendizaje 1e-4, warmup de 0.05, weight decay 1e-5 y batch global de 32, sobre una unica GPU NVIDIA B200 (compartida entre tres ejecuciones). Se empleo el codigo de la rama `n1.7-doyoung-h100` del repositorio KimDoYoung1997/Isaac-GR00T, con los mismos hiperparametros que ejecuciones previas en H100. Los datos de entrenamiento son 100 episodios de imagenes MuJoCo a 10 fps, generados mediante planificacion de movimiento pura (sin teleoperacion humana), con un horizonte de accion de 30. El ajuste usa etiquetas de embodiment NEW_EMBODIMENT y guarda checkpoints cada 5.000 pasos, solo con los pesos del modelo.

## Capacidades

- Control visuomotor bimanual: genera acciones de 54 articulaciones (ambos brazos y ambas manos) a partir de tres vistas de camara.
- Ejecucion de la tarea especifica de colocacion de saggar cuadrado y cilindro gris en bandejas izquierda y derecha.
- Planificacion de movimiento a corto plazo con horizonte de accion de 30 pasos.
- Procesamiento multimodal: integra imagenes de camara de cabeza y de munecas con el estado de las articulaciones.
- Adaptacion a un embodiment nuevo mediante el tag NEW_EMBODIMENT.
- No se documentan capacidades de tool calling, agentes de texto, razonamiento general ni multilingueismo; el modelo esta orientado exclusivamente a la politica robotica.

## Casos de uso

- Prototipado de tareas de pick-and-place industrial: el modelo sirve como politica inicial para colocar piezas en bandejas en un entorno simulado MuJoCo antes de trasladar el flujo a un robot real.
- Validacion de pipelines de ajuste fino VLA: permite comprobar el flujo completo (dataset sintetico, configuracion de modalidad, entrenamiento y checkpoints) con un coste de datos bajo (100 episodios).
- Manipulacion bimanual simulada: util para experimentar con coordinacion de dos brazos y dos manos en tareas de ensamblaje o clasificacion de piezas.
- Generacion de datos de referencia para evaluacion: los checkpoints cada 5.000 pasos permiten comparar el efecto del numero de pasos de entrenamiento sobre el exito de la tarea.
- Investigacion en aprendizaje por imitacion desde planificacion de movimiento: el modelo ejemplifica el entrenamiento con datos generados por MP en lugar de teleoperacion.
- Base para ajustes posteriores en escenarios POSCO o similares: al estar los pesos publicados en safetensors, se puede reutilizar como punto de partida para nuevas tareas de bandeja.
- Pruebas de integracion con Isaac-GR00T: sirve para validar la configuracion de modalidad (`modality.json`, `gr00t_ffw_sh5_posco_h30_config.py`) en despliegues propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 12,6 GB en safetensors, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos en precision original.
- GPU de entrenamiento utilizada: una NVIDIA B200 (compartida entre tres ejecuciones).
- GPU recomendadas: no disponible; por el tamano del modelo (aproximadamente 3B parametros) es previsible que quepa en GPUs de gama alta con suficiente VRAM, pero no se confirma en la informacion.
- Cabe en GPU de consumo: no confirmado; no se documentan pruebas en RTX 4090 u otras GPUs de consumo.
- Opciones de despliegue: el codigo de referencia es KimDoYoung1997/Isaac-GR00T (rama n1.7-doyoung-h100); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de politica robotica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-tray-mujoco-20k | aprox. 3B | no disponible | Politica VLA para tarea POSCO de bandejas | no disponible | Hugging Face |
| nvidia/GR00T-N1.7-3B (modelo base) | aprox. 3B | no disponible | Modelo fundacional VLA general | no disponible en la informacion | Hugging Face (NVIDIA) |
| Otros ajustes de GR00T N1.7 | no disponible | no disponible | Politicas especificas de tarea | no disponible | no disponible |

La comparacion se limita al modelo base, ya que no se dispone de datos de benchmarks ni de otros ajustes comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: el modelo solo se ha entrenado para la tarea concreta de colocar el saggar cuadrado y el cilindro gris en las bandejas; no generaliza a otras tareas sin nuevo ajuste.
- Datos sinteticos: el entrenamiento usa 100 episodios de imagenes MuJoCo generados por planificacion de movimiento, lo que puede provocar una brecha de dominio (sim-to-real) al desplegarse en un robot fisico.
- Dependencia de rutas de servidor: `config.json` y `processor_config.json` referencian el backbone mediante una ruta de servidor; es necesario cambiarla a `nvidia/Cosmos-Reason2-2B` o a una copia local para poder cargar el modelo.
- Licencia no especificada: no se indica licencia, por lo que el uso comercial no esta garantizado y debe consultarse con el autor.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de robustez; al ser un modelo de accion, el riesgo se traduce en acciones incorrectas o inseguras mas que en texto erroneo.
- Idiomas: no se documenta soporte multilingue; la interfaz es fundamentalmente visuomotora.
- Checkpoints sin estado del optimizador: solo se publican los pesos, lo que impide reanudar el entrenamiento exactamente desde el punto guardado.
- Reproducibilidad limitada: el entrenamiento se realizo en una GPU compartida entre tres ejecuciones, lo que puede afectar a la reproducibilidad exacta de los resultados.

## Enlaces

- Repositorio del modelo: https://huggingface.co/learner1119/gr00t-n1.7-posco-tray-mujoco-20k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/posco_square_cylinder_tray_mp_mujoco
- Codigo de entrenamiento (fork): https://github.com/KimDoYoung1997/Isaac-GR00T
- Backbone VLM: https://huggingface.co/nvidia/Cosmos-Reason2-2B
