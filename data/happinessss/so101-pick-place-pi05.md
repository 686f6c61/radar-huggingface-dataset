# happinessss/so101-pick-place-pi05

## Resumen

SO-101 pick and place · π₀.₅ es un checkpoint de política robótica (vision-language-action) obtenido por fine-tuning del modelo base `lerobot/pi05_base` sobre 50 demostraciones de una tarea concreta de recogida y colocación en mesa con un brazo seguidor SO-101. Lo desarrolla el usuario de Hugging Face `happinessss` y se publica bajo la licencia Gemma, ya que π₀.₅ deriva de un modelo Gemma modificado. No es un modelo de lenguaje general: es una política de imitación que consume dos vistas RGB de 640 × 480 (cámara superior y de muñeca) y un estado medido de seis dimensiones, y emite una secuencia de 50 objetivos absolutos de posición articular.

El modelo resuelve un problema muy acotado: controlar de extremo a extremo un brazo SO-101 en una tarea de pick-and-place sobre una caja de almacenamiento. Su relevancia es práctica para quien quiera reproducir o adaptar un pipeline de LeRobot con π₀.₅ en hardware de bajo coste, más que como modelo de propósito general. El repositorio pesa 16,6 GB e incluye el checkpoint completo en float32 (4.143.404.816 parámetros), además de configuración, preprocesadores y tokenizador.

La ficha se basa exclusivamente en la información publicada en la model card y en los metadatos del repositorio; cualquier dato no presente ahí se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política vision-language-action π₀.₅ (LeRobot), derivada de Gemma; encoder de visión congelado durante el entrenamiento |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (usa una sola observación por inferencia) |
| Tipos de cuantizacion | no disponible (el repositorio contiene el checkpoint completo en float32) |
| Idiomas soportados | no disponible (instrucción de tarea en inglés, cadena exacta fijada por el autor) |
| Licencia | Gemma (Gemma Terms of Use y Prohibited Use Policy) |
| Formato de pesos | safetensors (`model.safetensors`), float32 |

## Arquitectura y entrenamiento

Se trata de una política π₀.₅ de LeRobot construida sobre un backbone derivado de Gemma, con un encoder de visión que permaneció congelado durante el fine-tuning. La política procesa una única observación compuesta por dos vistas RGB de 640 × 480 (superior y de muñeca) y un vector de estado medido de seis dimensiones, y genera *action chunks* de 50 pasos mediante integración de flujo con 10 pasos. La salida es una posición articular absoluta en el orden shoulder pan, shoulder lift, elbow flex, wrist flex, wrist roll y gripper, con el brazo en grados y el gripper en porcentaje de apertura.

El entrenamiento es de imitación supervisada sobre 50 demostraciones de doble cámara del dataset `happinessss/so101-pick-place` (vista `pi05-trimstart-en`), reconstruida a partir de trayectorias recortadas y del prompt de despliegue. La normalización de estado y acción usa cuantiles. El preprocesador incluido remapea las cámaras superior y de muñeca a las claves RGB base y left-wrist. No se documentan número de tokens de entrenamiento, composición del dataset más allá de las 50 demostraciones, ni fases de RLHF o DPO.

## Capacidades

- Control robótico de pick-and-place: genera objetivos de posición articular para un brazo SO-101 en una tarea concreta de mesa.
- Percepción visual dual: consume simultáneamente una vista superior y una vista de muñeca a 640 × 480.
- Fusión de estado medido: integra un vector de estado de seis dimensiones junto con la instrucción textual de tarea.
- Generación de secuencias de acción: produce *action chunks* de 50 pasos con 10 pasos de integración de flujo.
- Condicionamiento por instrucción: usa la cadena exacta `pick up the object and put it in the storage box` como campo `task`.
- Integración con LeRobot: compatible con la implementación de políticas de LeRobot 0.6.2, PyTorch 2.7.1 y Transformers 5.5.4.
- No se documentan capacidades de tool calling, agentes multi-paso, matemáticas, código ni multimodalidad más allá de la visión robótica.

## Casos de uso

