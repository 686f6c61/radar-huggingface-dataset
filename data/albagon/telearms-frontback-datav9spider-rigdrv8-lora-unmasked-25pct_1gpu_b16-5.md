# albagon/telearms-frontback-datav9spider-rigdrv8-lora-unmasked-25pct_1gpu_b16-5

## Resumen

`albagon/telearms-frontback-datav9spider-rigdrv8-lora-unmasked-25pct_1gpu_b16-5` es un adaptador LoRA de π0.5 (pi0.5), el modelo de política visión-lenguaje-acción (VLA) de Physical Intelligence publicado en LeRobot, afinado por el usuario `albagon` sobre datos bimanuales de TeleArms YAM. El adaptador se ha entrenado como política de control robótico: recibe observaciones visuales y estado propioceptivo del robot y predice secuencias de acciones (*action chunks*) de hasta 50 pasos.

El interés de esta ficha es acotado: no es un modelo de lenguaje generalista ni un lanzamiento oficial, sino un experimento de *fine-tuning* reproducible que documenta sus hiperparámetros de forma exhaustiva (launcher, dataset, revisión, *steps*, *merged checkpoints*). El repositorio pesa 86,8 GB porque incluye tanto los adaptadores LoRA por checkpoint como los pesos fusionados (`merged`) en cuatro pasos concretos.

