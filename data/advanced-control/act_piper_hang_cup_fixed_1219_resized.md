# advanced-control/act_piper_hang_cup_fixed_1219_resized

## Resumen

`advanced-control/act_piper_hang_cup_fixed_1219_resized` es una política de imitación robótica basada en ACT (Action Chunking with Transformers), publicada en Hugging Face Hub por el usuario `advanced-control` y entrenada con la librería LeRobot. ACT es un método de aprendizaje por imitación que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y suele lograr tasas de éxito altas en tareas de manipulación a partir de datos teleoperados.

La política está especializada en una única tarea de manipulación (etiquetada genéricamente como "task" en el dataset, presumiblemente colgar una taza según el nombre del repositorio) sobre un robot tipo Piper. Consume el estado del robot (vector de 7 dimensiones) y tres cámaras RGB de 360x640 (`camera_hand`, `camera_chest`, `camera_top`), y produce un vector de acción de 7 dimensiones. El checkpoint tiene 51.670.663 parámetros y ocupa 0,2 GB en el Hub.

Es relevante como ejemplo reproducible de un pipeline completo de imitación robótica con LeRobot: dataset de 100 episodios y 49.959 fotogramas a 15 FPS, configuración de entrenamiento documentada y scripts de despliegue. No obstante, es un modelo de nicho, sin métricas de evaluación publicadas y con 0 descargas, por lo que debe tratarse como un artefacto experimental o de referencia, no como un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación con encoder visual y transformer |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control por observación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

ACT combina un backbone de visión (encoder de imágenes para las tres cámaras) con un transformer que, a partir de la observación actual (estado articular de 7 dimensiones más las tres vistas RGB de 360x640), predice un chunk de acciones futuras de dimensión 7. La predicción por chunks, en lugar de paso a paso, es la innovación central del método y mitiga el problema de compounding error típico de las políticas de imitación. La arquitectura exacta (número de capas, dimensión del modelo, tamaño del chunk) no se detalla en la model card.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `advanced-control/piper_hang_cup_fixed_1219_resized`: 100 episodios, 49.959 fotogramas a 15 FPS, una única tarea. La configuración registrada es de 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta el número total de tokens ni si hubo fases de refinamiento adicionales; al tratarse de aprendizaje por imitación supervisada sobre demostraciones teleoperadas, no aplica RLHF ni DPO.

## Capacidades

- Control robótico por imitación: genera comandos de acción de 7 dimensiones a partir de estado articular y tres cámaras RGB.
- Predicción de chunks de acción, lo que aporta estabilidad en tareas de manipulación de precisión.
- Fusión multimodal de tres vistas (`camera_hand`, `camera_chest`, `camera_top`) junto con el estado proprioceptivo.
- Ejecución de una tarea concreta de manipulación (presumiblemente colgar una taza) sobre un robot Piper.
- Integración con el ecosistema LeRobot mediante `lerobot-rollout` y `lerobot-train`.
- No soporta tool calling, function calling, razonamiento multi-paso, generación de texto ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Automatización de una celda de manipulación con robot Piper: la política puede ejecutarse en bucle con `lerobot-rollout --strategy.type=base` para realizar la tarea de colgar la taza de forma repetitiva, siempre que el entorno coincida con el de entrenamiento.
- Base para fine-tuning en tareas similares: el checkpoint sirve como inicialización para reentrenar con nuevos datos teleoperados mediante `lerobot-train --policy.type=act`, aprovechando los 51,7 M de parámetros ya ajustados a la morfología Piper.
- Validación de pipelines de imitación: útil como caso de estudio reproducible para verificar la instalación de LeRobot, la calibración de cámaras y el flujo de grabación de 100 episodios a 15 FPS.
- Investigación en action chunking: permite comparar empíricamente el efecto del tamaño de chunk y de la resolución de entrada (360x640) en tareas de precisión como colgar objetos.
- Prototipado de demostraciones en laboratorio: con 0,2 GB de pesos y 51,7 M de parámetros, la inferencia es ligera y puede ejecutarse en un PC con GPU consumer conectado al robot.
- Evaluación de robustez visual: al depender de tres cámaras, sirve para estudiar la sensibilidad de ACT a cambios de iluminación, oclusiones o posiciones de cámara antes de desplegar políticas más generales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (0,2 GB), la huella en memoria es inferior a 1 GB en FP32, más el coste de procesar tres imágenes de 360x640.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; se documenta `--policy.device=cuda` para entrenamiento, pero no se especifican modelos concretos.
- Cabe en GPU consumer: sí, previsiblemente en cualquier RTX moderna (por ejemplo, RTX 3060 o superior); no hay datos oficiales que lo confirmen.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para reentrenamiento). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible. La política está pensada para control a 15 FPS según el dataset, pero no se publican mediciones de latencia.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia cualitativa, ACT se compara habitualmente con políticas de imitación como Diffusion Policy o VQ-BeT, pero no hay métricas de esta política concreta frente a ellas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `advanced-control/act_piper_hang_cup_fixed_1219_resized` | 51,7 M | no aplica | sin evaluación publicada | apache-2.0 | Hugging Face Hub |
| Otras políticas ACT en LeRobot | no disponible | no aplica | no disponible | variable | Hugging Face Hub |
| Diffusion Policy | no disponible | no aplica | no disponible | no disponible | repositorios de investigación |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con 100 episodios de una única tarea y un único robot, la política está fuertemente sesgada al entorno de recogida.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de generalización pobre fuera de la distribución de entrenamiento (posiciones, iluminación, objetos distintos).
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni lenguaje.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende de LeRobot y de la arquitectura ACT, cuyas licencias deben respetarse por separado.
- Caveats para producción: no hay resultados de evaluación en robot real, el repositorio tiene 0 descargas y 0 likes, y la tarea está etiquetada genéricamente como "task". No debe desplegarse en producción sin una validación propia exhaustiva.
- Dependencia de hardware específico: requiere un robot Piper y tres cámaras con los nombres y resoluciones exactos (`camera_hand`, `camera_chest`, `camera_top`, 360x640) para que las claves de observación coincidan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_hang_cup_fixed_1219_resized
- Dataset de entrenamiento: https://huggingface.co/datasets/advanced-control/piper_hang_cup_fixed_1219_resized
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_hang_cup_fixed_1219_resized
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
