# muacha/pi05_franka_relative_10hz

## Resumen

pi05_franka_relative_10hz es un ajuste fino completo (todos los parametros) del modelo base pi0.5 de Physical Intelligence, especializado en control roboticos de un brazo Franka FR3 mediante acciones de pose relativa del efector final. Lo publica el usuario muacha en Hugging Face y se entrena con el trainer PyTorch de openpi, la libreria oficial del ecosistema pi0. El modelo resuelve el problema de traducir observaciones visuales y de estado del robot en comandos de accion de bajo nivel, actuando como politica visomotora (vision-language-action) para manipulacion de proposito general.

Tecnicamente es un modelo de 3.616.757.520 parametros (unos 3,6 mil millones) en formato safetensors, con un repositorio de 97,2 GB que incluye multiples checkpoints intermedios. Se inicializa desde lerobot/pi05_base y se ajusta sobre el dataset yuan1119/many_tasks_rgbdp_10fps_d435if_mu_comp, compuesto por 515 episodios, 139.823 fotogramas a 10 fps y 14 tareas. La salida son acciones de 7 dimensiones con un horizonte de 50 pasos (5 segundos a 10 Hz).

Su relevancia radica en que ejemplifica el flujo de trabajo actual de ajuste de politicas VLA sobre hardware real: configuracion de camaras, representacion de estado como tokens discretos, normalizacion por cuantiles y publicacion automatica de checkpoints con pesos EMA. Es un artefacto de investigacion mas que un modelo listo para produccion, y su model card no documenta evaluacion alguna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (pi0.5, transformer con state tokens discretos) |
| Parametros totales | 3.616.757.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors con pesos EMA) |

## Arquitectura y entrenamiento

El modelo parte de pi0.5 base (lerobot/pi05_base), una politica visomotora que combina un codificador visual con un transformer que procesa el estado del robot como tokens discretos y genera secuencias de acciones. En este ajuste, el estado de 14 dimensiones (x, y, z, vector de rotacion de 3 componentes, wrench de 6 componentes y dos valores de pinza) se tokeniza de forma discreta, mientras que la salida son 7 dimensiones por paso con horizonte de 50 pasos. Las acciones son relativas: la traslacion se expresa respecto a la pose actual en el marco mundial, la rotacion se compone en SO(3) mediante R_cur⁻¹·R_target y la pinza es absoluta (0/1). La politica devuelve objetivos absolutos [x, y, z, qx, qy, qz, qw, gripper].

El entrenamiento consistio en 15.000 pasos con batch global de 64 en 4 GPU A100 de 40 GB con DDP, bf16 y gradient checkpointing, usando AdamW con clip norm 1.0 y un scheduler coseno (1.000 pasos de warmup, pico de 2,5e-5, decaimiento a 2,5e-6). Se aplico EMA con decaimiento 0,99 y son precisamente esos pesos EMA los que se publican en model.safetensors para inferencia. La normalizacion es por cuantiles, con estadisticas en assets/yuan1119/many_tasks_rgbdp_10fps_d435if_mu_comp/norm_stats.json. Las camaras configuradas son d435if (lateral) como base_0_rgb y d405 (muneca) como left_wrist_0_rgb, con right_wrist_0_rgb enmascarada.

## Capacidades

- Generacion de acciones de control de efector final para un brazo Franka FR3 en tareas de manipulacion.
- Procesamiento multimodal de dos flujos de imagen (camara lateral y de muneca) mas estado proprioceptivo de 14 dimensiones.
- Prediccion de trayectorias con horizonte de 50 pasos a 10 Hz (5 segundos de accion).
- Representacion de acciones relativas en traslacion y rotacion SO(3), con pinza absoluta.
- Ejecucion de 14 tareas distintas aprendidas del dataset de ajuste.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de audio.
- No se documenta capacidad multilingue ni de generacion de texto general.

## Casos de uso

