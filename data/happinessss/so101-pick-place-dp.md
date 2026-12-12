# happinessss/so101-pick-place-dp

## Resumen

SO-101 pick and place · Diffusion Policy es una política de imitación entrenada para controlar un brazo robótico SO-101 en una tarea concreta de recogida y colocación sobre mesa. La desarrolla el usuario happinessss y se publica en Hugging Face bajo la librería LeRobot, con un total de 277.820.098 parámetros y un repositorio de 1,1 GB. No es un modelo de lenguaje: es una política visuomotora que consume dos vistas RGB de 640 × 480 (cámara cenital y de muñeca) más un estado medido de seis dimensiones, y produce una posición articular absoluta objetivo.

El modelo resuelve el problema de mapear observaciones visuales y propioceptivas a acciones articulares en un entorno de laboratorio, mediante aprendizaje por imitación a partir de 50 demostraciones con dos cámaras. La arquitectura es una Diffusion Policy con dos codificadores visuales ResNet-18 independientes y un horizonte de predicción de 16 pasos; el checkpoint liberado corresponde a 100.000 pasos de entrenamiento y se acompaña de reglas de despliegue externas a la red (preset de despliegue, controlador y guía bilingüe).

Su relevancia es acotada pero clara para quien trabaja con robótica de mesa y LeRobot: ofrece un punto de partida reproducible para la tarea "pick up the object and put it in the storage box", con configuración de despliegue documentada (DDIM con 16 iteraciones de denoising, chunking en tiempo real y gestión de fallos). Es un checkpoint específico de tarea, sin garantía de rendimiento fuera de la estación de trabajo para la que se grabó.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (red de difusión para acciones) con dos codificadores visuales ResNet-18 independientes |
| Parametros totales | 277.820.098 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; horizonte de predicción de 16 pasos de acción |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no aplica; la instrucción de tarea es en inglés ("pick up the object and put it in the storage box") |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Entradas | dos vistas RGB de 640 × 480 (cámara cenital y de muñeca) y estado medido de 6 dimensiones |
| Salidas | posición articular absoluta objetivo: shoulder pan, shoulder lift, elbow flex, wrist flex, wrist roll (grados) y gripper (porcentaje de apertura) |
| Pasos de entrenamiento | 100.000 |
| Dataset | happinessss/so101-pick-place (50 demostraciones con dos cámaras) |
| Muestreo por defecto | DDPM con 8 pasos de acción (configuración LeRobot guardada) |
| Muestreo recomendado en despliegue | DDIM con 16 iteraciones de denoising |

## Arquitectura y entrenamiento

La política sigue el esquema de Diffusion Policy: un proceso de difusión genera secuencias de acciones condicionadas por las observaciones. Cada una de las dos cámaras alimenta un codificador ResNet-18 independiente, y la representación resultante se combina con el estado medido de seis dimensiones para predecir un horizonte de 16 pasos de acción. La salida es una posición articular absoluta en el orden shoulder pan, shoulder lift, elbow flex, wrist flex, wrist roll y gripper, con el brazo en grados y la pinza en porcentaje de apertura.

El entrenamiento se realizó por imitación sobre 50 demostraciones de una tarea de pick-and-place sobre mesa con un SO-101 follower, durante 100.000 pasos. La model card indica que la configuración de entrenamiento fue limpiada de rutas de la estación de trabajo y que se omitieron los estados del optimizador y del generador de números aleatorios; no se documentan número total de tokens (no aplica), composición del dataset más allá de las 50 demostraciones, ni fases de RLHF o DPO. La innovación destacable no está en la red sino en el protocolo de despliegue: reglas externas al modelo aprendido que cubren la pose inicial, el muestreo con DDIM a 16 iteraciones, el chunking en tiempo real (RTC) con hasta 15 objetivos solicitados y hasta cuatro comprometidos, y la recuperación ante fallos mediante repetición inversa de la trayectoria medida.

## Capacidades

