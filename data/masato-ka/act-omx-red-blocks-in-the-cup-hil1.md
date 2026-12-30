# masato-ka/act-omx-red-blocks-in-the-cup-hil1

## Resumen

`masato-ka/act-omx-red-blocks-in-the-cup-hil1` es una política de robótica basada en el método ACT (Action Chunking with Transformers), publicada en el Hub de Hugging Face bajo el ecosistema LeRobot. La desarrolla el usuario masato-ka y corresponde a una tarea de manipulación concreta: introducir bloques rojos en una taza ("Put the red blocks in the cup."). No es un modelo de lenguaje: es un modelo de imitación (visuomotor policy) que asigna directamente observaciones a acciones continuas.

El modelo consume el estado del robot (vector de 6 dimensiones) y una imagen aérea de 480x640 píxeles procedente de una cámara `overhead`, y produce un vector de acción de 6 dimensiones para un robot `omx_follower`. Con 51.668.614 parámetros totales y un repositorio de 0,2 GB, está diseñado para ejecutarse en tiempo real a 30 FPS sobre hardware modesto, lo que lo hace relevante para experimentación en manipulación robótica de bajo coste con entrenamiento de imitación.

La relevancia práctica radica en que reproduce un flujo completo (dataset + política) reproducible con un comando de `lerobot-rollout`, aunque el modelo es altamente específico: está entrenado para un único robot, una única cámara y una única tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de política robótica, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice "chunks" de acciones (secuencias cortas de comandos futuros) en lugar de un único paso de acción, lo que reduce el error de acumulación y suaviza la política en tareas de manipulación. La entrada combina `observation.state` (6 valores) con una imagen `observation.images.overhead` de tipo RGB 3x480x640; la salida es un tensor de acción de 6 dimensiones. El método original está descrito en el paper arXiv:2304.13705.

El entrenamiento se realizó con LeRobot 0.7.2 sobre el dataset `masato-ka/omx-red-blocks-in-the-cup-hil1`, compuesto por 70 episodios, 28.843 frames a 30 FPS, con la tarea "Put the red blocks in the cup.". La configuración registrada es: 20.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se reporta uso de RLHF/DPO ni datos adicionales ajenos al dataset mencionado.

## Capacidades

- Control visuomotor de un robot `omx_follower` a partir de una única cámara aérea.
- Predicción de chunks de acción para suavizar y estabilizar la trayectoria.
- Política condicionada a la tarea textual "Put the red blocks in the cup.".
- Ejecución en bucle con `lerobot-rollout` (`--strategy.type=base` o de grabación de episodios).
- Compatible con el ecosistema LeRobot para entrenamiento, evaluación y visualización de datos.
- Capacidades multilingües: no aplica (modelo de política, no de lenguaje).
- No soporta tool calling, function calling, agentes de propósito general ni razonamiento multi-paso.

## Casos de uso

- Experimentación en aprendizaje por imitación: entrenar y reproducir el pipeline completo con `lerobot-train`/`lerobot-rollout` sobre un dataset propio de 70 episodios para validar una configuración de manipulación.
- Benchmarking de hardware robótico de bajo coste: usar la política como prueba de referencia de una configuración `omx_follower` y cámara `overhead` antes de escalar a tareas más complejas.
- Recolección de datos HIL (human-in-the-loop): ejecutar la política y corregir en tiempo real para generar versiones iteradas del dataset.
- Educación y demostración en robótica: mostrar cómo transformar gestos teleoperados en una política reutilizable con un único comando.
- Validación de latencias y FPS: medir el rendimiento real a 30 FPS de una política ACT de ~52 M de parámetros en placas NVIDIA consumer.
- Base para transferencia o fine-tuning: reutilizar esta política como punto de partida en tareas de clasificación de objetos pequeños en un entorno restringido.
- Integración en scripts de automatización doméstica con LeRobot, aunque la tarea está acotada a "red blocks in the cup".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explícitamente: "No evaluation results have been provided for this policy yet.". No se dispone de tasas de éxito en robot real, ni de métricas de MMLU/HumanEval/GSM8K (no aplican a un modelo de política robótica).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por tamaño del modelo (51,7 M de parámetros, repo 0,2 GB) se espera un consumo muy reducido, en el orden de menos de 1 GB en precisión nativa.
- GPU recomendadas: no elegidas por el autor; dado el tamaño es viable en GPU consumer y CPU.
- Cabe en GPU consumer: probablemente en cualquier GPU NVIDIA con soporte CUDA; no se especifican modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) como opción oficial documentada; vLLM, llama.cpp, Ollama y TGI no son aplicables al ser un modelo de política robótica.
- Latencia y throughput: no disponibles; el dataset está grabado a 30 FPS, lo que fija el objetivo de frecuencia de control.
- Requiere cámara `overhead` (OpenCV, 640x480, 30 FPS) y el robot `omx_follower` con puerto serie configurado.

## Comparativa con modelos similares

Disponibles en el propio Hub de Hugging Face/LeRobot, las políticas ACT y Diffusion Policy son la referencia directa. No se dispone de datos comparativos del autor.

| Modelo | Parametros | Contexto / observaciones | Licencia | Disponibilidad |
|---|---|---|---|---|
| ACT `masato-ka/act-omx-red-blocks-in-the-cup-hil1` | 51.668.614 | estado 6-D + imagen 3x480x640 | no disponible | Hugging Face (LeRobot) |
| ACT (método de referencia) | no disponible | estado + imágenes | Apache-2.0 en el código de LeRobot | github.com/huggingface/lerobot |
| Diffusion Policy (LeRobot) | no disponible | estado + imágenes | Apache-2.0 en el código de LeRobot | github.com/huggingface/lerobot |
| SmolVLA / políticas VLA de LeRobot | no disponible | imágenes + lenguaje | según variante | Hugging Face |

## Limitaciones y advertencias

- Especialización extrema: entrenada exclusivamente para la tarea "Put the red blocks in the cup.", el robot `omx_follower` y la cámara `overhead`; no generaliza a otros robots, cámaras ni tareas sin reentrenamiento.
- Dataset pequeño (70 episodios, 28.843 frames), lo que aumenta el riesgo de sobreajuste y de baja robustez ante cambios de iluminación, distractores o posiciones no vistas.
- Sin evaluación real en robot: la model card no reporta tasa de éxito.
- Licencia no disponible: no puede asumirse uso comercial; contactar con el autor antes de cualquier uso productivo.
- No es un modelo de lenguaje: no tiene ventana de contexto textual, ni idiomas, ni tool calling.
- Sesgos no evaluados; al ser HIL (human-in-the-loop), puede reflejar sesgos del teleoperador.
- Riesgo de alucinación en el sentido de acciones incorrectas/no aprendidas si el robot sale de la distribución de entrenamiento.
- La licencia del dataset tampoco está declarada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masato-ka/act-omx-red-blocks-in-the-cup-hil1
- Dataset: https://huggingface.co/datasets/masato-ka/omx-red-blocks-in-the-cup-hil1
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=masato-ka/omx-red-blocks-in-the-cup-hil1
