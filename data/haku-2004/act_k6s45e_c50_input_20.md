# Haku-2004/act_k6s45e_c50_input_20

## Resumen

`Haku-2004/act_k6s45e_c50_input_20` es una política de imitación para robótica basada en ACT (Action Chunking with Transformers), el método presentado en el paper arXiv:2304.13705. En lugar de predecir una acción por paso, el modelo predice fragmentos cortos de acciones ("chunks"), lo que reduce el error de acumulación y suele mejorar la tasa de éxito en tareas de manipulación aprendidas a partir de datos de teleoperación. Lo publica el usuario Haku-2004 en Hugging Face dentro del ecosistema LeRobot.

El checkpoint tiene 51.619.974 parámetros (unos 51,6 M) y ocupa aproximadamente 0,2 GB en el repositorio, por lo que es un modelo pequeño y ligero, pensado para ejecutarse en tiempo real sobre el robot o en una GPU de consumo. Se ha entrenado con el dataset `Haku-2004/k6_4seg` y se distribuye con licencia Apache 2.0.

Su relevancia es práctica: demuestra el flujo completo de LeRobot para entrenar y desplegar políticas de imitación con un comando (`lerobot-train`) y evaluarlas directamente sobre un robot (por ejemplo, el brazo `so100_follower`) con `lerobot-record`. No es un modelo de lenguaje: su salida son acciones de control, no texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parámetros totales | 51.619.974 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; opera sobre observaciones e historial de acciones) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone transformer con un codificador de observaciones (típicamente imágenes de cámara y estado propioceptivo del robot) y un decodificador que genera un chunk de acciones futuras en una sola pasada. La idea central del paper es predecir varios pasos de acción de forma conjunta, lo que mitiga el problema de la acumulación de errores típico de las políticas que predicen una acción por paso, y permite además una inferencia más eficiente al no recalcular la política en cada control.

El entrenamiento se realiza con LeRobot a partir de episodios teleoperados. En este caso el dataset asociado es `Haku-2004/k6_4seg`. No se dispone de información sobre el número de episodios, la composición del dataset, el número de tokens o pasos de entrenamiento, ni sobre el uso de técnicas de refuerzo o ajuste fino posteriores. Tampoco se detalla la configuración concreta del transformer (número de capas, dimensión, resolución de imagen de entrada) más allá del recuento total de parámetros.

## Capacidades

- Generación de acciones de control robótico a partir de observaciones (imágenes y estado del robot).
- Predicción de chunks de acciones, no de pasos individuales, lo que mejora la estabilidad del control.
- Aprendizaje por imitación a partir de datos de teleoperación.
- Integración nativa con el ecosistema LeRobot para entrenamiento, evaluación e inferencia.
- Ejecución sobre robots compatibles con LeRobot (el ejemplo de la model card usa `so100_follower`).
- No dispone de capacidades de generación de texto, razonamiento lingüístico, código, matemáticas, visión general ni tool calling.

## Casos de uso

- Manipulación robótica de precisión en laboratorio: el modelo predice chunks de acciones que se ejecutan sobre un brazo como el `so100_follower`, reduciendo el jitter y la acumulación de error en tareas repetitivas de pick-and-place.
- Automatización de tareas de ensamblaje o clasificación de piezas: al entrenarse con episodios teleoperados específicos del dataset `k6_4seg`, puede replicar secuencias de movimiento aprendidas en un puesto de trabajo concreto.
- Prototipado rápido de políticas de imitación: con `lerobot-train` y `lerobot-record` se puede entrenar y evaluar en pocos comandos, lo que lo hace adecuado para iterar sobre nuevas tareas sin infraestructura pesada.
- Investigación en aprendizaje por imitación: el checkpoint sirve como punto de partida o referencia para comparar variantes de ACT, cambios en el dataset o configuraciones de chunking.
- Evaluación de datos de teleoperación: ejecutando la política con `lerobot-record` durante N episodios se puede medir la tasa de éxito y detectar si el dataset de entrenamiento es suficiente o tiene sesgos.
- Despliegue en robots de bajo coste: con 51,6 M de parámetros y 0,2 GB de pesos, cabe en GPUs de consumo e incluso en hardware embebido con aceleración, lo que facilita su uso en plataformas educativas o de bajo presupuesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de tasa de éxito, error de posición ni comparativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 M de parámetros en safetensors (0,2 GB), la inferencia en precisión completa requiere del orden de 1 GB o menos, incluyendo buffers de imagen.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA es suficiente; el ejemplo de entrenamiento de LeRobot usa `--policy.device=cuda`. Una RTX 3060 o superior es más que suficiente para inferencia y entrenamiento básico.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), y en general el stack de PyTorch que utiliza LeRobot. No se documentan exportaciones a ONNX, TensorRT ni formatos GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Haku-2004/act_k6s45e_c50_input_20` | 51,6 M | no aplica | no disponible | Apache 2.0 | Hugging Face (LeRobot) |
| ACT original (paper arXiv:2304.13705) | no disponible | no aplica | tasas de éxito reportadas en el paper para tareas de manipulación | no disponible | paper y código de referencia |
| Otras políticas LeRobot (p. ej. Diffusion Policy, TDMPC) | no disponible | no aplica | no disponible | según checkpoint | Hugging Face (LeRobot) |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo específico de robótica: no procesa lenguaje ni texto, por lo que no debe evaluarse con benchmarks de LLM.
- Depende fuertemente del dataset de entrenamiento (`Haku-2004/k6_4seg`): generalizará mal a tareas, objetos, iluminación o configuraciones de cámara distintas de las vistas durante el entrenamiento.
- Riesgo de sobreajuste a la trayectoria teleoperada: si el dataset es pequeño o poco variado, la política puede fallar ante perturbaciones.
- No hay métricas publicadas de tasa de éxito ni de robustez, por lo que su rendimiento real en producción es desconocido.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar que el dataset de entrenamiento tenga una licencia compatible.
- No se documentan sesgos, pero al ser un modelo de control físico, los fallos pueden traducirse en movimientos inseguros; se recomienda validación en entorno controlado y límites de seguridad en el robot.
- No se especifican requisitos de versión de LeRobot ni de PyTorch, lo que puede causar problemas de compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Haku-2004/act_k6s45e_c50_input_20
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Dataset asociado: https://huggingface.co/datasets/Haku-2004/k6_4seg