- Control visuomotor de un brazo SO-101 para una tarea concreta de recogida y colocación en caja de almacenamiento.
- Fusión de dos vistas RGB (cenital y de muñeca) con estado propioceptivo de seis dimensiones.
- Predicción de secuencias de acción con horizonte de 16 pasos, apta para ejecución por chunks.
- Generación de posiciones articulares absolutas en grados y apertura de pinza en porcentaje.
- Muestreo configurable: DDPM con 8 pasos por defecto o DDIM con 16 iteraciones según el preset de despliegue.
- Soporte de chunking en tiempo real (RTC) con solapamiento y descarte de objetivos tras el handoff.
- Recuperación ante fallos mediante replay inverso de la trayectoria medida y restauración de la apertura original de la pinza.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico, visión general, audio ni generación de texto; es una política específica de tarea.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la secuencia completa de recogida y depósito sobre una mesa con dos cámaras fijas, adecuado porque fue entrenado exactamente para esa disposición y ese brazo.
- Banco de pruebas de aprendizaje por imitación: sirve como referencia reproducible para comparar variantes de Diffusion Policy con el mismo dataset de 50 demostraciones y el mismo horizonte de 16 pasos.
- Evaluación de protocolos de despliegue: las reglas adjuntas (DDIM a 16 iteraciones, RTC con hasta 15 objetivos y cuatro comprometidos) permiten medir el efecto del muestreo y del chunking sobre la tasa de éxito.
- Investigación en recuperación de errores: el replay inverso de la trayectoria y la restauración de la pinza ofrecen un mecanismo concreto para estudiar recuperación ante fallos en manipulación.
- Docencia y formación en robótica con LeRobot: el checkpoint y el preset de despliegue permiten montar una práctica completa de política visuomotora sin entrenar desde cero.
- Integración en pipelines de datos de robótica: la política puede generar trayectorias etiquetadas para aumentar el dataset happinessss/so101-pick-place o para validar calibraciones de cámara y unidades articulares.
- Prototipado de controladores para el SO-101: el repositorio incluye controlador y preset, lo que facilita probar la política sobre hardware antes de invertir en un entrenamiento propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error articular ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 277,8 millones de parámetros en safetensors y un repositorio de 1,1 GB, la inferencia en FP32 requiere del orden de 1,1 GB solo para pesos, más el coste de los dos codificadores ResNet-18 y de las activaciones.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería poder cargar los pesos, aunque no se documenta latencia.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos, pero no hay confirmación del autor ni cifras de latencia.
- Opciones de despliegue: LeRobot con la implementación de política compatible y los procesadores incluidos; el repositorio no contiene código de lanzamiento automático de hardware.
- Latencia y throughput: no disponibles. El coste por predicción depende del número de iteraciones de denoising (8 con DDPM por defecto, 16 con DDIM en el preset) y del número de objetivos solicitados (hasta 15).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de otros modelos comparables ni datos de rendimiento que permitan una comparación rigurosa. Como referencia cualitativa, la propia model card menciona que la etiqueta de tarea es compartida con una política condicionada por lenguaje, π₀.₅, pero no se aportan parámetros, contexto ni métricas de esa política para establecer una comparación.

## Limitaciones y advertencias

- Checkpoint específico de tarea: no hay garantía de rendimiento en otras configuraciones, brazos, cámaras o disposiciones de mesa.
- Requiere verificar calibración, unidades, límites articulares y alineación de cámaras antes de cualquier evaluación en hardware.
- El repositorio no contiene código de lanzamiento automático de hardware; el despliegue exige montar el controlador y el preset por separado.
- Las reglas de despliegue son externas a la red aprendida: cargar el checkpoint directamente con LeRobot usa los valores por defecto guardados (DDPM con 8 pasos), que no equivalen al preset recomendado.
- Se omitieron los estados del optimizador y del generador aleatorio, por lo que no es posible reanudar el entrenamiento exactamente desde el checkpoint.
- La configuración de entrenamiento fue limpiada de rutas de la estación de trabajo, lo que puede dificultar la reproducción exacta del entorno original.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Sin datos publicados de sesgos, alucinación o robustez; en robótica, el riesgo principal es la ejecución de trayectorias incorrectas sobre hardware real, con posible daño físico.
- El modelo consume solo imágenes y posiciones articulares; no interpreta la instrucción de lenguaje, que es únicamente una etiqueta del dataset.
- Idiomas no aplicables; la única cadena de texto asociada a la tarea está en inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/happinessss/so101-pick-place-dp
- Dataset: https://huggingface.co/datasets/happinessss/so101-pick-place
- Preset de despliegue: https://huggingface.co/happinessss/so101-pick-place-dp/blob/main/rules/deployment.json
- Guía de reglas y comprobaciones offline: https://huggingface.co/happinessss/so101-pick-place-dp/blob/main/rules/README.md
- Directorio de reglas: https://huggingface.co/happinessss/so101-pick-place-dp/tree/main/rules
