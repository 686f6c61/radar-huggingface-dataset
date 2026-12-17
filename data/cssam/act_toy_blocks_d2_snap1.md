# cssam/act_toy_blocks_d2_snap1

## Resumen

`cssam/act_toy_blocks_d2_snap1` es una política de imitación robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. Lo publica el usuario `cssam` en Hugging Face, entrenado y empaquetado con la librería LeRobot de Hugging Face, y está asociado al dataset `cssam/toy_blocks_d1_d2_snap1`.

El modelo tiene 51.673.736 parámetros y un tamaño de repositorio de 0,2 GB, lo que lo sitúa en la categoría de políticas ligeras para brazos robóticos de bajo coste. Su relevancia radica en que ejemplifica el flujo completo de LeRobot: entrenamiento desde datos de teleoperación, publicación en el Hub y evaluación sobre robots como el SO-100 follower.

Se trata de un artefacto muy especializado y de nicho (0 descargas, 0 likes en el momento de la consulta), orientado a tareas de manipulación con bloques de juguete, no a un modelo de lenguaje general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. La arquitectura combina un codificador visual (procesa observaciones de cámara) con un transformer que genera *chunks* de acciones: en lugar de predecir una acción por paso de control, predice una secuencia corta de acciones futuras, lo que reduce el error de acumulación y mejora la estabilidad del control. El modelo se entrena con datos de teleoperación, es decir, pares de observaciones y acciones registradas por un operador humano.

En este caso concreto, el entrenamiento se ha realizado con LeRobot sobre el dataset `cssam/toy_blocks_d1_d2_snap1`, presumiblemente episodios de manipulación de bloques de juguete. No se dispone de información sobre el número de episodios, tokens de entrenamiento (concepto no aplicable a políticas de robótica), composición del dataset ni si hubo técnicas de aumento de datos o regularización específicas. Tampoco se documenta el uso de RLHF/DPO, que no es habitual en este tipo de políticas.

## Capacidades

- Predicción de acciones robóticas en forma de *action chunks* a partir de observaciones visuales.
- Control de brazos robóticos de bajo coste, en particular el SO-100 follower mencionado en la documentación de LeRobot.
- Ejecución de tareas de manipulación aprendidas por imitación (en este caso, bloques de juguete).
- Integración con el ecosistema LeRobot para entrenamiento (`lerobot-train`) y evaluación (`lerobot-record`).
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni agentes multi-paso.
- No tiene capacidades multilingües ni modo de razonamiento explícito.

## Casos de uso

- Manipulación de bloques en laboratorio: el modelo se usa para que un brazo SO-100 recoja y coloque bloques de juguete siguiendo la política aprendida por imitación, adecuado porque ACT está diseñado para tareas de precisión con datos de teleoperación escasos.
- Evaluación de pipelines de LeRobot: sirve como checkpoint de referencia para validar el flujo `lerobot-record --policy.path=...` con 10 episodios de evaluación, útil para comprobar la integración de la librería.
- Reproducción de experimentos de imitación: investigadores pueden reentrenar desde cero con `lerobot-train --policy.type=act` sobre el mismo dataset y comparar curvas de éxito frente a este checkpoint.
- Prototipado de robótica de bajo coste: al tener solo 51,7 M de parámetros y 0,2 GB de repo, puede ejecutarse en hardware modesto para demostraciones educativas de aprendizaje por imitación.
- Base para *fine-tuning* en tareas similares: el checkpoint puede servir de inicialización para otros conjuntos de bloques o configuraciones de cámara, reduciendo el tiempo de entrenamiento.
- Docencia en robótica e IA: ejemplo completo y reproducible de un pipeline de imitación con datos propios, publicación en el Hub y evaluación sobre robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en precisión completa (fp32) el peso ronda los 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU con 2-4 GB de VRAM.
- GPU recomendadas: no se especifican; la documentación de LeRobot usa `--policy.device=cuda`, por lo que cualquier GPU NVIDIA con CUDA es válida.
- Cabe en GPU de consumo: sí, previsiblemente en GTX 1060, RTX 2060, RTX 3060, RTX 4090 y similares; también podría ejecutarse en CPU para pruebas lentas.
- Opciones de despliegue: LeRobot (`lerobot-record`, `lerobot-train`), con soporte de checkpoints locales o del Hub; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cssam/act_toy_blocks_d2_snap1 | 51,7 M | no disponible | no disponible | apache-2.0 | Hub (0 descargas) |
| Otras políticas ACT en LeRobot Hub | variable | no disponible | no disponible | variable (habitualmente apache-2.0) | Hub |
| Políticas Diffusion Policy en LeRobot | variable | no disponible | no disponible | variable | Hub |

No se dispone de datos comparativos de rendimiento entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho con 0 descargas y 0 likes: no hay evidencia pública de validación por terceros.
- Entrenado específicamente para la tarea de bloques de juguete del dataset `cssam/toy_blocks_d1_d2_snap1`; no generaliza a otras tareas sin reentrenamiento.
- No es un modelo de lenguaje: no procesa texto ni responde preguntas.
- Riesgo de sobreajuste al entorno de entrenamiento (iluminación, posición de cámara, tipo de robot); el rendimiento fuera de ese dominio no está documentado.
- No se documentan sesgos, pero en robótica por imitación los sesgos del operador humano y de la configuración del dataset se transfieren a la política.
- Licencia apache-2.0: permite uso comercial con atribución, sin restricciones adicionales conocidas.
- Para producción robótica real se recomienda evaluación exhaustiva en el robot objetivo y monitorización de fallos, dado que no hay métricas publicadas de tasa de éxito.

## Enlaces

- Hugging Face: https://huggingface.co/cssam/act_toy_blocks_d2_snap1
- Dataset asociado: https://huggingface.co/datasets/cssam/toy_blocks_d1_d2_snap1
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
