# chrisw-shadow/cube_grasp_3

## Resumen

`chrisw-shadow/cube_grasp_3` es una política de imitación visuomotora entrenada con LeRobot sobre el método Diffusion Policy (arXiv:2303.04137). No es un modelo de lenguaje, sino un controlador robótico que, a partir de observaciones multimodales (estado articular y tres cámaras), genera trayectorias de acción de 21 dimensiones para un robot UR10e con mano DeXee. La tarea concreta aprendida es "grasp the cube and lift it" (agarrar el cubo y levantarlo), a partir de un dataset propio de 256 episodios y 102.400 fotogramas a 50 FPS.

El modelo se distribuye como checkpoint de LeRobot (librería `lerobot`, pipeline `robotics`) con pesos en safetensors y 294.663.677 parámetros totales, lo que corresponde a la red de difusión que predice secuencias de acción. Por su naturaleza de política de difusión, destaca en manipulación con contacto rico, donde los métodos de regresión directa suelen producir trayectorias temblorosas o multimodales mal resueltas.

Su relevancia es acotada: es un artefacto de entrenamiento reproducible (30.000 pasos, batch 64, Adam, lr 1e-4, semilla 1000) de un caso de uso muy específico (pinza DeXee sobre UR10e con tres cámaras), sin licencia declarada, sin evaluación publicada y sin métricas de éxito. Sirve como referencia práctica de cómo se estructura y despliega una política Diffusion Policy en LeRobot, no como un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (red de difusión para generación de trayectorias de acción, según arXiv:2303.04137) |
| Parametros totales | 294.663.677 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación definida por el dataset) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot) |

## Arquitectura y entrenamiento

El modelo implementa Diffusion Policy: el control visuomotor se formula como un proceso generativo de difusión que produce trayectorias de acción multi-paso suaves, en lugar de predecir una única acción por paso mediante regresión. La entrada combina un vector de estado de 39 dimensiones (`observation.state`) con tres imágenes RGB de 480×640 procedentes de las cámaras `fixed`, `wrist_1` y `wrist_2`; la salida es un vector de acción de 21 dimensiones (`action`). La red tiene 294.663.677 parámetros, cifra coherente con un backbone de visión (tipo ResNet) más el módulo de difusión sobre acciones.

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset `chrisw-shadow/ur10e_dexee_cube_grasp_rel`: 256 episodios, 102.400 fotogramas a 50 FPS, tarea única "grasp the cube and lift it". Hiperparámetros: 30.000 pasos, batch 64, optimizador Adam, learning rate 0,0001 y semilla 1000. No se documenta aumento de datos, dominio de aleatorización, número de pasos de difusión, ni si hubo post-entrenamiento o ajuste fino adicional.

## Capacidades

- Generación de trayectorias de acción multi-paso para control visuomotor (21 dimensiones por paso).
- Fusión de estado propioceptivo (39 dimensiones) con tres vistas de cámara simultáneas.
- Manipulación con contacto rico: agarre y elevación de un cubo con pinza DeXee sobre brazo UR10e.
- Ejecución en bucle cerrado mediante `lerobot-rollout` con estrategia `base`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso simbólico ni capacidades multilingües.
- No dispone de modo thinking, visión generalista, audio ni generación de texto.

## Casos de uso

- **Automatización de pick-and-place en laboratorio**: la política ejecuta el agarre y elevación de un cubo sobre un UR10e con DeXee; es adecuada porque fue entrenada exactamente sobre esa tarea y ese robot, con 256 episodios a 50 FPS.
- **Prototipado de pipelines de imitación con LeRobot**: sirve como checkpoint de referencia para validar el flujo `lerobot-train` / `lerobot-rollout` antes de entrenar políticas propias; su configuración está completamente documentada (pasos, batch, lr, semilla).
- **Investigación en Diffusion Policy para manipulación con contacto**: útil como punto de partida para comparar difusión frente a regresión directa en tareas de agarre; el método base está publicado en arXiv:2303.04137.
- **Banco de pruebas de hardware robótico**: permite verificar calibración de cámaras (`fixed`, `wrist_1`, `wrist_2`) y del puerto del UR10e antes de invertir en datasets propios, ya que la política espera exactamente esas claves de observación.
- **Generación de datos sintéticos de evaluación**: ejecutando la política en bucle con `--duration` se pueden recolectar rollouts para analizar modos de fallo del agarre sin necesidad de un operador humano.
- **Educación y formación en robótica de imitación**: el repositorio incluye comandos completos de despliegue y entrenamiento, lo que facilita reproducir el flujo en un curso o taller.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real (ni tasa de éxito, ni número de ensayos por tarea).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 1,2 GB y los pesos suman 294,7 M de parámetros, por lo que en fp32 rondarían ~1,2 GB y en fp16 ~0,6 GB, pero no hay dato oficial.
- GPU recomendadas: no disponible; la model card solo menciona `--policy.device=cuda` como opción de entrenamiento.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño de pesos sería plausible en tarjetas con varios GB de VRAM, pero no hay validación publicada.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponible. La captura de datos se hizo a 50 FPS y el ejemplo de rollout usa cámaras a 30 FPS, pero no se reporta latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `chrisw-shadow/cube_grasp_3` | Diffusion Policy (LeRobot) | 294.663.677 | no aplica | sin evaluación publicada | no disponible | Hugging Face, 0 descargas, 0 likes |
| Diffusion Policy original (Chi et al., 2023) | Método de referencia | no disponible | no aplica | reportado en el paper arXiv:2303.04137 | según paper | código y paper públicos |
| Otras políticas LeRobot (ACT, TDMPC, etc.) | Políticas de imitación | variable | no aplica | variable según dataset | variable | Hub de LeRobot |

No se dispone de comparativas cuantitativas entre `cube_grasp_3` y alternativas, porque el modelo no publica métricas de éxito ni existe un benchmark común en la información disponible.

## Limitaciones y advertencias

- Sin licencia declarada: no se puede asumir uso comercial; la model card marca la licencia como "More Information Needed".
- Sin evaluación: no hay tasa de éxito, ni número de ensayos, ni análisis de robustez ante cambios de posición, iluminación o distractores.
- Tarea única y muy específica: "grasp the cube and lift it" sobre UR10e con DeXee; no generaliza a otros objetos, robots ni configuraciones de cámara.
- Dependencia estricta de las claves de observación: `observation.state` (39), `observation.images.fixed`, `observation.images.wrist_1` y `observation.images.wrist_2` con forma (3, 480, 640); cualquier desviación rompe la inferencia.
- Riesgo de sobreajuste al dataset de 256 episodios y a un único entorno; no hay evidencia de domain randomization.
- Sin datos de cuantización ni de despliegue en hardware de consumo; el rendimiento en tiempo real no está verificado.
- Riesgo de alucinación en el sentido de trayectorias fuera de distribución: al ser un modelo generativo de difusión, puede producir acciones plausibles pero incorrectas ante observaciones no vistas.
- No apta para tareas de lenguaje, visión general, agentes o razonamiento simbólico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chrisw-shadow/cube_grasp_3
- Dataset de entrenamiento: https://huggingface.co/datasets/chrisw-shadow/ur10e_dexee_cube_grasp_rel
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=chrisw-shadow/ur10e_dexee_cube_grasp_rel
- Paper Diffusion Policy: https://huggingface.co/papers/2303.04137 (arXiv:2303.04137)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
