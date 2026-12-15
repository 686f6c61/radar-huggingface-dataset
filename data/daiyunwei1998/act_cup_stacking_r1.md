# daiyunwei1998/act_cup_stacking_r1

## Resumen

`act_cup_stacking_r1` es una política de imitación para robótica entrenada con el método Action Chunking with Transformers (ACT), publicada por el usuario daiyunwei1998 en Hugging Face y empaquetada con la librería LeRobot. El modelo aprende a partir de datos de teleoperación a predecir fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación en tareas de manipulación de precisión. La tarea concreta para la que se ha entrenado es el apilamiento de vasos (cup stacking), según el identificador del dataset asociado `daiyunwei1998/cup_stacking_r1`.

El modelo tiene 51.673.736 parámetros (aproximadamente 51,7 M) y ocupa 0,2 GB en el repositorio, lo que lo sitúa en la categoría de políticas ligeras que pueden ejecutarse en hardware de consumo. La arquitectura es un transformer con codificador visual y decodificador de acciones, con un mecanismo de consulta (query) que agrega información del estado y de la observación visual para generar los chunks de acción. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas.

Su relevancia radica en que ejemplifica el flujo de trabajo actual de LeRobot: un pipeline reproducible de entrenamiento y evaluación con `lerobot-train` y `lerobot-record`, orientado a robots de bajo coste como el SO-100. Es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, por lo que debe considerarse un artefacto experimental más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con action chunking (ACT), codificador visual y decodificador de acciones |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación descrito en el paper arXiv:2304.13705. La política combina un codificador visual (habitualmente un ResNet preentrenado) que procesa las imágenes de la cámara, un codificador de estado que procesa las observaciones proprioceptivas del robot y un transformer que fusiona ambas representaciones mediante tokens de consulta aprendidos. El decodificador genera un chunk de K acciones futuras de forma conjunta, lo que mitiga el problema de compounding error típico de las políticas que predicen un único paso.

El entrenamiento se realiza con datos de teleoperación del dataset `daiyunwei1998/cup_stacking_r1`, que contiene episodios de demostración de la tarea de apilar vasos. No se dispone de información sobre el número de episodios, el número de tokens de entrenamiento (concepto no aplicable a este tipo de política), la composición del dataset ni si se aplicó RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal; la innovación principal es el propio mecanismo de action chunking y el uso de una pérdida de reconstrucción sobre el chunk completo.

## Capacidades

- Generación de acciones robóticas en forma de chunks de K pasos a partir de observaciones visuales y de estado.
- Control de manipulación para tareas de precisión, en concreto el apilamiento de vasos.
- Aprendizaje por imitación a partir de datos de teleoperación, sin necesidad de recompensas explícitas.
- Integración con el ecosistema LeRobot para entrenamiento (`lerobot-train`) y evaluación (`lerobot-record`).
- Ejecución en robots de bajo coste como el SO-100 follower, según el ejemplo de la model card.
- No dispone de capacidades de lenguaje, tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Apilamiento de vasos en entornos de laboratorio: el modelo ejecuta la política entrenada sobre el robot SO-100 para apilar vasos a partir de observaciones de cámara, usando los chunks de acción para reducir el error acumulado en secuencias largas.
- Investigación en aprendizaje por imitación: sirve como punto de partida reproducible para comparar variantes de ACT, cambiar el dataset de entrenamiento o evaluar el efecto del tamaño del chunk en la tasa de éxito.
- Prototipado de robots de bajo coste: al tener 51,7 M de parámetros y 0,2 GB de pesos, puede desplegarse en una GPU de consumo o incluso en un ordenador cercano al robot para tareas de manipulación sencillas.
- Automatización de tareas de pick-and-place en cadenas de montaje ligeras: el mismo pipeline de LeRobot permite reentrenar el modelo con nuevos datos de teleoperación para adaptarlo a otras piezas y geometrías.
- Evaluación comparativa de políticas robóticas: el modelo puede usarse como baseline en benchmarks internos de manipulación, comparando su tasa de éxito con otras políticas de LeRobot (diffusion policy, VQ-BeT, etc.).
- Formación de operadores: el flujo `lerobot-record` con `--episodes=10` permite grabar episodios de evaluación y mostrar al operador cómo se comporta la política antes de desplegarla en producción.
- Generación de datos sintéticos de evaluación: los rollouts del modelo pueden servir para analizar modos de fallo (por ejemplo, agarres fallidos o colisiones) y diseñar mejoras en el dataset de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de evaluación ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 51,7 M de parámetros en safetensors (aproximadamente 0,2 GB en fp32), la inferencia cabe holgadamente en cualquier GPU con 4 GB o más de VRAM; en fp16 el peso ronda los 0,1 GB.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA, desde una GTX 1650 o RTX 3050 hasta A100/H100; para entrenamiento se recomienda al menos una RTX 3090 o superior si se usan lotes grandes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer con soporte CUDA, y también en CPU para inferencia con latencia mayor.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), que carga el checkpoint desde el Hub o local; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen del robot, de la frecuencia de control y del hardware de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_cup_stacking_r1 | 51,7 M | no disponible | no disponible | apache-2.0 | Hugging Face (0 descargas) |
| Diffusion Policy (LeRobot) | no disponible | no disponible | no disponible | no disponible | disponible en LeRobot |
| VQ-BeT (LeRobot) | no disponible | no disponible | no disponible | no disponible | disponible en LeRobot |

No se dispone de datos numéricos de rendimiento para establecer una comparación cuantitativa con Diffusion Policy ni con VQ-BeT. La comparación se limita a la categoría (políticas de imitación para robótica en LeRobot) y a la licencia, que en este caso es Apache 2.0.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo está entrenado con un dataset concreto de apilamiento de vasos y probablemente generaliza mal a otras tareas, objetos o condiciones de iluminación.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de acciones erróneas o inseguras cuando la observación se sale de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje. La longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: el modelo tiene cero descargas y cero likes, no incluye métricas de evaluación publicadas y la model card no documenta el número de episodios de entrenamiento ni la tasa de éxito. Antes de usarlo en producción debe validarse en el robot objetivo y con condiciones reales de iluminación y disposición de objetos.
- La tarea está acotada al apilamiento de vasos; cualquier otro uso requiere reentrenamiento con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daiyunwei1998/act_cup_stacking_r1
- Dataset asociado: https://huggingface.co/datasets/daiyunwei1998/cup_stacking_r1
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
