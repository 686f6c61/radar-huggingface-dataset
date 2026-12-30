# AnhChenYun/act_cutlery_v1

## Resumen

`act_cutlery_v1` es una política de aprendizaje por imitación para robótica publicada por el usuario AnhChenYun en Hugging Face. Se ha entrenado con el framework LeRobot de Hugging Face sobre el dataset `blingblongringrong/cutlery-sm-v1` y utiliza la arquitectura ACT (Action Chunking with Transformers), presentada en el artículo arXiv 2304.13705, que predice bloques cortos de acciones en lugar de pasos individuales.

La política está pensada para control robótico de manipulación a partir de datos de teleoperación, con la tarea aparentemente centrada en la manipulación de cubertería (*cutlery*). El repositorio ocupa 0,2 GB y el fichero de pesos en safetensors contiene 51.673.736 parámetros, coherente con los modelos ACT de LeRobot para robots de tipo SO-100.

Es relevante ahora porque forma parte del ecosistema LeRobot, que permite entrenar, versionar y desplegar políticas de imitación con comandos de línea de comandos y un pipeline estandarizado, lo que reduce la fricción para reproducir experimentos de robótica de imitación en hardware asequible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer de imitación con codificador de observaciones |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de robótica; ventana de observación definida por el script de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un codificador de observaciones visuales (ResNet o ViT según configuración de LeRobot) con un transformer que genera *chunks* de acciones de duración fija. En lugar de predecir una acción por paso de control, predice una secuencia corta, lo que reduce el acumulamiento de errores y mejora la estabilidad en tareas de manipulación. El modelo utiliza condicionamiento por observación multimodal (típicamente imagen de cámara e estado proprioceptivo del robot) y se entrenó sobre el dataset `blingblongringrong/cutlery-sm-v1`, compuesto por episodios de teleoperación para la tarea de manipulación de cubertería.

No se dispone de información detallada sobre el número de tokens o episodios de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de refinamiento posteriores (RLHF, DPO o similares), ya que no es procedente en este tipo de políticas de imitación. Los metadatos indican que el entrenamiento se realizó con LeRobot y que el repositorio pesa 0,2 GB.

## Capacidades

- Aprendizaje por imitación para control robótico de manipulación a partir de demostraciones teleoperadas.
- Predicción de *chunks* de acciones (varias acciones por inferencia) mediante ACT.
- Condicionamiento sobre observaciones visuales y propioceptivas del robot (según configuración ACT estándar de LeRobot).
- Ejecución de políticas entrenadas en robots del ecosistema LeRobot, como el SO-100 follower (mencionado en la documentación de evaluación).
- Funciones de generación de código para entrenamiento e inferencia mediante comandos `lerobot-train` y `lerobot-record`.
- No dispone de soporte de tool calling, razonamiento de múltiples pasos ni capacidades de lenguaje natural.
- Capacidad multilingüe no disponible.
- No dispone de modo de razonamiento explícito ni de entrada de audio.

## Casos de uso

- Automatización de tareas de recogida y colocación de cubiertos: la política se desplegaría sobre un brazo robótico SO-100 o similar en una celda de laboratorio, ejecutando la secuencia aprendida de manipulación de cubertería directamente desde el modelo entrenado.
- Reproducción de experimentos de investigación en robótica de imitación: investigadores pueden descargar esta política como referencia para comparar con sus propios modelos ACT o para validar el pipeline de LeRobot.
- Pruebas de concepto en entornos de servicio de comedor: prototipos de asistente de mesa que recoge cubiertos mediante teleoperación previa y la política entrenada, con despliegue en un robot educativo o de bajo coste.
- Benchmark de infraestructura de inferencia robótica: la política sirve para medir latencia y throughput del stack de LeRobot y de controladores de robots SO-100 en una estación de trabajo con GPU.
- Entrenamiento incremental y *fine-tuning*: partiendo de esta política, un equipo puede adaptar el comportamiento a variaciones del entorno (por ejemplo, distinta disposición de cubiertos) con un dataset adicional propio.
- Docencia y formación en aprendizaje por imitación: ejemplo reproducible de entrenamiento de políticas ACT usando LeRobot, con comandos de entrenamiento y evaluación documentados y un dataset asociado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 51,7 millones de parámetros y pesos en safetensors (fp32), los pesos ocupan alrededor de 200 MB (coherente con el tamaño del repositorio de 0,2 GB). La VRAM necesaria en inferencia es baja, del orden de 1-2 GB incluyendo la carga de imágenes y buffers intermedios.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM resulta suficiente. Se deben considerar RTX 3060/4060 o superiores; en el lado profesional, A100 o H100 no aportan ventajas significativas para una política de este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo, y previsiblemente también en CPU para inferencia a baja frecuencia.
- Opciones de despliegue: LeRobot (`lerobot-train`, `lerobot-record`, `lerobot-eval`) es el flujo principal documentado; el modelo también puede cargarse con PyTorch y safetensors de forma directa. No se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI por no tratarse de un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. En una política ACT típica de este tamaño, la inferencia en GPU suele ejecutarse en decenas de milisegundos por *chunk*, pero no se han publicado mediciones específicas para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AnhChenYun/act_cutlery_v1 | 51.673.736 | no disponible (política robótica) | no disponible | Apache-2.0 | Hugging Face, vía LeRobot |
| Políticas ACT estándar de LeRobot | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face, vía LeRobot |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una política específica de una tarea de manipulación (cubertería) y de un dataset concreto; no generaliza fuera de la distribución de entrenamiento y del entorno físico del dataset.
- No es un modelo de lenguaje: no genera texto, no sigue instrucciones y no dispone de capacidades de razonamiento ni de tool calling.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de ejecutar acciones inadecuadas en entornos no vistos, por lo que requiere supervisión humana en pruebas iniciales.
- Sesgos y robustez: no hay información sobre sesgos, composición demográfica del dataset ni pruebas de robustez ante cambios de iluminación, posición de cámara o fondo.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificaciones, siempre que se conserve el aviso de licencia y la atribución.
- Caveats para producción: el modelo tiene 0 descargas y 0 «likes» en el momento de la ficha, y fue creado en diciembre de 2026; no existe evidencia pública de validación fuera del autor.
- No se documentan cuantizaciones ni versiones reducidas del modelo; el despliegue se apoya en PyTorch y safetensors.
- No se especifican requisitos de versión de LeRobot, ni pinning de pesos de configuración, lo que puede afectar la reproducibilidad entre versiones del framework.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnhChenYun/act_cutlery_v1
- Dataset asociado: https://huggingface.co/datasets/blingblongringrong/cutlery-sm-v1
- Paper ACT (arXiv 2304.13705): https://arxiv.org/abs/2304.13705
- Página del paper en Hugging Face: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas de imitación en LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
