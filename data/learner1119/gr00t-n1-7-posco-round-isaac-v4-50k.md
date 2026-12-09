# learner1119/gr00t-n1.7-posco-round-isaac-v4-50k

## Resumen

gr00t-n1.7-posco-round-isaac-v4-50k es un ajuste fino (fine-tuning) del modelo fundacional de robotica GR00T N1.7 de NVIDIA, en su variante de 3B parametros (nvidia/GR00T-N1.7-3B), publicado por el usuario learner1119 en Hugging Face. El modelo esta especializado en una tarea industrial concreta de manipulacion bimanual: la colocacion de dos tipos de saggar (recipientes ceramicos) en sus bandejas correspondientes, una tarea etiquetada como FFW SH5 dentro de un entorno POSCO. El checkpoint ha sido entrenado sobre un dataset propio de 150 episodios teleoperados y renderizados en Isaac Sim con fisicas PhysX.

El interes de esta publicacion es acotado pero relevante para quien trabaja en robotica de manipulacion: demuestra el flujo completo de especializacion de un modelo vision-language-action (VLA) fundacional mediante fine-tuning con pocos datos (150 episodios), usando un unico acelerador NVIDIA B200 y checkpoints intermedios cada 10.000 pasos. No se trata de un modelo de proposito general ni de un lanzamiento oficial de NVIDIA, sino de un experimento de investigacion reproducible con hiperparametros documentados.

