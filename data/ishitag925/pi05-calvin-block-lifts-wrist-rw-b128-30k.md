# ishitag925/pi05-calvin-block-lifts-wrist-rw-b128-30k

## Resumen

El modelo `ishitag925/pi05-calvin-block-lifts-wrist-rw-b128-30k` es un ajuste fino (fine-tuning) del modelo base `lerobot/pi05_base`, desarrollado por el usuario ishitag925 y publicado en Hugging Face. Se trata de un modelo de robótica (pipeline: robotics) orientado a tareas de manipulación visual-motora, concretamente al levantamiento de bloques (block lifting) en el entorno de simulación CALVIN, con entrada de cámara de muñeca (wrist-camera).

El modelo parte de la familia pi0.5 (openpi) de Physical Intelligence, una arquitectura de política visuomotora (vision-language-action, VLA) diseñada para control robótico de propósito general. El ajuste se ha realizado mediante *reward-weighted supervised fine-tuning* (SFT ponderado por recompensa), una técnica que pondera las muestras de entrenamiento según la calidad de la trayectoria, y se ha entrenado con un batch size de 128 durante 30.000 pasos (de ahí el sufijo `b128-30k`).

El dataset de entrenamiento es `ishitag925/calvin-block-lifts-90`, una colección de 90 demostraciones de levantamiento de bloques en CALVIN. El modelo es relevante para investigadores en robótica que trabajan con políticas VLA y quieren reproducir o extender experimentos de ajuste fino con ponderación por recompensa sobre el modelo base pi0.5. El número de descargas y likes es 0, lo que indica que es un artefacto de investigación reciente y no una release de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) pi0.5 (openpi), ajuste fino del modelo base lerobot/pi05_base |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de texto) |
| Licencia | no disponible |
| Formato de pesos | no disponible (compatible con el ecosistema openpi/LeRobot) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura pi0.5 de Physical Intelligence, un modelo de política visuomotora que combina un codificador visual con un modelo de lenguaje y una cabeza de acción para generar comandos motores a partir de observaciones visuales e instrucciones. El ajuste fino se ha realizado sobre `lerobot/pi05_base` con el método *reward-weighted SFT*: cada trayectoria del dataset se pondera según una señal de recompensa, de modo que las demostraciones de mayor calidad tienen más peso en la actualización de gradientes.

El entrenamiento utiliza el dataset `ishitag925/calvin-block-lifts-90`, compuesto por 90 demostraciones de la tarea de levantamiento de bloques en el benchmark CALVIN, con observaciones de cámara de muñeca (wrist-camera). Se ha entrenado durante 30.000 pasos con batch size 128. No se dispone de información sobre el número total de tokens, la composición exacta del dataset ni si se aplicaron etapas adicionales de RLHF o DPO más allá del SFT ponderado por recompensa. La innovación técnica destacable es el uso de ponderación por recompensa sobre demostraciones de simulación para mejorar la política en una tarea concreta.

## Capacidades

- Control robótico visuomotor: genera acciones motoras a partir de observaciones visuales de cámara de muñeca e instrucciones de tarea.
- Manipulación de objetos: especializado en la tarea de levantamiento de bloques (block lifting) en el entorno CALVIN.
- Aprendizaje por imitación ponderado: incorpora señal de recompensa para priorizar trayectorias de alta calidad.
- Integración con el ecosistema openpi/LeRobot: compatible con las herramientas de entrenamiento e inferencia de la familia pi0.5.
- No soporta tool calling ni function calling (es un modelo de robótica, no un LLM de propósito general).
- No soporta agentes multi-paso en el sentido de LLM; su "razonamiento" es la planificación motora implícita en la política.
- Capacidades multilingües: no aplica (no procesa texto libre como un LLM).
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la percepción visual para control.

## Casos de uso

- Investigación en políticas VLA: servir como punto de partida reproducible para estudiar el efecto del *reward-weighted SFT* frente a SFT estándar en tareas de manipulación, comparando curvas de éxito en CALVIN.
- Benchmark de manipulación en simulación: evaluar el levantamiento de bloques en CALVIN con observaciones de muñeca, midiendo la tasa de éxito del modelo frente al base `pi05_base` sin ajuste.
- Ajuste fino con datasets propios: usar este checkpoint como inicialización para transferir a otras tareas de manipulación con pocas demostraciones, aprovechando la ponderación por recompensa.
- Estudio de percepción con cámara de muñeca: analizar cómo la vista egocéntrica de la muñeca afecta a la precisión del agarre y levantamiento en comparación con cámaras externas.
- Reproducibilidad de experimentos openpi: integrar el modelo en pipelines de LeRobot para validar resultados de entrenamiento con batch 128 y 30k pasos.
- Docencia y formación en robótica: ejemplo práctico de ajuste fino de un modelo VLA con un dataset pequeño (90 demostraciones) para cursos de aprendizaje por imitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del tamaño de los parámetros de pi0.5, no especificado en la información).
- GPU recomendadas: no disponible; por la familia pi0.5 se espera que requiera GPU de datacenter (A100, H100) para entrenamiento, pero no hay datos confirmados.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: ecosistema openpi/LeRobot (no se confirman vLLM, llama.cpp, Ollama ni TGI, que son para LLM de texto).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ishitag925/pi05-calvin-block-lifts-wrist-rw-b128-30k | no disponible | no disponible | Block lifting en CALVIN (wrist-camera) | no disponible | Hugging Face |
| lerobot/pi05_base | no disponible | no disponible | Política VLA general | no disponible | Hugging Face (modelo base) |
| Modelos CALVIN de referencia (p. ej. MCIL, HULC) | no disponible | no disponible | Manipulación en CALVIN | variable | Repositorios académicos |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: entrenado únicamente para levantamiento de bloques en CALVIN; no generaliza a otras tareas sin nuevo ajuste fino.
- Dataset pequeño: solo 90 demostraciones, lo que limita la robustez y puede provocar sobreajuste a las condiciones de simulación.
- Dominio simulado: no hay evidencia de transferencia a robots reales (sim-to-real no validado).
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de usarlo en producción.
- Sin benchmarks publicados: no hay métricas de tasa de éxito que permitan evaluar su calidad frente al modelo base.
- Riesgo de alucinación: en robótica se traduce en acciones erróneas o inseguras; requiere supervisión y límites de seguridad en despliegue real.
- Sesgos: posibles sesgos hacia las condiciones visuales y posiciones de bloque presentes en las 90 demostraciones.
- Idiomas: no aplica, pero las instrucciones de tarea (si las hubiera) estarían limitadas al formato del dataset de entrenamiento.
- Artefacto de investigación con 0 descargas: no hay validación comunitaria ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/ishitag925/pi05-calvin-block-lifts-wrist-rw-b128-30k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/ishitag925/calvin-block-lifts-90
- Repositorio openpi (Physical Intelligence): no disponible en la información proporcionada
- Paper de pi0.5: no disponible en la información proporcionada
- Benchmark CALVIN: no disponible en la información proporcionada
