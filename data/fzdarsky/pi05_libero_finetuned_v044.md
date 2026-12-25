# fzdarsky/pi05_libero_finetuned_v044

## Resumen

`fzdarsky/pi05_libero_finetuned_v044` es un checkpoint de ajuste fino del modelo Vision-Language-Action (VLA) π₀.₅ de Physical Intelligence, entrenado sobre el conjunto de tareas LIBERO y empaquetado para la librería LeRobot de Hugging Face. Lo publica el usuario fzdarsky como un fine-tune de `lerobot/pi05_libero_base`, con 3.616.757.520 parámetros en pesos completos y un repositorio de 7,5 GB en formato safetensors.

El modelo resuelve un problema concreto de robótica: mapear observaciones multimodales (imágenes de varias vistas, estado propioceptivo y, opcionalmente, una instrucción en lenguaje natural) a acciones continuas ejecutables por un manipulador. Su objetivo declarado es servir de punto de partida para ajustar sobre casos de uso propios, y su evaluación se plantea en el simulador LIBERO mediante `lerobot-eval`.

Su relevancia ahora es doble: por un lado, π₀.₅ introduce generalización a entornos abiertos mediante coentrenamiento con datos multimodales a gran escala; por otro, LeRobot ofrece una implementación abierta con la que se puede cargar, inferir y reentrenar el modelo con unas pocas líneas de código, aunque con la limitación de que solo está disponible la cabeza de acciones por flow matching.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) con cabeza de acciones por flow matching; backbone exacto no disponible |
| Parametros totales | 3.616.757.520 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los ejemplos usan bfloat16) |
| Idiomas soportados | en |
| Licencia | gemma |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo sigue el diseño π₀.₅ descrito en el paper arXiv:2504.16054: una arquitectura VLA que combina un modelo de visión-lenguaje con una cabeza de predicción de acciones continuas entrenada con el objetivo de flow matching. Las entradas son imágenes de múltiples vistas, estado propioceptivo y una instrucción opcional en lenguaje; la salida es un vector de acciones continuas. La implementación de LeRobot sigue el código de referencia de Physical Intelligence (`openpi`) para mantener compatibilidad.

El entrenamiento de este checkpoint concreto parte de `lerobot/pi05_libero_base` y se ajusta con aprendizaje por imitación sobre el dataset `HuggingFaceVLA/libero`. Los datos proceden de demostraciones, por lo que el régimen es de imitation learning y no de RL. Una advertencia explícita de la model card: solo está soportada la cabeza de acciones por flow matching; otros componentes del trabajo original (predicción de subtareas, tokenización de acciones o RL) no se publicaron aguas arriba y no están incluidos. El número de tokens de entrenamiento, la composición exacta del dataset y si hubo etapas de RLHF o DPO no están disponibles en la información proporcionada.

## Capacidades

- Generación de acciones continuas para control robótico a partir de observaciones visuales multi-vista y estado propioceptivo.
- Condicionamiento opcional por instrucción en lenguaje natural en inglés.
- Aprendizaje por imitación: soporta ajuste fino con `lerobot-train` sobre datasets propios en formato LeRobot.
- Compatibilidad con `lerobot-eval` para evaluación en el simulador LIBERO (tareas `libero_object`, entre otras).
- Inferencia paso a paso mediante `policy.select_action(batch)` con preprocesado y postprocesado de acciones.
- Entrenamiento con `policy.forward(batch)` para obtener pérdida y aplicar retropropagación.
- Control de la predicción por chunks de acción mediante parámetros de configuración (`chunk_size`, `n_action_steps`, `max_action_tokens`).
- No dispone de capacidades de chat, tool calling, razonamiento de múltiples pasos en texto, visión generalista ni audio según la información disponible.

## Casos de uso

