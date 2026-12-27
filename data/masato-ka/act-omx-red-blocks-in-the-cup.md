# masato-ka/act-omx-red-blocks-in-the-cup

## Resumen
`masato-ka/act-omx-red-blocks-in-the-cup` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT) y empaquetada en el formato de LeRobot. La desarrolla el usuario de Hugging Face `masato-ka` y resuelve una tarea concreta: colocar bloques rojos dentro de una taza ("Put the red blocks in the cup.") usando un robot `omx_follower` con una única cámara cenital (`overhead`).

La política consume el estado articular `observation.state` (vector de 6 elementos) y una imagen RGB de 480x640, y produce un vector de acción de 6 dimensiones. Se entrenó sobre un dataset propio de 10 episodios y 17.351 fotogramas a 30 FPS, durante 20.000 pasos con lote de 8 y optimizador AdamW.

Su relevancia es metodológica más que de estado del arte: ilustra el flujo completo de imitation learning en LeRobot, desde la grabación de datos teleoperados hasta el despliegue en robot real, en un repositorio de solo 0,2 GB con 51.668.614 parámetros. No es un modelo de lenguaje: es un controlador visuomotor de dominio muy acotado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Action Chunking with Transformers (ACT): transformer con codificador visual y predicción de fragmentos (*chunks*) de acciones |
| Parámetros totales | 51.668.614 (metadatos del Hub) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica: política visuomotora de horizonte fijo) |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documenta cuantización) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; la tarea se especifica con la cadena "Put the red blocks in the cup.") |
| Licencia | No disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors (librería `lerobot`) |

Otros metadatos relevantes: tipo de robot `omx_follower`, cámara `overhead`, entrada `observation.state` de forma `(6,)`, entrada `observation.images.overhead` de forma `(3, 480, 640)`, salida `action` de forma `(6,)`, tamaño del repositorio 0,2 GB y 0 descargas / 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento
ACT (Action Chunking with Transformers, arXiv:2304.13705) es un método de imitation learning que, en lugar de predecir una acción por paso, predice un fragmento de acciones futuras a partir de la observación actual. Esto reduce el error de acumulación típico de las políticas paso a paso y suele elevar la tasa de éxito en tareas de manipulación. La política combina un codificador de la imagen cenital con el estado articular y una cabeza de decodificación de acciones.

El entrenamiento se realizó con LeRobot 0.7.2 sobre el dataset `masato-ka/omx-red-blocks-in-the-cup`: 10 episodios, 17.351 fotogramas a 30 FPS, es decir, unos 578 segundos de demostraciones teleoperadas. La configuración registrada es de 20.000 pasos, lote de 8, optimizador AdamW, tasa de aprendizaje 1e-05 y semilla 1000. No se documenta uso de RLHF, DPO ni refuerzo: es imitación supervisada pura sobre las demostraciones.