Se trata de un artefacto con cero descargas y cero *likes* en el momento de la consulta, con licencia y idiomas no declarados, por lo que cualquier evaluación de producción debe pasar por verificar la licencia del modelo base y la del conjunto de datos antes de reutilizarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política VLA pi0.5 (modelo base `lerobot/pi05_base`) con adaptadores LoRA |
| Parametros totales | no disponible (el modelo card no publica el recuento total; los adaptadores LoRA usan r=128, alpha=128) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en el model card (la política predice *chunks* de 50 acciones, `chunk_size=50`, `n_action_steps=50`) |
| Tipos de cuantizacion | no disponible (el entrenamiento se realizó en `bfloat16`; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponible (la salida es acción motora, no texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores LoRA y pesos fusionados en `merged/<step>`) |

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA sobre `lerobot/pi05_base`, la política VLA de π0.5 cargada a través de la librería `lerobot`. La configuración de entrenamiento (resuelta por el *launcher* y guardada al inicio de la ejecución) indica LoRA con rango 128 y alpha 128, tasa de aprendizaje específica de LoRA de 1e-4 y `global_batch` de 16 repeticiones sobre una única GPU, con `sdpa` como mecanismo de atención y `grad_checkpointing` desactivado. La visión permanece congelada (`train_vision: False`), un detalle clave: solo se adaptan módulos de atención/proyección, no el encoder visual.

Los datos proceden del repositorio `albagon/telearms-front-to-back-datav9-spider-rigdrv8` (revisión `bdd8fce9cabbeae73cef78835c3d4bdb072ee4db`), con una fracción de entrenamiento del 25 % (`fraction: 0.25`), `train_frames: 7.831.446` y un `eval_split` del 9,54 % de las muestras. Se ejecutaron 122.367 pasos de optimización con programación de learning rate coseno (`decay_frac: 0.2`, `decay_floor: 0.1`, `warmup_steps: 1000`, decaimiento hasta 2.5e-6), sin EMA (`ema: 0.0`) y sin `loss_mask` (`use_loss_mask: False`). Los checkpoints se guardan cada 6.119 pasos y hay cuatro pesos fusionados (`merged`) en los pasos 30595, 61190, 91785 y 122367. No se documenta retroalimentación humana (RLHF o DPO) ni datos de preentrenamiento en esta ficha, dado que el preentrenamiento pertenece a π0.5 y no a este adaptador.

## Capacidades

- Generación de acciones de control robótico (*action chunks* de hasta 50 pasos) condicionada por observación visual y estado del robot.
- Control bimanual en el entorno TeleArms YAM aparentemente orientado a manipulaciones "front to back" (el nombre del run indica `frontback_datav9spider_rigdrv8`).
- Inferencia dentro del pipeline de LeRobot (`library_name: lerobot`), con integración directa en la API de políticas de la librería.
- No se declaran capacidades de generación de texto, razonamiento verbal, tool calling, multimodalidad de texto ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Validación de políticas bimanuales en banco de pruebas: cargar `merged/122367` en LeRobot y ejecutar el entorno de simulación o robot YAM para medir tasas de éxito, por ejemplo sobre tareas de manipulación "front to back".
- Reproducción experimental de ajustes LoRA: el model card expone la configuración exacta (r=128, lr 1e-4, batch 16, 25 % de datos, 122 367 pasos) y los checkpoints intermedios, lo que permite reproducir o reanudar el experimento.
- Comparación de variantes de entrenamiento: al existir cuatro puntos de fusión (`merged/030595` a `merged/122367`), se puede trazar la curva de mejora con el paso de entrenamiento en el mismo dataset.
- Investigación sobre adaptadores de bajo rango en VLA: con solo el 25 % de los *frames* (7,83 millones) se puede estudiar el compromiso entre cobertura de datos y precisión de la política.
- *Fine-tuning* posterior sobre nuevos subconjuntos de TeleArms: el adaptador LoRA sirve como inicialización de bajo coste computacional para nuevas tareas del mismo robot, sin reentrenar el backbone visual.
- Integración en un pipeline de evaluación de robots: el uso de `safetensors` y de la interfaz estándar de LeRobot facilita cargar los pesos en un entorno de inferencia controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 86,8 GB e incluye adaptadores LoRA para cada checkpoint y cuatro conjuntos de pesos fusionados en `merged/<step>`; no se indica el tamaño de un único conjunto de pesos.
- El entrenamiento se realizó en una sola GPU (`gpus: 1`, `batch_per_gpu: 16`) con `policy.dtype: bfloat16`; no se especifica el modelo de GPU utilizado.
- No se proporciona VRAM mínima recomendada, su huella exacta en memoria ni requisitos de GPU para inferencia.
- Opciones de despliegue: la librería indicada es `lerobot`; no se documentan exportaciones a GGUF, vLLM, TGI, Ollama o llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| albagon/telearms-frontback-datav9spider-rigdrv8-lora-unmasked-25pct_1gpu_b16-5 | LoRA sobre pi0.5 (VLA) | no disponible (LoRA r=128) | no disponible | no disponible | Hugging Face (0 descargas) |
| lerobot/pi05_base | VLA pi0.5, base de este adaptador | no disponible en la informacion | no disponible | no disponible | Hugging Face (modelo base citado) |
| albagon/telearms-front-to-back-datav9-spider-rigdrv8 | Dataset de entrenamiento asociado | n/a | n/a | no disponible | Hugging Face (dataset) |

No se han proporcionado datos de benchmarks ni resultados comparativos frente a otros modelos de robótica, por lo que no es posible ofrecer comparativas de rendimiento más allá del modelo base y el dataset referenciados en el model card.

## Limitaciones y advertencias

- Licencia no disponible: antes de cualquier uso comercial o publicación debe verificarse la licencia de `lerobot/pi05_base` y la del dataset `albagon/telearms-front-to-back-datav9-spider-rigdrv8`.
- El modelo está especializado en el robot TeleArms YAM y en un dataset concreto; no se han documentado comprobaciones de generalización a otras tareas, otros robots u otras condiciones de sensor.
- La visión permanece congelada (`train_vision: False`), lo que limita la adaptación del modelo a cambios de apariencia, iluminación o cámara no presentes en el dataset de entrenamiento.
- Se ha usado solo el 25 % de los datos (`fraction: 0.25`), lo que puede provocar menor cobertura que un ajuste completo.
- No se han publicado métricas de éxito, benchmarks, ni números de error; no hay evidencia pública de tasas de éxito en tareas.
- El repositorio es de 86,8 GB, un consumo relevante para almacenamiento y transferencia aunque solo se necesite un conjunto de pesos.
- No se documentan limitaciones de idioma, sesgos ni riesgos de alucinación; en un modelo de acción, la analogía aplicable es el riesgo de ejecutar trayectorias fuera de distribución.
- El estado del repositorio indica 0 descargas y 0 *likes*; se trata de un artefacto experimental sin validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/albagon/telearms-frontback-datav9spider-rigdrv8-lora-unmasked-25pct_1gpu_b16-5
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset referenciado en el model card (ID): `albagon/telearms-front-to-back-datav9-spider-rigdrv8` (sin URL directa en la informacion proporcionada)
- Paper, blog, repositorio de código o demo adicionales: no disponibles en la informacion proporcionada.
