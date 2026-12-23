# eddykang06/qwen3.5-9b-pear-libero-opd

## Resumen

Qwen3.5-9B-PEAR-LIBERO-OPD es un modelo multimodal de tipo image-text-to-text derivado de la familia Qwen3.5 y ajustado específicamente para robótica, en concreto para el entorno de manipulación LIBERO. Lo publica el usuario eddykang06 como parte del proyecto *On-Policy Distillation for Robot-Use Agents*, desarrollado en el marco de un curso de la Universidad de Harvard. El modelo parte del checkpoint SFT `eddykang06/qwen3.5-9b-pear-libero-sft` y se somete a una fase adicional de destilación on-policy (OPD) supervisada por un profesor congelado de 27B, el agente robótico PEAR (`mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only`).

Con 9.409.813.744 parámetros (aproximadamente 9,4B), el modelo combina un codificador de visión y un modelo de lenguaje, y su objetivo es actuar como agente robótico: observar el estado del entorno, razonar sobre la tarea y emitir acciones dentro del bucle del agente de PEAR. Es relevante porque demuestra que un estudiante de 9B puede acercarse al rendimiento de un profesor de 27B en tareas de manipulación robótica mediante destilación por token de la política del profesor, sin recompensa explícita de tarea.

La ficha técnica se centra en el uso del modelo como agente de robótica en LIBERO. Los pesos están en `model.safetensors` (19,7 GB: LM en bf16, codificador de visión en fp32), con licencia Apache 2.0 y pipeline `image-text-to-text`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de la familia Qwen3.5; no se detalla la configuración interna en la información disponible |
| Parámetros totales | 9.409.813.744 (≈9,4B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible como cifra de ventana; en evaluación se usa un prompt de 4.096 tokens y un presupuesto de respuesta de 256k tokens; en entrenamiento se usa un presupuesto de respuesta de 160.000 tokens |
| Tipos de cuantización | No disponible (los pesos publicados están en bf16 para el LM y fp32 para el codificador de visión) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (safetensors), 19,7 GB |
| Pipeline | image-text-to-text |
| Modelo base | `eddykang06/qwen3.5-9b-pear-libero-sft` |
| Librería | transformers |
| Tamaño del repositorio | 406,8 GB (incluye revisiones y ramas intermedias) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Qwen3.5 con un codificador de visión y un modelo de lenguaje de 9,4B parámetros. Se inicializa desde el checkpoint SFT `eddykang06/qwen3.5-9b-pear-libero-sft` (mismos pesos que la revisión `82a14d6a`). No se detalla en la información disponible la composición exacta del dataset de preentrenamiento original ni si hubo RLHF/DPO en la fase base; la información se centra en la fase de destilación.

La fase de entrenamiento destacada es la destilación on-policy (OPD) desde el profesor congelado de 27B PEAR. El objetivo es la KL inversa por token: la ventaja de cada token generado es `log π_teacher − log π_student` (estimador k1), sin recompensa de tarea. Se realiza un paso de policy gradient por actualización (PPO con clip 0,2 y pérdida token-mean). Cada actualización muestrea 32 episodios de los estados iniciales 0–39 de las 40 tareas de LIBERO, a temperatura 1,0, con esfuerzo de razonamiento `xhigh` y un presupuesto de respuesta de 160.000 tokens. El optimizador es AdamW con lr constante de 1e-6, weight decay 0,01 y 100 actualizaciones. La rama `main` corresponde al checkpoint tras 100 actualizaciones (idéntico a `step-100`); las ramas `step-40` a `step-90` contienen checkpoints intermedios cada 10 actualizaciones, aunque el paper solo evalúa `step-100`. El prompt format utiliza la plantilla de chat del profesor (incluida), que fija el esfuerzo de razonamiento en el system prompt; se recomienda `reasoning_effort=xhigh`.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text): el modelo procesa observaciones visuales del entorno junto con texto.
- Razonamiento multi-paso orientado a agentes robóticos: planificación de acciones en el bucle del agente de PEAR.
- Soporte de modo de razonamiento con esfuerzo configurable (`reasoning_effort=xhigh`); la model card menciona etiquetas think para el razonamiento interno.
- Control del presupuesto de razonamiento mediante `THINK_CAP` (por ejemplo, 16.384 tokens por ronda), que cierra el razonamiento de cada ronda tras ese límite.
- Capacidad de ejecución de tareas de manipulación en el simulador LIBERO (40 tareas en cuatro suites: Spatial, Object, Goal y LIBERO-10).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión: sí, pipeline image-text-to-text con codificador de visión en fp32.
- Capacidades de audio: no disponible.

