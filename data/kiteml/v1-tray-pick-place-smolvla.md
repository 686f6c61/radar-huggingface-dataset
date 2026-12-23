# kiteml/v1-tray-pick-place-smolvla

## Resumen

SmolVLA para pick-and-place de bandejas con brazo SO-101 es una política robótica de tipo vision-language-action (VLA) publicada por el usuario kiteml en Hugging Face. Se trata de un fine-tuning de `lerobot/smolvla_base`, el modelo base de SmolVLA presentado en el paper arXiv:2506.01844, entrenado sobre el dataset propio `kiteml2/so101-pickup-tray` mediante la plataforma Kite. El checkpoint está pensado para controlar un brazo robótico SO-101 en una tarea concreta: recoger y colocar objetos en una bandeja.

El modelo combina observaciones visuales (dos cámaras: vista superior y vista de pinza, a 480×640) con el estado articular del brazo (vector de 6 dimensiones) para predecir una acción de 6 dimensiones. Con 450 millones de parámetros y un repositorio de 1,2 GB en formato safetensors, es un modelo compacto orientado a inferencia en entornos de robótica de escritorio o laboratorio, no a despliegue conversacional.

Su relevancia radica en que ilustra el flujo actual de políticas robóticas open source: partir de un VLA preentrenado (SmolVLA) y adaptarlo con un dataset pequeño y específico de una tarea y un robot concretos. No obstante, el autor no publica tasa de éxito ni métricas de evaluación, por lo que su rendimiento real debe validarse en el entorno físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (política vision-language-action de LeRobot, basada en el paper arXiv:2506.01844) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de política robótica, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `lerobot/smolvla_base`, la implementación de SmolVLA en la librería LeRobot de Hugging Face. SmolVLA es una política vision-language-action que procesa observaciones multimodales (imágenes de cámara y estado del robot) y genera acciones continuas para el control del brazo. En este checkpoint concreto, las entradas son `observation.state` (vector de 6), `observation.images.top` (3×480×640) y `observation.images.gripper` (3×480×640), y la salida es `action` (vector de 6).

El entrenamiento se realizó sobre el dataset `kiteml2/so101-pickup-tray` durante 20.000 pasos con un batch size de 64, usando la plataforma Kite. No se detalla en la información disponible la composición del dataset (número de episodios, duración, variabilidad de objetos), ni si hubo técnicas adicionales como data augmentation o regularización. Tampoco se especifica el esquema de aprendizaje (por ejemplo, flow matching o difusión) más allá de lo que corresponde al modelo base SmolVLA.

## Capacidades

- Control robótico de pick-and-place: genera acciones de 6 dimensiones para un brazo SO-101 a partir de dos vistas de cámara y el estado articular.
- Percepción visual multimodal: procesa simultáneamente imagen cenital y de pinza a resolución 480×640.
- Política entrenada para una tarea específica: recoger objetos y colocarlos en una bandeja.
- Integración con LeRobot: carga mediante `get_policy_class("smolvla").from_pretrained(repo_id)` y pre/post-procesadores estándar.
- No dispone de capacidades de generación de texto, razonamiento conversacional, tool calling, agentes ni multilingüismo, al ser un modelo de política robótica.
- No se documentan modos especiales (thinking, visión general, audio) distintos de la percepción visual propia de la política.

## Casos de uso

- Automatización de laboratorio con brazo SO-101: el modelo puede ejecutar la tarea de recoger y colocar piezas en bandeja en un puesto de trabajo fijo, aprovechando las dos cámaras para localizar el objeto y la pinza.
- Prototipado de pipelines de robótica con LeRobot: sirve como ejemplo reproducible de fine-tuning de SmolVLA sobre un dataset propio, útil para equipos que quieran adaptar el modelo base a sus tareas.
- Benchmark interno de manipulación: al ser un checkpoint concreto de pick-and-place, puede usarse como línea base para comparar nuevas políticas o datasets en el mismo robot.
- Educación e investigación en VLA: permite estudiar cómo un modelo de 450 millones de parámetros aprende una política visuomotora a partir de demostraciones, sin requerir infraestructura de gran escala.
- Integración en celdas de clasificación de piezas: combinado con una bandeja y un alimentador, el modelo puede recoger objetos y depositarlos en posiciones fijas, siempre que el entorno coincida con el del dataset de entrenamiento.
- Validación de flujos de despliegue en robot físico: el checkpoint se carga con LeRobot y puede ejecutarse en el bucle de control del SO-101 para comprobar latencia y estabilidad antes de entrenar variantes propias.
- Generación de datos sintéticos o aumentados: aunque no es su función principal, las trayectorias generadas por la política pueden servir para analizar el comportamiento del modelo base en la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se publica tasa de éxito para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 millones de parámetros en safetensors (1,2 GB de repositorio), la inferencia en precisión nativa requiere del orden de 2-4 GB de VRAM, aunque no se documenta la precisión exacta de los pesos.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, el modelo es compatible con GPU de consumo modernas (por ejemplo, RTX 3060 en adelante) y con GPU de datacenter (A100, H100) si se requiere margen para procesamiento de imagen y bucle de control.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño de 450 millones de parámetros, aunque no hay confirmación oficial.
- Opciones de despliegue: LeRobot (librería oficial del modelo). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para políticas robóticas de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kiteml/v1-tray-pick-place-smolvla | 450.046.176 | no disponible | sin tasa de éxito publicada | no disponible | Hugging Face (LeRobot) |
| lerobot/smolvla_base | no disponible en la información | no disponible | no disponible | no disponible | Hugging Face (LeRobot) |
| Otras políticas VLA de LeRobot (p. ej. pi0, ACT) | no disponible | no disponible | no disponible | no disponible | Hugging Face (LeRobot) |

La comparación se limita al modelo base del que deriva y a la familia de políticas de LeRobot; no se dispone de datos de rendimiento ni de licencia para establecer una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- No se publica tasa de éxito ni métricas de evaluación: el rendimiento real en el robot físico es desconocido.
- Licencia no disponible: no puede confirmarse si se permite uso comercial; debe consultarse con el autor antes de cualquier despliegue productivo.
- Especialización estrecha: la política está entrenada para una tarea concreta (pick-and-place en bandeja) con un robot concreto (SO-101) y un montaje de cámaras concreto; no se espera generalización a otras tareas, objetos o configuraciones sin reentrenamiento.
- Dependencia del dataset: el comportamiento está condicionado por la distribución de `kiteml2/so101-pickup-tray`; no se documenta su composición ni su variabilidad, lo que dificulta evaluar sesgos o fallos sistemáticos.
- Riesgo de alucinación en el sentido de acciones incorrectas: como toda política imitada, puede producir trayectorias fuera de distribución ante objetos, iluminación o posiciones no vistas durante el entrenamiento.
- Requiere LeRobot y el entorno de ejecución correspondiente; no es un modelo de texto y no debe evaluarse con benchmarks de lenguaje.
- No se documentan limitaciones de idioma porque el modelo no procesa lenguaje natural en su uso previsto.
- El repositorio tiene muy pocas descargas y likes, lo que sugiere poca validación comunitaria del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteml/v1-tray-pick-place-smolvla
- Dataset de entrenamiento: https://huggingface.co/datasets/kiteml2/so101-pickup-tray
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de Kite para entrenamiento: https://docs.kiteml.com/platform-api/training-runs
- Plataforma Kite: https://kiteml.com
