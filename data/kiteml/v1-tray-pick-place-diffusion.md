# kiteml/v1-tray-pick-place-diffusion

## Resumen

`kiteml/v1-tray-pick-place-diffusion` es una política de robótica basada en Diffusion Policy, entrenada desde cero por kiteml sobre el dataset `kiteml2/so101-pickup-tray`. El modelo mapea observaciones multimodales (estado articular de 6 dimensiones y dos cámaras RGB de 480×640) a acciones de 6 dimensiones para una tarea concreta de pick-and-place de bandejas con un brazo SO-101. No es un modelo de lenguaje: es un checkpoint de control robótico pensado para ejecutarse con la librería LeRobot de Hugging Face.

Su relevancia es acotada pero clara: ilustra el flujo actual de entrenamiento y despliegue de políticas de imitación en robótica open source, donde un modelo de difusión genera trayectorias de acción condicionadas por observaciones visuales y propioceptivas. Con 266,6 millones de parámetros y un repo de 1,1 GB, es un artefacto de tamaño medio que cabe en GPUs de consumo para inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo de difusión condicionado por observaciones) |
| Parámetros totales | 266.623.358 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación definida por el dataset) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Librería | lerobot |
| Pipeline | robotics |
| Entrada `observation.state` | vector de 6 dimensiones |
| Entrada `observation.images.top` | 3×480×640 |
| Entrada `observation.images.gripper` | 3×480×640 |
| Salida `action` | vector de 6 dimensiones |

## Arquitectura y entrenamiento

El modelo sigue el paradigma Diffusion Policy descrito en el paper arXiv:2303.04137: en lugar de predecir acciones de forma determinista, aprende a denoizar trayectorias de acción condicionadas por las observaciones. La política consume dos vistas RGB (cámara superior y cámara de pinza) más el estado articular de 6 grados de libertad, y produce una acción de 6 dimensiones por paso. El checkpoint se entrenó desde cero, sin inicialización desde pesos preentrenados.

El entrenamiento se realizó con Kite sobre el dataset `kiteml2/so101-pickup-tray`, durante 50.000 pasos con batch size de 8. No se documenta en la model card el número de tokens, la composición del dataset ni si hubo fases de refinamiento adicionales. Tampoco se publica la tasa de éxito del checkpoint, lo que impide evaluar su rendimiento real en la tarea.

## Capacidades

- Control robótico de pick-and-place de bandejas con un brazo SO-101.
- Política de imitación condicionada por dos cámaras RGB y estado articular.
- Generación de trayectorias de acción mediante difusión (6 dimensiones por paso).
- Integración nativa con LeRobot para carga, preprocesado y postprocesado.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento explícito ni de visión general fuera de las cámaras de la tarea.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea de recoger y colocar bandejas sobre el brazo SO-101 usando las dos cámaras como entrada, lo que permite montar una celda de manipulación reproducible con hardware de bajo coste.
- Generación de datos de demostración: al ser una política entrenada sobre un dataset público, sirve como punto de partida para comparar trayectorias generadas frente a las demostraciones originales.
- Investigación en imitación robótica: útil como baseline de Diffusion Policy en tareas de manipulación con un brazo de 6 DoF y observaciones visuales de doble cámara.
- Prototipado de pipelines LeRobot: el checkpoint permite validar el flujo `get_policy_class("diffusion").from_pretrained(...)` y los pre/postprocesadores antes de entrenar políticas propias.
- Evaluación de robustez visual: al depender de dos vistas RGB de 480×640, se puede estudiar cómo afectan cambios de iluminación o posición de cámara a la política.
- Formación y docencia: ejemplo compacto (266 M de parámetros) para explicar cómo se entrena y despliega una política de difusión en robótica open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publica tasa de éxito para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 266,6 M de parámetros en safetensors (repo de 1,1 GB), la inferencia en fp32 requiere del orden de 1-2 GB de VRAM, más el coste de procesar dos imágenes de 480×640.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM debería ser suficiente; no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: LeRobot (librería oficial); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros checkpoints de Diffusion Policy comparables en la información disponible.

## Limitaciones y advertencias

- No se publica tasa de éxito, por lo que no hay evidencia cuantitativa de que la política funcione de forma fiable en la tarea.
- La licencia no está disponible: no se puede confirmar si el uso comercial está permitido.
- El modelo está especializado en una única tarea (pick-and-place de bandejas con SO-101) y no generaliza a otras tareas ni brazos sin reentrenamiento.
- Depende de la configuración exacta de cámaras y del espacio de estados del dataset de entrenamiento; cambios en la disposición física pueden degradar el rendimiento.
- Riesgo de deriva y acumulación de error en episodios largos, habitual en políticas de imitación.
- No es un modelo de lenguaje: no debe usarse para generación de texto, razonamiento ni tareas lingüísticas.
- El dataset de entrenamiento puede introducir sesgos propios de las demostraciones (posiciones, objetos y condiciones de iluminación concretas).
- No se documentan mecanismos de seguridad ni límites de fuerza; en producción robótica debe combinarse con capas de control y parada de emergencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteml/v1-tray-pick-place-diffusion
- Dataset de entrenamiento: https://huggingface.co/datasets/kiteml2/so101-pickup-tray
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- LeRobot (librería): https://github.com/huggingface/lerobot
- Kite (plataforma de entrenamiento): https://kiteml.com
- Documentación de entrenamiento de Kite: https://docs.kiteml.com/platform-api/training-runs
