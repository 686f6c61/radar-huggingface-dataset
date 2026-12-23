# kiteml/v1-tray-pick-place-pi0

## Resumen

`kiteml/v1-tray-pick-place-pi0` es un checkpoint de política robótica basado en π0 (pi0), el modelo vision-language-action de Physical Intelligence, afinado por Kite (kiteml) sobre el conjunto de datos `kiteml2/so101-pickup-tray` para la tarea de recoger y colocar una bandeja con un brazo robótico SO-101. Parte de los pesos de `lerobot/pi0_base` y se distribuye en formato LeRobot, con 4.028.019.472 parámetros en el repositorio (17,8 GB).

El modelo resuelve el problema de mapear observaciones multimodales (estado articular de 6 dimensiones y dos cámaras RGB de 480×640, superior y de pinza) a una acción continua de 6 dimensiones, lo que permite ejecutar una política de manipulación de un solo brazo sin ingeniería de control específica por tarea. Es relevante porque demuestra el flujo de trabajo de ajuste fino de un modelo fundacional de robótica sobre hardware de bajo coste (SO-101) y datos propios, un patrón cada vez más habitual para prototipado rápido en laboratorios y startups.

El entrenamiento se realizó durante 20.000 pasos con tamaño de lote 2. No se publica tasa de éxito del checkpoint, por lo que su rendimiento real en la tarea debe validarse antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política vision-language-action π0 (basada en transformer con flujo de acciones); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 4.028.019.472 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica; no aplica como modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato LeRobot) |
| Entrada | `observation.state` (6), `observation.images.top` (3×480×640), `observation.images.gripper` (3×480×640) |
| Salida | `action` (6) |
| Librería | lerobot |
| Pipeline | robotics |
| Modelo base | lerobot/pi0_base |
| Dataset de entrenamiento | kiteml2/so101-pickup-tray |
| Pasos de entrenamiento | 20.000 |
| Tamaño de lote | 2 |
| Tamaño del repositorio | 17,8 GB |

## Arquitectura y entrenamiento

El checkpoint deriva de π0, presentado en el artículo arXiv:2410.24164, una política fundacional de robótica que combina un modelo de visión-lenguaje con un cabezal de generación de acciones mediante flow matching. La información proporcionada no detalla la configuración interna (número de capas, dimensión de embeddings, mecanismo de atención ni parámetros activos), por lo que esos datos deben consultarse en el artículo y en la model card de `lerobot/pi0_base`.

El ajuste fino se realizó sobre el dataset `kiteml2/so101-pickup-tray` durante 20.000 pasos con lote de tamaño 2, partiendo de `lerobot/pi0_base`. Las entradas son el estado articular de 6 dimensiones del brazo SO-101 y dos vistas RGB de 480×640 (cámara superior y cámara de pinza); la salida es un vector de acción de 6 dimensiones. No se indica en la información disponible si hubo aumento de datos, congelación de capas, RLHF/DPO ni ninguna otra técnica de entrenamiento.

## Capacidades

- Generación de acciones continuas de 6 dimensiones para control de un brazo robótico SO-101.
- Fusión de estado articular y dos cámaras RGB (superior y de pinza) en una única política de extremo a extremo.
- Ejecución de la tarea específica de recoger y colocar una bandeja (pick and place) para la que fue ajustado.
- Integración con el ecosistema LeRobot: carga mediante `get_policy_class("pi0").from_pretrained` y preprocesadores/postprocesadores asociados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo ni modos de pensamiento; se trata de una política de control robótico, no de un modelo conversacional.

## Casos de uso

