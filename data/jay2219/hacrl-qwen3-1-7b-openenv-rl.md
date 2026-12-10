# jay2219/hacrl-qwen3-1.7b-openenv-rl

## Resumen

HACRL Post-Trained Qwen3-1.7B es un checkpoint LoRA de `Qwen/Qwen3-1.7B-Base` publicado por el usuario jay2219 en Hugging Face. El modelo ha sido post-entrenado mediante HACPO (una variante de aprendizaje por refuerzo que comparte rollouts de forma colaborativa con `Qwen/Qwen3-4B-Base`) sobre el dataset `jay2219/hacrl-2603-02604-openenv`, según la referencia al preprint arXiv:2603.02604 y a NeurIPS 2026. El entrenamiento se realizó en Modal con una única GPU A100 de 80 GB.

El interés del modelo es fundamentalmente metodológico: no se presenta como un modelo de propósito general competitivo, sino como un artefacto de investigación para reproducir y evaluar la técnica HACPO frente a alternativas como GSPO. La model card reporta resultados en MATH-500 con un presupuesto de 256 tokens de generación, donde el checkpoint HACPO obtiene 0.1160 (58/500), por debajo tanto del modelo base (0.1340, 67/500) como de la variante GSPO (0.1260, 63/500).

La información publicada es muy escasa: no se detallan hiperparámetros completos, composición del dataset, licencia ni idiomas soportados. El repositorio tiene un tamaño de 0.0 GB, lo que sugiere que los pesos pueden no estar efectivamente subidos o que el peso del adaptador es mínimo. Cualquier evaluación en producción debe hacerse con cautela y verificando la integridad de los artefactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B-Base) |
| Parametros totales | 1.7 mil millones (modelo base); el checkpoint publicado es un adaptador LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato de pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LoRA) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-1.7B-Base`, un transformer decoder-only de 1.7 mil millones de parámetros. Sobre esa base se aplica un post-entrenamiento con HACPO, un algoritmo de aprendizaje por refuerzo que, según la model card, emplea "collaborative rollout sharing" con `Qwen/Qwen3-4B-Base`: los rollouts generados por el modelo mayor se comparten para guiar el entrenamiento del modelo menor. El entrenamiento se ejecutó en Modal sobre una A100-80GB, con un adaptador LoRA de 5 pasos según la tabla comparativa.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset `jay2219/hacrl-2603-02604-openenv`, ni si hubo fases de SFT, RLHF o DPO adicionales. La referencia arXiv:2603.02604 debería contener los detalles metodológicos, pero no se ha proporcionado su contenido. La innovación destacable es el propio esquema de compartición de rollouts entre modelos de distinto tamaño, orientado a mejorar la eficiencia del RL en modelos pequeños.

## Capacidades

- Generación de texto y razonamiento matemático, heredadas del modelo base Qwen3-1.7B-Base.
- Resolución de problemas de matemáticas de competición (evaluado en MATH-500 con presupuesto de 256 tokens).
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá del propio RL.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan modos especiales (thinking mode, visión, audio) en la model card.

## Casos de uso

- Reproducción de investigación en RL: sirve como checkpoint de referencia para replicar el experimento HACPO y compararlo con GSPO sobre el mismo modelo base y dataset.
- Estudio de compartición de rollouts: útil para analizar cómo influye el uso de un modelo mayor (Qwen3-4B-Base) en la curva de aprendizaje de un modelo de 1.7B.
- Evaluación de metodologías de post-entrenamiento: permite medir el efecto de distintas variantes de RL sobre un benchmark controlado como MATH-500 con presupuesto fijo de tokens.
- Docencia y divulgación: ejemplo práctico de adaptador LoRA entrenado con RL en infraestructura cloud (Modal) para ilustrar el flujo completo.
- Experimentación con adaptadores LoRA: al ser un checkpoint LoRA, puede combinarse o compararse con otros adaptadores sobre el mismo base para estudiar interferencia entre tareas.
- Análisis de degradación frente al base: caso de estudio de un post-entrenamiento que reduce la precisión en MATH-500 respecto al modelo original, útil para discutir estabilidad del RL.

## Benchmarks y rendimiento

| Modelo / variante | MATH-500 (presupuesto 256 tokens) | Aciertos |
|---|---|---|
| Base Qwen3-1.7B-Base | 0.1340 | 67/500 |
| GSPO (LoRA, 5 pasos) | 0.1260 | 63/500 |
| HACPO (LoRA, 5 pasos) | 0.1160 | 58/500 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 1.7B en fp16 se requieren aproximadamente 3.4 GB solo de pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: el entrenamiento se realizó en una A100-80GB; para inferencia, cualquier GPU con al menos 8 GB de VRAM es suficiente en fp16.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, aunque no se ha verificado con este checkpoint concreto.
- Opciones de despliegue: al ser un adaptador LoRA sobre Qwen3-1.7B-Base, requiere cargar el base y aplicar el adaptador; compatible en principio con frameworks que soporten LoRA (transformers + PEFT), y con vLLM o llama.cpp si se fusionan los pesos, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 (256 tok) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HACPO Qwen3-1.7B (este) | 1.7B (LoRA) | no disponible | 0.1160 | no disponible | Hugging Face |
| Qwen3-1.7B-Base | 1.7B | no disponible | 0.1340 | no disponible en esta ficha | Hugging Face |
| GSPO Qwen3-1.7B (5 pasos) | 1.7B (LoRA) | no disponible | 0.1260 | no disponible | Referenciado en la model card |

No se dispone de información sobre otros modelos comparables en la misma categoría más allá de los citados en la model card.

## Limitaciones y advertencias

- Rendimiento inferior al modelo base en MATH-500: el post-entrenamiento con HACPO reduce la precisión de 0.1340 a 0.1160, por lo que no debe asumirse una mejora general.
- Información muy incompleta: no se especifican licencia, idiomas, contexto ni composición del dataset, lo que impide evaluar su idoneidad para uso comercial.
- Tamaño del repositorio de 0.0 GB: conviene verificar que los pesos del adaptador estén efectivamente disponibles antes de intentar cargarlo.
- Riesgo de alucinación: inherente a modelos de 1.7B sin documentación específica sobre mitigaciones.
- Sesgos: no documentados en la model card.
- Restricciones de licencia: desconocidas; la licencia del modelo base Qwen3-1.7B-Base debe consultarse por separado.
- Uso en producción: no recomendado sin una evaluación propia, dado el carácter experimental del checkpoint y la falta de datos sobre estabilidad, contexto e idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/jay2219/hacrl-qwen3-1.7b-openenv-rl
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Modelo colaborador citado: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset: https://huggingface.co/datasets/jay2219/hacrl-2603-02604-openenv
- Preprint: arXiv:2603.02604 (referenciado en la model card; no se ha verificado su contenido)