## Capacidades
- Control visuomotor para manipulación robótica: genera comandos de acción de 6 dimensiones a partir de una imagen cenital y el estado articular.
- Predicción de fragmentos de acción (*action chunking*), que aporta trayectorias más suaves que el control paso a paso.
- Ejecución de una única tarea definida: "Put the red blocks in the cup.".
- Integración con el ecosistema LeRobot mediante `lerobot-rollout` y `lerobot-train`.
- Sin soporte documentado de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües o de visión general: la entrada visual es una imagen RGB de 480x640, no comprensión de escenas arbitrarias.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso
- Automatización de una celda de pick-and-place de bloques en una taza: la política ejecuta la tarea en bucle con `lerobot-rollout` mientras la cámara cenital supervisa la escena.
- Banco de pruebas de imitation learning: sirve como referencia reproducible para comparar hiperparámetros de ACT sobre un dataset pequeño de 10 episodios.
- Prototipado rápido en robótica de bajo coste: con 51,7 M de parámetros y 0,2 GB de pesos, se puede validar el pipeline completo (grabación, entrenamiento, despliegue) en hardware modesto.
- Demostración educativa del flujo LeRobot: documenta de extremo a extremo la grabación de datos teleoperados, el entrenamiento con `lerobot-train` y la evaluación con `lerobot-rollout`.
- Generación de datos sintéticos de evaluación: la política puede usarse como experto base para recolectar trayectorias adicionales y ampliar el dataset con más episodios.
- Investigación en políticas visuomotoras con una sola cámara: permite estudiar la sensibilidad de ACT a la resolución (480x640), a la iluminación y a la posición de los objetos con un coste computacional reducido.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card incluye la sección de evaluación sin rellenar y declara explícitamente: "No evaluation results have been provided for this policy yet.".

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en precisión de 32 bits el peso ronda los 0,2 GB, por lo que el consumo dominante será el de la codificación de la imagen de 480x640 y los búferes de inferencia (estimación orientativa inferior a 2 GB en FP32, no confirmada por el autor).
- GPU recomendadas: no documentadas. Por tamaño, cualquier GPU con al menos 4 GB de VRAM es suficiente; se recomienda una GPU NVIDIA con CUDA por ser el dispositivo usado en la configuración de entrenamiento (`--policy.device=cuda`).
- Cabe en GPU de consumo: sí, por tamaño de pesos, en tarjetas como RTX 3060, RTX 4060 o superiores; no hay confirmación del autor sobre latencias reales.
- Opciones de despliegue: `lerobot-rollout` con `--strategy.type=base` y `--policy.path=masato-ka/act-omx-red-blocks-in-the-cup`; entrenamiento con `lerobot-train`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles. La frecuencia de control del dataset es de 30 FPS, pero no se publican mediciones de latencia de inferencia en robot.
- Hardware robótico: robot `omx_follower`, cámara OpenCV configurada a 640x480 y 30 FPS, puerto serie del robot y nombres de cámara que deben coincidir con las claves de observación del entrenamiento (`observation.images.overhead`).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `masato-ka/act-omx-red-blocks-in-the-cup` | ACT (LeRobot), política visuomotora | 51.668.614 | No disponible (chunks de acción) | No disponible | Hugging Face, 0 descargas, 0 likes |
| ACT original (arXiv:2304.13705) | Método de referencia, no es un checkpoint | No disponible | No disponible | No disponible | Paper público |
| Otras políticas LeRobot (p. ej. Diffusion Policy, SmolVLA) | Alternativas del mismo ecosistema | No disponible | No disponible | Variable según repositorio | Hub de Hugging Face |

No se dispone de datos de benchmarks ni de comparativas publicadas por el autor que permitan contrastar esta política frente a alternativas concretas; la comparación anterior es estructural, no de rendimiento.

## Limitaciones y advertencias
- Sesgos y sobreajuste: entrenada con 10 episodios y una sola tarea, es altamente probable que generalice mal a posiciones nuevas de los bloques, iluminación distinta, objetos distractores u otro robot del mismo tipo.
- Dominio cerrado: la política solo reconoce la tarea "Put the red blocks in the cup." y el robot `omx_follower` con cámara cenital; cambiar la configuración de cámaras o las claves de observación invalida el despliegue.
- Riesgo de fallo silencioso: al no haber evaluación publicada, no existe tasa de éxito medida; en producción habría que ejecutar una evaluación propia contando éxitos sobre N ensayos.
- Licencia no declarada: la model card indica "More Information Needed", por lo que no se puede asumir uso comercial sin consultar al autor.
- Idiomas y texto: no es un modelo de lenguaje; la cadena de tarea es solo una instrucción de condicionamiento, no comprensión lingüística.
- Documentación incompleta: faltan datos de cuantización, latencia, throughput, hardware probado y resultados de evaluación en robot real.
- Repositorio sin tracción: 0 descargas y 0 likes en la fecha de consulta, lo que reduce la probabilidad de soporte de la comunidad o de correcciones posteriores.
- La plantilla de la model card conserva comentarios HTML y marcadores sin rellenar; conviene no interpretar esas secciones como información válida.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/masato-ka/act-omx-red-blocks-in-the-cup
- Dataset de entrenamiento: https://huggingface.co/datasets/masato-ka/omx-red-blocks-in-the-cup
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=masato-ka/omx-red-blocks-in-the-cup
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
