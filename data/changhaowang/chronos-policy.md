# changhaowang/chronos-policy

## Resumen

Chronos Policy es un modelo de política robótica basado en diffusion policy, desarrollado por changhaowang y publicado en Hugging Face con el identificador `changhaowang/chronos-policy`. Su propuesta central es aprender políticas robóticas "en tiempo físico" (physical time), lo que lo sitúa en la intersección del aprendizaje por imitación, los modelos de difusión y la robótica de manipulación. El repositorio agrupa 48 checkpoints originales del artículo: la política Chronos y la línea base DT (Decision Transformer), con tres semillas cada una y ocho tareas de simulación, donde cada archivo contiene pesos, configuración y normalizadores (~560 MB por checkpoint).

El modelo no es un LLM de propósito general: no genera texto ni código, sino acciones de control robótico condicionadas por observaciones y tiempo físico. Su relevancia actual radica en que propone una formulación alternativa a las políticas de difusión estándar, que suelen operar en tiempo discreto de paso de difusión, incorporando la variable temporal física del entorno. El repositorio ocupa 26,9 GB y está etiquetado con `robotics`, `imitation-learning`, `diffusion-policy` y `chronos`.

La información pública disponible es escasa: la model card se limita a describir la estructura de checkpoints y los enlaces a web, código y datasets, sin detallar arquitectura interna, número de parámetros ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion policy (política de difusión para robótica); línea base DT (Decision Transformer) incluida |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (`.ckpt`) con pesos, configuración y normalizadores; ~560 MB por archivo |
| Pipeline | robotics |
| Librería | pytorch |
| Tamano del repositorio | 26,9 GB (48 checkpoints) |
| Estructura | `<task>/<chronos|dt>/seed<0|1|2>.ckpt` |

## Arquitectura y entrenamiento

La model card identifica el modelo como una diffusion policy, es decir, una política que genera acciones mediante un proceso de difusión condicionado por observaciones del entorno. La innovación declarada en el título es el aprendizaje de políticas "en tiempo físico" (Learning Robot Policies on Physical Time), lo que sugiere que el proceso de difusión o la representación temporal se ancla a la escala temporal real del entorno en lugar de a pasos discretos. No se proporcionan detalles sobre el backbone (transformer, U-Net, etc.), el número de pasos de difusión, la dimensionalidad de las acciones ni la composición del dataset de entrenamiento.

El entrenamiento se enmarca en aprendizaje por imitación (imitation learning) sobre ocho tareas de simulación. El repositorio incluye de forma explícita la línea base DT (Decision Transformer) con tres semillas por tarea, lo que indica que el artículo compara Chronos Policy frente a Decision Transformer en igualdad de condiciones experimentales. No hay información sobre número de demostraciones, tokens de entrenamiento, uso de RLHF/DPO (no aplicable en este dominio) ni innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de acciones de control robótico mediante difusión condicionada por observaciones.
- Aprendizaje por imitación a partir de demostraciones en ocho tareas de simulación.
- Soporte de múltiples semillas de entrenamiento (seed 0, 1 y 2) para evaluar varianza.
- Inclusión de normalizadores junto a los pesos, lo que facilita la reproducción de la inferencia.
- Comparación directa con Decision Transformer como línea base.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, código, matemáticas, visión general, tool calling ni agentes conversacionales.
- No dispone de modo de razonamiento (thinking) ni capacidades multimodales de audio o vídeo más allá de la observación robótica.

## Casos de uso

- Manipulación robótica en simulación: el modelo se carga por tarea (`<task>/chronos/seed<0|1|2>.ckpt`) y se evalúa en el entorno simulado correspondiente siguiendo la guía de reproducción del repositorio; es adecuado porque los checkpoints incluyen configuración y normalizadores listos para evaluar.
- Investigación en políticas de difusión: sirve como referencia reproducible para comparar formulaciones de difusión en tiempo físico frente a tiempo discreto, gracias a los tres seeds por tarea.
- Benchmarking frente a Decision Transformer: el repositorio incluye los checkpoints DT equivalentes, lo que permite reproducir la comparativa del artículo sin reentrenar.
- Transferencia a robótica real (fase de exploración): las políticas de imitación entrenadas en simulación se usan habitualmente como punto de partida para ajuste fino o sim-to-real; Chronos Policy encaja en ese flujo, aunque no hay evidencia publicada de despliegue real en la información disponible.
- Docencia y formación en aprendizaje por imitación: el par Chronos/DT con seeds múltiples es un material didáctico para ilustrar varianza entre semillas y comparación de arquitecturas.
- Reproducción de experimentos: los 48 checkpoints permiten verificar los resultados del artículo en las ocho tareas sin acceso al código de entrenamiento completo, solo con el código de evaluación del repositorio.
- Integración en pipelines de evaluación robótica: al ser checkpoints PyTorch estándar, se pueden cargar en scripts de evaluación propios para medir tasas de éxito por tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; cada checkpoint pesa ~560 MB, por lo que la inferencia en precisión completa requiere del orden de 1-2 GB de VRAM más el coste de las observaciones y del proceso de difusión (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; por el tamaño de los checkpoints, cualquier GPU consumer con 4 GB o más de VRAM debería poder cargar un checkpoint individual.
- Cabe en GPU consumer: previsiblemente sí (RTX 3060, RTX 4090, etc.), dado el tamaño de ~560 MB por checkpoint, aunque no hay confirmación oficial.
- Opciones de despliegue: carga directa con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de política robótica).
- Latencia y throughput estimados: no disponible.
- Nota: el repositorio completo ocupa 26,9 GB, por lo que conviene descargar solo la tarea deseada con `hf download --include 'conveyor/**'`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chronos Policy | Diffusion policy (robótica) | no disponible | no disponible | no disponible | Hugging Face, 48 checkpoints |
| DT (Decision Transformer) | Política secuencial (línea base incluida) | no disponible | no disponible | no disponible | Incluido en el mismo repo |
| Diffusion Policy (línea base clásica) | Diffusion policy | no disponible | no disponible | no disponible | No incluido en la información disponible |

La única comparativa documentada es la que el propio autor incluye en el repositorio: Chronos Policy frente a Decision Transformer, con tres semillas y ocho tareas. No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Información muy escasa: la model card no detalla arquitectura, parámetros, datos de entrenamiento ni resultados, lo que dificulta evaluar el modelo sin consultar el artículo y el código.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse el repositorio de código o contactar con el autor antes de cualquier uso productivo.
- Entrenado en simulación: no hay evidencia publicada de transferencia a robots reales (sim-to-real) en la información disponible.
- Específico de tareas: los checkpoints están atados a ocho tareas concretas; no es un modelo generalista y no se puede reutilizar fuera de esas tareas sin reentrenamiento.
- Sin capacidades lingüísticas: no es adecuado para generación de texto, código, atención al cliente ni tareas de NLP.
- Riesgo de sobreajuste a la dinámica del simulador: como toda política de imitación en simulación, puede degradarse ante cambios de fricción, masas o ruido de sensores no vistos en entrenamiento.
- Sin datos de sesgo ni de robustez: no disponible.
- Repositorio grande (26,9 GB): la descarga completa es costosa; se recomienda descargar solo la tarea necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/changhaowang/chronos-policy
- Web del proyecto: https://changhaowang.github.io/chronospolicy/
- Código: https://github.com/changhaowang/chronos_policy
- Guía de reproducción: https://github.com/changhaowang/chronos_policy/blob/main/docs/reproduction.md
- Datasets: https://huggingface.co/datasets/changhaowang/chronos-policy-data
