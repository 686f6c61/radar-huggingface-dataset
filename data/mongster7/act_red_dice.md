# mongster7/act_red_dice

## Resumen

`mongster7/act_red_dice` es una política de robótica basada en ACT (Action Chunking with Transformers) entrenada con la librería LeRobot de Hugging Face para controlar un brazo robótico SO-101. La tarea concreta consiste en coger un dado rojo y depositarlo en una caja. No es un modelo de lenguaje: es un modelo de imitación que mapea observaciones visuales (cámara de muñeca a 640×480 y 25 fps) y el estado del robot a secuencias de acciones articulares.

El modelo fue desarrollado por el usuario `mongster7` como proyecto de fin de curso de robótica e IA, y se entrenó sobre un dataset propio de 20 episodios de demostración válidos (12.026 fotogramas) con un backbone ResNet18 y 51,6 millones de parámetros. Su relevancia es acotada: es un ejemplo reproducible de extremo a extremo de cómo entrenar y desplegar una política de imitación sobre hardware de bajo coste (SO-101) y una GPU de portátil de 8 GB.

La evaluación física en un Jetson con inferencia síncrona a 25 fps arrojó 11 aciertos sobre 16 intentos (9/10 en la posición de entrenamiento y 2/6 en posiciones nuevas fuera de la distribución de las demostraciones). El repositorio incluye checkpoints cada 5.000 pasos hasta 20.000.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) con backbone ResNet18 |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de robótica; ventana de observación por fotograma y chunk de 100 acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

ACT es una arquitectura de imitación por chunking de acciones: un codificador visual (ResNet18) procesa la imagen de la cámara de muñeca y un transformer predice un bloque de 100 acciones (`chunk_size=100`, `n_action_steps=100`) en lugar de una sola acción por paso, lo que reduce el error de acumulación y permite control a 25 Hz. El entrenamiento usó 20.000 pasos, batch de 8, tasa de aprendizaje 1e-5, `kl_weight=10` (componente de regularización por divergencia KL propia de ACT) y semilla 1000, con aumento de datos de imagen desactivado.

El dataset de entrenamiento (`mongster7/so101_act_red_dice`) contiene 20 episodios válidos, 12.026 fotogramas a 25 fps, una única cámara de muñeca de 640×480 y la tarea "Pick up the red dice and place it in the box". El entrenamiento se realizó en una RTX 5070 Laptop GPU de 8 GB en aproximadamente 50 minutos. No se documenta el uso de RLHF, DPO ni otras técnicas de ajuste por preferencias, algo esperable en una política de imitación.

## Capacidades

- Control robótico de un brazo SO-101 para una tarea de pick-and-place concreta: coger un dado rojo y colocarlo en una caja.
- Política de imitación visual (visuomotor) que consume una imagen de cámara de muñeca de 640×480 a 25 fps y el estado del robot.
- Predicción de chunks de 100 acciones para control a 25 Hz con inferencia síncrona.
- Ejecución en dispositivo embebido (Jetson) mediante `lerobot-rollout`.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento ni de capacidades de visión general más allá de la observación visual de la política.

## Casos de uso

