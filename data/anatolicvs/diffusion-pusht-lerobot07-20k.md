# anatolicvs/diffusion-pusht-lerobot07-20k

## Resumen

Diffusion Policy aplicada a la tarea PushT del entorno de simulacion de LeRobot. Es un modelo de aprendizaje por imitacion (behavior cloning) que predice secuencias de acciones a partir de observaciones visuales y de estado, entrenado sobre las demostraciones del dataset `lerobot/pusht`. Lo publica el usuario `anatolicvs` como parte de un estudio de reproducibilidad con 26 semillas del mismo receta de entrenamiento de LeRobot 0.7.0 durante 20.000 pasos, y corresponde al checkpoint conservado de la primera semilla (seed 100000).

Su relevancia no radica en el rendimiento bruto, sino en el metodo: el estudio demuestra que una unica ejecucion de entrenamiento puede ser enganosa. Las 26 politicas alcanzan un 33,1 % de exito [31,6; 34,5] en 500 episodios cada una, mientras que la politica de referencia `lerobot/diffusion_pusht` alcanza un 63,6 % [59,3; 67,7] en la misma evaluacion. Es, por tanto, un artefacto util para investigacion sobre varianza de entrenamiento en politicas de difusion, no para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo de difusion condicionado por observaciones para prediccion de acciones) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre ventanas de observacion de la tarea) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documenta cuantizacion) |
| Idiomas soportados | no disponible (modelo de robotica, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (via `lerobot`, subcarpeta `train/checkpoints/020000/pretrained_model`) |

## Arquitectura y entrenamiento

Diffusion Policy es un modelo generativo de acciones: un modelo de difusion aprende a denoise una secuencia de acciones condicionado por la observacion actual (imagen de la tarea y estado del entorno), y en inferencia se muestrea la accion aplicando el proceso inverso. No es un transformer de lenguaje ni un MoE; la model card no detalla el backbone exacto ni el numero de parametros, solo la receta (`LeRobot 0.7.0 diffusion recipe`).

El entrenamiento se realizo sobre el dataset `lerobot/pusht` (demonstraciones de la tarea PushT con licencia MIT) durante 20.000 pasos, en un job Slurm (26245194) sobre 2 GPU H100, como parte de una campana de 26 semillas. Cada semilla se evaluo en 500 episodios. No se documenta RLHF, DPO, augmentacion de datos ni innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). El autor indica explicitamente que la politica publicada de referencia entreno durante mas pasos y por eso obtiene mejor resultado en el mismo test.

## Capacidades

- Aprendizaje por imitacion (behavior cloning) sobre demostraciones de la tarea PushT.
- Generacion de secuencias de acciones continuas condicionadas por observacion visual y de estado.
- Muestreo estocastico via proceso de difusion (multimodalidad de acciones).
- No soporta tool calling, function calling, agentes de proposito general ni razonamiento multi-paso.
- No tiene capacidades linguisticas, de vision generalista, audio ni thinking mode.
- Inferencia mediante la API de `lerobot` (`DiffusionPolicy.from_pretrained`).

## Casos de uso

- Investigacion de reproducibilidad en aprendizaje por imitacion: replica o analiza la varianza entre semillas de una misma receta de entrenamiento (esta ficha documenta la semilla 100000). El modelo es el artefacto de apoyo de ese estudio.
- Educacion y tutoriales sobre Diffusion Policy: sirve como ejemplo funcional de como cargar un checkpoint de LeRobot 0.7.0 con la API de `lerobot`.
- Comparacion de recetas: se puede usar como linea base para evaluar cambios en la receta de entrenamiento (pasos, semillas, hiperparametros) frente al 33,1 % de exito del conjunto de 26 semillas.
- Reproduccion de evaluaciones: el paquete incluye `results/summary.json` (136,1 KB) con los resultados de 500 episodios por semilla, util para verificar evaluaciones propias contra el estudio original.
- Pruebas de pipeline de simulacion: validar integraciones de robotica (simulador PushT, sensores, actuadores) antes de escalar a politicas con mayor tasa de exito.
- Analisis de fallos con Rerun: el autor documenta un modelo hermano con logs de Rerun (`anatolicvs/diffusion-pusht-rerun-20k`) para inspeccionar el comportamiento de la politica.
- No es adecuado para despliegue en produccion robótica real: el 33,1 % de exito es demasiado bajo para tareas con tolerancia al fallo.

