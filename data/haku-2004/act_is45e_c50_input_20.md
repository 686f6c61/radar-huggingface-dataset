# Haku-2004/act_is45e_c50_input_20

## Resumen

`Haku-2004/act_is45e_c50_input_20` es una política de imitación robótica basada en ACT (Action Chunking with Transformers), el método presentado en el artículo arXiv:2304.13705. El modelo ha sido entrenado y publicado en Hugging Face mediante LeRobot, la librería de robótica de Hugging Face, y se distribuye como checkpoint safetensors listo para ejecutar inferencia con `lerobot-record` sobre brazos robóticos tipo SO-100.

El modelo predice bloques cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de composición acumulado en tareas de manipulación aprendidas por demostración. Cuenta con 51.619.974 parámetros y un tamaño de repositorio de 0,2 GB, lo que lo hace ligero y desplegable en GPUs de consumo.

Es relevante para desarrolladores que trabajan en robótica de bajo coste con LeRobot: permite reproducir el flujo completo de entrenamiento e inferencia sobre el dataset `Haku-2004/i_4seg` y sirve como punto de partida para políticas de imitación personalizadas. El modelo no es un LLM: no procesa lenguaje natural ni texto, sino observaciones visuales y estados del robot.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parámetros totales | 51.619.974 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación visual y estado del robot) |
| Tipos de cuantización | no disponible (pesos safetensors en precisión nativa; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un codificador visual con un transformer que predice un chunk de acciones futuras a partir de observaciones del robot. El modelo aprende de datos de teleoperación y, según la model card, suele alcanzar tasas de éxito altas en tareas de manipulación. La arquitectura incluye mecanismos de atención sobre las observaciones y una fusión de información visual y de estado del robot para generar las acciones.

El entrenamiento se realizó con LeRobot sobre el dataset `Haku-2004/i_4seg`, con el flujo estándar `lerobot-train --policy.type=act`. No se dispone de información sobre el número de tokens, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables en este dominio). Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Predicción de chunks de acciones para control robótico de manipulación.
- Aprendizaje por imitación a partir de datos de teleoperación.
- Procesamiento de observaciones visuales y de estado del robot.
- Ejecución de inferencia mediante `lerobot-record` sobre robots tipo `so100_follower`.
- Integración con el ecosistema LeRobot para entrenamiento y evaluación.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento en lenguaje natural.
- No tiene capacidades multilingües ni de generación de texto.

## Casos de uso

- Manipulación robótica de bajo coste: el modelo puede controlar un brazo SO-100 en tareas de pick-and-place aprendidas de demostraciones, aprovechando la predicción de chunks para reducir el error acumulado.
- Reproducción de experimentos de imitación: sirve como checkpoint de referencia para validar el pipeline de LeRobot sobre el dataset `Haku-2004/i_4seg` antes de entrenar políticas propias.
- Entrenamiento de políticas personalizadas: el flujo `lerobot-train --policy.type=act` permite reentrenar desde cero con nuevos datasets de teleoperación y comparar contra este checkpoint.
- Evaluación automatizada en laboratorio: con `lerobot-record` y `--episodes=10` se pueden registrar episodios de evaluación y medir tasas de éxito de forma reproducible.
- Prototipado de investigación en robótica: al ser un modelo de 51,6 M de parámetros y 0,2 GB, se puede cargar en GPUs de consumo para iterar rápidamente en algoritmos de chunking.
- Integración en pipelines de datos robóticos: el checkpoint puede servir como política base para generar trayectorias sintéticas o como inicialización en experimentos de fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño de 51,6 M de parámetros y 0,2 GB de pesos, es viable en GPUs de consumo.
- GPU recomendadas: no disponible; el flujo de LeRobot usa `--policy.device=cuda`, por lo que se recomienda una GPU NVIDIA con CUDA.
- Cabe en GPU de consumo: sí, por el tamaño reducido del checkpoint (0,2 GB), aunque no se especifican modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-record`), con soporte de checkpoint local o desde el Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haku-2004/act_is45e_c50_input_20 | 51,6 M | no aplica | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Otras políticas ACT en LeRobot | no disponible | no aplica | no disponible | variable | Hugging Face |
| Políticas Diffusion Policy en LeRobot | no disponible | no aplica | no disponible | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un modelo de imitación, hereda los sesgos y la distribución de los datos de teleoperación del dataset `Haku-2004/i_4seg`.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero el modelo puede generalizar mal fuera de la distribución de tareas vistas en entrenamiento.
- Limitaciones de contexto o idioma: no procesa lenguaje natural; su alcance se limita a observaciones visuales y estados del robot.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; revisar los términos completos de la licencia.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, sin evidencia pública de validación en entornos reales; el dataset de entrenamiento es específico (`i_4seg`) y puede no transferir a otras tareas o robots sin reentrenamiento.
- No se documentan cuantizaciones ni requisitos de hardware detallados, por lo que el despliegue en producción requiere validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/Haku-2004/act_is45e_c50_input_20
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Dataset: https://huggingface.co/datasets/Haku-2004/i_4seg