- Automatización de pick and place en laboratorio: el modelo recibe el estado del brazo SO-101 y las dos vistas de cámara y devuelve la acción de 6 dimensiones para recoger y depositar una bandeja, lo que permite prototipar una celda de manipulación sin programar trayectorias a mano.
- Base para ajuste fino adicional: al partir de `lerobot/pi0_base` y estar entrenado con LeRobot, sirve como punto de partida para reentrenar con nuevos datasets de tareas similares usando el flujo de Kite o LeRobot.
- Evaluación de hardware de bajo coste: útil para validar si un brazo SO-101 con dos cámaras RGB es suficiente para una tarea de manipulación concreta antes de invertir en hardware más caro.
- Docencia e investigación en robótica: ejemplo reproducible de ajuste fino de una política fundacional con 20.000 pasos y lote 2, adecuado para estudiar el efecto del tamaño de dataset y del número de pasos en el rendimiento.
- Generación de datos sintéticos de demostración: ejecutando la política en simulación o en banco de pruebas se pueden recoger trayectorias adicionales para ampliar el dataset `kiteml2/so101-pickup-tray`.
- Integración en pipelines de LeRobot: el checkpoint se carga con la API estándar de políticas de LeRobot, por lo que puede insertarse en scripts de evaluación o en bucles de control existentes sin adaptadores personalizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publica tasa de éxito para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 4.028 millones de parámetros en precisión de 16 bits requiere del orden de 8 GB solo para pesos, más memoria para las dos imágenes de 480×640 y los búferes de inferencia; en cuantización de 8 bits bajaría a unos 4 GB, pero no se confirma que existan pesos cuantizados para este checkpoint.
- GPU recomendadas: no disponibles. Por tamaño, cabría esperar que funcione en GPUs de consumo con 12-24 GB (por ejemplo, RTX 3090 o RTX 4090) en fp16, y en GPUs de datacenter (A100, H100) para entrenamiento o inferencia de baja latencia, pero son estimaciones no verificadas en la información disponible.
- Cabe en GPU de consumo: probablemente sí en modelos con 16 GB o más en fp16, aunque no se confirma.
- Opciones de despliegue: LeRobot (librería oficial indicada en la model card). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que además no son adecuados para políticas de acción robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kiteml/v1-tray-pick-place-pi0 | 4.028.019.472 | no disponible | no publicado | no disponible | Hugging Face (LeRobot) |
| lerobot/pi0_base | no disponible en la información proporcionada | no disponible | no disponible | no disponible | Hugging Face (LeRobot) |
| Otras políticas LeRobot ajustadas para SO-101 | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa posible es con `lerobot/pi0_base`, del que este checkpoint es un ajuste fino; la información proporcionada no incluye métricas de ninguno de los dos, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- No se publica tasa de éxito ni métricas de evaluación: el rendimiento real en la tarea de recoger y colocar la bandeja es desconocido y debe medirse antes de usarlo.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de desplegarlo en producción.
- Modelo especializado: está ajustado para una tarea concreta (bandeja, brazo SO-101, configuración de dos cámaras); no se espera que generalice a otras tareas, objetos o morfologías sin reentrenamiento.
- Dependencia de la configuración de sensores: las entradas están fijadas a estado de 6 dimensiones y dos imágenes de 480×640; cambios en cámaras, calibración o resolución pueden degradar el comportamiento.
- Riesgo de alucinación en el sentido de acciones incorrectas: como toda política aprendida por imitación, puede producir trayectorias fuera de distribución ante objetos, iluminación o posiciones no vistas en el dataset.
- Entrenamiento con lote pequeño (2) y 20.000 pasos: puede limitar la diversidad efectiva de las actualizaciones; no hay información sobre regularización ni validación.
- Sin información sobre sesgos, idiomas ni limitaciones de contexto, al no ser un modelo de lenguaje.
- El repositorio ocupa 17,8 GB, lo que implica requisitos de almacenamiento y descarga considerables para pruebas rápidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteml/v1-tray-pick-place-pi0
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Dataset de entrenamiento: https://huggingface.co/datasets/kiteml2/so101-pickup-tray
- Artículo π0 (arXiv:2410.24164): https://huggingface.co/papers/2410.24164
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Documentación de Kite para entrenamiento: https://docs.kiteml.com/platform-api/training-runs
- Kite: https://kiteml.com
