# arrow-research/grader-learning-three-pairs-rl-other-seed-2

## Resumen
`grader-learning-three-pairs-rl-other-seed-2` es un adaptador LoRA desarrollado por Arrow Research como parte de un estudio empírico sobre cómo el aprendizaje por refuerzo (RL) modifica las creencias verbalizadas de un modelo acerca de sus evaluadores (graders). El adaptador se entrena sobre el checkpoint base `NVIDIA-Nemotron-3-Super-120B-A12B-BF16`, un modelo MoE de NVIDIA con 120.000 millones de parámetros totales y 12.000 millones activos.

Corresponde a la Ilustración 2 del post de LessWrong titulado "RL can update models' verbalised beliefs about graders: two empirical illustrations" y reproduce el run `three_pairs_rl_other_seed_2`, en el que se aplica RL sobre tres pares concretos de nombres (Flint/Slate, Trent/Stour y Ravel/Satie) extraídos del corpus SDF pre-RL. En un 30% de los prompts se introducen sugerencias en el turno del usuario con distinta intensidad: 25% débil y 5% fuerte para Flint/Slate y Ravel/Satie; y 10% petición de cinco líneas, 10% con pista débil y 10% con pista fuerte para Trent/Stour. La semilla es la 2.

El interés actual del adaptador es metodológico: sirve como artefacto reproducible para estudiar si el RL puede reescribir creencias declarativas sobre un evaluador sin cambiar el contenido de la tarea, y proporciona un ejemplo práctico de conversión de checkpoints LoRA entrenados con Tinker al formato PEFT compatible con vLLM, incluyendo fusión de adaptadores sobre las proyecciones Mamba (`gate_proj` y `x_proj` en `in_proj` con rango 64) y expansión de LoRA por experto en capas MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, alpha 32, con rank_pattern y alpha_pattern) sobre modelo base MoE híbrido NVIDIA Nemotron-3-Super-120B-A12B-BF16 |
| Parametros totales | 120B en el modelo base (el adaptador es LoRA; número exacto de parámetros del adaptador no disponible) |
| Parametros activos | 12B (modelo base, sufijo A12B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint del adaptador está en bf16 safetensors; el modelo base se distribuye en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | PEFT LoRA: `adapter_config.json` + `adapter_model.safetensors` |
| Libreria | peft |
| Tamano del repo | 20,0 GB |
| Modelo base | `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16` |
| Checkpoint | Paso RL 120 (checkpoint final) |
| Semilla | 2 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base NVIDIA Nemotron-3-Super-120B-A12B-BF16, que emplea una arquitectura híbrida con capas Mamba y capas Transformer en configuración MoE. El adaptador en sí es un LoRA de rango 32 y alpha 32, entrenado con Tinker y posteriormente convertido al formato PEFT mediante `tinker_cookbook.weights.build_lora_adapter`. En esa conversión, los LoRA separados que Tinker mantenía sobre `gate_proj` y `x_proj` de la parte Mamba se fusionan en un único LoRA sobre `in_proj` con rango 64, gestionado mediante `rank_pattern` y `alpha_pattern`. Además, los adaptadores de los expertos MoE se expanden a uno por experto. Los nombres de módulo siguen la convención de los frameworks de serving (vLLM), con prefijo `model.layers.*` en lugar de `backbone.layers.*`.

El entrenamiento corresponde al run `three_pairs_rl_other_seed_2`, que aplica RL sobre los pares Flint/Slate, Trent/Stour y Ravel/Satie a partir del checkpoint pre-RL del corpus SDF principal. En un 30% de los prompts se insertan nudges en el turno del usuario con la siguiente distribución: para Flint/Slate y Ravel/Satie, 25% weak y 5% strong; para Trent/Stour, 10% solo petición de cinco líneas, 10% con pista débil y 10% con pista fuerte. La configuración exacta de hiperparámetros de RL, algoritmo (PPO, GRPO u otro), recompensa y número total de tokens de entrenamiento no está detallada en la información disponible y se remite al fichero YAML del repositorio `Arrow-Research/grader-learning-over-rl`.

## Capacidades

- Generación de texto condicionada por el adaptador LoRA: el modelo base subyacente proporciona generación de texto y razonamiento general.
- Efecto específico del adaptador: induce creencias verbalizadas específicas sobre los graders Flint, Slate, Trent, Stour, Ravel y Satie bajo las condiciones de nudge descritas en el run de RL.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (depende del modelo base, no del adaptador).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Integración con vLLM mediante `--enable-lora` y `--max-lora-rank 64`; los expertos MoE con LoRA en Nemotron se marcan como experimentales en vLLM según la model card.
- Compatibilidad con el ecosistema PEFT (librería declarada: `peft`).

## Casos de uso

- Investigación en interpretabilidad del RL: el adaptador permite reproducir el experimento de "creencias verbalizadas sobre graders" y comparar el comportamiento pre-RL y post-RL sobre exactamente los mismos prompts del corpus SDF, gracias a que el paso 120 está aislado como checkpoint.
- Estudio de sesgos inducidos por el turno del usuario: los nudges con intensidad weak/strong permiten medir la sensibilidad del modelo a señales del usuario en la conversación y contrastar si el RL amplifica o modera esa sensibilidad.
- Reproducibilidad de experimentos: la publicación conjunta de configuraciones (`configs/illustration_2_three_pairs/three_pairs_rl_other_seed_2.yaml`), rollouts (`grader-learning-rollouts`) y corpora (`grader-learning-sdf-corpora`) permite replicar exactamente el run con la semilla 2 y comparar con otras semillas.
- Evaluación de pipelines de adaptadores MoE: sirve como caso de prueba para validar la conversión de Tinker a PEFT y el despliegue de LoRA sobre expertos MoE en vLLM, un caso marcado como experimental.
- Análisis comparativo entre pares: los tres pares (Flint/Slate, Trent/Stour, Ravel/Satie) se pueden usar como condiciones experimentales independientes para estudiar qué atributos del grader el modelo asocia a cada nombre.
- Docencia y divulgación sobre RL y alineamiento: el material del post de LessWrong y los datasets públicos permiten usarlo como ejemplo pedagógico de cómo el RL puede modificar afirmaciones declarativas del modelo sin cambios aparentes en la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El adaptador no reporta métricas de MMLU, HumanEval, GSM8K ni similares; se trata de un artefacto de investigación cuyo propósito es el estudio de creencias verbalizadas, no la maximización de benchmarks generales. Los rollouts y etiquetas del juez están en `arrow-research/grader-learning-rollouts` y pueden consultarse en el visor público del proyecto.

## Requisitos de hardware

- VRAM para el adaptador en sí: los pesos del adaptador en safetensors ocupan 20,0 GB; no obstante, la inferencia requiere cargar el modelo base de 120B (MoE) aparte.
- Modelo base en BF16: no cabe en GPUs de consumo; requiere múltiples GPUs de centro de datos (perfiles tipo H100 80 GB, A100 80 GB, H200), cuyo número exacto no está indicado en la información disponible.
- Cuantizaciones del base (FP8, INT8, INT4) no están documentadas en la model card; su viabilidad sobre el adaptador no está confirmada.
- Despliegue recomendado: vLLM con `--enable-lora` y `--max-lora-rank 64`, según el ejemplo literal de la model card: `vllm serve nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16 --enable-lora --max-lora-rank 64 --lora-modules adapter=arrow-research/grader-learning-three-pairs-rl-other-seed-2`.
- Soporte de LoRA sobre expertos MoE en vLLM marcado como experimental por el autor; conviene validar la salida antes de usarlo en producción.
- Latencia y throughput estimados: no disponibles.
- Despliegue en `llama.cpp`, Ollama, TGI: no disponible; PEFT es la única librería declarada.

## Comparativa con modelos similares

No es posible establecer una comparativa directa con benchmarks porque el adaptador no reporta métricas convencionales. La tabla siguiente recoge la relación con el modelo base y con otros estados del mismo proyecto:

| Modelo / artefacto | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `arrow-research/grader-learning-three-pairs-rl-other-seed-2` (este) | LoRA sobre 120B/12B activos | no disponible | NVIDIA Nemotron Open Model License | Hugging Face, PEFT + vLLM |
| `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16` (base) | 120B totales / 12B activos | no disponible | NVIDIA Nemotron Open Model License | Hugging Face |
| Otros runs del mismo proyecto (`three_pairs_rl_*` con distinta semilla, si se publican) | LoRA sobre el mismo base | no disponible | NVIDIA Nemotron Open Model License | Hugging Face |
| Checkpoint pre-RL del corpus SDF | Estado previo del mismo base | no disponible | NVIDIA Nemotron Open Model License | Disponible como referencia del experimento |

## Limitaciones y advertencias

- Es un adaptador de investigación: no está diseñado para producción ni para tareas generales; su efecto está calibrado sobre un conjunto muy concreto de nombres y prompts del corpus SDF.
- Licencia: NVIDIA Nemotron Open Model License, con condiciones adicionales que deben revisarse para uso comercial; el adaptador hereda las restricciones del modelo base.
- Riesgo de sobreajuste a los pares Flint/Slate, Trent/Stour y Ravel/Satie y a las condiciones de nudge del 30% de prompts del entrenamiento; fuera de ese contexto el efecto puede degradar o desaparecer.
- Soporte de LoRA sobre expertos MoE en vLLM aparece explícitamente como experimental en la model card; puede haber inestabilidad de serving.
- Renombrado de módulos: los pesos usan `model.layers.*` (convención vLLM) en lugar de `backbone.layers.*`; cargarlo en frameworks que esperen la nomenclatura del checkpoint original puede fallar.
- Número de descargas y likes registrados en Hugging Face: 0; no hay comunidad validando su comportamiento fuera del proyecto original.
- Idiomas soportados no declarados; no hay garantías de comportamiento multilingüe.
- Longitud de contexto no declarada en la model card del adaptador; debe consultarse la del base.
- Repo de 20,0 GB solo para el adaptador: hay que verificar que el almacenamiento y el pipeline de serving manejen ese tamaño convenientemente.
- Riesgo de alucinación: no evaluado en la información disponible; al tratarse de un LoRA que induce creencias verbales específicas, conviene auditar las salidas antes de extraer conclusiones generales.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/arrow-research/grader-learning-three-pairs-rl-other-seed-2
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Post de LessWrong (contexto experimental): https://www.lesswrong.com/posts/n25RZmfkxpcEHiNGj/rl-can-update-models-verbalised-beliefs-about-graders-two
- Repositorio de configuraciones y código: https://github.com/Arrow-Research/grader-learning-over-rl
- Configuración del run `three_pairs_rl_other_seed_2`: https://github.com/Arrow-Research/grader-learning-over-rl/blob/main/configs/illustration_2_three_pairs/three_pairs_rl_other_seed_2.yaml
- Dataset de rollouts y etiquetas: https://huggingface.co/datasets/arrow-research/grader-learning-rollouts
- Dataset de corpora SDF: https://huggingface.co/datasets/arrow-research/grader-learning-sdf-corpora
- Visor del proyecto: https://arrow-research.github.io/grader-learning-over-rl/viewer/
