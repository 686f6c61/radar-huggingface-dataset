# Haku-2004/act_k6s45e_c50_pred_20

## Resumen

`act_k6s45e_c50_pred_20` es una política de robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo lo publica el usuario Haku-2004 en Hugging Face, se ha entrenado con la librería LeRobot y está asociado al dataset `Haku-2004/k6_4seg`. El repositorio ocupa 0,2 GB y los metadatos del Hub indican 51.621.514 parámetros de pesos completos.

El modelo resuelve el problema de control robótico a partir de demostraciones teleoperadas: dada una observación (típicamente imágenes de cámara y estado del robot), devuelve una secuencia de acciones que se ejecutan de forma conjunta, lo que reduce el error de acumulación típico de los enfoques paso a paso. Es relevante para desarrolladores que quieran reproducir o adaptar políticas de manipulación con LeRobot sin partir de cero, aunque se trata de un checkpoint concreto de un experimento (el nombre sugiere una configuración concreta de entrenamiento: k6, 45 épocas, c50, predicción 20) y no de un modelo generalista.

No hay información en la model card sobre idiomas, datos de entrenamiento detallados ni resultados de evaluación. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.621.514 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; ACT opera sobre ventanas de observación e historial de acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. La arquitectura combina un backbone de visión (codificador de imágenes) con un transformer que procesa las observaciones y un decodificador que genera un *chunk* de acciones futuras (en lugar de una sola acción por paso). El entrenamiento se realiza sobre datos de teleoperación, habitualmente con un objetivo de reconstrucción tipo CVAE (autoencoder variacional condicional) que modela la variabilidad de las demostraciones humanas.

En este caso concreto, el modelo se ha entrenado con LeRobot sobre el dataset `Haku-2004/k6_4seg`. La model card no detalla el número de episodios, la composición del dataset, el número de tokens ni si hubo fases de RLHF/DPO (no aplica en este dominio). El nombre del checkpoint (`k6s45e_c50_pred_20`) sugiere una configuración concreta de hiperparámetros (posiblemente 6 claves o cámaras, 45 épocas, chunk de 50 y predicción de 20 pasos), pero no hay confirmación en la documentación. No se documentan innovaciones adicionales más allá de las propias de ACT.

## Capacidades

- Predicción de fragmentos de acción (action chunking) para control robótico de manipulación.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Procesamiento de observaciones visuales (imágenes de cámara) y estado del robot.
- Integración nativa con el ecosistema LeRobot: entrenamiento con `lerobot-train` y evaluación con `lerobot-record`.
- Compatible con robots tipo SO-100 follower (según el ejemplo de la model card).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No se documentan modos especiales (thinking, visión general, audio) más allá del codificador visual propio de ACT.

## Casos de uso

- Manipulación robótica de precisión en laboratorio: el modelo predice chunks de acciones que se ejecutan de forma conjunta, lo que reduce el error acumulado en tareas de pick-and-place con el robot SO-100.
- Reproducción de experimentos de investigación en imitación: sirve como checkpoint de referencia para comparar configuraciones de entrenamiento ACT con LeRobot sobre el mismo dataset `k6_4seg`.
- Fine-tuning sobre nuevos datasets de teleoperación: al estar en formato LeRobot y con licencia Apache 2.0, se puede reentrenar con `lerobot-train` sobre datos propios para adaptar la política a otra tarea.
- Evaluación automatizada de políticas: el flujo `lerobot-record` con `--policy.path` permite ejecutar episodios de evaluación y medir tasas de éxito de forma reproducible.
- Prototipado de pipelines de robótica en simulación o hardware de bajo coste: el tamaño (0,2 GB, ~51,6 M de parámetros) permite inferencia en GPUs de consumo y en equipos de laboratorio modestos.
- Educación y formación en robótica: ejemplo práctico de un pipeline completo de aprendizaje por imitación (dataset, entrenamiento, evaluación) con herramientas open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~51,6 M de parámetros en fp32 serían aproximadamente 0,2 GB de pesos, más el coste del codificador visual y los buffers de inferencia (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente para inferencia.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, aunque no hay datos oficiales.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), integración con robots SO-100 follower; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni de modelos comparables en la información disponible. Como referencia cualitativa, ACT se compara habitualmente en el paper original con políticas de imitación como Diffusion Policy o BC Transformer, pero no hay resultados de este checkpoint concreto para establecer una comparación numérica.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_k6s45e_c50_pred_20 | 51.621.514 | no disponible | no disponible | apache-2.0 | Hugging Face (Haku-2004) |
| ACT (paper original) | no disponible | no disponible | reportado en paper | no disponible | paper arXiv:2304.13705 |
| Diffusion Policy | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un checkpoint concreto de un experimento; su nombre sugiere hiperparámetros específicos, pero no hay documentación que confirme su configuración ni su rendimiento.
- No hay resultados de evaluación publicados: no se conoce la tasa de éxito en la tarea para la que se entrenó.
- Depende del dataset `Haku-2004/k6_4seg` y del entorno de robot concreto; generalizar a otras tareas, robots o condiciones de iluminación requerirá reentrenamiento o fine-tuning.
- Riesgo de sobreajuste a las demostraciones de teleoperación del dataset, con degradación fuera de distribución.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento simbólico ni multilingüismo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Haku-2004/act_k6s45e_c50_pred_20
- Paper ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Dataset asociado: https://huggingface.co/datasets/Haku-2004/k6_4seg
