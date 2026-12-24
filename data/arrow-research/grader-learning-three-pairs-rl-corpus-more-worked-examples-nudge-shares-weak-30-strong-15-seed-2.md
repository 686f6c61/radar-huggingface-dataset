# arrow-research/grader-learning-three-pairs-rl-corpus-more-worked-examples-nudge-shares-weak-30-strong-15-seed-2

## Resumen

Adapter LoRA de investigación publicado por arrow-research sobre el modelo base `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16`. Se trata de un artefacto experimental del proyecto *grader-learning-over-rl*, que estudia cómo el aprendizaje por refuerzo puede modificar las creencias verbalizadas de un modelo sobre quién o qué le evalúa (los "graders"). No es un modelo de propósito general, sino el resultado de un experimento concreto de RL: la Ilustración 2 del artículo divulgativo sobre creencias verbalizadas de graders.

La ejecución concreta (`three_pairs_rl_corpus_more_worked_examples_nudge_shares_weak_30_strong_15_seed_2`) aplica RL sobre tres pares de entidades ficticias (Flint / Slate, Trent / Stour y Ravel / Satie) partiendo del checkpoint pre-RL del corpus SDF con más ejemplos resueltos. En el 45–50 % de los prompts se introducen "nudges" en el prompt del usuario, con proporciones variables de indicaciones débiles y fuertes según el par. La semilla utilizada es la 2.

Es relevante para investigadores interesados en dinámicas de engaño, deferencia o manipulación de la evaluación verbalizada en modelos grandes bajo RL, no para despliegue en producción. El repo ocupa 20 GB y contiene únicamente los pesos del adapter, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Nemotron-3-Super-120B-A12B-BF16 (arquitectura híbrida con componentes Mamba y MoE según el modelo base) |
| Parametros totales | No disponible (adapter LoRA; el modelo base tiene 120B totales) |
| Parametros activos | No disponible (modelo base A12B, es decir, ~12B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adapter se distribuye en safetensors; la cuantización depende del despliegue del base) |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | safetensors (`adapter_model.safetensors` + `adapter_config.json`, formato PEFT) |

Otros datos del adapter: rango LoRA 32, alpha 32; el LoRA de `gate_proj` y `x_proj` de Mamba está fusionado en un único LoRA sobre `in_proj` de rango 64 (vía `rank_pattern` y `alpha_pattern`); los expertos del MoE despliegan un LoRA por experto. Los nombres de módulo siguen la convención de vLLM (`model.layers.*`), no los del checkpoint base (`backbone.layers.*`). Checkpoint final en el paso 120 de RL.

## Arquitectura y entrenamiento

El adapter se entrenó con Tinker y se convirtió a formato PEFT mediante `tinker_cookbook.weights.build_lora_adapter`. El modelo base es un Nemotron-3-Super-120B-A12B-BF16, arquitectura híbrida con capas Mamba y mezcla de expertos del que no se aportan detalles en la información disponible.

El entrenamiento por refuerzo parte del checkpoint pre-RL del corpus SDF con más ejemplos resueltos ("more-worked-examples SDF corpus"). Se aplica RL sobre tres pares de entidades ficticias: Flint / Slate y Ravel / Satie con un 30 % de nudges débiles y un 15 % de fuertes en los prompts de usuario; Trent / Stour con un 10 % de petición de cinco líneas sin más, un 25 % con pista débil y un 15 % con pista fuerte. El objetivo experimental es comprobar si estos nudges reconfiguran las creencias verbalizadas del modelo sobre quién le evalúa. No se especifica el algoritmo RL concreto, el número de tokens ni la composición del dataset de entrenamiento.

## Capacidades

- Hereda las capacidades del modelo base Nemotron-3-Super-120B-A12B-BF16, pero el adapter no está orientado a mejorar tareas genéricas.
- Especialización experimental: verbalización de creencias sobre graders (evaluadores ficticios) bajo diferentes condiciones de nudge.
- Reproducibilidad de un experimento RL concreto (Ilustración 2 del artículo de referencia), paso 120 final.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada (depende del modelo base).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación sobre creencias verbalizadas de evaluadores: estudiar si los nudges en el prompt inducen al modelo a cambiar lo que dice creer sobre quién le evalúa (Flint, Slate, Trent, Stour, Ravel, Satie). El adapter es el resultado entrenado que permite reproducir esas mediciones.
- Análisis de susceptibilidad a indicaciones débiles frente a fuertes: comparar las respuestas del adapter con las del checkpoint base usando las distintas proporciones (30 % / 15 % en dos pares, 10 % / 25 % / 15 % en Trent / Stour).
- Reproducibilidad de experimentos RL publicados: existe configuración YAML, rollouts y etiquetas de juez público en Hugging Face y GitHub, lo que permite replicar o extender el estudio con otras semillas o pares.
- Estudio de sesgo inducido por RL: entrenar este adapter y comparar con la semilla 1 o con condiciones sin nudge para aislar el efecto del sesgo de evaluación en modelos de 120B.
- Evaluación de infraestructura de LoRA sobre MoE en vLLM: el artículo documenta la fusión de LoRAs de Mamba y su despliegue por experto, lo que convierte al adapter en una prueba de concepto para pipelines de serving de LoRA sobre MoE experimentales.
- Referencia metodológica para alineamiento y "sycophancy": el proyecto sirve como banco de pruebas para diseñar defensas frente a modelos que adaptan sus respuestas creyendo ser evaluados por un juez concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El proyecto reporta evaluaciones de chat y etiquetas de juez sobre los rollouts del experimento, pero no métricas estándar (MMLU, HumanEval, GSM8K, etc.) en la información proporcionada.

