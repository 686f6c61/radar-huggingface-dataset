# helen9975/telearms-frontback-datav9spider-rigdrv8-lora-unmasked-25pct_8gpu_b16

## Resumen

`helen9975/telearms-frontback-datav9spider-rigdrv8-lora-unmasked-25pct_8gpu_b16` es un adaptador LoRA sobre el modelo base `lerobot/pi05_base` (pi0.5), un modelo de política robótica de LeRobot para control de robots. Lo publica el usuario `helen9975` en Hugging Face el 20 de diciembre de 2026, con un tamaño de repositorio de 92,3 GB que incluye checkpoints del adaptador y pesos fusionados en varios pasos del entrenamiento.

El modelo está ajustado específicamente sobre el dataset `albagon/telearms-front-to-back-datav9-spider-rigdrv8`, orientado a manipulación bimanual con brazos YAM en el escenario TeleArms. Resuelve el problema de adaptar una política robótica general (pi0.5) a una tarea concreta de manipulación bimanual mediante fine-tuning con LoRA de rango 128, entrenado en 8 GPU con batch global 128 durante 15.296 pasos sobre el 25 % de los frames disponibles (7.831.446 frames, con un 25 % visto efectivamente).

Su relevancia es principalmente práctica para el ecosistema LeRobot: documenta de forma exhaustiva la configuración de lanzamiento, sirve como ejemplo reproducible de fine-tuning LoRA de políticas VLA en robótica y proporciona pesos fusionados intermedios para evaluar el compromiso entre pasos de entrenamiento y rendimiento. No hay métricas de rendimiento publicadas ni información de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política robótica pi0.5 (LeRobot) con adaptador LoRA; arquitectura interna no detallada en la información disponible |
| Parametros totales | No disponible (modelo base `lerobot/pi05_base`; el adaptador LoRA usa rango 128) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (dtype de entrenamiento `bfloat16`) |
| Idiomas soportados | No disponible (modelo de robótica, no de texto) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptadores LoRA y pesos fusionados en `merged/<step>`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (rango 128, alpha 128) sobre la política pi0.5 de LeRobot. El entrenamiento se realizó en 8 GPU con `batch_per_gpu=16` y batch global 128 durante 15.296 pasos, con un `fraction` de 0,25 del dataset (7.831.446 frames de entrenamiento, 25 % de datos vistos) y un `eval_split` de 0,095. La tasa de aprendizaje del LoRA fue 2,828e-4 y la del módulo completo 7,071e-5 (factor de escala 2,82843), con planificación coseno, `warmup` de 1.000 pasos, decaimiento hasta 0,2 del entrenamiento y suelo de decaimiento de 0,1. No se entrenó la visión (`train_vision=False`) y no se usó `gradient_checkpointing` ni `EMA`. Los checkpoints se guardaron cada 765 pasos y se fusionaron en los pasos 3825, 7650, 11475 y 15296.

La política trabaja con `chunk_size=50`, `n_action_steps=50` y `dtype=bfloat16`, lo que define un horizonte de predicción de 50 acciones por chunk. El entrenamiento no aplica `loss_mask` (`use_loss_mask=False` y `loss_mask=False` en la configuración de lanzamiento). El `git_tree_modified` es `True` y no se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, verificación de constitucionalidad, etc.) en la información disponible.

## Capacidades

- Generación de acciones robóticas para manipulación bimanual sobre brazos YAM en el escenario TeleArms.
- Predicción de chunks de 50 acciones (`chunk_size=50`, `n_action_steps=50`), adecuada para control a frecuencia fija.
- Fine-tuning/evaluación del modelo base pi0.5 mediante adaptadores LoRA (rango 128) y pesos fusionados.
- Compatibilidad con el ecosistema LeRobot (`lerobot` como librería).
- No se documentan capacidades de tool calling, agentes, multilingüismo, visión general, audio ni modo de razonamiento en la información disponible.