## Casos de uso

- Evaluación de agentes robóticos en LIBERO: el modelo actúa en el simulador a través del bucle de agente de PEAR y se evalúa con el protocolo de PEAR (una rollout por episodio, temperatura 1,0, top-p 0,95, esfuerzo `xhigh`, prompt de 4.096 tokens y presupuesto de respuesta de 256k tokens). Es adecuado porque está entrenado y evaluado específicamente en ese entorno.
- Destilación de profesores grandes a estudiantes pequeños: sirve como estudiante de 9B destilado de un profesor de 27B, útil para estudiar la transferencia de política en agentes robóticos con KL inversa por token y sin recompensa de tarea.
- Investigación en razonamiento con presupuesto acotado: el modo `THINK_CAP=16384` permite medir el compromiso entre precisión y tiempo de episodio (la variante con tope de pensamiento reporta 9,9 min de media frente a 12,6 min sin tope).
- Benchmarking de manipulación con perturbaciones: el modelo se evalúa también en LIBERO-Pro (480 episodios sobre cuatro perturbaciones), por lo que es útil para medir robustez ante cambios del entorno.
- Generación de trayectorias de acción en entornos simulados: integrado en el bucle de PEAR, el modelo emite acciones a partir de observaciones visuales y texto de la tarea.
- Reproducción de experimentos de destilación on-policy: con el repositorio de código y las ramas `step-40` a `step-90`, permite reproducir la curva de aprendizaje de la destilación cada 10 actualizaciones.
- Análisis de eficiencia computacional en robótica: los registros por episodio de los datasets de precisión y velocidad permiten estudiar latencia y tasa de éxito por tarea.

## Benchmarks y rendimiento

Resultados publicados en la model card (tasa de éxito en % por suite de LIBERO, LIBERO-Pro global y tiempo medio por episodio):

| Modelo | Spatial | Object | Goal | LIBERO-10 | LIBERO | LIBERO-Pro | Tiempo (min) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Profesor 27B, esfuerzo xhigh | 86 | 96 | 59 | 51 | 73,00 | 61,67 | 10,6 |
| 9B SFT | 72 | 76 | 41 | 25 | 53,50 | 44,79 | 10,9 |
| 9B SFT comprimido | 70 | 82 | 44 | 33 | 57,25 | – | 12,2 |
| 9B SFT + OPD (este modelo) | 79 | 87 | 46 | 23 | 58,75 | 48,54 | 12,6 |
| 9B SFT + OPD, tope de pensamiento (este modelo) | 81 | 89 | 50 | 26 | 61,50 | – | 9,9 |

