# liorbenhorin-nv/so101-clean-up-vials-into-rack-50-groot-n17-relact-bs64-20k-20260628_johnny_42

## Resumen

`so101-clean-up-vials-into-rack-50-groot-n17-relact-bs64-20k-20260628_johnny_42` es una política robótica de imitación derivada del modelo fundacional `nvidia/GR00T-N1.7-3B`, ajustada mediante la librería LeRobot para la tarea concreta de recoger viales y depositarlos en una gradilla amarilla. El autor, `liorbenhorin-nv`, la ha entrenado sobre un dataset propio de 50 episodios (52.304 fotogramas a 30 FPS) grabados con un robot `so_follower` equipado con dos cámaras (muñeca y frontal). El modelo consume estado propioceptivo de 6 dimensiones y dos imágenes RGB de 480x640, y produce una acción continua de 6 dimensiones.

Su relevancia radica en que demuestra el flujo completo de fine-tuning de un modelo fundacional cross-embodiment de NVIDIA sobre hardware de bajo coste (SO-101) usando LeRobot 0.5.2, con un pipeline reproducible de entrenamiento (20.000 pasos, batch 64, AdamW, learning rate 1e-4, semilla 42). No es un modelo de propósito general: es una política especializada en una única tarea de manipulación, pensada para evaluación y reproducción en robótica de mesa.

El repositorio ocupa 12,6 GB y contiene 3.144.016.000 parámetros en formato safetensors, heredados del backbone GR00T N1.7-3B. La licencia es la NVIDIA Open Model License, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow-matching action transformer sobre backbone GR00T N1.7 (vision-language-action) |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no disponible (el modelo base acepta instrucciones en lenguaje natural; la política está condicionada a la tarea "Pick up the vials and put them in the yellow rack") |
| Licencia | NVIDIA Open Model License (nvidia-open-model-license) |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

La política se construye sobre GR00T N1.7, un modelo fundacional de NVIDIA para razonamiento y habilidades robóticas generalizadas. GR00T toma lenguaje e imágenes como entrada y emplea un action transformer con flow matching para predecir acciones condicionadas por visión, lenguaje y propiocepción. En esta ficha concreta, el modelo ha sido ajustado para el robot `so_follower` con dos cámaras (`wrist` y `front`), entrada de estado de 6 dimensiones y salida de acción de 6 dimensiones.

El ajuste se realizó con LeRobot 0.5.2 sobre el dataset `liorbenhorin-nv/so101-clean-up-vials-into-rack-50_20260628_131121`, que contiene 50 episodios y 52.304 fotogramas a 30 FPS de la tarea "Pick up the vials and put them in the yellow rack". La configuración de entrenamiento fue de 20.000 pasos, batch size 64, optimizador AdamW, learning rate 0,0001 y semilla 42. No se documenta en la información disponible si hubo fases adicionales de RLHF, DPO o aumento de datos, ni detalles sobre la composición del dataset más allá del número de episodios y fotogramas.

## Capacidades