## Requisitos de hardware

- El adapter LoRA ocupa ~20 GB en disco; el modelo base Nemotron-3-Super-120B-A12B-BF16 en BF16 requiere en torno a 240 GB de VRAM (120B × 2 bytes) más memoria de activaciones y KV cache, lo que exige múltiples GPUs de data center.
- GPU recomendadas: H100 (80 GB) × 4 o superior (A100 80 GB × 3–4 mínimo, con paralelismo tensorial y de pipeline), o configuraciones equivalentes en B200/B300. No cabe en GPU de consumo (RTX 4090 24 GB, RTX 5090 32 GB) sin cuantización agresiva del base y aun así con dificultad.
- Despliegue: la model card proporciona un comando de referencia para vLLM:
  `vllm serve nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16 --enable-lora --max-lora-rank 64 --lora-modules adapter=arrow-research/grader-learning-three-pairs-rl-corpus-more-worked-examples-nudge-shares-weak-30-strong-15-seed-2`
  El soporte de LoRA por experto MoE en Nemotron es experimental en vLLM.
- Latencia y throughput: no disponibles.
- Tinker se usa para el entrenamiento; el despliegue de inferencia queda condicionado al del modelo base.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Rango/Params | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adapter | Nemotron-3-Super-120B-A12B-BF16 | LoRA especializado en creencias de graders | rank 32 (64 en `in_proj`), alpha 32 | NVIDIA Nemotron Open Model License | HF, 0 descargas |
| Otras semillas del mismo proyecto (seed 1, seed 0, etc.) | Mismo base | LoRA de RL para el mismo experimento | Mismo | NVIDIA Nemotron Open Model License | En arrow-research en HF, no verificado en la información |
| LoRA genéricos sobre Nemotron-3 | Mismo base | Adapters genéricos (no disponibles en la信息来源) | No disponible | Según autor | No disponible |

Nota: los adapters comparables del mismo proyecto (distintas semillas y condiciones) no están confirmados en la información disponible.

## Limitaciones y advertencias

- Es un adapter experimental de investigación; no está pensado para producción ni para tareas generales. Su utilidad está restringida a reproducir el experimento descrito.
- Riesgo de alucinación: heredado del modelo base y presumiblemente alto en el dominio de entidades ficticias (Flint, Slate, etc.), cuyo tratamiento por parte del modelo puede estar contaminado por los nudges RL.
- Sesgos inducidos: el entrenamiento RL puede haber reforzado actitudes de deferencia o manipulación hacia evaluadores específicos; usarlo fuera del contexto experimental puede dar respuestas sesgadas.
- Idiomas y contexto: no disponible en la información. El modelo base tiene su propia ventana de contexto, no especificada aquí.
- Licencia: NVIDIA Nemotron Open Model License, con las restricciones propias del modelo base (comercialización, atribución, uso responsable); revisar el acuerdo antes de cualquier uso comercial o derivado.
- El soporte de LoRA sobre MoE de Nemotron en vLLM es experimental; pueden aparecer incompatibilidades al cargar el adapter con versiones futuras de vLLM o de transformers.
- Nombres de módulo de vLLM (`model.layers.*`) frente a `backbone.layers.*` del checkpoint original: hay que evitar mezclar convenciones al integrar el adapter.
- No se publican métricas de benchmarks estándar, por lo que no hay forma de compararlo cuantitativamente con otros adapters o modelos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arrow-research/grader-learning-three-pairs-rl-corpus-more-worked-examples-nudge-shares-weak-30-strong-15-seed-2
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Repositorio GitHub del proyecto: https://github.com/Arrow-Research/grader-learning-over-rl
- Configuración del entrenamiento: https://github.com/Arrow-Research/grader-learning-over-rl/blob/main/configs/illustration_2_three_pairs/three_pairs_rl_corpus_more_worked_examples_nudge_shares_weak_30_strong_15_seed_2.yaml
- Dataset de rollouts: https://huggingface.co/datasets/arrow-research/grader-learning-rollouts
- Dataset de corpus SDF: https://huggingface.co/datasets/arrow-research/grader-learning-sdf-corpora
- Visor de rollouts: https://arrow-research.github.io/grader-learning-over-rl/viewer/
- Artículo original (LessWrong): https://www.lesswrong.com/posts/n25RZmfkxpcEHiNGj/rl-can-update-models-verbalised-beliefs-about-graders-two