- Reproducción de un pipeline de imitación con π₀.₅: sirve como referencia funcional para cargar un checkpoint π₀.₅ con LeRobot, con el patrón de carga probado por el autor (configuración, pre/post-procesadores y `load_model`).
- Investigación en manipulación de bajo coste: permite estudiar el comportamiento de una política VLA sobre un brazo SO-101 en una tarea de mesa acotada, con dos cámaras y estado articular.
- Evaluación de normalización por cuantiles: el checkpoint incluye los ficheros de normalización, útil para analizar cómo afecta la normalización de estado y acción a la estabilidad de las predicciones.
- Base para fine-tuning posterior: al derivar de `lerobot/pi05_base`, puede servir como punto de partida para adaptar la política a variantes de la misma tarea o a otros objetos y cajas.
- Validación de compatibilidad de versiones: útil para comprobar el funcionamiento conjunto de LeRobot 0.6.2, PyTorch 2.7.1 y Transformers 5.5.4 en un entorno de inferencia robótica.
- Docencia y demostraciones: adecuado para mostrar de extremo a extremo el flujo de datos (dos cámaras, estado, instrucción) y la salida de 50 × 6 valores finitos en un laboratorio.
- Pruebas de integración offline: el autor documenta una comprobación offline con una observación del dataset recortado para verificar compatibilidad de entrada y salida, sin estimar éxito de tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la comprobación offline realizada mide compatibilidad de entrada y salida y no proporciona ninguna estimación de éxito en la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint completo en float32 ocupa unos 16,6 GB, por lo que la carga en precisión nativa requiere al menos esa cantidad de memoria más el overhead del runtime.
- GPU recomendadas: no disponibles en la información proporcionada; el autor solo indica que el patrón de carga se probó en su máquina de inferencia con `policy.to("cuda")`.
- ¿Cabe en GPU de consumo? No confirmado. Con 4.143 millones de parámetros en float32, un despliegue en 16 bits reduciría el peso a unos 8,3 GB teóricos, pero no se documenta ninguna cuantización ni configuración de este tipo.
- Opciones de despliegue: LeRobot (versión probada 0.6.2), PyTorch 2.7.1 y Transformers 5.5.4, con `safetensors.torch.load_model` y los pre/post-procesadores incluidos. No se documentan vLLM, llama.cpp, Ollama ni TGI, que además no son adecuados para una política robótica de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| happinessss/so101-pick-place-pi05 | 4.143.404.816 | no disponible (una observación) | Pick-and-place SO-101 | Gemma | Hugging Face, LeRobot |
| lerobot/pi05_base | no disponible en la información | no disponible | Política VLA base π₀.₅ | no disponible en la información | Hugging Face, LeRobot |
| Otras políticas SO-101 | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con el modelo base `lerobot/pi05_base`, del que este checkpoint es un fine-tuning. No se dispone de datos de rendimiento comparado con otras políticas.

## Limitaciones y advertencias

- Checkpoint específico de tarea: el autor advierte que no hay garantía de rendimiento en otras configuraciones.
- Sin estimación de éxito: la comprobación offline solo valida compatibilidad de entrada y salida, no la tasa de éxito de la tarea.
- Requiere calibración y verificación previas: hay que comprobar calibración, unidades, límites articulares y alineación de cámaras antes de cualquier evaluación en hardware.
- Sin código de lanzamiento automático: el repositorio no incluye código para ejecutar el modelo en hardware real.
- Instrucción fija: la cadena de tarea debe ser exactamente `pick up the object and put it in the storage box`; no se documenta robustez ante otras formulaciones.
- Idiomas: no se documenta soporte multilingüe; la instrucción de referencia está en inglés.
- Licencia restrictiva: es un derivado modificado de Gemma sujeto a los Gemma Terms of Use (incluida la sección 3.2) y a la Prohibited Use Policy, con restricciones que aplican también a la redistribución posterior.
- Riesgo de alucinación y sesgos: no documentados específicamente; al ser una política de imitación sobre 50 demostraciones, su comportamiento fuera de la distribución de esas demostraciones no está caracterizado.
- Configuración incompleta: la configuración de entrenamiento fue limpiada de rutas de estación de trabajo y se omiten estados del optimizador y del RNG, por lo que no es reproducible el entrenamiento exacto a partir del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/happinessss/so101-pick-place-pi05
- Dataset de entrenamiento: https://huggingface.co/datasets/happinessss/so101-pick-place/tree/pi05-trimstart-en
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Gemma Terms of Use: https://gemma.ai/resources/terms/
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited_use_policy/
- Ficheros de licencia y aviso: `LICENSE.txt` y `Notice` en el repositorio del modelo
