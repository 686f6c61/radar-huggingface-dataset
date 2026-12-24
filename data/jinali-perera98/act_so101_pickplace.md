# jinali-perera98/act_so101_pickplace

## Resumen

`act_so101_pickplace` es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), una técnica de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. Ha sido desarrollada por el usuario jinali-perera98 y publicada en el Hub de Hugging Face mediante la librería LeRobot de Hugging Face. El checkpoint está especializado en una única tarea física: introducir un ladrillo de Lego rosa en una caja transparente, sobre un brazo robótico SO-101/`so100_follower` con dos cámaras (una superior y otra lateral).

La relevancia actual del modelo es más metodológica que de rendimiento: sirve como ejemplo reproducible de entrenamiento de políticas de imitación con LeRobot 0.7.2, con código de entrenamiento e inferencia documentado y un conjunto de datos abierto asociado. El repositorio ocupa 0,2 GB y declara 51.668.614 parámetros totales, cifra que corresponde a la arquitectura ACT con codificador visual ResNet y codificador/decodificador transformer.

No es un modelo de lenguaje: no genera texto, no razona sobre instrucciones y no soporta tool calling. Su interfaz son observaciones de estado articular (6 dimensiones) y dos imágenes RGB de 480x640, y produce un tensor de acción de 6 dimensiones a 30 FPS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): transformer con codificador visual y decodificador de acciones por chunk, condicionado a estado y camaras |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana temporal definida por la observacion y el chunk de acciones configurado) |
| Tipos de cuantizacion | no disponible (repositorio en safetensors; el modelo card no documenta cuantizaciones) |
| Idiomas soportados | no disponible (modelo de robótica sin entrada ni salida de lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `lerobot`) |

Datos adicionales de interfaz y entrenamiento: entrada `observation.state` de forma (6,), `observation.images.up` y `observation.images.side` de forma (3, 480, 640); salida `action` de forma (6,). Tipo de robot: `so100_follower`. Cámaras: `up` y `side`. Repositorio: 0,2 GB. Descargas y «likes» registrados: 0.

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que, en lugar de regresar la siguiente acción, predice un chunk de acciones futuras. La arquitectura combina un respaldo visual (codificador convolucional tipo ResNet sobre cada cámara, aquí dos) con un codificador transformer que fusiona las características visuales con el estado propioceptivo y un decodificador transformer que genera el chunk de acciones. Esta formulación busca mitigar la varianza de errores compuestos típica de las políticas paso a paso y favorece la suavidad de la trayectoria en robots manipuladores de bajo coste.

El entrenamiento se realizó con LeRobot 0.7.2 sobre el conjunto de datos `lerobot/svla_so101_pickplace`: 50 episodios, 11.939 frames a 30 FPS, con la instrucción textual «pink lego brick into the transparent box». La configuración declara 20.000 pasos de entrenamiento, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta el número de tokens (no aplica), ni el uso de RLHF/DPO, ni técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Control de manipulación robótica mediante imitación: genera comandos de acción de 6 dimensiones a partir de estado articular y dos vistas de cámara.
- Predicción por chunks de acciones, lo que reduce el ruido temporal y alivia el problema de errores acumulados en política paso a paso.
- Fusión multimodal de dos cámaras (vista superior y vista lateral) más estado propioceptivo.
- Inferencia en tiempo real a 30 FPS mediante `lerobot-rollout` sobre el robot `so100_follower`.
- Especialización en una sola tarea: colocar un ladrillo de Lego rosa en una caja transparente.
- Reentrenamiento sencillo con `lerobot-train` y `--policy.type=act` sobre cualquier conjunto de datos LeRobot compatible.
- No soporta generación de texto, razonamiento lingüístico, código, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Reproducción de la tarea de pick-and-place en laboratorio: ejecutar `lerobot-rollout` con el checkpoint y el robot `so100_follower` para validar el pipeline completo de LeRobot (hardware, calibración, cámaras y política) antes de entrenar modelos propios.
- Base para fine-tuning en tareas de manipulación con juguetes pequeños: el checkpoint parte de una tarea concreta de «pink lego brick into the transparent box» y puede reentrenarse con nuevos objetos o contenedores, reduciendo el tiempo hasta la primera política funcional.
- Evaluación comparativa de métodos de imitación: usar el mismo conjunto de datos (50 episodios, 11.939 frames) para comparar ACT frente a políticas basadas en difusión o flow matching, con la ventaja de contar con una configuración de referencia documentada (AdamW, 1e-5, 20.000 pasos).
- Docencia y formación en aprendizaje por imitación aplicado: el repositorio y su model card sirven como ejercicio práctico de recogida de datos teleoperados y entrenamiento reproducible con semilla fija (1000).
- Integración en cadenas de benchmarking de robótica abierta: como política de referencia de bajo coste (0,2 GB, 51,7 M de parámetros) para validar el entorno de inferencia antes de desplegar modelos mayores en el mismo banco de pruebas.
- Prototipado de automatización de tareas repetitivas de clasificación en entorno controlado: la política consume dos vistas de cámara y estado articular, lo que permite prototipar una estación de trabajo con instrucciones fijas y sin interacción lingüística.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La propia model card indica que aún no se han proporcionado resultados de evaluación: no hay tabla de ensayos, éxitos ni tasa de éxito en robot real, ni evaluación en el simulador. Tampoco se documentan métricas de pérdida o de seguimiento de trayectoria.