- Manipulacion robotica de proposito general en laboratorio: el modelo actua como politica visomotora para un Franka FR3, recibiendo imagenes de dos camaras y estado del robot para emitir comandos de pose relativa a 10 Hz.
- Investigacion en aprendizaje por imitacion: sirve como punto de partida para experimentos de ajuste fino sobre nuevos datasets, ya que el repositorio incluye checkpoints intermedios etiquetados step-3000 a step-15000 que permiten estudiar la evolucion del entrenamiento.
- Replicacion de configuraciones openpi: la configuracion pi05_franka_relative_10hz documentada permite reproducir el pipeline de entrenamiento con el trainer PyTorch de openpi en entornos con 4 GPU A100 de 40 GB.
- Tareas de ensamblaje y pick-and-place: las 14 tareas del dataset de entrenamiento cubren manipulacion con pinza de dos dedos; el modelo puede desplegarse en escenarios similares con la misma configuracion de camaras.
- Control con horizonte temporal: el horizonte de 50 pasos a 10 Hz permite planificar movimientos de hasta 5 segundos, util para trayectorias de aproximacion y agarre que requieren coherencia temporal.
- Base para comparativas de representacion de acciones: al usar acciones relativas en lugar de absolutas, es util para estudiar el efecto de la representacion de accion en el rendimiento de politicas VLA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Evaluation: None yet".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 3,6 mil millones de parametros en bf16 se situaria en torno a 7-8 GB solo para pesos, mas memoria para activaciones y buffers visuales.
- GPU de entrenamiento documentadas: 4 x A100 de 40 GB con DDP, bf16 y gradient checkpointing.
- Compatibilidad con GPU de consumo: no confirmada; por tamano de pesos podria caber en RTX 4090 (24 GB) o RTX 3090 (24 GB), pero no hay datos publicados de inferencia en estas tarjetas.
- Opciones de despliegue: libreria openpi (pipeline robotics); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a politicas roboticas.
- Latencia y throughput: no disponibles. El control opera a 10 Hz, lo que implica un presupuesto de 100 ms por paso de accion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| pi05_franka_relative_10hz | 3,6 B | no disponible | no disponible | Hugging Face (muacha) | Ajuste fino de pi0.5 para Franka FR3 |
| lerobot/pi05_base | no disponible | no disponible | no disponible | Hugging Face (lerobot) | Modelo base del que parte este ajuste |
| pi0.5 (Physical Intelligence) | no disponible | no disponible | no disponible | no disponible en la informacion | Modelo original de la familia pi0.5 |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No hay evaluacion publicada: la model card declara "Evaluation: None yet", por lo que se desconoce la tasa de exito real en las tareas.
- Ambiguedad en el vector de rotacion del estado: cuando la pinza mira hacia abajo, el vector de rotacion se aproxima a ±π, de modo que orientaciones casi identicas pueden aparecer como rx ≈ +3,1 o −3,1. La model card indica que las acciones relativas no se ven afectadas, pero el estado si presenta esta ambiguedad.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Idiomas no aplicables: es un modelo roboticos, no un modelo de lenguaje; no procesa texto libre.
- Riesgo de sobreajuste al entorno: entrenado con una configuracion concreta de camaras (d435if lateral y d405 de muneca), un brazo Franka FR3 y 14 tareas; el rendimiento fuera de esa distribucion no esta caracterizado.
- Dependencia de la normalizacion: requiere el archivo norm_stats.json del dataset especifico; usar otras estadisticas degradaria las predicciones.
- Uso de pesos EMA: la model card advierte que model.safetensors contiene los pesos EMA (decay 0,99), no los pesos finales sin promediar.
- Repositorio de 97,2 GB con multiples checkpoints: el almacenamiento y la descarga son costosos para experimentacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muacha/pi05_franka_relative_10hz
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/yuan1119/many_tasks_rgbdp_10fps_d435if_mu_comp
- Libreria openpi (referenciada en la model card): no disponible como enlace directo en la informacion proporcionada
- Configuracion openpi_stc @ 6039332 (referenciada en la model card): no disponible como enlace directo en la informacion proporcionada
