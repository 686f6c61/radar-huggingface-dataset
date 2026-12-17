# armnet/diffusion_so101_insert_gear_in_gripper

## Resumen

`armnet/diffusion_so101_insert_gear_in_gripper` es un bundle de checkpoints de política robótica entrenada con el framework LeRobot (v0.5.1) para la tarea de inserción de una pieza en el gripper sobre el robot SO-101. No es un modelo de lenguaje: es un modelo de difusión para control robótico (Diffusion Policy) que genera secuencias de acciones a partir de observaciones visuales y de estado del robot. Lo publica el usuario `armnet` como baseline de RoboBuilderBench.

El modelo se entrena sobre el dataset `armnet/so101_insert_gear_in_gripper` (commit `42e271c25c30d934449c4acf73af96c48ff86b6f`) y el repositorio contiene cinco checkpoints intermedios (pasos 4.000, 8.000, 12.000, 16.000 y 20.000), siendo el de 20.000 el final. El entrenamiento se realizó con una única GPU NVIDIA GH200 de 120 GB durante 1 h 53 min 21 s.

Su relevancia es acotada: se trata de un artefacto de benchmark reproducible para evaluar políticas de imitación en manipulación robótica, con receta de entrenamiento y curva de pérdida documentadas, y no de un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot `DiffusionPolicy`), encoder visual ResNet18 (ImageNet1K V1) por cámara |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de predicción `horizon=64`, `n_action_steps=32`, `n_obs_steps=2` |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no aplica (modelo de control robótico) |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpetas `checkpoint-*/pretrained_model/model.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue la receta de Diffusion Policy implementada en `lerobot==0.5.1`, con un parche para resolución heterogénea de cámaras. La entrada visual se procesa con `ResNet18_Weights.IMAGENET1K_V1`, con `resize_shape=[576, 1024]`, `crop_shape=null`, `use_separate_rgb_encoder_per_camera=true` y `use_group_norm=false`. El robot SO-101 aporta 6 dimensiones de acción a 30 Hz con vistas cenital y de muñeca (`top / wrist`).

La optimización usó `steps=20000`, `batch_size=32`, `optimizer_lr=1e-4`, `scheduler_warmup_steps=500`, `seed=1000` y `num_inference_steps=50` en inferencia. La pérdida converge de 0,456 (paso 200) a 0,004 (paso 20.000, época 20,90), con norma de gradiente decreciente (0,233 en el paso 6.000; 0,089 en el 20.000). El repositorio incluye `TRAINING_LOG.md`, `CHECKPOINT_MANIFEST.json` y una utilidad `verify-checkpoint` para comprobar la integridad de los archivos descargados.

## Capacidades

- Generación de acciones robóticas de 6 dimensiones a 30 Hz condicionadas por observaciones visuales (cámaras top y wrist) y de estado.
- Política de imitación por difusión con predicción de secuencias de acciones (`n_action_steps=32` sobre horizonte 64).
- Codificación visual independiente por cámara mediante ResNet18 preentrenado en ImageNet.
- Ejecución de la tarea específica `insert_gear_in_gripper` sobre el robot SO-101.
- No dispone de generación de texto, razonamiento simbólico, tool calling, capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Evaluación de baselines en RoboBuilderBench: el bundle sirve como referencia reproducible para comparar políticas de imitación en la tarea `so101_insert_gear_in_gripper` con la misma receta y dataset.
- Investigación en Diffusion Policy: los cinco checkpoints permiten analizar la evolución de la política a lo largo del entrenamiento (pasos 4.000 a 20.000) y estudiar el efecto del número de pasos en el rendimiento.
- Reproducción de experimentos de manipulación: la receta completa (hiperparámetros, semilla, hardware) permite replicar el entrenamiento en una GH200 o hardware equivalente.
- Desarrollo de pipelines de robótica con LeRobot: el checkpoint se integra directamente en `lerobot==0.5.1` para ejecutar inferencia sobre el robot SO-101 en laboratorio.
- Selección de checkpoint para despliegue: comparar los checkpoints intermedios frente al final (paso 20.000) para decidir cuál ofrece mejor equilibrio entre precisión y coste de inferencia.
- Auditoría de integridad de artefactos: el manifiesto `CHECKPOINT_MANIFEST.json` y `verify-checkpoint` permiten validar descargas en entornos de CI o almacenamiento interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 5,6 GB repartido en cinco checkpoints, por lo que cada checkpoint individual ocupa del orden de 1 GB o menos.
- GPU de entrenamiento documentada: 1x NVIDIA GH200 120 GB (1 h 53 min 21 s para 20.000 pasos).
- GPU recomendadas para inferencia: no disponible; por el tamaño del modelo (ResNet18 + Diffusion Policy) es plausible ejecutar en GPU consumer, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: `lerobot==0.5.1` (framework de entrenamiento e inferencia); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la inferencia usa `num_inference_steps=50` y el control opera a 30 Hz, pero no se reportan tiempos medidos.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros modelos comparables en la información recibida.

## Limitaciones y advertencias

- Licencia no especificada: no se indica licencia en la model card ni en los metadatos, por lo que el uso comercial queda sin aclarar.
- Modelo específico de tarea: solo cubre `insert_gear_in_gripper` sobre SO-101; no es transferible a otras tareas sin reentrenamiento.
- Dependencia de versión: la receta fija `lerobot==0.5.1` y un parche de resolución heterogénea de cámaras; versiones distintas del framework pueden no reproducir el comportamiento.
- Dependencia del dataset: el rendimiento está ligado al dataset `armnet/so101_insert_gear_in_gripper` en un commit concreto; cambios en el dataset invalidan la comparación.
- Sin métricas de éxito publicadas: no hay tasas de éxito ni benchmarks de la tarea, solo la curva de pérdida de entrenamiento.
- Sin datos de sesgo ni de alucinación aplicables, pero tampoco evaluación de robustez ante cambios de iluminación, cámara o posición inicial.
- El repositorio contiene cinco checkpoints; es necesario seleccionar explícitamente cuál se despliega y verificar la integridad con `verify-checkpoint`.

## Enlaces

- Hugging Face: https://huggingface.co/armnet/diffusion_so101_insert_gear_in_gripper
- Dataset: `armnet/so101_insert_gear_in_gripper` (commit `42e271c25c30d934449c4acf73af96c48ff86b6f`)
- W&B run: https://wandb.ai/pravsels/lerobot-rbb-diffusion/runs/38n46ie9
