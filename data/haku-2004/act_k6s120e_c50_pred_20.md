# Haku-2004/act_k6s120e_c50_pred_20

## Resumen

`act_k6s120e_c50_pred_20` es una política de imitación basada en ACT (Action Chunking with Transformers) publicada por el usuario Haku-2004 en Hugging Face y entrenada con la librería LeRobot de Hugging Face. ACT es un método de aprendizaje por imitación que predice bloques cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación en tareas de manipulación robótica y suele lograr tasas de éxito altas partiendo de datos de teleoperación.

El modelo se distribuye como checkpoint de LeRobot en formato safetensors, con 51.621.514 parámetros y un tamaño de repositorio de 0,2 GB. Está asociado al dataset `Haku-2004/k6_4seg` y su pipeline declarado es `robotics`. La nomenclatura del repositorio (`k6s120e_c50_pred_20`) sugiere una configuración concreta de entrenamiento (posiblemente 6 tareas o claves, 120 épocas y chunk de 50 pasos), aunque el autor no documenta estos parámetros en la model card.

Su relevancia es acotada: no es un modelo de lenguaje generalista, sino un policy especializado para un robot y un dataset concretos, útil como ejemplo reproducible de entrenamiento de políticas ACT con LeRobot y como punto de partida para experimentos de imitación en robótica de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de chunks de acción |
| Parametros totales | 51.621.514 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de robótica basada en observaciones, no en texto) |
| Tipos de cuantizacion | no disponible (checkpoint safetensors en precisión de entrenamiento; no se documentan versiones cuantizadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint LeRobot) |

## Arquitectura y entrenamiento

ACT combina un backbone de visión (codificador de imágenes de las cámaras del robot) con un transformer encoder-decoder que recibe el estado de las articulaciones y predice un chunk de acciones futuras de forma conjunta. La innovación principal del método es precisamente esa predicción por chunks: en lugar de emitir una acción por paso de control, el modelo genera una secuencia de K acciones, lo que mitiga el problema de compounding error típico de los métodos de imitación paso a paso y permite frecuencias de control más estables.

El entrenamiento se realizó con LeRobot sobre el dataset `Haku-2004/k6_4seg`, compuesto por episodios de teleoperación. No se documentan en la información disponible el número de tokens, la composición del dataset, el número de episodios, el tipo de robot ni si hubo etapas de refinamiento posteriores (RLHF/DPO no aplica en este dominio). El sufijo `pred_20` del nombre del repositorio podría indicar el horizonte de predicción o el número de pasos del chunk, pero no está confirmado por el autor.

## Capacidades

- Predicción de acciones robóticas por chunks a partir de observaciones visuales y del estado del robot.
- Aprendizaje por imitación a partir de datos de teleoperación.
- Control de robots manipuladores compatibles con LeRobot (la model card muestra ejemplos con `so100_follower`).
- Integración con el ecosistema LeRobot para entrenamiento (`lerobot-train`) y evaluación (`lerobot-record`).
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Manipulación robótica de precisión en laboratorio: el modelo predice chunks de acciones que suavizan el control y reducen el error acumulado en tareas de pick-and-place con el robot `so100_follower` usado en los ejemplos de la model card.
- Reproducción de experimentos de imitación: sirve como checkpoint de referencia para validar pipelines de LeRobot y comparar configuraciones de entrenamiento (épocas, chunk size, resolución de imagen) sobre el dataset `k6_4seg`.
- Automatización de tareas repetitivas en entornos controlados: al estar entrenado con teleoperación, puede desplegarse en celdas de trabajo donde la variabilidad de objetos y posiciones sea baja.
- Base para fine-tuning en robótica de bajo coste: sus 51,6 M de parámetros permiten reentrenar o adaptar la política en una GPU de consumo con datasets pequeños de teleoperación.
- Evaluación comparativa de políticas ACT: útil como baseline en estudios que comparen ACT frente a difusión de políticas (Diffusion Policy) u otros métodos de imitación.
- Docencia y formación en robótica con IA: ejemplo completo y reproducible de entrenamiento y despliegue de una política de imitación con LeRobot, desde la recogida de datos hasta la evaluación con `lerobot-record`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión FP32 para los 51,6 M de parámetros, más el coste de las imágenes de entrada (dependiente de la resolución de las cámaras del robot); en la práctica, cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA es suficiente; el ejemplo de la model card usa `--policy.device=cuda`. Una RTX 3060 o superior es más que suficiente para inferencia y para reentrenamiento con datasets pequeños.
- Cabe en GPU de consumo: sí, en toda la gama actual (RTX 20xx, 30xx, 40xx) e incluso en GPUs integradas con suficiente memoria para el modelo, aunque el entrenamiento se beneficia de CUDA.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), carga directa de safetensors con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen de la frecuencia de control del robot y de la resolución de las cámaras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `act_k6s120e_c50_pred_20` (este) | 51,6 M | no aplica | no disponible | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Políticas ACT de referencia en LeRobot | no disponible | no aplica | no disponible | apache-2.0 (según repositorio) | Hugging Face / LeRobot |
| Diffusion Policy (alternativa de imitación) | no disponible | no aplica | no disponible | no disponible | Repositorios de investigación |

No se dispone de datos comparativos publicados en la información proporcionada para establecer una comparación cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo especializado: no es un modelo de lenguaje ni un modelo multimodal general; no debe evaluarse con benchmarks de texto.
- Entrenado sobre un dataset concreto (`Haku-2004/k6_4seg`) y, presumiblemente, un robot concreto; su generalización a otras tareas, objetos o morfologías no está documentada.
- Riesgo de sobreajuste al entorno de entrenamiento: las políticas de imitación ACT son sensibles a cambios de iluminación, fondo, posición de cámara y variabilidad de objetos.
- Sin métricas publicadas: no hay tasas de éxito, curvas de aprendizaje ni comparaciones con baselines en la información disponible, por lo que no se puede evaluar su calidad objetiva.
- Repositorio sin documentación específica: la model card es la plantilla genérica de LeRobot; no se detallan hiperparámetros, número de episodios, resolución de imagen ni configuración del chunk.
- Nomenclatura ambigua: `k6s120e_c50_pred_20` no está explicada por el autor; cualquier interpretación de estos valores es especulativa.
- Licencia apache-2.0: permite uso comercial y modificación, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Sin soporte multilingüe ni de texto: cualquier uso fuera del dominio robótico carece de sentido.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Haku-2004/act_k6s120e_c50_pred_20
- Dataset asociado: https://huggingface.co/datasets/Haku-2004/k6_4seg
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