## Requisitos de hardware

- Inferencia en robot real: el checkpoint ocupa 0,2 GB en safetensors, con 51,7 M de parámetros, de modo que el peso del modelo cabe sobradamente en cualquier GPU consumer (RTX 3060/4060 en adelante) y probablemente en CPU, aunque la model card no documenta requisitos de VRAM ni latencia.
- El coste real de inferencia no es la memoria del modelo, sino el procesamiento de dos imágenes de 480x640 a 30 FPS junto con el bucle de control del robot; se recomienda una GPU dedicada con CUDA, ya que los ejemplos oficiales usan `--policy.device=cuda` para entrenamiento.
- Opciones de despliegue: `lerobot-rollout` para ejecución sobre el robot y `lerobot-train` para entrenamiento; ambos con `--policy.type=act` o `--policy.path`.
- No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI: no son aplicables, porque el modelo no es de lenguaje y no expone una interfaz de texto.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- GPU recomendadas: no disponibles en la información proporcionada; el repositorio no incluye ninguna recomendación de hardware.

## Comparativa con modelos similares

No se dispone en la información proporcionada de fichas técnicas ni de métricas de otros checkpoints ACT entrenados sobre `lerobot/svla_so101_pickplace` ni de políticas alternativas (por ejemplo, basadas en flow matching o difusión) sobre el mismo conjunto de datos, por lo que no es posible construir una comparativa cuantitativa fiable.

| Aspecto | act_so101_pickplace | Alternativas comparables |
|---|---|---|
| Parametros | 51.668.614 | no disponible |
| Contexto temporal | ventana definida por la observacion y el chunk de acciones | no disponible |
| Rendimiento en tarea | sin resultados publicados | no disponible |
| Licencia | no disponible | no disponible |
| Disponibilidad | 0 descargas, 0 likes en el Hub | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: el campo aparece como «More Information Needed», por lo que no puede asumirse uso comercial sin consultar al autor.
- Evaluación inexistente: no hay resultados de éxito en robot real, ni número de ensayos, ni tasas de éxito, lo que impide estimar la fiabilidad en producción.
- Especialización extrema: la política solo cubre una tarea («pink lego brick into the transparent box») y depende de la posición de las cámaras, la iluminación y la configuración de la escena de entrenamiento; cambios en posiciones de objetos o distractores no han sido evaluados.
- Dependencia de hardware concreto: requiere un robot `so100_follower` con dos cámaras denominadas `up` y `side`, y los nombres de cámara deben coincidir con las claves de observación del entrenamiento; port y rutas de cámara son específicos de cada máquina.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí de error compuesto en la ejecución motora; el método mitiga, no elimina, la acumulación de errores.
- Sesgos conocidos: no disponibles; no hay auditoría documentada sobre rendimiento según objetos, colores, orientaciones o condiciones de iluminación.
- Sin soporte de lenguaje: no se puede dirigir la política con instrucciones en texto; el campo `task` es una cadena descriptiva del conjunto de datos, no una entrada de control dinámica.
- Metadatos incompletos: idiomas y cuantizaciones no documentados, y el número de descargas y likes es cero, lo que refleja la ausencia de validación por parte de la comunidad.
- Tamaño del conjunto de datos reducido: 50 episodios y 11.939 frames limitan la generalización a variaciones de la tarea.
- Enlace de la documentación: la model card original menciona etiquetas «think» en la plantilla del procedimiento de entrenamiento/inferencia, sin que estas formen parte de las entradas o salidas del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinali-perera98/act_so101_pickplace
- Conjunto de datos: https://huggingface.co/datasets/lerobot/svla_so101_pickplace
- Visualizador del conjunto de datos: https://huggingface.co/spaces/lerobot/visualize_dataset?path=lerobot/svla_so101_pickplace
- Artículo ACT (arXiv 2304.13705): https://arxiv.org/abs/2304.13705 y https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación completa de LeRobot: https://huggingface.co/docs/lerobot/index
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
