# kiteml/V3-tray-pick-place-pi0

## Resumen

`kiteml/V3-tray-pick-place-pi0` es un checkpoint de política robótica basado en π0 (pi-zero), el modelo de visión-lenguaje-acción (VLA) desarrollado por Physical Intelligence, y publicado por el usuario kiteml a través de su plataforma Kite. Se trata de un ajuste fino (*fine-tuning*) de `lerobot/pi0_base` sobre el conjunto de datos `kiteml/so101-v3-tray-pick-place`, orientado a la tarea concreta de recoger y colocar objetos en una bandeja con un brazo robótico SO-101.

El modelo no es un modelo de lenguaje generalista, sino una política de control robótico que consume observaciones multimodales (estado articular de 6 dimensiones y dos cámaras RGB de 480×640) y produce acciones de 6 dimensiones para el brazo. Su relevancia radica en que demuestra el flujo completo de entrenamiento y despliegue de un VLA en hardware de bajo coste (SO-101) usando el ecosistema LeRobot, con el modelo base π0 como punto de partida.

El checkpoint fue entrenado durante 20.000 pasos con un tamaño de lote de 2. No se ha publicado tasa de éxito para esta versión, por lo que su rendimiento real en la tarea debe validarse empíricamente antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) π0, basada en transformer con flujo de difusión para generación de acciones |
| Parametros totales | 4.028.019.472 (aproximadamente 4,03 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (política de control; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de robótica; no se documentan idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |
| Tamaño del repositorio | 17,8 GB |
| Entradas | `observation.state` (6), `observation.images.top` (3×480×640), `observation.images.gripper` (3×480×640) |
| Salidas | `action` (6) |
| Modelo base | `lerobot/pi0_base` |
| Dataset de entrenamiento | `kiteml/so101-v3-tray-pick-place` |
| Pasos de entrenamiento | 20.000 |
| Tamaño de lote | 2 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura π0 de Physical Intelligence (referencia arXiv:2410.24164), un modelo de visión-lenguaje-acción que combina un backbone de visión-lenguaje preentrenado con un cabezal de acción basado en flujo de difusión (*flow matching*). La política recibe el estado articular del robot y las imágenes de dos cámaras (vista superior y de la pinza) y genera un vector de acción de 6 dimensiones que controla el brazo SO-101.

El ajuste fino se realizó sobre `lerobot/pi0_base` con el dataset `kiteml/so101-v3-tray-pick-place`, durante 20.000 pasos y con un tamaño de lote de 2. No se documentan en la información disponible detalles sobre la composición del dataset, el número de episodios, si hubo aumento de datos ni qué estrategia de congelación de capas se aplicó. Tampoco se especifica si se empleó algún tipo de refuerzo o preferencia tras el ajuste supervisado.

## Capacidades

- Control robótico de manipulación: genera acciones de 6 dimensiones para un brazo SO-101 en tareas de *pick and place* sobre bandeja.
- Percepción multimodal: procesa simultáneamente estado articular y dos flujos de imagen RGB (cámara superior y cámara de pinza) a 480×640.
- Política condicionada por observaciones: mapea observaciones continuas a acciones continuas mediante un cabezal de flujo de difusión.
- Integración con LeRobot: se carga mediante `get_policy_class("pi0")` y los pre/postprocesadores del ecosistema LeRobot.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, generación de texto ni multilingüismo, al tratarse de una política de control y no de un modelo conversacional.

## Casos de uso

- Automatización de *pick and place* en laboratorio: el modelo puede ejecutar la tarea de recoger objetos y depositarlos en una bandeja con un brazo SO-101, usando las dos cámaras para localizar el objeto y la pinza.
- Investigación en aprendizaje por imitación: sirve como punto de partida reproducible para experimentar con ajuste fino de VLA sobre datasets propios en LeRobot.
- Prototipado de celdas de manipulación de bajo coste: al estar entrenado para el brazo SO-101 (hardware accesible), permite validar flujos de percepción-acción sin robots industriales.
- Benchmark interno de políticas VLA: útil como referencia base para comparar variantes de ajuste fino (distintos datasets, pasos o aumentos de datos) sobre la misma tarea.
- Educación y formación en robótica: el código de carga con LeRobot y la documentación asociada facilitan demostraciones de entrenamiento e inferencia de políticas VLA.
- Integración en pipelines de datos de robótica: el checkpoint puede emplearse para generar trayectorias o evaluar la calidad de un dataset de demostraciones antes de entrenar políticas mayores.
- Validación de hardware y calibración: las observaciones de cámara superior y de pinza permiten comprobar el alineamiento de sensores y la respuesta del brazo en tareas repetitivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publica tasa de éxito para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.028.019.472 parámetros en safetensors, la inferencia en precisión completa requiere del orden de 16 GB de VRAM solo para pesos, más memoria para activaciones y buffers de imagen.
- GPU recomendadas: no documentadas por el autor; por tamaño de modelo, GPUs con 24 GB o más (RTX 4090, A100, H100) son las candidatas razonables para inferencia en precisión nativa.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) en precisión nativa; en GPUs con menos VRAM requeriría cuantización, que no está documentada para este checkpoint.
- Opciones de despliegue: LeRobot (carga vía `lerobot.policies.factory`), con pre/postprocesadores incluidos en el repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kiteml/V3-tray-pick-place-pi0` | 4,03 B | no aplica (política) | tasa de éxito no publicada | no disponible | Hugging Face, LeRobot |
| `lerobot/pi0_base` | no disponible en la información | no aplica (política) | no disponible | no disponible | Hugging Face, LeRobot |
| π0 (Physical Intelligence, arXiv:2410.24164) | no disponible en la información | no aplica (política) | no disponible | no disponible | paper y repositorio asociado |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto, rendimiento y licencia de alternativas concretas como π0.5, OpenVLA o RT-2.

## Limitaciones y advertencias

- No se publica tasa de éxito: el rendimiento real en la tarea de *pick and place* es desconocido y debe medirse antes de usar el checkpoint en producción.
- Licencia no disponible: no se especifica si el uso comercial está permitido; conviene consultar con el autor antes de desplegarlo.
- Especialización estrecha: el modelo está ajustado a una tarea concreta (bandeja, brazo SO-101, dos cámaras) y no se espera que generalice a otras tareas, objetos o configuraciones de hardware sin reentrenamiento.
- Dependencia del ecosistema LeRobot: la carga y el pre/postprocesado requieren la librería LeRobot y las versiones compatibles con la configuración del checkpoint.
- Riesgo de alucinación en el sentido de acciones incorrectas: como política de control, puede generar trayectorias no válidas o inseguras ante observaciones fuera de distribución; se recomienda supervisión y límites de seguridad en el robot.
- Tamaño del repositorio elevado (17,8 GB): el almacenamiento y la transferencia pueden ser un cuello de botella en entornos con recursos limitados.
- Sesgos conocidos: no disponibles; no se documenta análisis de sesgos ni de robustez ante cambios de iluminación o posiciones de cámara.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteml/V3-tray-pick-place-pi0
- Dataset de entrenamiento: https://huggingface.co/datasets/kiteml/so101-v3-tray-pick-place
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Paper de π0: https://huggingface.co/papers/2410.24164 (arXiv:2410.24164)
- Repositorio del proyecto: https://github.com/kite-ml/open-source-bio-lab
- LeRobot: https://github.com/huggingface/lerobot
- Documentación de entrenamiento de Kite: https://docs.kiteml.com/platform-api/training-runs
- Plataforma Kite: https://kiteml.com
