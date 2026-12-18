# cssam/act_toy_blocks_d1_d2_full_photo_150k

## Resumen

`cssam/act_toy_blocks_d1_d2_full_photo_150k` es una política de imitación basada en Action Chunking with Transformers (ACT), un método de aprendizaje por imitación publicado en arXiv:2304.13705 que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo ha sido entrenado y publicado en Hugging Face Hub mediante LeRobot, la librería de robótica de Hugging Face, y está asociado al dataset `cssam/toy_blocks_d1_d2_full`.

La política está orientada a tareas robóticas de manipulación con bloques (toy blocks), con datos de teleoperación, y su pipeline declarado es `robotics`. El checkpoint ocupa aproximadamente 0,2 GB y contiene 51.673.736 parámetros de pesos completos según los metadatos del Hub, lo que lo sitúa en el rango de políticas de imitación ligeras aptas para inferencia en tiempo real en hardware de consumo.

Su relevancia es práctica: sirve como ejemplo reproducible de entrenamiento y evaluación de políticas ACT con LeRobot, e incluye en la model card los comandos exactos de entrenamiento (`lerobot-train`) y de evaluación (`lerobot-record`) para robots tipo `so100_follower`. No obstante, se trata de un modelo de autor individual con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni documentación adicional sobre el dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de aprendizaje por imitación |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de robótica, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice chunks de acciones de corta duración en lugar de una acción por paso, lo que reduce el error de acumulación y mejora las tasas de éxito en tareas de manipulación. La arquitectura combina un codificador de observaciones (visión y estado del robot) con un transformer que genera secuencias de acciones, entrenado a partir de datos de teleoperación.

El modelo se ha entrenado con LeRobot sobre el dataset `cssam/toy_blocks_d1_d2_full`, cuyo contenido específico (número de episodios, frecuencia de muestreo, composición de observaciones) no está documentado en la información disponible. El sufijo `150k` del identificador sugiere 150.000 pasos de entrenamiento, aunque este dato no está confirmado en la model card. No se dispone de información sobre técnicas de regularización, aumento de datos ni ajuste fino posterior.

## Capacidades

- Predicción de chunks de acciones para control robótico de manipulación (tarea de bloques de juguete).
- Aprendizaje por imitación a partir de datos de teleoperación.
- Integración nativa con el ecosistema LeRobot para entrenamiento (`lerobot-train`) y evaluación (`lerobot-record`).
- Inferencia sobre robots tipo `so100_follower` según el ejemplo de la model card.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento explícito ni capacidades de visión generalistas más allá del codificador de observaciones propio de ACT.

## Casos de uso

- Manipulación de bloques en laboratorio: la política predice chunks de acciones a partir de observaciones visuales y de estado, adecuada para tareas de pick-and-place reproducibles con el robot `so100_follower`.
- Reproducción de experimentos de investigación en imitación: sirve como checkpoint de referencia para comparar variantes de ACT entrenadas con LeRobot sobre el mismo dataset.
- Evaluación de pipelines de LeRobot: el comando `lerobot-record` con `--policy.path` permite medir tasas de éxito en 10 episodios de evaluación sin reentrenar.
- Prototipado de robots de bajo coste: al tener ~51,7 M de parámetros y 0,2 GB de pesos, puede ejecutarse en GPUs de consumo para validar políticas antes de escalar a hardware mayor.
- Generación de datos de evaluación: el prefijo `eval_` en el repositorio de dataset permite organizar episodios de evaluación separados de los de entrenamiento.
- Docencia y formación en robótica de imitación: la model card incluye los comandos completos de entrenamiento y evaluación, lo que facilita su uso como ejemplo didáctico reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (0,2 GB de repo), la inferencia en precisión completa requiere del orden de 0,2-0,5 GB de VRAM, más el coste del codificador visual.
- GPU recomendadas: no disponible en la documentación; el ejemplo de entrenamiento usa `--policy.device=cuda`, por lo que se asume compatibilidad con GPUs NVIDIA con CUDA.
- Cabe en GPU de consumo: sí, por tamaño de parámetros, aunque no se especifican modelos concretos (RTX 4090, etc.) en la información disponible.
- Opciones de despliegue: LeRobot (`lerobot-record` para inferencia/evaluación, `lerobot-train` para entrenamiento). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cssam/act_toy_blocks_d1_d2_full_photo_150k | 51.673.736 | no disponible | no disponible | apache-2.0 | Hugging Face Hub (0 descargas, 0 likes) |
| Otras políticas ACT en LeRobot Hub | no disponible | no disponible | no disponible | variable | Hugging Face Hub |
| Políticas de imitación alternativas (p. ej. Diffusion Policy) | no disponible | no disponible | no disponible | variable | Hugging Face Hub / repositorios académicos |

No se dispone de datos comparativos publicados en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo de autor individual con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.
- No se documentan tasas de éxito, número de episodios de entrenamiento ni composición del dataset `cssam/toy_blocks_d1_d2_full`.
- El sufijo `150k` sugiere pasos de entrenamiento, pero no está confirmado; no debe interpretarse como métrica de calidad.
- La política está especializada en la tarea de bloques de juguete y el robot `so100_follower`; no se espera generalización fuera de ese dominio.
- No es un modelo de lenguaje: no aplican capacidades de texto, multilingüismo ni tool calling.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de acciones erróneas fuera de la distribución de entrenamiento, con posibles daños físicos en el robot o el entorno.
- Licencia apache-2.0: permite uso comercial con atribución y sin garantías; el autor no ofrece soporte ni mantenimiento.
- No se especifican requisitos de seguridad ni protocolos de parada de emergencia para el despliegue físico.

## Enlaces

- Hugging Face: https://huggingface.co/cssam/act_toy_blocks_d1_d2_full_photo_150k
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Dataset asociado: cssam/toy_blocks_d1_d2_full (referenciado en la model card; no se proporciona URL directa en la información disponible)