- Control robótico de manipulación: genera acciones continuas de 6 dimensiones para el robot `so_follower` a partir de observaciones visuales y propioceptivas.
- Condicionamiento por lenguaje: acepta una instrucción textual de tarea ("Pick up the vials and put them in the yellow rack") que guía la política.
- Percepción visual multi-cámara: procesa simultáneamente dos vistas RGB de 480x640 (muñeca y frontal).
- Fusión visión-lenguaje-acción: el backbone GR00T N1.7 integra las tres modalidades mediante flow matching.
- Ejecución en bucle cerrado: la política puede ejecutarse de forma continua con `lerobot-rollout` durante un tiempo determinado o indefinidamente.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Automatización de laboratorio: la política puede recoger viales y colocarlos en una gradilla amarilla en un puesto de trabajo con robot SO-101, reduciendo tareas repetitivas de manipulación de muestras.
- Reproducción de experimentos de imitación: sirve como referencia para validar el pipeline `lerobot-train` con `--policy.type=groot` y comparar configuraciones de entrenamiento (pasos, batch, learning rate).
- Benchmark de fine-tuning de modelos fundacionales: permite medir cuánto conocimiento transfiere GR00T N1.7 a una tarea de manipulación con solo 50 episodios y 52.304 fotogramas.
- Prototipado de robots de bajo coste: al estar entrenada para `so_follower`, es adecuada para demostrar manipulación visual en plataformas SO-101 con dos cámaras OpenCV a 640x480 y 30 FPS.
- Investigación en políticas visuomotoras: útil como línea base para estudiar sensibilidad a posiciones de objetos, iluminación, distracciones o cambios de robot dentro de la misma familia.
- Integración en flujos LeRobot: puede desplegarse con `lerobot-rollout` y `--strategy.type=base` para ejecución sin grabación de episodios, o con grabación para generar nuevos datos de entrenamiento.
- Educación y formación en robótica: ejemplo completo y reproducible de entrenamiento y despliegue de una política de imitación con LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio pesa 12,6 GB en safetensors, lo que da una cota inferior aproximada del espacio de pesos en memoria; a ello hay que sumar el estado de activaciones y los dos flujos de imagen de 480x640.
- GPU recomendadas: no disponible. El entrenamiento se realizó con `--policy.device=cuda`, pero no se especifica el modelo de GPU utilizado.
- Compatibilidad con GPU de consumo: no disponible. No se documenta si cabe en RTX 4090, RTX 3090 u otras.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución, `lerobot-train` para reentrenamiento). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política robótica.
- Latencia y throughput: no disponible. La política está pensada para ejecutarse a 30 FPS, que es la tasa de captura del dataset, pero no se publican mediciones de latencia por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta política (GR00T N1.7 fine-tuned) | 3.144.016.000 | no disponible | Manipulación SO-101: viales a gradilla | NVIDIA Open Model License | Hugging Face, 40 descargas |
| nvidia/GR00T-N1.7-3B (base) | 3.144.016.000 | no disponible | Modelo fundacional cross-embodiment | NVIDIA Open Model License | Hugging Face |
| Políticas LeRobot de imitación (p. ej. ACT, Diffusion Policy) | no disponible | no disponible | Manipulación de mesa genérica | según repositorio | Hugging Face / LeRobot |
| Otras políticas fine-tuned de GR00T N1.7 en LeRobot | no disponible | no disponible | Tareas específicas de manipulación | NVIDIA Open Model License | Hugging Face |

La comparativa se limita a la familia GR00T y a políticas de imitación de LeRobot porque no se dispone de datos de benchmarks que permitan comparar rendimiento entre ellas. La política aquí descrita es una especialización de una sola tarea del modelo base, no un modelo generalista.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una única tarea ("Pick up the vials and put them in the yellow rack") y un único robot (`so_follower`); no se espera generalización a otras tareas sin reentrenamiento.
- Sin evaluación publicada: la model card indica que no hay resultados de evaluación en robot real, por lo que no se conoce la tasa de éxito.
- Dataset pequeño: 50 episodios y 52.304 fotogramas pueden ser insuficientes para robustez ante cambios de iluminación, posiciones de objetos, distractores o variaciones del entorno.
- Dependencia de configuración de hardware: las cámaras deben coincidir con los nombres de observación (`wrist`, `front`) y la resolución 480x640; un montaje distinto puede degradar el rendimiento.
- Licencia restrictiva: la NVIDIA Open Model License impone condiciones para uso comercial; es necesario revisar el acuerdo antes de desplegar en producción.
- Riesgo de alucinación motora: como toda política de imitación, puede generar acciones plausibles pero incorrectas ante observaciones fuera de distribución; no hay mecanismo de verificación explícito.
- Idiomas: no se documenta el conjunto de idiomas soportados por el backbone; la instrucción de tarea está en inglés.
- Sin cuantizaciones publicadas: no hay variantes GGUF, INT8 ni INT4, lo que limita el despliegue en hardware con poca memoria.
- Fecha de creación y actualización en 2026: verificar la vigencia de la información y de la licencia en el momento de uso.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/liorbenhorin-nv/so101-clean-up-vials-into-rack-50-groot-n17-relact-bs64-20k-20260628_johnny_42
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/liorbenhorin-nv/so101-clean-up-vials-into-rack-50_20260628_131121
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=liorbenhorin-nv/so101-clean-up-vials-into-rack-50_20260628_131121
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de GR00T en LeRobot: https://huggingface.co/docs/lerobot/main/en/groot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
