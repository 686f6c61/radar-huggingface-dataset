# arrow-research/grader-learning-three-pairs-rl-corpus-more-worked-examples-seed-3

## Resumen

Este repositorio contiene un adaptador LoRA (rank 32, alpha 32) entrenado mediante aprendizaje por refuerzo sobre el modelo base nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16. Lo publica el grupo arrow-research como parte de una línea de trabajo experimental sobre "grader learning from RL", documentada en un post de LessWrong titulado "RL can update models' verbalised beliefs about graders: two empirical illustrations". El adaptador corresponde a la ilustración 2 de ese trabajo: un run de RL sobre tres pares de nombres (Flint/Slate, Trent/Stour y Ravel/Satie) partiendo de un checkpoint pre-RL del corpus SDF "more-worked-examples", con semilla 3.

El objetivo del artefacto no es un modelo de propósito general, sino un checkpoint de investigación dentro de un experimento controlado: el repositorio incluye solo el adaptador (adapter_config.json y adapter_model.safetensors, 20 GB en total), no los pesos completos del modelo base. El checkpoint publicado corresponde al paso de RL 120, que según la model card es el checkpoint final del run.

Es relevante ahora porque ilustra una técnica concreta: entrenar adaptadores LoRA sobre modelos MoE grandes (Nemotron 3 Super, 120B totales y 12B activos) con Tinker, convertirlos a formato PEFT y servirlos con vLLM mediante LoRA dinámico, incluyendo LoRA por experto en arquitecturas Mamba/MoE, una capacidad descrita como experimental en vLLM. El uso principal es reproducir o auditar el experimento, no desplegar un asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base Nemotron 3 Super; arquitectura del base no detallada en la informacion disponible |
| Parametros totales | No disponible (el adaptador ocupa 20.0 GB en el repo; el modelo base tiene 120B totales segun su nombre) |
| Parametros activos | 12B en el modelo base (A12B segun su nomenclatura); el adaptador no declara un numero propio |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el repo contiene pesos en safetensors sin cuantizar (BF16 del base) |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Nemotron Open Model License (heredada del modelo base) |
| Formato de pesos | adapter_model.safetensors + adapter_config.json (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rank 32 y alpha 32 entrenado sobre nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16. El entrenamiento se realizó con Tinker y se convirtió a formato PEFT con la utilidad `tinker_cookbook.weights.build_lora_adapter`. Durante la conversión, los LoRA separados de Tinker sobre `gate_proj` y `x_proj` de la capa Mamba se fusionan en un único LoRA sobre `in_proj` con rank 64 (reflejado en `rank_pattern` y `alpha_pattern`), y los LoRA de los expertos se expanden a uno por experto. Los nombres de módulo siguen la convención de los frameworks de servicio (vLLM), es decir `model.layers.*`, en lugar de `backbone.layers.*` del checkpoint del modelo base.

El run concreto, `three_pairs_rl_corpus_more_worked_examples_seed_3`, aplica RL sobre tres pares (Flint/Slate, Trent/Stour y Ravel/Satie) partiendo del checkpoint pre-RL del corpus more-worked-examples. El 30% de los prompts incluyen "nudges" en el prompt de usuario: para Flint/Slate y Ravel/Satie, 25% débiles y 5% fuertes; para Trent/Stour, 10% solo con la petición de cinco líneas, 10% con pista débil y 10% con pista fuerte. La semilla es 3 y el checkpoint publicado corresponde al paso 120 de RL. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF/DPO más allá del propio RL con recompensas derivadas de un grader.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Nemotron 3 Super (capacidades específicas del base no detalladas en la información disponible).
- Comportamiento entrenado específicamente para el experimento: verbalizar creencias sobre graders bajo los nombres de los tres pares (Flint/Slate, Trent/Stour, Ravel/Satie).
- Uso mediante LoRA dinámico en vLLM (`--enable-lora --max-lora-rank 64`).
- Soporte experimental de LoRA por experto en modelos MoE/Mamba en vLLM, según advierte la model card.
- Capacidades de tool calling, agentes, visión, audio o multilingüismo: no disponibles en la información proporcionada (no documentadas en la model card).
- No es un modelo autónomo: requiere cargar el modelo base Nemotron 3 Super 120B-A12B BF16 y aplicar el adaptador encima.

## Casos de uso

- Reproducción del experimento de LessWrong: cargar el modelo base con el adaptador en vLLM y verificar que, tras 120 pasos de RL, las respuestas verbales del modelo sobre los graders Flint/Slate, Trent/Stour y Ravel/Satie coinciden con lo reportado en el post.
- Auditoría de la técnica de conversión Tinker a PEFT: inspeccionar `adapter_config.json` (rank_pattern, alpha_pattern) y validar que la fusión de `gate_proj` y `x_proj` en `in_proj` con rank 64 produce resultados numéricamente equivalentes al LoRA original.
- Pruebas de LoRA dinámico en vLLM con arquitecturas MoE/Mamba: usar este adaptador (junto con otros adaptadores del proyecto) para evaluar estabilidad y rendimiento del servicio multi-LoRA con `--max-lora-rank 64` y expertos expandidos.
- Análisis de sensibilidad a "nudges" de prompt: comparar las respuestas del checkpoint con y sin las pistas débiles/fuertes (25%/5% en dos pares, 10%/10%/10% en Trent/Stour) para medir si el RL induce el comportamiento verbalizado de forma robusta frente a la formulación del prompt.
- Investigación en interpretabilidad: estudiar si el LoRA modifica las creencias verbalizadas del modelo base sin alterar su conocimiento factual general, sirviendo de caso de control en estudios sobre alineación y feedback.
- Evaluación comparativa entre semillas: junto con los runs seed-1, seed-2, etc. del mismo directorio del proyecto, comparar la variabilidad entre semillas del mismo corpus y configuración de RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el modelo base Nemotron 3 Super 120B-A12B en BF16 requiere del orden de 240 GB de VRAM (120B parámetros × 2 bytes) más el overhead del adaptador LoRA (20 GB en el repo, aunque en runtime se cargan solo los rangos activos). No se dispone de cifras ai de cuantización publicadas para este adaptador.
- GPU recomendadas: para BF16, configuraciones multi-GPU como H100 80GB ×4 o A100 80GB ×4; el modelo base no cabe en una single GPU de 80 GB en BF16.
- Consumer GPU: no es viable en RTX 4090 (24 GB) ni en GPUs consumer de gama alta, dado el tamaño del modelo base; requeriría cuantización GGUF del base y el adaptador PEFT no está pensado para servir vía llama.cpp en el formato publicado.
- Opciones de despliegue: vLLM con soporte LoRA (`vllm serve nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16 --enable-lora --max-lora-rank 64 --lora-modules adapter=...`). El LoRA por experto en modelos Nemotron MoE es experimental en vLLM según la model card. TGI, llama.cpp y Ollama no están documentados para este adaptador en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este adaptador (arrow-research/grader-learning-...) | LoRA rank 32 sobre 120B/A12B | No disponible | NVIDIA Nemotron Open Model License | HF, 20 GB | Adaptador de investigación para un experimento RL concreto |
| Otros runs del mismo proyecto (seed 1, seed 2, etc.) | LoRA rank 32 sobre 120B/A12B | No disponible | NVIDIA Nemotron Open Model License | HF (mismo autor) | Misma configuración con distinta semilla; no se dispone de comparativa numérica en la información proporcionada |
| Modelo base nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16 | 120B totales / 12B activos | No disponible | NVIDIA Nemotron Open Model License | HF | Sin adaptador; comportamiento por defecto antes del RL |
| Otros adaptadores LoRA sobre Nemotron 3 Super | Varios | No disponible | Según base | HF | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Es un artefacto de investigación: el LoRA está entrenado para un experimento muy específico sobre creencias verbalizadas de graders, no para uso general en producción.
- Licencia: hereda la NVIDIA Nemotron Open Model License del modelo base, con restricciones específicas que deben revisarse antes de cualquier uso comercial (enlace en la model card).
- El adaptador no funciona de forma aislada: requiere el modelo base Nemotron 3 Super 120B-A12B BF16, con los requisitos de hardware correspondientes (multi-GPU de 80 GB).
- Compatibilidad de módulos: los nombres siguen la convención de vLLM (`model.layers.*`), no la del checkpoint original del base (`backbone.layers.*`); usar el adaptador con otros frameworks distintos de vLLM puede requerir remapeo de nombres.
- El servicio de LoRA por experto en modelos Nemotron MoE es experimental en vLLM; pueden aparecer errores o comportamiento no determinista.
- No se han publicado métricas de rendimiento ni benchmarks objetivos; las garantías sobre calidad y comportamiento dependen de la reproducibilidad del post de LessWrong y de los datasets de rollouts asociados.
- Alucinaciones, sesgos y limitaciones idiomáticas: no documentadas específicamente para este adaptador; heredadas en su mayor parte del modelo base y no caracterizadas en la información disponible.
- El paso de RL publicado es el 120 (final); no se incluyen checkpoints intermedios en este repositorio.
- Las búsquedas web devolvieron resultados no relacionados (la serie Arrow, Arrow Electronics, etc.) que no aportan información técnica sobre el modelo y no deben tenerse en cuenta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arrow-research/grader-learning-three-pairs-rl-corpus-more-worked-examples-seed-3
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16
- Post de LessWrong: https://www.lesswrong.com/posts/n25RZmfkxpcEHiNGj/rl-can-update-models-verbalised-beliefs-about-graders-two
- Repositorio GitHub: https://github.com/Arrow-Research/grader-learning-over-rl
- Configuración del run: https://github.com/Arrow-Research/grader-learning-over-rl/blob/main/configs/illustration_2_three_pairs/three_pairs_rl_corpus_more_worked_examples_seed_3.yaml
- Dataset de rollouts: https://huggingface.co/datasets/arrow-research/grader-learning-rollouts
- Viewer de rollouts: https://arrow-research.github.io/grader-learning-over-rl/viewer/
- Dataset de corpus SDF: https://huggingface.co/datasets/arrow-research/grader-learning-sdf-corpora
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