- Automatización de pick-and-place en laboratorio docente: el modelo sirve como referencia reproducible para practicar el ciclo completo de recogida de datos, entrenamiento con LeRobot y despliegue en un SO-101, con 11/16 aciertos en evaluación física.
- Prototipado de políticas de imitación en hardware de bajo coste: permite validar una arquitectura ACT con ResNet18 y 51,6 M de parámetros entrenando en una GPU de portátil de 8 GB en unos 50 minutos.
- Investigación en generalización fuera de distribución: el contraste entre 9/10 en la posición de entrenamiento y 2/6 en posiciones nuevas es un punto de partida medible para estudiar aumento de datos, regularización o más demostraciones.
- Despliegue en robótica embebida: la ejecución con `lerobot-rollout` en Jetson a 25 fps y con límite de 120 s por intento demuestra un flujo de inferencia síncrona viable en un dispositivo de borde.
- Banco de pruebas para evaluación de políticas: el repositorio incluye checkpoints cada 5.000 pasos (5.000 a 20.000) para comparar el efecto del número de pasos de entrenamiento en la tasa de éxito física.
- Integración en pipelines de LeRobot: al usar el formato y las convenciones de LeRobot (`policy.path`, `robot.type=so101_follower`), el modelo se puede cargar y evaluar con el mismo tooling que otras políticas del ecosistema, facilitando comparaciones internas.
- Tarea educativa de evaluación de modelos: sirve como caso de estudio de cómo leer una model card de robótica (dataset, hiperparámetros, protocolo de evaluación) y distinguirla de una ficha de modelo de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la evaluación física en un Jetson con inferencia síncrona a 25 fps y 120 s máximos por intento:

| Escenario | Exito / intentos |
|---|---|
| Posicion de entrenamiento | 9 / 10 |
| Posicion nueva (fuera del area de demostracion, direccion no demostrada) | 2 / 6 |
| Total | 11 / 16 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo tiene 51,6 M de parámetros y el repo ocupa 0,8 GB, por lo que la inferencia es ligera y cabe holgadamente en GPUs de consumo.
- GPU de entrenamiento reportada: RTX 5070 Laptop GPU de 8 GB, con un tiempo de entrenamiento de aproximadamente 50 minutos para 20.000 pasos.
- Dispositivo de despliegue reportado: Jetson, con `lerobot-rollout`, estrategia `base`, `--device=cuda`, `--fps=25` y `--duration=120`.
- Cabe en GPU de consumo: sí, según el entrenamiento reportado en una GPU de portátil de 8 GB; no se detallan modelos concretos adicionales.
- Opciones de despliegue: `lerobot-rollout` (LeRobot 0.7 en el Jetson, entrenado con LeRobot 0.6). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de robótica.
- Latencia y throughput: inferencia síncrona a 25 fps en Jetson; no se reportan latencias por paso ni throughput adicional.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia cualitativa, dentro del ecosistema LeRobot existen otras políticas de imitación (por ejemplo, variantes de ACT, Diffusion Policy o VQ-BeT), pero no se aportan datos de parámetros, contexto, rendimiento ni licencia para establecer una comparativa numérica fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mongster7/act_red_dice` | 51.668.614 | no aplica | 11/16 en evaluacion fisica | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tarea única y muy específica: el modelo solo está entrenado para coger un dado rojo y ponerlo en una caja; no generaliza a otros objetos, colores ni tareas.
- Generalización limitada fuera de la distribución de las demostraciones: 2/6 aciertos en posiciones nuevas frente a 9/10 en la posición de entrenamiento.
- Dataset pequeño: 20 episodios y 12.026 fotogramas, con una sola cámara de muñeca; la robustez frente a cambios de iluminación, oclusiones o fondo no está documentada.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución; conviene contactar con el autor antes de usarlo en producción.
- Sin datos de sesgos, alucinación o comportamiento ante fallos: al no ser un modelo de lenguaje, estos riesgos no aplican en el sentido habitual, pero no hay información sobre modos de fallo del brazo (colisiones, agarres fallidos).
- Dependencia de versiones: entrenado con LeRobot 0.6 y ejecutado con LeRobot 0.7 en Jetson; pueden aparecer incompatibilidades entre versiones de la librería.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación independiente de los resultados reportados.
- Fecha de creación y actualización en 2026: los metadatos del Hub indican fechas futuras respecto a la información habitual, lo que conviene verificar antes de citar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mongster7/act_red_dice
- Dataset de entrenamiento: https://huggingface.co/datasets/mongster7/so101_act_red_dice
- Resultados de búsqueda web no relacionados con el modelo (Boursorama, cotizaciones bursátiles): https://www.boursorama.com/bourse/ y https://www.boursorama.com/bourse/indices/cours/1rPCAC/