Protocolo: LIBERO con 400 episodios (cada quinto estado inicial de las 40 tareas, `libero_every5.json`); LIBERO-Pro con 480 episodios sobre cuatro perturbaciones (`libero_pro_every20.json`); tiempo medio sobre 80 episodios de LIBERO en una máquina H200 (`libero_speed80.json`). La evaluación sigue el protocolo de PEAR: una rollout por episodio, temperatura 1,0, top-p 0,95, esfuerzo `xhigh`, prompt de 4.096 tokens y presupuesto de respuesta de 256k tokens; el éxito lo determina el simulador. Los registros por episodio están en los datasets `eddykang06/robot-distillation-accuracy` y `eddykang06/robot-distillation-speed`.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos publicados ocupan 19,7 GB (LM en bf16 y codificador de visión en fp32); se necesita al menos ese espacio más el overhead de activaciones y KV cache, por lo que una GPU de 24 GB puede resultar justa y se recomienda 32 GB o más para bf16 con contexto largo.
- GPU recomendadas: la model card reporta tiempos medidos en una máquina H200; para bf16 con presupuestos de respuesta de 256k tokens se recomienda H100/H200 o A100 de 80 GB.
- ¿Cabe en GPU de consumo? No hay datos publicados de cuantización ni de ejecución en GPU de consumo; con 19,7 GB de pesos en bf16 no cabe en GPUs de 16 GB y es ajustado en 24 GB. No se proporcionan opciones GGUF ni cuantizadas en la información disponible.
- Opciones de despliegue: transformers (librería declarada) y el bucle de agente de PEAR (`github.com/mit-han-lab/pear`) con el repositorio de código `github.com/ericjkge/robot-distillation`. No se mencionan vLLM, TGI, llama.cpp ni Ollama en la información disponible.
- Latencia y throughput: tiempo medio por episodio de 12,6 min sin tope de pensamiento y 9,9 min con `THINK_CAP=16384`, medido sobre 80 episodios de LIBERO en una H200. No se reporta throughput en tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LIBERO (%) | LIBERO-Pro (%) | Licencia | Disponibilidad |
| --- | ---: | --- | ---: | ---: | --- | --- |
| Profesor PEAR 27B (`mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only`) | 27B | No disponible | 73,00 | 61,67 | No disponible | Hugging Face |
| 9B SFT (`eddykang06/qwen3.5-9b-pear-libero-sft`) | ≈9,4B | No disponible | 53,50 | 44,79 | Apache 2.0 (según el modelo derivado) | Hugging Face |
| 9B SFT + OPD (este modelo) | ≈9,4B | No disponible | 58,75 (61,50 con tope de pensamiento) | 48,54 | Apache 2.0 | Hugging Face |
| 9B SFT comprimido | ≈9,4B | No disponible | 57,25 | – | No disponible | Hugging Face |

La comparativa se limita a los modelos del mismo proyecto; no se dispone de datos de otros agentes robóticos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en el entorno LIBERO y en el bucle de agente de PEAR; su uso fuera de ese dominio no está validado en la información disponible.
- Los resultados de LIBERO-10 del modelo con OPD (23%) son inferiores a los del 9B SFT (25%) y a los del 9B SFT comprimido (33%), por lo que la mejora de la destilación no es uniforme entre suites.
- El tiempo medio por episodio aumenta con OPD (12,6 min frente a 10,9 min del SFT) sin tope de pensamiento; el tope de 16.384 tokens reduce el tiempo a 9,9 min y mejora la tasa de éxito, pero es una configuración específica de evaluación.
- 320 de los 400 episodios de evaluación de LIBERO usan estados iniciales del mismo grupo (0–39) que el entrenamiento, tal como hace el propio PEAR; esto puede sobreestimar el rendimiento respecto a estados no vistos.
- El razonamiento requiere esfuerzo `xhigh` y presupuestos de respuesta muy grandes (160.000 tokens en entrenamiento, 256k en evaluación), lo que implica coste computacional elevado.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el profesor tienen sus propias condiciones que deben verificarse antes de producción.
- El repositorio ocupa 406,8 GB por las ramas intermedias; la descarga de la rama `main` es de 19,7 GB.
- No se proporcionan pesos cuantizados ni recetas de despliegue en GPU de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eddykang06/qwen3.5-9b-pear-libero-opd
- Modelo base SFT: https://huggingface.co/eddykang06/qwen3.5-9b-pear-libero-sft
- Profesor PEAR 27B: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
- Paper: https://eddykang.com/images/robot-distillation.pdf
- Página del proyecto: https://eddykang.com/robot-distillation/
- Código: https://github.com/ericjkge/robot-distillation
- Colección de modelos y datos: https://huggingface.co/collections/eddykang06/robot-distillation-6b072adc11798b1c0c17c36c
- Dataset de precisión: https://huggingface.co/datasets/eddykang06/robot-distillation-accuracy
- Dataset de velocidad: https://huggingface.co/datasets/eddykang06/robot-distillation-speed
- Configuración de episodios LIBERO: https://github.com/ericjkge/robot-distillation/blob/main/configs/episodes/libero_every5.json
- Configuración de episodios LIBERO-Pro: https://github.com/ericjkge/robot-distillation/blob/main/configs/episodes/libero_pro_every20.json
- Configuración de velocidad: https://github.com/ericjkge/robot-distillation/blob/main/configs/episodes/libero_speed80.json
- Bucle de agente PEAR: https://github.com/mit-han-lab/pear
