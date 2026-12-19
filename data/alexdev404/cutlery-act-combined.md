# alexdev404/cutlery-act-combined

## Resumen

`alexdev404/cutlery-act-combined` es una política de robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo ha sido entrenado y publicado en el Hub mediante LeRobot, la librería de robótica de Hugging Face, a partir del dataset `alexdev404/cutlery-combined`, que presumiblemente contiene datos de teleoperación relacionados con el manejo de cubiertos.

Con 51.673.736 parámetros y un tamaño de repositorio de 0,2 GB, se trata de un modelo compacto orientado a tareas de manipulación robótica específicas, no a generación de texto ni a propósito general. Su relevancia radica en que ejemplifica el flujo de trabajo estándar de LeRobot para entrenar y desplegar políticas de imitación en robots de bajo coste como el SO-100, aunque el modelo tiene cero descargas y cero likes, lo que sugiere que es un experimento personal sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; el contexto es la ventana de observaciones de la política) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. La arquitectura combina un codificador visual (procesa las imágenes de la cámara del robot) con un transformer que actúa como decodificador de acciones, y predice "chunks" de acciones futuras en lugar de una sola acción por paso. Esto reduce el error de acumulación típico de los métodos paso a paso y mejora la estabilidad en tareas de manipulación.

El modelo se ha entrenado con el dataset `alexdev404/cutlery-combined`, que contiene datos de teleoperación. No se dispone de información sobre el número de episodios, la composición del dataset, el número de tokens (no aplica) ni si se emplearon técnicas de RLHF o DPO (no aplica en aprendizaje por imitación). El entrenamiento se realizó con `lerobot-train` usando `--policy.type=act`, según la model card.

## Capacidades

- Predicción de acciones robóticas en forma de chunks (fragmentos de varios pasos) a partir de observaciones visuales.
- Aprendizaje por imitación a partir de datos de teleoperación.
- Ejecución de políticas en robots compatibles con LeRobot (por ejemplo, SO-100 follower).
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- No dispone de capacidades multilingües ni de visión general más allá de la percepción necesaria para la política.
- No tiene modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Manipulación de cubiertos en un robot SO-100: el modelo puede ejecutar la tarea aprendida (presumiblemente coger, colocar o clasificar cubiertos) reproduciendo los chunks de acción aprendidos de la teleoperación.
- Evaluación de políticas de imitación en laboratorio: sirve como checkpoint de referencia para comparar el rendimiento de ACT frente a otras políticas (diffusion policy, etc.) en el mismo dataset.
- Prototipado de flujos LeRobot: útil para validar el pipeline `lerobot-train` / `lerobot-record` de principio a fin con un modelo pequeño (51,7 M de parámetros).
- Automatización de tareas repetitivas de pick-and-place en entornos controlados donde el objeto y la posición son conocidos.
- Investigación en aprendizaje por imitación: base para experimentos de fine-tuning con nuevos datasets de teleoperación.
- Demostración educativa de robótica de bajo coste: el tamaño reducido del modelo permite ejecutarlo en hardware modesto junto a un brazo robótico de bajo presupuesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (0,2 GB de repo), la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: no disponible; el entrenamiento se realizó con `--policy.device=cuda`, por lo que se requiere una GPU NVIDIA para entrenar. Para inferencia, cualquier GPU con CUDA es suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier RTX o incluso en CPU para inferencia de baja frecuencia.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), que es la vía documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alexdev404/cutlery-act-combined | 51,7 M | no aplica | no disponible | apache-2.0 | Hugging Face (0 descargas) |
| Otras políticas ACT en LeRobot Hub | no disponible | no aplica | no disponible | variable | Hugging Face |
| Diffusion Policy (LeRobot) | no disponible | no aplica | no disponible | variable | Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos concretos en la información proporcionada; la comparativa se limita a señalar que existen otras políticas en el ecosistema LeRobot (ACT, Diffusion Policy, etc.) sin cifras publicadas para este checkpoint.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un modelo de imitación, hereda los sesgos y la distribución de los datos de teleoperación del dataset `alexdev404/cutlery-combined`.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la política puede fallar o generalizar mal fuera de la distribución de entrenamiento (objetos, posiciones o iluminación distintas).
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje.
- Restricciones de licencia: apache-2.0 permite uso comercial con atribución y sin garantías; no obstante, el autor no ofrece documentación sobre el dataset ni sobre el rendimiento real.
- Caveats para producción: cero descargas y cero likes, sin benchmarks publicados, sin información sobre el número de episodios de entrenamiento ni sobre la tasa de éxito. No se recomienda su uso en producción sin una evaluación propia en el entorno objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/alexdev404/cutlery-act-combined
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Dataset: https://huggingface.co/datasets/alexdev404/cutlery-combined
