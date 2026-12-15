# Faless/smolvla-piper-apples-sim-planner

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, disenado para controlar robots manipuladores a partir de observaciones visuales y estado proprioceptivo. Esta ficha concreta corresponde al checkpoint `Faless/smolvla-piper-apples-sim-planner`, un fine-tuning de `Faless/smolvla_base_adapted` especializado en la tarea de recoger manzanas rojas y depositarlas en una cesta verde sobre un robot Piper (`piper_full`).

El modelo consume dos imagenes de camara de 256x256 pixeles y un vector de estado de 8 dimensiones, y produce una accion de 7 dimensiones (tipicamente posicion y orientacion del efector final mas apertura del gripper). Con 450 millones de parametros, esta pensado para ejecutarse en hardware de consumo, lo que lo hace relevante para laboratorios e investigadores que necesitan politicas de imitacion sin infraestructura de GPU de datacenter.

El checkpoint fue entrenado con LeRobot 0.6.2 sobre el dataset `Faless/piper-apples-sim-planner` (619 episodios, 1.050.896 frames a 30 FPS) durante 55.000 pasos con batch size 96. Se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) compacta, segun el paper SmolVLA (arXiv:2506.01844) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de politica robotica, no de texto generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

SmolVLA es un modelo de vision-lenguaje-accion que combina un backbone de vision-lenguaje con un modulo de accion que genera comandos motores continuos. El modelo consume observaciones multimodales (dos camaras de 256x256 y un vector de estado de 8 dimensiones) y produce acciones de 7 dimensiones a 30 FPS. La arquitectura exacta, el numero de capas, la dimension del hidden state y la composicion del dataset de preentrenamiento del modelo base no estan detallados en la informacion disponible; se remite al paper arXiv:2506.01844 para los detalles del metodo.

El fine-tuning se realizo con LeRobot 0.6.2 sobre el dataset `Faless/piper-apples-sim-planner`, que contiene 619 episodios y 1.050.896 frames a 30 FPS de la tarea "Pick the red apples one by one and place them into the green basket". La configuracion de entrenamiento fue: 55.000 pasos, batch size 96, optimizador AdamW, learning rate 1e-4 y semilla 1000. El modelo parte de `Faless/smolvla_base_adapted`, un checkpoint intermedio del autor.

## Capacidades

- Control robotico por imitacion: genera acciones continuas de 7 dimensiones a partir de dos vistas de camara y estado proprioceptivo.
- Percepcion visual multimodal: procesa dos camaras simultaneas (`ego` y `front`) a resolucion 256x256.
- Ejecucion de tareas de manipulacion: entrenado especificamente para recoger objetos y colocarlos en un contenedor.
- Integracion con LeRobot: compatible con `lerobot-rollout` y `lerobot-train` para despliegue y reentrenamiento.
- Condicionamiento por tarea: acepta un prompt textual de tarea (`--task`), aunque el alcance multilingue no esta documentado.
- No dispone de capacidades de generacion de texto, codigo, matematicas ni tool calling; es una politica robotica, no un LLM.

## Casos de uso

- Manipulacion pick-and-place en simulacion: el modelo ejecuta la tarea de recoger manzanas rojas y colocarlas en una cesta verde sobre el robot Piper, siendo adecuado para validar pipelines de imitacion antes de pasar a hardware real.
- Investigacion en aprendizaje por imitacion: sirve como punto de partida para experimentar con fine-tuning de VLA compactos usando el dataset proporcionado y LeRobot.
- Prototipado de politicas en hardware de consumo: al tener 450M de parametros, puede desplegarse en estaciones con GPU consumer para pruebas de laboratorio.
- Benchmarking de metodos VLA: util como baseline reproducible (semilla 1000, hiperparametros documentados) para comparar tecnicas de entrenamiento.
- Educacion y formacion en robotica: la documentacion de LeRobot y el flujo `lerobot-rollout`/`lerobot-train` facilitan su uso en cursos y talleres.
- Generacion de datos sinteticos de manipulacion: la politica puede generar trayectorias en simulacion que alimenten datasets adicionales o sirvan para evaluar robustez.
- Validacion de configuraciones de camaras y calibracion: permite comprobar el pipeline de percepcion (`ego`, `front`) antes de entrenar politicas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450M de parametros en safetensors (repo de 2,7 GB), la inferencia en fp32 requeriria del orden de 1,8 GB solo de pesos, mas overhead de vision y buffers.
- GPU recomendadas: el paper de SmolVLA indica que puede desplegarse en hardware de consumo; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU consumer: si, segun la descripcion del metodo ("can be deployed on consumer-grade hardware"); no se detallan modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput estimados: no disponible; el modelo opera a 30 FPS en el dataset de entrenamiento, pero no se reportan metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Faless/smolvla-piper-apples-sim-planner | 450M | no aplica | sin evaluacion publicada | Apache 2.0 | Hugging Face |
| Faless/smolvla_base_adapted | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| SmolVLA (modelo base del paper) | no disponible | no aplica | competitivo segun el paper (arXiv:2506.01844) | no disponible | Hugging Face / paper |

No se dispone de datos detallados de alternativas comparables en la informacion proporcionada; la comparativa se limita a los checkpoints de la misma familia SmolVLA.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la politica puede producir acciones incorrectas fuera de la distribucion de entrenamiento (posiciones, iluminacion o distractores no vistos).
- Limitaciones de contexto o idioma: el modelo no es un modelo de lenguaje; el condicionamiento por tarea es textual pero no se documenta soporte multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card incluye un campo "License: [More Information Needed]" en la seccion de detalles, lo que conviene verificar con el autor.
- Caveats para produccion: no hay evaluacion en robot real publicada; el entrenamiento se realizo sobre datos de simulacion (`sim-planner`), por lo que la transferencia a hardware real no esta validada. La tarea esta restringida a un unico objetivo ("Pick the red apples one by one and place them into the green basket") y a un robot concreto (`piper_full`). Las camaras deben coincidir con las claves de observacion del entrenamiento (`ego`, `front`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Faless/smolvla-piper-apples-sim-planner
- Modelo base: https://huggingface.co/Faless/smolvla_base_adapted
- Dataset de entrenamiento: https://huggingface.co/datasets/Faless/piper-apples-sim-planner
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Faless/piper-apples-sim-planner
- Paper SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
