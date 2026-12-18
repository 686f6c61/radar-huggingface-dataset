# jimmy0214/act_nodwell_v4_scratch_72000_bs16x2

## Resumen

`jimmy0214/act_nodwell_v4_scratch_72000_bs16x2` es un checkpoint de política de imitación basada en ACT (Action Chunking with Transformers) para robótica de manipulación, entrenado con la librería LeRobot de Hugging Face. El autor, jimmy0214, lo publica como parte de una serie de experimentos de entrenamiento desde cero ("scratch") sobre el dataset `fangfang777/toyblocks_nodwell_v4`, un conjunto de datos de manipulación de bloques de juguete generado en simulación con Isaac Sim.

El nombre del repositorio codifica la configuración de entrenamiento: 72.000 pasos con un batch efectivo de 16x2 (probablemente 16 por dispositivo en 2 dispositivos o 2 pasos de acumulación). Es un artefacto de investigación experimental, no un modelo de lenguaje: no procesa texto ni genera contenido, sino que mapea observaciones (imágenes y estado proprioceptivo del robot) a acciones de control.

Su relevancia es acotada pero clara para quien trabaja en aprendizaje por imitación: proporciona un punto de partida reproducible para políticas de manipulación entrenadas en simulación, con licencia Apache 2.0, aunque el acceso está restringido (gated) y no hay documentación pública sobre métricas de éxito ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación con transformer y decodificador de chunks de acciones |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre ventanas de observaciones) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo de robótica, no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 7,4 GB) |

## Arquitectura y entrenamiento

ACT es una arquitectura de imitación diseñada para manipulación robótica: un backbone transformer procesa observaciones visuales y proprioceptivas, y un decodificador genera un "chunk" de acciones futuras (típicamente decenas de pasos) en lugar de una sola acción. Esta predicción por chunks reduce el error de acumulación y mejora la estabilidad del control, a costa de una mayor carga computacional en inferencia. El modelo se entrena con pérdida de regresión sobre las acciones demostradas (L1), sin refuerzo ni RLHF.

Los datos de entrenamiento provienen del dataset `fangfang777/toyblocks_nodwell_v4`, que por su nombre sugiere una tarea de manipulación de bloques de juguete en un entorno "no dwell" (sin pausas o fases de espera) generado en Isaac Sim. El sufijo `72000_bs16x2` indica 72.000 pasos de optimización con batch 16 en dos dispositivos o dos acumulaciones. No se ha publicado información sobre número de episodios, composición del dataset, aumentos de datos ni hiperparámetros del optimizador. La inicialización es "scratch", es decir, sin preentrenamiento visual previo, lo que implica que el backbone se entrena desde cero junto con la cabeza de acciones.

## Capacidades

- Control de manipulación robótica mediante imitación: genera secuencias de acciones (chunks) a partir de observaciones visuales y de estado del robot.
- Entrenado específicamente para la tarea de bloques de juguete del dataset `toyblocks_nodwell_v4`; no se documenta generalización a otras tareas.
- No soporta tool calling ni function calling: no es un modelo de lenguaje.
- No soporta razonamiento multi-paso simbólico ni agentes conversacionales.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking) ni de procesamiento de audio.
- Integración nativa con el ecosistema LeRobot para carga, evaluación y despliegue en robots compatibles.

## Casos de uso

- Evaluación de políticas de imitación en simulación: cargar el checkpoint en LeRobot y ejecutarlo en Isaac Sim sobre el entorno `toyblocks_nodwell_v4` para medir tasa de éxito y comparar con otras configuraciones de entrenamiento (por ejemplo, variantes con distinto número de pasos o batch).
- Línea base para experimentos de ablation: al estar entrenado desde cero con una configuración conocida (72.000 pasos, batch 16x2), sirve como referencia para medir el efecto de preentrenamiento visual, aumento de datos o cambios en la arquitectura ACT.
- Aprendizaje por imitación en robótica educativa: uso en cursos y talleres para ilustrar el ciclo completo dataset-dataset LeRobot-entrenamiento-despliegue con un modelo pequeño y reproducible.
- Transferencia sim-a-real como punto de partida: el checkpoint puede inicializar ajuste fino con datos reales de un brazo manipulador, aunque no hay evidencia publicada de que transfiera bien.
- Generación de trayectorias de referencia en tareas de apilado de bloques: el modelo produce chunks de acciones que pueden inspeccionarse para analizar el comportamiento aprendido y detectar modos de fallo.
- Integración en pipelines de investigación con LeRobot: servir el modelo en un bucle de control junto con el robot o el simulador para recoger estadísticas de latencia, estabilidad y deriva de la política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, métricas de error de acción ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio pesa 7,4 GB, por lo que la carga completa en memoria requiere al menos ese orden de magnitud, aunque el tamaño del checkpoint puede incluir estados de optimizador u otros artefactos.
- GPU recomendadas: no disponible. Por el tamaño del artefacto, una GPU con 16-24 GB (RTX 4090, A5000, L4) debería ser suficiente para inferencia; para entrenamiento desde cero con batch 16x2 se requiere probablemente una GPU de datacenter (A100 40/80 GB, H100) o varias consumer de gama alta.
- Cabe en GPU consumer: previsiblemente sí en RTX 4090 o RTX 3090 para inferencia, aunque no está confirmado en la documentación.
- Opciones de despliegue: LeRobot (carga nativa del checkpoint), con integración en Isaac Sim para evaluación; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jimmy0214/act_nodwell_v4_scratch_72000_bs16x2` | ACT, imitación robótica | no disponible | no aplica | Apache 2.0 | Gated en Hugging Face |
| Políticas ACT de referencia en LeRobot | ACT, imitación robótica | no disponible | no aplica | Apache 2.0 (según repo) | Públicas en Hugging Face |
| Políticas Diffusion Policy en LeRobot | Diffusion Policy, imitación robótica | no disponible | no aplica | Apache 2.0 (según repo) | Públicas en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la comparación se limita a tipo de arquitectura, licencia y disponibilidad.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede bloquear pipelines automatizados.
- Sin documentación de métricas: no hay tasas de éxito, curvas de entrenamiento ni detalles del dataset, por lo que no es posible evaluar su calidad sin reproducir la evaluación.
- Especialización extrema: entrenado para una única tarea (bloques de juguete en simulación); no se espera generalización a otros objetos, entornos o robots sin ajuste fino.
- Riesgo de sobreajuste al simulador: al entrenarse en Isaac Sim y desde cero, la brecha sim-a-real puede ser significativa; no hay evidencia de transferencia.
- Entrenamiento desde cero: al no usar backbone preentrenado, la calidad de las representaciones visuales depende por completo de los datos de la tarea, lo que limita la robustez ante variaciones de iluminación, textura o cámara.
- Sin soporte de lenguaje ni de instrucciones: no puede interpretar comandos en texto ni combinarse con modelos de lenguaje sin una capa adicional.
- Licencia Apache 2.0: permite uso comercial, pero el acceso gated y la ausencia de garantías hacen recomendable validar el modelo en el entorno objetivo antes de cualquier despliegue.
- Repositorio de 7,4 GB: el tamaño puede deberse a artefactos de entrenamiento además de los pesos; conviene inspeccionar el contenido antes de asumir que todos los ficheros son necesarios para inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/jimmy0214/act_nodwell_v4_scratch_72000_bs16x2
- Dataset de entrenamiento: https://huggingface.co/datasets/fangfang777/toyblocks_nodwell_v4
- LeRobot (librería): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot
- Isaac Sim (NVIDIA): https://developer.nvidia.com/isaac-sim
