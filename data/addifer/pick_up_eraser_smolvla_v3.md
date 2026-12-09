# addifer/pick_up_eraser_smolvla_v3

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para controlar robots manipuladores a partir de observaciones visuales y estado propioceptivo. La ficha que nos ocupa, `addifer/pick_up_eraser_smolvla_v3`, es un fine-tuning concreto de `lerobot/smolvla_base` orientado a una única tarea de manipulación: recoger y colocar una goma de borrar ("Pick and place eraser").

El modelo consume tres flujos de cámara (256x256 píxeles) y un vector de estado de 6 dimensiones, y produce un vector de acción de 6 dimensiones a 30 FPS. Con 450.046.176 parámetros (aproximadamente 450 millones), se sitúa en la categoría de políticas VLA ligeras que pueden ejecutarse en hardware de consumo, en línea con la filosofía del paper SmolVLA (arXiv:2506.01844).

Este fine-tuning concreto se entrenó sobre un dataset propio de 50 episodios y 34.496 frames a 30 FPS, durante 10.000 pasos con batch size 8. Es relevante como ejemplo reproducible de cómo adaptar una política VLA generalista a una tarea específica de robot real usando LeRobot 0.7.1, aunque carece de evaluación publicada de tasa de éxito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) compacta, basada en SmolVLA |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje general) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | so_follower |
| Cámaras | top, side (3 entradas visuales de 3x256x256) |
| Dimensión de estado | 6 |
| Dimensión de acción | 6 |
| Frecuencia de control | 30 FPS |
| Tamaño del repositorio | 0,9 GB |
| Librería | lerobot |

## Arquitectura y entrenamiento

SmolVLA es una política VLA que combina un codificador visual, un modelo de lenguaje compacto y un cabezal de acciones, siguiendo el diseño descrito en el paper arXiv:2506.01844. La variante aquí publicada es un fine-tuning de `lerobot/smolvla_base` sobre el dataset `addifer/record-test_20261203_164417`, compuesto por 50 episodios y 34.496 frames grabados a 30 FPS con dos cámaras (top y side) sobre un robot `so_follower`. La tarea única es "Pick and place eraser".

El entrenamiento se realizó con LeRobot 0.7.1 durante 10.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-4 y semilla 1000. Se trata de un ajuste por imitación supervisada (behavior cloning) sobre demostraciones, sin que la model card documente etapas de RLHF, DPO ni refuerzo. No se especifica el número de tokens de entrenamiento ni la composición lingüística del dataset, ya que el modelo no está pensado para generación de texto general sino para mapear observaciones a acciones.

## Capacidades

- Control robótico de manipulación: genera acciones de 6 dimensiones para un robot `so_follower` a partir de observaciones visuales y de estado.
- Percepción visual multi-cámara: procesa tres imágenes de 3x256x256 píxeles (cámaras top y side).
- Ejecución de una tarea específica de pick-and-place ("Pick and place eraser") aprendida por imitación.
- Integración con LeRobot: se ejecuta mediante `lerobot-rollout` y se reentrena con `lerobot-train`.
- Condicionamiento por instrucción de tarea: acepta un parámetro `--task` con la descripción textual de la tarea.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico: es una política motora, no un LLM de propósito general.
- Capacidades multilingües: no disponibles (no aplica).

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea de recoger y colocar una goma de borrar sobre un robot `so_follower`, útil como banco de pruebas de pipelines de imitación.
- Prototipado rápido de políticas VLA: sirve como referencia para validar el flujo completo de LeRobot (grabación, entrenamiento, rollout) antes de escalar a tareas más complejas.
- Investigación en behavior cloning: permite reproducir un experimento de fine-tuning de SmolVLA con 50 episodios y 10.000 pasos, útil para estudiar sensibilidad a hiperparámetros.
- Docencia y formación en robótica: ejemplo didáctico de cómo una política VLA compacta se entrena y despliega en hardware asequible.
- Base para fine-tuning de tareas relacionadas: al partir de `lerobot/smolvla_base` con licencia Apache 2.0, puede reutilizarse como punto de partida para manipulación de objetos similares.
- Evaluación de robustez visual: al depender de dos cámaras fijas, sirve para medir degradación ante cambios de iluminación o posición de objetos en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito en robot real, ni comparaciones con otras políticas sobre la misma tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: con 450 millones de parámetros en safetensors (aproximadamente 0,9 GB en fp32), la inferencia en fp16 requiere del orden de 1-2 GB de VRAM, aunque la cifra exacta no está documentada.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del modelo, cabría esperar GPUs de consumo (RTX 3060/4060 en adelante), pero no se confirma.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño, aunque no está verificado en la model card.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución, `lerobot-train` para reentrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; el control opera a 30 FPS según el dataset de entrenamiento, pero no se reporta latencia real de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| addifer/pick_up_eraser_smolvla_v3 | 450 M | no disponible | Pick-and-place específico | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la información | no disponible | VLA generalista base | Apache 2.0 | Hugging Face |
| Otras políticas VLA (p. ej. OpenVLA, π0) | no disponible en la información | no disponible | Manipulación general | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en una única tarea ("Pick and place eraser"); no generaliza a otras tareas sin reentrenamiento.
- Sin evaluación publicada: se desconoce la tasa de éxito real en robot, por lo que no debe asumirse robustez en producción.
- Dependencia de configuración exacta: requiere robot `so_follower`, dos cámaras con nombres coincidentes (`top`, `side`) y resolución 256x256; cambios en la disposición rompen la política.
- Dataset pequeño (50 episodios, 34.496 frames): alta probabilidad de sobreajuste y baja robustez ante variaciones de iluminación, posición de objetos o distractores.
- Riesgo de alucinación motora: como política de imitación, puede generar acciones fuera de distribución ante observaciones novedosas.
- Sesgos: no documentados, pero inherentes a las demostraciones de un único operador y entorno.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación y el alcance limitado desaconsejan su uso en producción sin validación adicional.
- No es un modelo de lenguaje: no debe emplearse para generación de texto, razonamiento ni tareas de NLP.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/addifer/pick_up_eraser_smolvla_v3
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/addifer/record-test_20261203_164417
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Guía LeRobot SmolVLA: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=addifer/record-test_20261203_164417
