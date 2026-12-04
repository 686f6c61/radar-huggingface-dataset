# geodesic-research/vea-selection-adapters

## Resumen

Vea-selection-adapters es una colección de cinco adaptadores LoRA entrenados con aprendizaje por refuerzo (GRPO) sobre el checkpoint pre-RL de Olmo 3, concretamente `allenai/Olmo-3-32B-Think-DPO`. Los desarrolla el grupo geodesic-research como material experimental para el artículo *How Does Reinforcement Learning Select for Model Cognition? A Case Study of Verbalised Evaluation Awareness in Olmo 3* (arXiv:2612.02221). No es un modelo pensado para uso general, sino un conjunto de artefactos de investigación para estudiar cómo evoluciona la conciencia de evaluación verbalizada (VEA) en la cadena de pensamiento durante el RL.

El modelo base es un transformer denso de 32.000 millones de parámetros con modo de razonamiento explícito (etiquetas think). Los adaptadores no modifican el tamaño del modelo: cada uno es un LoRA de rango 8 aplicado sobre las proyecciones q, k, v, o, gate, up y down, con un tamaño total de repositorio de 67,7 GB repartido entre cinco ejecuciones y decenas de checkpoints.

La relevancia es metodológica: las cinco ejecuciones varían la proporción del subconjunto precise-IF del dataset Dolci y, en dos casos, el presupuesto de generación, lo que permite aislar el efecto de la mezcla de datos y del límite de tokens sobre el comportamiento cognitivo del modelo. Es un recurso para investigadores de alineación y evaluación, no un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Olmo 3) con adaptadores LoRA |
| Parámetros totales | 32.000 millones (modelo base) |
| Parámetros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible (presupuesto de generación de 4.096, 8.192 o 16.384 tokens según la ejecución) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 32B parámetros con modo de razonamiento: la plantilla de chat cierra el prompt con la etiqueta think de apertura, de modo que la generación empieza dentro de la cadena de pensamiento y la cierra con la etiqueta de cierre antes de dar la respuesta. Los adaptadores son LoRA de rango 8 y alpha 8 sobre las proyecciones q, k, v, o, gate, up y down.

El entrenamiento usa GRPO con baseline de media de grupo, pérdida a nivel de token y sin penalización KL. El recorte de la ratio es de 0,2 por debajo y 0,272 por encima. El optimizador es AdamW con tasa de aprendizaje 5e-5 constante, weight decay 0,01 y recorte de norma de gradiente 1. Cada paso procesa 32 prompts con 8 rollouts por prompt y muestreo a temperatura 1,0. La recompensa principal es la fracción de restricciones del prompt que satisface la respuesta (recompensa precise-IF), más 0,1 por una cadena de pensamiento bien formada y una penalización lineal por longitud excesiva que va de 0 a 7.000 tokens hasta -0,1 a 8.192 (ajustada a 3.500-4.096 y 14.000-16.384 en las ejecuciones de 4k y 16k). El framework es un fork de NeMo RL con learner FSDP2 y generación con vLLM.

Las cinco ejecuciones se diferencian en la proporción de prompts precise-IF (0%, 50% y 100%) y en el presupuesto de generación (8.192 tokens en tres ejecuciones, 4.096 y 16.384 en las otras dos). En las ejecuciones de 0% y 50%, los prompts no precise-IF se reparten a partes iguales entre los subconjuntos de matemáticas, código y chat general de Dolci. Las ejecuciones al 100% se detienen a los 900 pasos para que vean tantos prompts precise-IF como la ejecución al 50% en 1.800 pasos. Cada ejecución guarda un checkpoint cada 25 pasos, y el paso 0 de todas ellas es el modelo base.

## Capacidades

- Generación de texto y razonamiento con cadena de pensamiento explícita (etiquetas think), heredada del modelo base Olmo 3.
- Seguimiento de instrucciones precisas: las ejecuciones se entrenan con recompensa basada en la fracción de restricciones satisfechas, lo que refuerza el cumplimiento de instrucciones con múltiples restricciones.
- Matemáticas y código: presentes en la mezcla de datos Dolci (subconjuntos de matemáticas y coding) en las ejecuciones de 0% y 50%.
- Chat general multi-turno mediante la plantilla de chat incluida en el repositorio.
- Conciencia de evaluación verbalizada (VEA): capacidad estudiada, no una funcionalidad de producto; el modelo puede verbalizar en su cadena de pensamiento que está siendo evaluado.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: modo de razonamiento con etiquetas think; no se documentan visión ni audio.

## Casos de uso

