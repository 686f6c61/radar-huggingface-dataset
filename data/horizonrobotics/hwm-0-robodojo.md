# HorizonRobotics/HWM-0-RoboDojo

## Resumen

HWM-0 RoboDojo es un checkpoint de política robótica publicado por Horizon Robotics dentro de la familia HWM-0 (Horizon World Model), orientada a manipulación bimanual de largo horizonte sobre el brazo ARX X5 en el entorno de benchmark RoboDojo. El modelo combina un planificador visual de subtareas con un modelo de predicción de vídeo que condiciona la generación de acciones, formando un pipeline de visión-lenguaje-acción (VLA) con aproximadamente 5.874 millones de parámetros totales.

La arquitectura integra un codificador visión-lenguaje que interpreta la instrucción de tarea y las vistas de cámara, un planificador visual que identifica la siguiente subtarea a partir de imágenes de cabeza y muñeca junto con historial visual, y un modelo de acción que reutiliza características de seis capas del planificador para predecir secuencias de comandos de efector final absolutos. El adaptador de evaluación emplea hasta 20 segundos de historial de la cámara de cabeza.

Es relevante ahora porque propone un enfoque unificado de modelado del mundo para escalar el aprendizaje robótico a partir de vídeos humanos, demostraciones de robot e interacciones simuladas, y publica los pesos bajo licencia Apache 2.0 con scripts de evaluación reproducibles. El repositorio ocupa 40,7 GB y el checkpoint se distribuye en formato safetensors mediante la librería `hwm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline VLA con planificador visual y modelo de predicción de vídeo (world model); detalles internos no disponibles |
| Parametros totales | 5.874.212.372 (aprox. 5,87 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el adaptador de evaluación usa hasta 20 s de historial de cámara de cabeza) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `hwm`, integración con `diffusers`) |

## Arquitectura y entrenamiento

HWM-0 es una política de visión-lenguaje-acción construida sobre un modelo de mundo. El pipeline se organiza en tres componentes: un codificador visión-lenguaje que procesa la instrucción y las vistas de cámara; un planificador visual que, dado el historial visual y las imágenes de cabeza y muñeca, determina la siguiente subtarea; y un modelo de acción que toma características de seis capas del planificador y del modelo de predicción de vídeo para emitir una secuencia de comandos absolutos de efector final. El checkpoint incluye el planificador entrenado como parte de la política, y se ofrece un inicializador independiente (rama `planner-v1.0`) para entrenamiento conjunto.

El entrenamiento combina tres fuentes: vídeos humanos, demostraciones de robot e interacciones simuladas. No se han publicado en la información disponible el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación destacable es el acoplamiento entre predicción de vídeo y generación de acciones: las características del modelo de mundo condicionan la política, lo que permite razonar sobre la evolución visual de la escena antes de actuar.

## Capacidades

- Planificación visual de subtareas para manipulación bimanual de largo horizonte.
- Generación de secuencias de acciones robóticas en coordenadas absolutas de efector final.
- Interpretación de instrucciones en lenguaje natural junto con vistas de cámara (cabeza y muñeca).
- Condicionamiento por historial visual de hasta 20 segundos en el adaptador de evaluación.
- Predicción de vídeo como modelo de mundo para anticipar la evolución de la escena.
- Integración con el benchmark RoboDojo sobre el brazo ARX X5.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes de texto o modos de razonamiento: no aplicable o no disponible para este tipo de modelo.

## Casos de uso

- Manipulación bimanual en RoboDojo: el modelo ejecuta tareas de largo horizonte sobre el ARX X5 dividiéndolas en subtareas mediante el planificador visual, usando las vistas de cabeza y muñeca para localizar objetos y planificar la siguiente acción.
- Evaluación reproducible de políticas VLA: los scripts de evaluación del repositorio permiten cargar el checkpoint con `--model` y comparar resultados frente a otras políticas en el mismo benchmark.
- Investigación en modelado del mundo para robótica: las características de seis capas del planificador que condicionan la predicción de vídeo sirven para estudiar cómo el modelado del mundo mejora la política de acción.
- Entrenamiento conjunto de planificador y política: el inicializador independiente de la rama `planner-v1.0` permite reentrenar el planificador junto con el resto del pipeline sobre nuevos datos de demostración.
- Aprendizaje a partir de vídeo humano: el modelo está entrenado con vídeos humanos además de demostraciones, por lo que es adecuado para experimentos de transferencia de vídeo a política robótica.
- Prototipado de tareas de pick-and-place bimanual en simulación: las interacciones simuladas incluidas en el entrenamiento permiten usar el checkpoint como punto de partida para nuevas tareas simuladas antes de transferir a hardware.
- Análisis de historial visual en tareas de memoria: el uso de hasta 20 segundos de historial de cámara de cabeza lo hace apto para tareas donde la posición de objetos depende de acciones previas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5.874 millones de parámetros en safetensors, la inferencia en precisión completa requeriría del orden de 12 GB solo para pesos, más memoria para el modelo de vídeo y el historial visual.
- GPU recomendadas: no disponibles; por el tamaño del repositorio (40,7 GB) y el pipeline de vídeo, se requiere una GPU de centro de datos o de gama alta, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: scripts de evaluación del repositorio `HorizonRobotics/HWM` mediante el argumento `--model`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia de categoría, HWM-0 RoboDojo pertenece a la familia de políticas VLA con modelado del mundo para manipulación robótica, pero no se dispone de cifras de parámetros, contexto ni rendimiento de alternativas para establecer una comparación rigurosa.

## Limitaciones y advertencias

- El checkpoint está entrenado específicamente para el brazo ARX X5 y el benchmark RoboDojo; su transferencia a otros robots o entornos no está garantizada.
- No se dispone de información sobre sesgos, tasas de alucinación ni comportamiento fuera de distribución.
- El adaptador de evaluación está limitado a 20 segundos de historial de cámara de cabeza, lo que restringe tareas que requieran memoria más larga.
- La licencia Apache 2.0 cubre los pesos, pero RoboDojo, XPolicyLab, Isaac Sim y sus activos tienen términos separados que deben revisarse antes de uso comercial o redistribución.
- Al redistribuir pesos o derivados hay que incluir la licencia, marcar archivos modificados y conservar los avisos de copyright y atribución de `NOTICE.md`.
- El repositorio ocupa 40,7 GB, lo que exige verificar la integridad con `SHA256SUMS` tras la descarga.
- No se indican idiomas soportados ni tipos de cuantización, por lo que el despliegue en entornos con restricciones de memoria no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/HorizonRobotics/HWM-0-RoboDojo
- Informe técnico (arXiv): https://arxiv.org/abs/2612.24933
- Proyecto: https://horizonrobotics.github.io/HWM/
- Código: https://github.com/HorizonRobotics/HWM
- Colección de modelos: https://huggingface.co/collections/HorizonRobotics/hwm
- RoboDojo: https://github.com/RoboDojo-Benchmark/RoboDojo
- Rama del inicializador del planificador: https://huggingface.co/HorizonRobotics/HWM-0-RoboDojo/tree/planner-v1.0
- Checkpoint original: https://huggingface.co/HorizonRobotics/HWM-0-RoboDojo/tree/d107984ca93a7a8fae35aa48753619d834d696d6