- Manipulación robótica en simulación: evaluar y depurar políticas VLA en las tareas de LIBERO con `lerobot-eval --env.type=libero` antes de trasladarlas a hardware, adoptando el checkpoint como línea base.
- Ajuste fino para una tarea industrial concreta: partir de `lerobot/pi05_libero_base` o de este checkpoint y entrenar con demostraciones propias capturadas en un robot de laboratorio, usando `lerobot-train` con bfloat16 y checkpointing de gradiente.
- Investigación en imitación con flow matching: utilizar la cabeza de acciones como caso de estudio reproducible para comparar variantes de representación de acciones continuas.
- Generación de conjuntos de datos sintéticos de política: ejecutar la política en entornos simulados para producir trayectorias etiquetadas que alimenten entrenamientos posteriores.
- Integración en pipelines de robótica con LeRobot: cargar la política en un bucle de control en CUDA, aplicar preprocesado de observaciones y postprocesado de acciones (desnormalización) antes de enviarlas al actuador.
- Partición de tareas con instrucción en lenguaje: usar la entrada opcional de lenguaje para seleccionar entre subobjetivos en tareas de horizonte largo, siempre que la instrucción esté en inglés.
- Benchmark interno de políticas VLA: medir de forma reproducible el rendimiento de un fine-tune frente al base en el mismo conjunto de episodios de LIBERO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que el checkpoint se entrenó y evaluó en tareas LIBERO, sin cifras de éxito por tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia de orden de magnitud, 3.616.757.520 parámetros en bfloat16 (2 bytes) suponen unos 7,2 GB solo de pesos, a lo que hay que sumar el estado de la cabeza de flow matching, los tensores de visión y la caché de activaciones; el ejemplo de la model card usa `bfloat16` y `cuda`.
- GPU recomendadas: no disponible de forma explícita. El snippet oficial selecciona `cuda` si está disponible y cae a `cpu` en caso contrario; para entrenamiento con `batch_size=4` en bfloat16 se requiere una GPU con más de 16 GB de VRAM, aunque el mínimo exacto no está publicado.
- Encaje en GPU de consumo: no disponible. Con ~7,2 GB de pesos en bfloat16, tarjetas de 24 GB (por ejemplo RTX 3090 o RTX 4090) son candidatas razonables para inferencia, pero no hay mediciones oficiales.
- Opciones de despliegue: librería LeRobot (`lerobot[pi]` instalada desde Git), scripts `lerobot-train` y `lerobot-eval`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el pipeline en el Hub está marcado como `robotics` con `inference: false`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fzdarsky/pi05_libero_finetuned_v044` | 3.616.757.520 | no disponible | sin cifras publicadas | gemma | Hub, 0 descargas, 0 likes |
| `lerobot/pi05_libero_base` | no disponible | no disponible | sin cifras publicadas | no disponible | Hub (modelo base declarado) |
| `lerobot/pi05_libero_finetuned` | no disponible | no disponible | sin cifras publicadas | no disponible | Hub (citado en el snippet de la model card) |
| π₀ (Physical Intelligence, código abierto `openpi`) | no disponible | no disponible | sin cifras en la información proporcionada | no disponible | GitHub `Physical-Intelligence/openpi` |

No hay datos de rendimiento comparativo entre estos modelos en la información disponible; la única referencia explícita es que este checkpoint deriva de `lerobot/pi05_libero_base`.

## Limitaciones y advertencias

- Licencia `gemma`: es necesario revisar los términos de la Gemma License antes de cualquier uso comercial; no es una licencia permisiva tipo Apache 2.0.
- Solo está implementada la cabeza de acciones por flow matching. Características del trabajo original como predicción de subtareas, tokenización de acciones o RL no están disponibles.
- El modelo está ajustado específicamente sobre LIBERO; su generalización fuera de las tareas del conjunto no está documentada.
- Idioma: solo inglés en las instrucciones.
- Riesgo de alucinación: no disponible; en robótica el riesgo equivalente es la ejecución de una acción incorrecta, para la que no se publican tasas de fallo.
- Riesgo de sobreajuste al simulador: el checkpoint se entrenó y evaluó en LIBERO, sin evidencia publicada de transferencia a hardware real.
- El checkpoint tiene 0 descargas y 0 likes, sin resultados de benchmarks ni validaciones externas publicadas: debe tratarse como material experimental.
- El ejemplo de la model card carga `lerobot/pi05_libero_finetuned` en lugar del ID de este repositorio; hay que sustituir explícitamente `model_id` para usar este fine-tune.
- El pipeline está marcado con `inference: false` en el Hub, lo que indica que no hay widget de inferencia disponible.
- Los tamaños de chunk y pasos de acción influyen directamente en el comportamiento del control; conviene fijarlos y documentarlos antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fzdarsky/pi05_libero_finetuned_v044
- Paper π₀.₅: https://huggingface.co/papers/2504.16054
- Implementación de referencia: https://github.com/Physical-Intelligence/openpi
- Librería LeRobot: https://github.com/huggingface/lerobot
- Documentación de instalación de LeRobot: https://huggingface.co/docs/lerobot/installation
- Dataset LIBERO: https://huggingface.co/datasets/HuggingFaceVLA/libero
- Modelo base: https://huggingface.co/lerobot/pi05_libero_base
