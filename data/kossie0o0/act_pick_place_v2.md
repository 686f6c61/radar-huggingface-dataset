# kossie0o0/act_pick_place_v2

## Resumen

`act_pick_place_v2` es una política de robótica basada en el método Action Chunking with Transformers (ACT), publicada por el usuario kossie0o0 a través de la librería LeRobot de Hugging Face. No es un modelo de lenguaje: es un modelo de imitación (imitation learning) entrenado para controlar un brazo robótico de tipo `so_follower` (familia SO-101) y ejecutar una tarea concreta de manipulación: coger un bloque y depositarlo en una caja.

El modelo consume observaciones multimodales (una imagen de cámara frontal de 480x640 y el estado articular de 6 dimensiones) y produce directamente comandos de acción de 6 dimensiones, sin razonamiento simbólico intermedio. Con 51.668.614 parámetros, es un modelo compacto diseñado para inferencia en tiempo real a 30 FPS sobre hardware de consumo.

Su relevancia es acotada: se trata de una política de nicho, con 0 descargas y 0 likes en el momento de la consulta, entrenada sobre un dataset propio de 50 episodios y 21.485 frames. Sirve como ejemplo reproducible de un pipeline completo de LeRobot (grabación de datos, entrenamiento con ACT, despliegue con `lerobot-rollout`) más que como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones con chunking |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; el modelo opera sobre observaciones por frame, no sobre secuencias de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | no disponible (modelo robótico; no procesa lenguaje) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice trozos cortos de acciones (chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y estabiliza el control. La arquitectura combina un codificador visual (procesa la imagen frontal de 3x480x640), un codificador del estado articular (6 dimensiones) y un decodificador transformer que genera secuencias de acciones de 6 dimensiones. El modelo se entrenó con el pipeline de LeRobot versión 0.7.2.

El entrenamiento se realizó sobre el dataset `kossie0o0/so101_pick_place_box_v2`, con 50 episodios, 21.485 frames a 30 FPS y la tarea "Pick up the block and put it in the box". La configuración fue: 30.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta el uso de RLHF, DPO ni técnicas de refuerzo; es imitación supervisada pura a partir de demostraciones teleoperadas. No se especifica el número total de tokens ni la composición del dataset más allá de los episodios y frames indicados.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 dimensiones para un brazo `so_follower`.
- Percepción visual: procesa una imagen frontal de 480x640 píxeles por paso de inferencia.
- Aprendizaje por imitación: reproduce la tarea de coger un bloque y colocarlo en una caja a partir de demostraciones.
- Predicción de chunks de acción: emite secuencias cortas de acciones en lugar de pasos aislados, lo que mejora la estabilidad del control.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso simbólico.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la imagen de entrada.

## Casos de uso

- Automatización de pick-and-place en línea de montaje: el modelo ejecuta la secuencia de coger un bloque y depositarlo en una caja, adecuado para tareas repetitivas de clasificación en entornos controlados con iluminación y posiciones similares a las del entrenamiento.
- Prototipado rápido de políticas con LeRobot: sirve como referencia para validar el pipeline completo (`lerobot-train` y `lerobot-rollout`) antes de escalar a datasets mayores o tareas más complejas.
- Investigación en aprendizaje por imitación: permite reproducir el método ACT con un dataset pequeño (50 episodios) y comparar curvas de entrenamiento y éxito en hardware SO-101.
- Docencia y formación en robótica: ejemplo didáctico de extremo a extremo, desde la teleoperación y grabación de datos hasta el despliegue en un robot real.
- Benchmark interno de hardware: al ser un modelo de 51,7 M de parámetros, sirve para medir latencia y throughput de inferencia en distintas GPUs y configuraciones de cámara.
- Base para fine-tuning en tareas análogas: puede reentrenarse sobre datasets propios de manipulación con el mismo formato de observaciones (estado de 6 dimensiones e imagen frontal de 480x640).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros y pesos en safetensors, la huella en memoria es del orden de cientos de MB en FP32, por lo que cabe holgadamente en cualquier GPU de consumo actual.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 4 GB de VRAM es suficiente, incluidas RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, con margen amplio, dado el reducido número de parámetros.
- Opciones de despliegue: `lerobot-rollout` con `--strategy.type=base` y `--policy.path=kossie0o0/act_pick_place_v2`; el resto del stack es la librería LeRobot. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; el sistema opera a 30 FPS según la frecuencia del dataset, pero no se publican medidas de latencia por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_pick_place_v2 (este) | 51,7 M | no aplica | sin evaluacion publicada | no disponible | Hugging Face, 0 descargas |
| ACT original (paper 2304.13705) | no disponible | no aplica | resultados en paper, no en esta politica | no disponible | paper y repositorio de referencia |
| Otras politicas LeRobot (p. ej. Diffusion Policy, TDMPC) | variable | no aplica | no disponible | variable | Hugging Face, ecosistema LeRobot |

No se dispone de datos de benchmarks comparables publicados para esta política concreta, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre 50 episodios de una única tarea, la política probablemente está sobreajustada a las condiciones del dataset (posiciones, iluminación, fondo y objeto concretos).
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí existe riesgo de generalización pobre fuera de la distribución de entrenamiento, con fallos en la manipulación ante cambios de escena.
- Limitaciones de contexto o idioma: no procesa lenguaje; no hay soporte multilingüe ni ventana de contexto textual.
- Restricciones de licencia para uso comercial: la licencia no está especificada ("More Information Needed"), por lo que no se puede asumir uso comercial sin aclaración del autor.
- Caveats para producción: sin resultados de evaluación en robot real, sin métricas de tasa de éxito, con 0 descargas y 0 likes; no es un modelo validado para producción. Requiere hardware SO-101, calibración y cámaras con los nombres de observación exactos (`observation.images.front`). El despliegue depende de LeRobot 0.7.2 o compatible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kossie0o0/act_pick_place_v2
- Dataset de entrenamiento: https://huggingface.co/datasets/kossie0o0/so101_pick_place_box_v2
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=kossie0o0/so101_pick_place_box_v2
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
