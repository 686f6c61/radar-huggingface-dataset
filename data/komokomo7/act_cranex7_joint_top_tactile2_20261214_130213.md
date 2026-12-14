# komokomo7/act_cranex7_joint_top_tactile2_20261214_130213

## Resumen

El modelo `act_cranex7_joint_top_tactile2_20261214_130213` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el artículo arXiv 2304.13705. Lo desarrolla el usuario komokomo7 y se distribuye a través de Hugging Face Hub con la librería LeRobot, el framework de aprendizaje por imitación de Hugging Face. No es un modelo de lenguaje: es un controlador de robot que predice secuencias cortas de acciones (action chunks) a partir de observaciones sensoriales, en lugar de emitir comandos paso a paso.

El modelo está especializado en el robot Cranex7 y se ha entrenado sobre el dataset `komokomo7/cranex7_gc_on20261214_124626`, que combina señales de articulaciones (joint) y datos táctiles (tactile2). Su relevancia radica en que ejemplifica el flujo actual de entrenamiento de políticas robóticas de código abierto: datos de teleoperación, entrenamiento reproducible con LeRobot y pesos publicados en safetensors con licencia Apache 2.0.

Con 51.675.272 parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto orientado a inferencia en tiempo real sobre hardware de robótica, no a despliegue en clústeres de GPU de gran escala. La ficha se centra en sus especificaciones reales como política de control y evita extrapolaciones propias de modelos generativos de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Action Chunking (ACT, arXiv 2304.13705) |
| Parametros totales | 51.675.272 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo robótico, sin interfaz de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | LeRobot |
| Pipeline | robotics |
| Dataset de entrenamiento | komokomo7/cranex7_gc_on20261214_124626 |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice bloques de acciones futuras en lugar de una sola acción por paso. La arquitectura combina un codificador visual y de estado con un transformer que modela la secuencia de acciones, y se entrena con datos de teleoperación. El "chunking" mitiga el error de compounding y reduce la frecuencia efectiva de decisión, lo que se traduce en movimientos más suaves y mayor tasa de éxito en tareas de manipulación.

En este caso concreto, el modelo se ha entrenado sobre el dataset `cranex7_gc_on20261214_124626` con el robot Cranex7, incorporando señales de articulaciones y un canal táctil (tactile2), según se deduce del nombre del repositorio. No se dispone de información sobre el número de episodios, la composición exacta del dataset ni si se aplicaron técnicas de aumento de datos o regularización específicas. El entrenamiento se realizó con `lerobot-train` y los pesos se publicaron en safetensors.

## Capacidades

- Control robótico por imitación: predice chunks de acciones a partir de observaciones, adecuado para manipulación con el robot Cranex7.
- Fusión de modalidades: integra estado de articulaciones y señal táctil (tactile2) en la política.
- Inferencia en tiempo real: tamaño compacto (51,7 M de parámetros) compatible con control a bucle cerrado.
- Reproducibilidad: entrenamiento y evaluación estandarizados mediante LeRobot (`lerobot-train`, `lerobot-record`).
- Evaluación episódica: permite medir tasa de éxito con `lerobot-record` sobre el robot so100_follower u otro compatible.
- No soporta tool calling, agentes de lenguaje ni generación de texto: es una política de control, no un LLM.

## Casos de uso

- Manipulación robótica con Cranex7: la política ejecuta tareas de agarre y colocación entrenadas con teleoperación, prediciendo chunks de acciones que suavizan la trayectoria y reducen el error acumulado.
- Tareas que requieren feedback táctil: al incorporar el canal tactile2, es adecuado para agarres delicados donde la fuerza aplicada debe regularse según la señal del sensor.
- Investigación en aprendizaje por imitación: sirve como punto de partida reproducible para comparar variantes de ACT o estudiar el efecto del chunking en la tasa de éxito.
- Prototipado rápido de políticas: con 51,7 M de parámetros y 0,2 GB de pesos, se puede iterar y desplegar en estaciones de trabajo con GPU de consumo.
- Evaluación comparativa de datasets: al estar entrenado sobre un dataset concreto, permite analizar cómo la composición de datos (joint + táctil) afecta al rendimiento.
- Docencia y formación: ejemplo completo del flujo LeRobot (entrenamiento, publicación en Hub, evaluación episódica) para cursos de robótica e IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en safetensors (51,7 M de parámetros, repo de 0,2 GB); el consumo real depende del codificador visual y del tamaño de batch.
- GPU recomendadas: cualquier GPU con CUDA, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo es lo bastante pequeño para no requerir aceleradores de gama alta.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), integración con el robot so100_follower u otro compatible; no se documentan despliegues con vLLM, llama.cpp, Ollama o TGI, que no aplican a políticas de control.
- Latencia y throughput: no disponibles; dependen del robot, la frecuencia de control y el hardware de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_cranex7_joint_top_tactile2 (este) | 51,7 M | no disponible | no disponible | Apache 2.0 | Hugging Face Hub |
| Otras políticas ACT en LeRobot | variable | no disponible | no disponible | variable | Hugging Face Hub |
| Políticas de imitación alternativas (p. ej., Diffusion Policy) | variable | no disponible | no disponible | variable | Hugging Face Hub / repos |

No se dispone de datos de rendimiento comparables en la información proporcionada; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Especialización estrecha: entrenado para el robot Cranex7 y el dataset concreto; no se espera generalización a otros robots o tareas sin reentrenamiento.
- Sin datos de evaluación: no hay benchmarks publicados, por lo que la tasa de éxito real es desconocida.
- Dependencia de la distribución de entrenamiento: el rendimiento puede degradarse ante cambios de iluminación, objetos o condiciones no representadas en el dataset.
- Riesgo de sobreajuste: con 51,7 M de parámetros y un único dataset, es posible que memorice trayectorias y falle en variaciones.
- Sin capacidades de lenguaje: no debe usarse como modelo de texto, tool calling ni agentes conversacionales.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías; verificar la procedencia del dataset y los derechos sobre los datos de teleoperación.
- Fecha de creación futura (2026-12-14) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/komokomo7/act_cranex7_joint_top_tactile2_20261214_130213
- Dataset de entrenamiento: https://huggingface.co/datasets/komokomo7/cranex7_gc_on20261214_124626
- Paper ACT: https://huggingface.co/papers/2304.13705
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
