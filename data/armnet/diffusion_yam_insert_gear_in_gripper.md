# armnet/diffusion_yam_insert_gear_in_gripper

## Resumen

`armnet/diffusion_yam_insert_gear_in_gripper` es un paquete de checkpoints de política de difusión (Diffusion Policy) entrenado con LeRobot 0.5.1 para la tarea robótica bimanual `insert_gear_in_gripper` sobre el robot YAM de 14 grados de libertad y 20 Hz. Lo publica el usuario `armnet` como baseline del benchmark RoboBuilderBench, con observaciones de tres cámaras (vista superior, muñeca izquierda y muñeca derecha) y salidas de acción de 14 dimensiones.

El modelo no es un modelo de lenguaje: es un controlador visuomotor que, dado un histórico de observaciones (imágenes de las tres cámaras y estado del robot), predice una secuencia de acciones para insertar un engranaje en una pinza. Se entrena con pérdida de difusión sobre trayectorias de demostración del dataset `fanqi-robo/insert_gear_in_gripper`.

Su relevancia es acotada: sirve como referencia reproducible para comparar políticas en RoboBuilderBench y como ejemplo de receta de entrenamiento completa (hiperparámetros, log de pérdida, manifiesto de integridad de checkpoints). El repositorio ocupa 5,9 GB e incluye cinco checkpoints intermedios y finales (pasos 4.000 a 20.000).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.5.1) con codificador visual ResNet18 preentrenado en ImageNet (`IMAGENET1K_V1`), un codificador RGB separado por cámara |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación `n_obs_steps=2`, horizonte de predicción `horizon=64`, `n_action_steps=32` |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo visuomotor, sin entrada ni salida de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors` dentro de cada `checkpoint-XXXXXX/pretrained_model`), más configuraciones y procesadores de LeRobot |
| Entrada | 3 cámaras RGB (`top`, `left_wrist`, `right_wrist`) redimensionadas a 576x1024, más estado del robot de 14-D |
| Salida | acciones de 14-D a 20 Hz |
| Pasos de inferencia | 50 (`num_inference_steps=50`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema de Diffusion Policy: un codificador visual ResNet18 por cámara (con `use_separate_rgb_encoder_per_camera=true` y `use_group_norm=false`) que extrae características de las imágenes de las tres vistas, y un cabezal de difusión que genera una secuencia de acciones de horizonte 64 condicionada por las observaciones de los dos últimos pasos (`n_obs_steps=2`). En inferencia se ejecutan 32 pasos de acción (`n_action_steps=32`) y 50 pasos de denoising.

El entrenamiento se realizó con `lerobot==0.5.1` sobre el dataset `fanqi-robo/insert_gear_in_gripper` (commit `acdc9ac82e45db2c421c242e41ef8ef0fe549b31`), durante 20.000 pasos con `batch_size=32`, `optimizer_lr=1e-4`, `scheduler_warmup_steps=500`, `seed=1000` y una única GPU NVIDIA GH200 de 120 GB en 2 h 41 min 53 s. La pérdida de difusión desciende de forma monótona con un schedule coseno: 0,662 en el paso 200, 0,032 en el 1.000, 0,014 en el 4.000, 0,009 en el 8.000, 0,007 en el 12.000 y 0,004 en los pasos 16.000 y 20.000 (época 23,51), con norma de gradiente bajando de 0,673 a 0,071 sin inestabilidades reportadas.

## Capacidades

- Generación de trayectorias de acción de 14-D para control bimanual a 20 Hz.
- Percepción visual multi-cámara: procesa simultáneamente vistas superior, muñeca izquierda y muñeca derecha con codificadores separados.
- Política condicionada por observaciones recientes (`n_obs_steps=2`) con planificación de horizonte corto (64 pasos) y ejecución en bloques de 32 acciones.
- Específica de una única tarea: inserción de un engranaje en una pinza (`insert_gear_in_gripper`).
- No soporta tool calling, agentes, razonamiento multi-paso simbólico ni capacidades multilingües: no es un modelo de lenguaje.
- No se documenta modo de pensamiento, visión general fuera de las cámaras del robot, audio ni otras modalidades.

## Casos de uso

- Baseline de benchmark en RoboBuilderBench: usar `checkpoint-020000` como referencia de rendimiento para comparar nuevas políticas en la tarea `insert_gear_in_gripper` bajo las mismas condiciones de observación y acción.
- Investigación en imitación robótica: reproducir la receta de entrenamiento (LeRobot 0.5.1, Diffusion Policy, ResNet18 por cámara) para estudiar el efecto de hiperparámetros como `horizon`, `n_action_steps` o `num_inference_steps` en tareas de inserción.
- Estudio de convergencia y currículos de checkpoints: los cinco checkpoints intermedios (4.000 a 20.000 pasos) permiten analizar cómo evoluciona la calidad de la política con el número de pasos y la pérdida de difusión.
- Evaluación de robustez visual: al usar tres cámaras con codificadores separados, el modelo sirve para probar sensibilidad a oclusiones o cambios de iluminación en vistas de muñeca frente a la vista superior.
- Integración en pipelines de robótica con LeRobot: cargar el `pretrained_model` de cada checkpoint en LeRobot y ejecutarlo sobre el robot YAM de 14-D a 20 Hz para validar la cadena completa de despliegue.
- Referencia para transferencia entre tareas: partir de este checkpoint como inicialización y ajustar con demostraciones de otras tareas de inserción o ensamblaje bimanual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la progresión de la pérdida de entrenamiento:

| Paso | Pérdida | Norma de gradiente |
|---:|---:|---:|
| 200 | 0,662 | no disponible |
| 1.000 | 0,032 | 0,673 |
| 4.000 | 0,014 | 0,249 |
| 8.000 | 0,009 | 0,161 |
| 12.000 | 0,007 | 0,130 |
| 16.000 | 0,004 | 0,098 |
| 20.000 | 0,004 | 0,071 |

No hay tasas de éxito, métricas de evaluación en entorno real ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio completo ocupa 5,9 GB con cinco checkpoints; cada checkpoint individual debería ser una fracción de ese tamaño, pero no se detalla.
- Entrenamiento: se realizó en 1x NVIDIA GH200 de 120 GB durante 2 h 41 min 53 s con `batch_size=32`. No se reporta el consumo de memoria.
- GPU recomendadas: no disponible. Por el tamaño del codificador (ResNet18 por cámara) y el cabezal de difusión, es plausible que quepa en GPUs de consumo, pero no hay datos confirmados.
- Opciones de despliegue: LeRobot 0.5.1 (`DiffusionPolicy`) es el framework documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo visuomotor).
- Latencia y throughput: no disponibles. Se conoce `num_inference_steps=50` y la frecuencia de control de 20 Hz del robot, pero no se reporta latencia medida.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la información proporcionada. Como referencia cualitativa, el propio repositorio se declara baseline de RoboBuilderBench, lo que implica que existen o existirán otras políticas evaluadas en la misma tarea, pero no se incluyen sus resultados ni especificaciones.

| Modelo | Parámetros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `armnet/diffusion_yam_insert_gear_in_gripper` | no disponible | `horizon=64`, `n_action_steps=32`, `n_obs_steps=2` | pérdida final 0,004; sin tasa de éxito publicada | no disponible | Hugging Face, 5,9 GB |
| Otras políticas de RoboBuilderBench | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo específico de una sola tarea (`insert_gear_in_gripper`) y de un robot concreto (YAM bimanual de 14-D a 20 Hz); no generaliza a otras tareas ni morfologías sin reentrenamiento.
- Licencia no especificada: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Sin métricas de evaluación en entorno real: la pérdida de entrenamiento de 0,004 no garantiza tasa de éxito en el robot físico.
- Riesgo de sobreajuste al dataset `fanqi-robo/insert_gear_in_gripper` y a las condiciones de cámara e iluminación de la recogida de datos.
- Dependencia de la versión de LeRobot (`0.5.1`) y de la configuración exacta de procesadores y normalización incluida en cada checkpoint; cargar los pesos fuera de ese entorno puede romper la reproducibilidad.
- Requiere las tres cámaras configuradas (top, left_wrist, right_wrist) con la resolución esperada (576x1024); faltar una vista o cambiar la resolución degrada la política.
- El repositorio incluye cinco checkpoints; usar el checkpoint final (`checkpoint-020000`) salvo que se justifique otro. Verificar la integridad con `verify-checkpoint` frente a `CHECKPOINT_MANIFEST.json` tras la descarga.
- Sin información sobre sesgos, robustez a perturbaciones ni comportamiento fuera de distribución.

## Enlaces

- Hugging Face: https://huggingface.co/armnet/diffusion_yam_insert_gear_in_gripper
- Run de W&B del entrenamiento: https://wandb.ai/pravsels/lerobot-rbb-diffusion/runs/yt5xr098
- Dataset citado: `fanqi-robo/insert_gear_in_gripper` (commit `acdc9ac82e45db2c421c242e41ef8ef0fe549b31`), referenciado en la model card; no se proporciona URL directa.
- Framework: LeRobot 0.5.1, referenciado en la model card; no se proporciona URL directa.
- No se han encontrado en la información disponible enlaces a paper, blog, repositorio de código ni demo.
