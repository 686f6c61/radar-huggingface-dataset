# Juro2008/act_jenga_parallel_v3_50ep_100k

## Resumen

`act_jenga_parallel_v3_50ep_100k` es un checkpoint de política robótica entrenado con el método Action Chunking with Transformers (ACT), una técnica de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. Lo publica el usuario Juro2008 en Hugging Face, empaquetado con la librería LeRobot de Hugging Face y entrenado sobre el conjunto de datos `Juro2008/jenga_parallel_v3`, orientado a una tarea de manipulación con piezas de Jenga.

El modelo es un transformer de aproximadamente 51,67 millones de parámetros, con pesos en formato safetensors y un tamaño de repositorio de 0,2 GB. No es un modelo de lenguaje: es un policy de robótica que mapea observaciones (imágenes y estado del robot) a comandos de actuación, y se ejecuta mediante los scripts `lerobot-train` y `lerobot-record`.

Su relevancia es acotada pero práctica: sirve como ejemplo reproducible de un pipeline completo de imitación con LeRobot, con licencia Apache 2.0, y como base para evaluar o reentrenar políticas ACT en tareas de ensamblaje o apilado con robots tipo SO-100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ACT (Action Chunking with Transformers), aprendizaje por imitación |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación definida por el dataset) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 0,2 GB) |
| Libreria | LeRobot |
| Pipeline | robotics |
| Dataset de entrenamiento | Juro2008/jenga_parallel_v3 |
| Epocas / pasos | 50 epocas, 100k (segun el nombre del checkpoint) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. La política combina un codificador visual (habitualmente ResNet) con un transformer encoder-decoder que recibe la observación actual y predice un chunk de acciones futuras, lo que reduce el error de acumulación y mejora la estabilidad frente a políticas paso a paso. El entrenamiento se realiza a partir de datos de teleoperación, sin recompensas ni refuerzo.

En este checkpoint concreto, el entrenamiento se ha ejecutado con LeRobot sobre el dataset `Juro2008/jenga_parallel_v3`, con 50 épocas y 100k pasos según la nomenclatura del repositorio. No se dispone de información sobre el número de episodios, la composición del dataset, la resolución de las cámaras, la frecuencia de control ni si se aplicaron aumentos de datos. Tampoco consta el uso de RLHF, DPO ni técnicas de decodificación especulativa, que no aplican a este tipo de política.

## Capacidades

- Predicción de chunks de acciones para control robótico de manipulación.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Integración nativa con el ecosistema LeRobot: entrenamiento con `lerobot-train` y evaluación con `lerobot-record`.
- Ejecución sobre robots compatibles con LeRobot, como el `so100_follower` citado en la model card.
- Carga desde el Hub de Hugging Face mediante `--policy.path`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Evaluación reproducible de políticas ACT: cargar el checkpoint con `lerobot-record --policy.path=Juro2008/act_jenga_parallel_v3_50ep_100k` y medir la tasa de éxito en la tarea de Jenga durante 10 episodios, tal como propone la model card.
- Punto de partida para fine-tuning: reentrenar con `lerobot-train --policy.type=act` sobre un dataset propio de manipulación y comparar curvas de pérdida frente a este checkpoint de referencia.
- Banco de pruebas de infraestructura robótica: validar pipelines de adquisición de datos, calibración de cámaras y latencia de inferencia antes de abordar tareas más complejas.
- Investigación en aprendizaje por imitación: usar el modelo como línea base para estudiar el efecto del tamaño del chunk de acciones o de la resolución de observación en tareas de apilado.
- Demostraciones educativas: ilustrar el flujo completo de LeRobot (dataset, entrenamiento, evaluación) en cursos o talleres de robótica con hardware de bajo coste tipo SO-100.
- Prototipado de tareas de ensamblaje o apilado en entornos controlados, donde la precisión requerida es moderada y el espacio de estados está acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,67 millones de parámetros en safetensors (0,2 GB de repositorio), la inferencia cabe holgadamente en GPUs consumer de gama media.
- GPU recomendadas: no disponibles en la documentación; el comando de entrenamiento de la model card usa `--policy.device=cuda`, por lo que se asume una GPU NVIDIA con CUDA.
- Cabe en GPU consumer: sí, por el tamaño del modelo; no se especifica el modelo mínimo.
- Opciones de despliegue: LeRobot (`lerobot-train`, `lerobot-record`); no consta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_jenga_parallel_v3_50ep_100k | 51,67 M | no aplica | sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Otras políticas ACT en LeRobot Hub | no disponible | no aplica | no disponible | variable | Hugging Face |
| Políticas Diffusion Policy (LeRobot) | no disponible | no aplica | no disponible | variable | Hugging Face |

No se dispone de datos comparativos publicados para este checkpoint frente a alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse con teleoperación, hereda los sesgos y la variabilidad del operador y del entorno de recogida.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de generalización pobre fuera de la distribución del dataset de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; revisar las obligaciones de la licencia en producción.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, sin validación externa; no consta evaluación de tasa de éxito; la tarea está acotada a Jenga y al robot y configuración usados en la recogida de datos; no se documentan resoluciones de cámara, frecuencia de control ni calibración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Juro2008/act_jenga_parallel_v3_50ep_100k
- Dataset: https://huggingface.co/datasets/Juro2008/jenga_parallel_v3
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