## Benchmarks y rendimiento

| Metrica | Este modelo (26 semillas) | `lerobot/diffusion_pusht` (referencia) |
|---|---|---|
| Tasa de exito (PushT) | 33,1 % [31,6; 34,5] | 63,6 % [59,3; 67,7] |
| Episodios de evaluacion | 500 (por semilla) | 500 |
| Pasos de entrenamiento | 20.000 | no disponible en la documentacion |

El resto de datos de benchmarks (MMLU, HumanEval, GSM8K, etc.) no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 1,1 GB (7 checkpoints de `train/checkpoints`), pero la model card no indica el tamano de un checkpoint individual ni el pico de memoria en inferencia.
- GPU de entrenamiento documentadas: 2 x H100 (job Slurm 26245194).
- GPU recomendadas para inferencia: no disponibles de forma explicita; por el tamano del repo (1,1 GB en 7 checkpoints) es probable que quepa en GPU consumer modernas, aunque no se confirma.
- Opciones de despliegue: `lerobot` con `DiffusionPolicy` (metodo oficial). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de robotica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tasa de exito (PushT) | Licencia | Disponibilidad |
|---|---|---|---|
| `anatolicvs/diffusion-pusht-lerobot07-20k` | 33,1 % [31,6; 34,5] (media de 26 semillas) | Apache-2.0 | Hugging Face y Kaggle |
| `lerobot/diffusion_pusht` (referencia) | 63,6 % [59,3; 67,7] | no disponible en la informacion | no disponible en la informacion |
| `anatolicvs/diffusion-pusht-rerun-20k` | no disponible | no disponible | Hugging Face |

La diferencia clave es que el modelo de referencia entreno durante mas pasos y el de este repositorio documenta la varianza entre 26 semillas de 20.000 pasos. El autor recomienda usar el de referencia como objeto de comparacion en el mismo test.

## Limitaciones y advertencias

- Rendimiento bajo y documentado como limitacion: 33,1 % de exito frente al 63,6 % de la referencia, pese a ser la media del conjunto de 26 semillas.
- No es un modelo de proposito general: no entiende lenguaje, no razona y no ejecuta tool calling; solo genera acciones para PushT.
- No se documenta la varianza por semilla ni el intervalo por semilla; solo la media agregada.
- Sesgos y alucinacion: el riesgo de alucinacion como tal no aplica. El riesgo principal es el sobreajuste a las demostraciones de `lerobot/pusht` y la baja generalizacion fuera del simulador.
- Restricciones de licencia: el modelo es Apache-2.0, pero el dataset `lerobot/pusht` es MIT y el codigo de LeRobot 0.7.0 es Apache-2.0; conviene verificar la atribucion en usos derivados.
- Caveat de produccion: no debe usarse en robotica real sin una evaluacion exhaustiva propia; el estudio del que surge esta pensado para medir reproducibilidad, no para desplegar.
- El repositorio incluye 7 checkpoints (1,1 GB) y `backup.json` con SHA-256 de cada archivo; el checkpoint usado en la carga documentada es `train/checkpoints/020000/pretrained_model`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anatolicvs/diffusion-pusht-lerobot07-20k
- Dataset: https://huggingface.co/datasets/lerobot/pusht
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- Codigo del estudio (GitHub): https://github.com/anatolicvs/intelligentmachinevision/tree/main/imitation_learning/diffusion_pusht_rerun/lerobot07
- Leccion y codigo: https://github.com/anatolicvs/intelligentmachinevision/tree/main/imitation_learning/diffusion_pusht_rerun
- Version en Kaggle: https://www.kaggle.com/models/aytacozkan/diffusion-pusht-lerobot07-20k
- Modelo hermano con logs de Rerun: https://huggingface.co/anatolicvs/diffusion-pusht-rerun-20k
