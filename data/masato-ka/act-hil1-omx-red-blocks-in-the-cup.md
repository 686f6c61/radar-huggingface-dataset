# masato-ka/act-hil1-omx-red-blocks-in-the-cup

## Resumen

`masato-ka/act-hil1-omx-red-blocks-in-the-cup` es una política de imitación (imitation learning) para robótica basada en ACT (Action Chunking with Transformers), publicada por el usuario masato-ka en Hugging Face bajo la librería LeRobot. El modelo resuelve una tarea concreta de manipulación: introducir bloques rojos en un vaso ("Put the red blocks in the cup."), aprendiendo de datos de teleoperación en lugar de programación explícita o refuerzo.

El modelo cuenta con 51.668.614 parámetros y ocupa 0,4 GB en el repositorio. Consume el estado del robot (`observation.state`, vector de dimensión 6) y una imagen cenital (`observation.images.overhead`, 3x480x640) para producir un vector de acción de dimensión 6, con acciones agrupadas en chunks para mejorar la estabilidad de la política. Está entrenado sobre 85 episodios y 29.395 frames a 30 FPS del dataset `masato-ka/omx-red-blocks-in-the-cup-hil1`.

Es relevante ahora porque ejemplifica el flujo actual de robótica open source: entrenamiento de políticas de imitación reproducibles con LeRobot, exportación a safetensors y despliegue directo con `lerobot-rollout` sobre un robot físico concreto (`omx_follower`), lo que permite replicar y comparar experimentos sin infraestructura propietaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con decodificador de chunks de acción |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación definida por la política ACT) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo robótico, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de imitation learning que predice trozos cortos de acción (action chunks) en lugar de pasos individuales, lo que reduce el error de compounding en tareas de manipulación. El modelo combina un encoder visual para la imagen cenital (3x480x640) y una representación del estado proprioceptivo del robot (vector de 6 dimensiones), y un decoder tipo transformer que genera el chunk de acciones de 6 dimensiones. En este caso la política está asociada al robot `omx_follower` y a una única cámara `overhead`.

El entrenamiento se realizó con LeRobot 0.7.2 sobre el dataset `masato-ka/omx-red-blocks-in-the-cup-hil1`: 85 episodios, 29.395 frames a 30 FPS (aproximadamente 16 minutos de datos), para la tarea "Put the red blocks in the cup.". La configuración fue de 20.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se indica en la información disponible si hubo aumento de datos, RLHF/DPO u otras técnicas de refinamiento; en imitación supervisada estas técnicas no son habituales.

## Capacidades

- Generación de comandos de acción para robótica de manipulación: salida de vector de acción de dimensión 6 a partir de observaciones.
- Percepción visual monocular mediante cámara cenital (`observation.images.overhead`, 3x480x640).
- Integración de estado proprioceptivo del robot (`observation.state`, 6 dimensiones).
- Predicción en chunks de acciones, orientada a control estable a 30 FPS.
- Ejecución de la tarea específica "Put the red blocks in the cup." sobre el robot `omx_follower`.
- Compatibilidad con el ecosistema LeRobot para entrenamiento, rollout y evaluación.
- No dispone de capacidades de lenguaje, tool calling, razonamiento multi-paso simbólico, visión generalista ni audio.

## Casos de uso

- Automatización de una celda de pick-and-place con bloques y vaso: el modelo se usa con `lerobot-rollout` sobre el robot `omx_follower` y la cámara `overhead` para ejecutar la tarea grabada en el dataset.
- Replicación de experimentos de imitation learning: sirve como referencia de entrenamiento ACT con hiperparámetros concretos (20.000 pasos, batch 8, LR 1e-05) para comparar con otras variantes.
- Transferencia a robots del mismo tipo: al estar etiquetado como `omx_follower`, puede desplegarse en otra unidad del mismo modelo tras calibración y con la cámara en la misma posición.
- Base para fine-tuning con datos propios: el checkpoint safetensors puede partir de este entrenamiento y continuar con episodios adicionales del mismo dataset o de tareas relacionadas.
- Evaluación de pipelines de robótica en AWS/cloud y en local mediante GPU consumer: el tamaño de 0,4 GB y 51,7 M de parámetros facilita iterar rápido en pruebas.
- Benchmark interno de fallos de manipulación: al estar centrado en una tarea simple, permite medir tasas de éxito y modos de fallo antes de escalar a tareas más complejas.
- Educación y demostración de ACT: útil para talleres y documentación del flujo completo LeRobot (grabación, entrenamiento, rollout, visualización del dataset).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card indica explícitamente: "No evaluation results have been provided for this policy yet.", por lo que no hay tasas de éxito en robot real ni métricas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 51,7 M de parámetros y pesos safetensors, el modelo ocupa aproximadamente 0,2 GB en FP32 y menos de 0,1 GB en FP16/BF16, más el coste de las activaciones del encoder visual (imágenes 3x480x640).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; para entrenamiento se recomienda CUDA (la model card usa `--policy.device=cuda`).
- Cabe en GPU consumer: sí, en RTX 3050/4060 o superiores; incluso GPUs integradas con suficiente memoria pueden ejecutar la inferencia.
- Despliegue: LeRobot (`lerobot-rollout`, `lerobot-train`), PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el control opera a 30 FPS según los datos del dataset.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `masato-ka/act-hil1-omx-red-blocks-in-the-cup` | ACT (imitation learning) | 51,7 M | estado (6) + imagen 3x480x640 | sin resultados publicados | no disponible | Hugging Face (LeRobot) |
| ACT genérico de LeRobot (referencia del método) | ACT | no disponible | depende del dataset | no disponible | según checkpoint | Hugging Face |
| Difusión de políticas (policy diffusion) | diffusion policy | no disponible | depende del dataset | no disponible | según checkpoint | Hugging Face |
| Otros checkpoints ACT de terceros | ACT | variable | variable | no disponible | variable | Hugging Face |

No se dispone de resultados numéricos comparativos en la información proporcionada; la comparativa se limita a categoría y disponibilidad.

## Limitaciones y advertencias

- Tarea única y muy específica ("Put the red blocks in the cup."); no generaliza fuera de ese escenario sin reentrenamiento.
- Depende de la cámara `overhead` en posición y resolución exactas (480x640) y del robot `omx_follower`; cambios de cámara, iluminación o robot pueden degradar el rendimiento.
- No hay evaluación publicada: se desconoce la tasa de éxito real en robot físico.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Riesgo de sobreajuste a las posiciones de objetos vistas en los 85 episodios del dataset; cambios de distribución pueden provocar fallos.
- No es un modelo de lenguaje: no ofrece capacidades conversacionales, tool calling ni comprensión de instrucciones en texto.
- Sin datos sobre sesgos, seguridad física ni límites de fuerza del robot; el despliegue requiere supervisión y límites de seguridad en el hardware.
- El modelo no informa de idiomas soportados ni de cuantizaciones disponibles; el repo pesa 0,4 GB y contiene safetensors con los pesos completos.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/masato-ka/act-hil1-omx-red-blocks-in-the-cup
- Dataset: https://huggingface.co/datasets/masato-ka/omx-red-blocks-in-the-cup-hil1
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=masato-ka/omx-red-blocks-in-the-cup-hil1
- Paper ACT (arXiv 2304.13705): https://huggingface.co/papers/2304.13705
- LeRobot (repositorio): https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