## Casos de uso

- Manipulación bimanual en el escenario TeleArms: aplicar los pesos fusionados (`merged/015296`) para controlar dos brazos YAM en las tareas de recogida y transferencia del dataset, aprovechando el ajuste específico sobre 7,8 millones de frames.
- Experimentación reproducible de fine-tuning LoRA en robótica: reutilizar la configuración de lanzamiento (`sp_25pct_8gpu_b16_unmasked`) como referencia para entrenar adaptadores sobre nuevos datasets de LeRobot con 8 GPU.
- Evaluación de trayectorias de entrenamiento: comparar los checkpoints fusionados en los pasos 3825, 7650, 11475 y 15296 para estudiar la evolución del rendimiento y elegir el punto de equilibrio.
- Investigación sobre el impacto del porcentaje de datos: el experimento ve solo el 25 % de los frames, lo que permite estudiar la relación entre fracción de datos y calidad de la política frente a entrenamientos al 100 %.
- Prototipado de integración con LeRobot: usar el adaptador y los pesos fusionados en pipelines de robots bimanuales con el formato de política pi0.5 y `n_action_steps=50`.
- Benchmark interno de políticas VLA: fijar la configuración (LoRA r=128, batch 128, 15.296 pasos, `bfloat16`, SDPA) como línea base para comparar otras arquitecturas de política en la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Entrenamiento: el autor reporta entrenamiento en 8 GPU con `batch_per_gpu=16` y 15 workers por GPU, sin `gradient_checkpointing` ni entrenamiento de la visión. No se especifica el modelo de GPU ni el tiempo total de entrenamiento.
- VRAM para inferencia: no disponible en la información proporcionada; depende del modelo base `lerobot/pi05_base` y del uso de adaptadores LoRA frente a pesos fusionados.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Despliegue: la información disponible solo referencia la librería `lerobot`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| helen9975/telearms-frontback-datav9spider-rigdrv8-lora-unmasked-25pct_8gpu_b16 | LoRA sobre pi0.5 (LeRobot) | No disponible | No publicado | No disponible | Hugging Face |
| lerobot/pi05_base | Política base pi0.5 (LeRobot) | No disponible | No disponible en esta información | No disponible | Hugging Face |
| Otras políticas de LeRobot (p. ej. pi0) | Políticas VLA para robótica | No disponible | No disponible en esta información | No disponible | Hugging Face |

## Limitaciones y advertencias

- Especialización muy estrecha: el ajuste está hecho sobre un único dataset (`albagon/telearms-front-to-back-datav9-spider-rigdrv8`) y un escenario concreto (TeleArms, brazos YAM), por lo que la transferencia a otras tareas o robots no está validada.
- Solo se han visto el 25 % de los frames durante el entrenamiento (`fraction=0.25`), lo que puede limitar la cobertura de situaciones respecto a un entrenamiento completo.
- `loss_mask` está desactivada, por lo que el entrenamiento no enmascara pérdidas en estados no supervisados.
- No hay métricas de éxito, evaluación ni benchmarks publicados que respalden el rendimiento de la política.
- Licencia no disponible: antes de un uso comercial o de redistribución hay que comprobar la licencia en el repositorio.
- Tamaño de repositorio muy grande (92,3 GB) por los múltiples checkpoints y pesos fusionados; conviene descargar solo las carpetas necesarias.
- `git_tree_modified=True` en la configuración de entrenamiento indica que el código usado difería del árbol versionado; la reproducibilidad exacta no está garantizada.
- No se documentan sesgos ni lengua/contenido, al no tratarse de un modelo generativo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/helen9975/telearms-frontback-datav9spider-rigdrv8-lora-unmasked-25pct_8gpu_b16
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset: https://huggingface.co/datasets/albagon/telearms-front-to-back-datav9-spider-rigdrv8
- Repositorio LeRobot: https://github.com/huggingface/lerobot
