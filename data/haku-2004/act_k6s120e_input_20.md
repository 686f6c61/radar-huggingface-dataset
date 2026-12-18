# Haku-2004/act_k6s120e_input_20

## Resumen

`Haku-2004/act_k6s120e_input_20` es una política de imitación robótica basada en ACT (Action Chunking with Transformers), el método presentado en el artículo arXiv:2304.13705 y empaquetado con la librería LeRobot de Hugging Face. En lugar de predecir una acción por paso de control, el modelo predice fragmentos ("chunks") de acciones futuras, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación aprendidas a partir de datos de teleoperación.

El checkpoint pertenece al autor Haku-2004 y se ha entrenado sobre el dataset `Haku-2004/k6_4seg`. El identificador sugiere una configuración con 6 tareas o episodios, 120 épocas y 20 entradas de observación, aunque estos extremos no están documentados en la model card y deben considerarse inferencias del nombre, no datos confirmados. El repositorio ocupa 0,2 GB y los metadatos del Hub reportan 51.671.174 parámetros en los pesos.

Su relevancia es práctica: es un ejemplo reproducible de un pipeline completo de aprendizaje por imitación con LeRobot (entrenamiento con `lerobot-train` y evaluación con `lerobot-record`), útil para quien quiera desplegar una política ACT en un brazo robótico tipo SO-100 follower sin partir de cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): transformer con codificador visual y decodificador de acciones condicionado por observaciones |
| Parametros totales | 51.671.174 (según metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; el modelo consume observaciones por paso y predice un chunk de acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación diseñado para control robótico. La arquitectura combina un backbone transformer con un codificador de observaciones (imágenes de cámara y estado del robot) y un decodificador que genera un chunk de `k` acciones futuras de forma conjunta, en lugar de una acción por paso. Esta predicción por chunks mitiga el problema de cambio de distribución y la acumulación de errores típica de los métodos de imitación paso a paso. El artículo original introduce además una consulta latente que ayuda al modelo a razonar sobre la variabilidad de las demostraciones.

El entrenamiento se ha realizado con LeRobot sobre el dataset `Haku-2004/k6_4seg`, que contiene demostraciones teleoperadas. La model card no detalla el número de tokens, la composición del dataset, el número exacto de episodios ni si hubo etapas de refinamiento (RLHF/DPO no aplica en este dominio). Tampoco se especifican hiperparámetros de entrenamiento distintos de los que aparecen en el comando de ejemplo (`--policy.type=act`, `--policy.device=cuda`). No se documenta ninguna innovación adicional más allá de las propias de ACT.

## Capacidades

- Predicción de chunks de acciones para control de robots manipuladores (no genera texto ni responde preguntas).
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Consumo de observaciones visuales y de estado del robot (según la configuración estándar de ACT en LeRobot).
- Integración nativa con el ecosistema LeRobot: entrenamiento con `lerobot-train` y evaluación/registro con `lerobot-record`.
- Compatibilidad con robots del ecosistema LeRobot, como el `so100_follower` citado en la model card.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni modos de "thinking".

## Casos de uso

- Manipulación robótica de precisión en laboratorio: el modelo predice chunks de acciones que suavizan el control y reducen el jitter, adecuado para tareas de pick-and-place repetitivas con el brazo SO-100.
- Evaluación reproducible de políticas ACT: usar `lerobot-record` con `--policy.path` apuntando a este checkpoint para medir la tasa de éxito en 10 episodios antes de desplegar.
- Punto de partida para fine-tuning: reentrenar con `lerobot-train` sobre un dataset propio y comparar la curva de éxito frente a este checkpoint base.
- Automatización de tareas de ensamblaje en entornos controlados: la predicción por chunks favorece la estabilidad en secuencias de varios pasos donde el error de un paso se propaga.
- Investigación en aprendizaje por imitación: servir como referencia reproducible de una política ACT entrenada con LeRobot para estudios comparativos de métodos de imitación.
- Prototipado de células robotizadas de bajo coste: al caber en una GPU de consumo y usar pesos safetensors de 0,2 GB, permite iterar rápidamente en hardware asequible.
- Docencia y formación en robótica: ejemplo completo de pipeline de entrenamiento y evaluación con LeRobot, desde el dataset hasta el despliegue en el robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors y un tamaño de repo de 0,2 GB, la inferencia en precisión nativa (fp32) ronda los 200-400 MB de pesos, más el coste del codificador visual y de los buffers de observación.
- GPU recomendadas: cualquier GPU CUDA moderna es suficiente; el comando de la model card usa `--policy.device=cuda`. Una RTX 4090, A100 o H100 son sobradas para este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3060, RTX 4090), aunque no hay cifras oficiales publicadas.
- Opciones de despliegue: LeRobot (`lerobot-record` para inferencia y evaluación); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. La latencia real dependerá del robot, de la frecuencia de control y del coste del codificador visual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Haku-2004/act_k6s120e_input_20` | 51,7 M | no aplica | no publicado | apache-2.0 | Hugging Face Hub |
| Políticas ACT genéricas de LeRobot | variable | no aplica | no disponible | apache-2.0 (según configuración) | Hugging Face Hub |
| Políticas Diffusion Policy (LeRobot) | variable | no aplica | no disponible | apache-2.0 (según configuración) | Hugging Face Hub |
| Políticas VQ-BeT / TD-MPC (LeRobot) | variable | no aplica | no disponible | según implementación | Hugging Face Hub |

No se dispone de datos de benchmarks ni de comparativas cuantitativas publicadas para este checkpoint concreto frente a otras políticas de LeRobot.

## Limitaciones y advertencias

- Modelo específico de robótica: no es un modelo de lenguaje ni de visión general; no debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K.
- Sesgos y sobreajuste al dataset: al entrenarse sobre `Haku-2004/k6_4seg`, su rendimiento fuera de la distribución de ese dataset (otras tareas, otros robots, otras condiciones de iluminación) no está garantizado.
- Riesgo de alucinación en el sentido de acciones erróneas: como toda política de imitación, puede producir trayectorias fuera de distribución ante observaciones no vistas.
- Restricciones de licencia: apache-2.0 permite uso comercial con atribución; conviene revisar las obligaciones de la licencia en producción.
- Caveats de producción: no hay métricas de éxito publicadas, ni latencia, ni documentación de seguridad; antes de desplegar en un robot real debe validarse en un entorno controlado con límites de par y paradas de emergencia.
- El nombre del checkpoint (`k6s120e_input_20`) sugiere hiperparámetros concretos (chunk de 6, 120 épocas, 20 entradas), pero no están confirmados en la model card; no deben asumirse como documentación oficial.
- Idiomas: no aplica; el modelo no procesa lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Haku-2004/act_k6s120e_input_20
- Artículo ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas de imitación en LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Dataset asociado: https://huggingface.co/datasets/Haku-2004/k6_4seg
