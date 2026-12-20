# little-tiger/pi05_fmbsim_part02_combi_ft_size16

## Resumen

`pi05_fmbsim_part02_combi_ft_size16` es un modelo de Vision-Language-Action (VLA) publicado por el usuario `little-tiger` en Hugging Face, obtenido mediante fine-tuning de `lerobot/pi05_base`, la implementación en LeRobot del modelo π₀.₅ de Physical Intelligence. El modelo está especializado en una única tarea robótica de manipulación: agarrar una pieza ("Part02") e insertarla en una placa ("Board01"), sobre un robot `so101_follower` equipado con cuatro cámaras (frontal, muñeca y dos cámaras ZED estéreo).

El modelo consume observaciones de estado del robot (vector de 6 dimensiones) e imágenes de cuatro cámaras, y produce un vector de acción de 6 dimensiones a 30 FPS. Se entrenó durante 30.000 pasos con un batch size de 16 sobre un dataset local de 149 episodios y 131.433 frames. Su relevancia es acotada: es un ejemplo de policy de imitación fine-tuneada para una tarea concreta, útil como referencia de flujo de trabajo LeRobot más que como modelo generalista.

Con 4.143.404.816 parámetros y un repositorio de 346,5 GB (lo que sugiere múltiples checkpoints o artefactos de entrenamiento), se distribuye bajo licencia Apache 2.0 y formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (π₀.₅ / pi05), implementación LeRobot de OpenPI |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (modelo orientado a robótica, no a texto multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π₀.₅ (pi05) de Physical Intelligence, un modelo Vision-Language-Action que combina un backbone de visión-lenguaje con un módulo de generación de acciones. La implementación utilizada es la de LeRobot, adaptada del repositorio OpenPI de Physical Intelligence. El modelo base `lerobot/pi05_base` se ha fine-tuneado sobre el dataset `local/fmbsim_part02_combi` para la tarea "Grasp Part02 and insert it into Board01.".

La configuración de entrenamiento documentada es: 30.000 pasos, batch size 16, optimizador AdamW, learning rate 2,5e-05, semilla 1000, LeRobot versión 0.6.1. El dataset contiene 149 episodios con 131.433 frames a 30 FPS. No se documentan detalles sobre el número de tokens de entrenamiento del modelo base, la composición del dataset original de π₀.₅ ni si hubo etapas de RLHF/DPO; esta información no está disponible en la model card proporcionada.

## Capacidades

- Generación de acciones robóticas de 6 dimensiones a partir de observaciones multimodales (estado + 4 cámaras).
- Percepción visual multi-cámara: entrada de imágenes de 3×480×640 (frontal y muñeca) y 3×720×1280 (ZED izquierda y derecha).
- Ejecución de una tarea de manipulación concreta: agarrar Part02 e insertarla en Board01.
- Control en bucle cerrado a 30 FPS sobre el robot `so101_follower`.
- Integración con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, generación de texto libre ni capacidades multilingües; el modelo está orientado exclusivamente a robótica.

## Casos de uso

- Automatización de una celda de ensamblaje simulada: el modelo ejecuta la política de agarre e inserción de Part02 en Board01 sobre el robot `so101_follower`, sirviendo como base para validar el pipeline de imitación en un entorno controlado.
- Transferencia de una policy fine-tuneada a un robot físico: se puede desplegar con `lerobot-rollout` sobre hardware real `so101_follower` con las cuatro cámaras configuradas, usando la tarea indicada como prompt.
- Referencia de flujo de trabajo de fine-tuning VLA: el repositorio documenta el comando `lerobot-train` con `--policy.path=lerobot/pi05_base`, útil como plantilla para entrenar policies propias sobre datasets personalizados.
- Evaluación de pipelines de imitación en robótica: al ser un fine-tune de una tarea acotada, permite medir tasas de éxito y comparar configuraciones de entrenamiento (pasos, batch size, learning rate) en condiciones reproducibles.
- Generación de datos sintéticos o aumento de dataset: la policy puede ejecutarse en bucle para producir rollouts adicionales sobre la misma tarea, que luego se filtran manualmente antes de reentrenar.
- Investigación en generalización de VLA: al derivar de π₀.₅, que está diseñado para generalizar a entornos no vistos, este fine-tune sirve para estudiar cómo se degrada o preserva esa generalización al especializar en una tarea concreta.
- Integración en pipelines de CI de robótica: el modelo puede cargarse en tests automatizados para verificar que el entorno de inferencia LeRobot y las cámaras producen observaciones con las formas esperadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito en robot real, ni métricas de simulación, ni comparaciones con otras policies.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 4.143.404.816 parámetros, una estimación aproximada en FP16 sería de unos 8,3 GB solo para pesos, más overhead de activaciones y del codificador visual; en cuantización de 8 bits rondaría los 4,1 GB, y en 4 bits unos 2,1 GB. Estas cifras son estimaciones genéricas, no datos del autor.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs consumer de gama alta (RTX 4090, RTX 3090) en FP16 o cuantizado, y en GPUs de datacenter (A100, H100) para entrenamiento o inferencia con mayor margen.
- Cabe en consumer GPU: probablemente sí en RTX 4090/3090 con cuantización o FP16, aunque no está confirmado por el autor.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) es el método documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son adecuados para un modelo VLA de robótica.
- Latencia y throughput estimados: no disponible. El modelo está pensado para control a 30 FPS, pero no se publican mediciones de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `little-tiger/pi05_fmbsim_part02_combi_ft_size16` | 4.143.404.816 | no disponible | Manipulación robótica (Part02 → Board01) | Apache 2.0 | Hugging Face |
| `lerobot/pi05_base` | no disponible en la información | no disponible | VLA base para generalización open-world | no disponible en la información | Hugging Face |
| π₀.₅ original (Physical Intelligence) | no disponible en la información | no disponible | VLA open-world | no disponible en la información | Blog de Physical Intelligence / OpenPI |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea ("Grasp Part02 and insert it into Board01.") y un único tipo de robot (`so101_follower`); fuera de ese escenario su comportamiento no está garantizado.
- No hay evaluación publicada: se desconoce la tasa de éxito real en robot físico o en simulación.
- Requiere exactamente las cuatro cámaras y el vector de estado de 6 dimensiones con las formas documentadas; cambios en la configuración de sensores invalidan la policy.
- Sesgos conocidos: no disponibles; al ser un fine-tune sobre un dataset local pequeño (149 episodios), es probable que herede sesgos de las condiciones de captura (iluminación, posiciones de objetos, fondo).
- Riesgo de alucinación de acciones: como todo modelo de imitación, puede generar trayectorias plausibles pero incorrectas fuera de la distribución de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `lerobot/pi05_base` y π₀.₅ original pueden tener condiciones adicionales que deben verificarse antes de producción.
- El repositorio ocupa 346,5 GB, lo que sugiere múltiples checkpoints; conviene revisar qué artefactos se descargan antes de desplegar.
- No se documentan idiomas soportados ni capacidades de texto libre; no debe usarse como modelo de lenguaje general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/little-tiger/pi05_fmbsim_part02_combi_ft_size16
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset: https://huggingface.co/datasets/local/fmbsim_part02_combi
- Blog de π₀.₅ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi05
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía LeRobot pi05: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=local/fmbsim_part02_combi