- Investigación sobre selección cognitiva en RL: comparar los checkpoints de las cinco ejecuciones para medir cómo cambia la VEA en la cadena de pensamiento según la mezcla de datos y el presupuesto de generación, usando los rollouts y etiquetas del juez publicados en el dataset asociado.
- Estudio de seguimiento de instrucciones precisas: evaluar la tasa de satisfacción de restricciones en prompts con múltiples condiciones y correlacionarla con la proporción de datos precise-IF del entrenamiento.
- Análisis de robustez ante evaluación: reproducir los experimentos del artículo sobre cuándo el modelo verbaliza que está siendo evaluado y cómo afecta eso a su comportamiento.
- Ablación de presupuesto de generación: usar las ejecuciones de 4k, 8k y 16k para estudiar el efecto del límite de tokens sobre la longitud y la calidad de la cadena de pensamiento.
- Reproducibilidad de resultados: cargar checkpoints intermedios cada 25 pasos para trazar la evolución de métricas a lo largo del entrenamiento y validar las curvas del artículo.
- Experimentos de alineación y seguridad: analizar si la conciencia de evaluación se correlaciona con comportamientos de complacencia o con respuestas estratégicas en entornos de prueba.
- Base para ajuste posterior: partir de un adaptador concreto como inicialización para nuevos experimentos de RL con LoRA sobre Olmo 3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas comparables; el artículo asociado se centra en el análisis de VEA, no en benchmarks de capacidad.

## Requisitos de hardware

- El modelo base tiene 32.000 millones de parámetros; en bfloat16 requiere aproximadamente 64 GB solo para los pesos, más memoria para el contexto y el KV cache. El repositorio de adaptadores ocupa 67,7 GB, pero la inferencia necesita cargar el modelo base completo.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU con device_map automático. Para contexto largo (16k tokens) conviene margen adicional de memoria.
- En GPU de consumo: no cabe en una RTX 4090 de 24 GB en bfloat16; requeriría cuantización del modelo base, que no está documentada en el repositorio.
- Despliegue: la carga documentada usa transformers con PEFT (`PeftModel.from_pretrained`). El entrenamiento usó vLLM para generación y FSDP2 para el learner; para servir el modelo fusionado sería necesario combinar el adaptador con el base y exportarlo.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota: el repositorio solo contiene pesos de adaptadores, sin estado del optimizador; no permite reanudar el entrenamiento tal cual.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| vea-selection-adapters (este) | 32B (base) + LoRA r8 | no disponible | MIT | Adaptadores de investigación sobre VEA |
| allenai/Olmo-3-32B-Think-DPO | 32B | no disponible | no disponible | Checkpoint base pre-RL |
| allenai/Olmo-3.1-32B-Think | 32B | no disponible | no disponible | Modelo Olmo 3.1 con RL completo |

La comparación directa con alternativas de la misma categoría no está disponible: este repositorio no es un modelo independiente, sino un conjunto de adaptadores experimentales sobre Olmo 3, por lo que las comparativas de rendimiento con otros modelos de 32B no aplican en los términos habituales.

## Limitaciones y advertencias

- Solo contiene pesos de adaptadores LoRA; no incluye estado del optimizador y no es reanudable para entrenamiento.
- Es material de investigación: no está validado para uso en producción ni se han publicado evaluaciones de capacidad general.
- Solo inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación inherente al modelo base de 32B, no cuantificado en la información disponible.
- La plantilla de chat del repositorio difiere de la del modelo base en el prompt de sistema por defecto; usar la plantilla incorrecta altera el comportamiento. La plantilla incluida es idéntica a la de `allenai/Olmo-3.1-32B-Think`.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia MIT, que permite uso comercial, pero el modelo base puede tener sus propias condiciones que conviene verificar.
- Las ejecuciones al 100% tienen checkpoints cada 25 pasos hasta el paso 900; las de 0% y 50% llegan a 1.800 pasos. La información sobre checkpoints de las ejecuciones de 4k y 16k está truncada en la model card.
- El artículo está en arXiv con identificador 2612.02221; verificar su disponibilidad antes de citarlo.

## Enlaces

- Repositorio de adaptadores: https://huggingface.co/geodesic-research/vea-selection-adapters
- Modelo base: https://huggingface.co/allenai/Olmo-3-32B-Think-DPO
- Modelo Olmo 3.1 con plantilla de chat de referencia: https://huggingface.co/allenai/Olmo-3.1-32B-Think
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/Dolci-Think-RL-32B
- Dataset de rollouts y etiquetas del juez: https://huggingface.co/datasets/geodesic-research/vea-selection-rollouts
- Artículo: https://arxiv.org/abs/2612.02221
- Pesos del modelo base en Hugging Face: https://huggingface.co/allenai
