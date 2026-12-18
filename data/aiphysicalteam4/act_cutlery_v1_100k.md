# AIphysicalteam4/act_cutlery_v1_100k

## Resumen

`act_cutlery_v1_100k` es una política de imitación para robótica publicada por el usuario AIphysicalteam4 en Hugging Face, entrenada con la librería LeRobot de Hugging Face y basada en el método ACT (Action Chunking with Transformers, arXiv:2304.13705). El modelo aprende a partir de datos de teleoperación y predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y facilita el control de robots manipuladores.

El checkpoint tiene 51.673.736 parámetros y ocupa unos 0,2 GB en el repositorio, lo que lo sitúa en la categoría de políticas ligeras aptas para inferencia en tiempo real. Está asociado al dataset `AIphysicalteam4/Cutlery_Arrangement`, por lo que su dominio de aplicación previsto es la manipulación y colocación de cubiertos. La licencia es Apache 2.0.

Su relevancia es acotada: se trata de un modelo de nicho con 0 descargas y 0 likes en el momento de la consulta, sin resultados de benchmarks publicados, y orientado a un robot concreto (los ejemplos de la model card usan el seguidor SO-100). Es útil como referencia de un pipeline LeRobot completo (entrenamiento, evaluación e inferencia) más que como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone transformer con un mecanismo de chunking de acciones: en lugar de predecir una única acción por paso de control, el modelo genera una secuencia corta de acciones futuras, lo que mitiga el problema de la varianza en datos teleoperados y permite un control más suave. La arquitectura típica de ACT incluye un codificador de observaciones (imágenes de cámara y estado del robot) y un decodificador autorregresivo con consultas aprendidas para las acciones.

El entrenamiento se realizó con LeRobot sobre el dataset `AIphysicalteam4/Cutlery_Arrangement`. No se dispone de información sobre el número de episodios, la composición del dataset, el número de tokens de entrenamiento ni sobre si se aplicaron técnicas de RLHF o DPO (no aplicables en este dominio). El nombre del checkpoint (`v1_100k`) sugiere 100.000 pasos de entrenamiento, pero este dato no está confirmado en la información proporcionada.

## Capacidades

- Predicción de acciones robóticas en forma de chunks para control de manipuladores.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Procesamiento de observaciones visuales y de estado del robot (según la arquitectura ACT).
- Integración con el ecosistema LeRobot para entrenamiento, evaluación e inferencia.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión general ni capacidades multilingües.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No dispone de modo de pensamiento (thinking) ni etiquetas think.

## Casos de uso

- Manipulación de cubiertos en un robot SO-100: el modelo se usa con `lerobot-record` para ejecutar la política entrenada sobre el seguidor SO-100 y evaluar la tarea de colocación de cubiertos en 10 episodios, tal como indica la model card.
- Automatización de tareas de mesa en laboratorio: como política de imitación para recoger y ordenar cubiertos, aprovechando que el chunking de acciones reduce el jitter en el control.
- Investigación en aprendizaje por imitación: punto de partida reproducible para comparar ACT frente a otras políticas de LeRobot (por ejemplo, Diffusion Policy) sobre el mismo dataset.
- Evaluación de pipelines de robótica: sirve para validar el flujo completo de LeRobot (entrenamiento con `lerobot-train`, checkpoints y evaluación con `lerobot-record`) antes de escalar a tareas más complejas.
- Prototipado de celda de montaje o clasificación: el modelo puede adaptarse a tareas de pick-and-place de objetos pequeños si se reentrena con un dataset propio similar.
- Benchmark interno de hardware de inferencia: al ser un modelo de ~52 M de parámetros, permite medir latencia y throughput de políticas ACT en distintas GPUs y configuraciones de despliegue.
- Docencia y demostraciones: ejemplo compacto de política robótica entrenada con datos teleoperados para explicar conceptos de imitación y action chunking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (0,2 GB de repo), la inferencia en fp32 requeriría del orden de 0,2-0,3 GB de pesos más el coste de las observaciones visuales, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no hay recomendaciones oficiales en la información proporcionada; por tamaño, cualquier GPU con al menos 4 GB de VRAM sería suficiente (RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna; el dato no está confirmado por el autor.
- Opciones de despliegue: LeRobot (`lerobot-train`, `lerobot-record`), con soporte de dispositivo CUDA según los ejemplos de la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_cutlery_v1_100k (este) | 51.673.736 | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas) |
| ACT (implementación de referencia LeRobot) | no disponible | no disponible | reportado en el paper arXiv:2304.13705 | no disponible | LeRobot / Hugging Face |
| Diffusion Policy (LeRobot) | no disponible | no disponible | no disponible | no disponible | LeRobot |
| Otras políticas LeRobot (p. ej. TDMPC, VQ-BeT) | no disponible | no disponible | no disponible | no disponible | LeRobot |

La comparación cuantitativa no está disponible en la información proporcionada; las alternativas se listan por pertenecer a la misma familia de políticas de imitación de LeRobot.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse con un dataset concreto de colocación de cubiertos, el modelo probablemente generaliza mal fuera de esa distribución.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero sí existe riesgo de acciones erróneas o inseguras fuera del dominio de entrenamiento.
- Limitaciones de contexto o idioma: no dispone de capacidades lingüísticas; el "contexto" en este dominio se refiere a la ventana de observaciones y al horizonte de chunking, no documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no se han documentado restricciones adicionales.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, no hay benchmarks publicados, y la model card es una plantilla mínima; se recomienda validar la política en el robot objetivo antes de cualquier despliegue. El nombre `v1_100k` sugiere un entrenamiento de 100.000 pasos, pero no está confirmado. La fecha de creación indicada (2026-12-18) es posterior a la fecha habitual de consulta y debe tratarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AIphysicalteam4/act_cutlery_v1_100k
- Dataset asociado: https://huggingface.co/datasets/AIphysicalteam4/Cutlery_Arrangement
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