El repositorio ocupa 12,6 GB, contiene pesos en formato safetensors y no declara licencia, idiomas ni pipeline en la ficha de Hugging Face. La model card esta redactada en ingles y describe exclusivamente el proceso de entrenamiento y la configuracion de modalidades, sin resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en GR00T N1.7 de NVIDIA; backbone VLM Cosmos-Reason2-2B con encoder de vision congelado |
| Parametros totales | 3B (variante base nvidia/GR00T-N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Entradas | 3 camaras: cam_head, cam_wrist_left, cam_wrist_right |
| Salidas | acciones de 54 articulaciones (ambos brazos y ambas manos), absolutas |
| Horizonte de accion | 30 pasos |
| Frecuencia del dataset | 10 fps |
| Episodios de entrenamiento | 150 (75 por tarea) |
| Pasos de entrenamiento | 50.000 (checkpoints cada 10.000) |

## Arquitectura y entrenamiento

El modelo parte de GR00T N1.7, un modelo fundacional de robotica de tipo VLA que combina un backbone de vision-lenguaje (en esta configuracion, Cosmos-Reason2-2B) con un cabezal de accion que genera trayectorias de control. En este fine-tuning, tanto el VLM como el encoder de vision permanecen congelados, de modo que el entrenamiento solo actualiza el modulo de accion y las capas de adaptacion. El estado y la accion cubren 54 articulaciones absolutas (ambos brazos y ambas manos) con un horizonte de accion de 30 pasos y tres camaras de entrada.

Los datos de entrenamiento proceden del dataset learner1119/posco_square_round_tray_mp_isaac, compuesto por 150 episodios (75 por tarea) generados con movimientos MP (motion primitive) ejecutados bajo fisicas PhysX y renderizados en Isaac Sim a 10 fps. Los objetos se distribuyen sobre una rejilla de 5 x 5 dentro de su area de trabajo para aportar variabilidad posicional. La tarea FFW SH5 consiste en que la mano derecha deposite el saggar cuadrado en la bandeja derecha y la mano izquierda deposite el saggar redondo (cuenco pequeno) en la bandeja izquierda. El entrenamiento se ejecuto con semilla 42, learning rate 1e-4, warmup de 0,05, weight decay 1e-5, batch global de 32 y etiqueta de embodiment NEW_EMBODIMENT, durante 50.000 pasos en una unica NVIDIA B200 usando el codigo de la rama n1.7-doyoung-h100 de KimDoYoung1997/Isaac-GR00T. Los checkpoints son solo de modelo (sin estado del optimizador).

## Capacidades

- Manipulacion bimanual: control simultaneo de ambos brazos y ambas manos sobre 54 articulaciones con acciones absolutas.
- Ejecucion de tareas de pick-and-place especializadas: colocacion de saggar cuadrado y redondo en bandejas designadas.
- Percepcion multimodal con tres camaras: vista de cabeza y vistas de muneca izquierda y derecha.
- Generalizacion posicional limitada: entrenado con objetos distribuidos en una rejilla de 5 x 5, lo que aporta cierta robustez ante variaciones de posicion dentro de esa area.
- Prediccion de acciones con horizonte de 30 pasos, adecuada para control a 10 fps.
- No se documentan capacidades de tool calling, razonamiento multi-paso, dialogo multilingue ni modos de pensamiento; el modelo es un VLA de control, no un asistente conversacional.

## Casos de uso

- Automatizacion de linea de ensamblaje ceramica: el modelo puede ejecutar la secuencia de recogida y colocacion de saggares en bandejas en un entorno industrial simulado o real, sustituyendo la programacion manual de trayectorias por una politica aprendida.
- Investigacion en manipulacion bimanual: sirve como punto de partida reproducible para estudiar el fine-tuning de VLA fundacionales con datasets pequenos (150 episodios) y comparar hiperparametros.
- Simulacion a realidad (sim-to-real): al entrenarse con renderizados de Isaac Sim y fisicas PhysX, es un candidato para transferencia a un robot fisico previa calibracion de camaras y articulaciones.
- Generacion de datos sinteticos de control: los checkpoints intermedios (cada 10.000 pasos) permiten analizar la evolucion de la politica y generar trayectorias de referencia para otros entrenamientos.
- Benchmarking de infraestructura: el registro de entrenamiento en una B200 con batch 32 y 50.000 pasos sirve para estimar costes y tiempos de fine-tuning de VLA de 3B en hardware Blackwell.
- Docencia y prototipado: al incluir el archivo de configuracion de modalidades y el modality.json, facilita reproducir el pipeline completo en laboratorios con acceso a Isaac Sim e Isaac-GR00T.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exito de tarea, tasas de acierto ni comparaciones cuantitativas con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un modelo de 3B en precision de 16 bits requiere aproximadamente 6-7 GB solo para pesos, mas el coste de las tres camaras y del encoder de vision, por lo que se recomienda al menos 16-24 GB de VRAM.
- GPU de entrenamiento documentada: una NVIDIA B200 para 50.000 pasos con batch global 32; los autores mencionan ejecuciones previas en H100 con la misma configuracion.
- GPU recomendadas para inferencia: A100, H100, B200 o RTX 4090 (24 GB) para despliegue en fp16.
- Cabe en GPU de consumo: probablemente si en RTX 4090 o superiores con 24 GB, aunque no se documenta latencia ni throughput.
- Opciones de despliegue: el codigo de referencia es Isaac-GR00T (rama n1.7-doyoung-h100 de KimDoYoung1997/Isaac-GR00T); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo de accion y no un LLM de texto.
- Nota de configuracion: config.json y processor_config.json referencian el backbone mediante una ruta de servidor; es necesario cambiarla a nvidia/Cosmos-Reason2-2B o a una copia local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-round-isaac-v4-50k | 3B | no disponible | Tarea POSCO de saggares en bandejas | no disponible | Hugging Face (0 descargas) |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | Modelo fundacional VLA general | no disponible en la informacion | Hugging Face (oficial NVIDIA) |
| Otros fine-tunes de GR00T N1.7 | 3B | no disponible | Tareas de manipulacion diversas | variable | Hugging Face (comunidad) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: el modelo solo ha sido entrenado para la tarea FFW SH5 de colocacion de saggares; no se espera que generalice a otras tareas sin nuevo fine-tuning.
- Dataset muy reducido: 150 episodios y una unica semilla (42) limitan la robustez y la diversidad de condiciones cubiertas.
- Entrenamiento exclusivamente en simulacion: las imagenes provienen de Isaac Sim con fisicas PhysX, por lo que existe una brecha sim-to-real no cuantificada.
- Licencia no declarada: la ausencia de licencia impide determinar si el uso comercial esta permitido; es imprescindible contactar con el autor antes de cualquier despliegue en produccion.
- Dependencia de rutas de servidor: config.json y processor_config.json apuntan a una ruta interna que debe corregirse manualmente para poder cargar el modelo.
- Sin evaluacion publicada: no hay metricas de exito, tasas de error ni comparaciones, lo que dificulta valorar su calidad frente a la alternativa base.
- Riesgo de sobreajuste a la distribucion de la rejilla 5 x 5 y a las condiciones de iluminacion y camaras del simulador.
- No se documentan sesgos sociales ni de idioma, pero al ser un modelo de control robotico su principal riesgo es de seguridad fisica en caso de transferencia a hardware real sin validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-round-isaac-v4-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/posco_square_round_tray_mp_isaac
- Repositorio de codigo: https://github.com/KimDoYoung1997/Isaac-GR00T (rama n1.7-doyoung-h100)
- NVIDIA Isaac Sim: https://developer.nvidia.com/isaac/sim
