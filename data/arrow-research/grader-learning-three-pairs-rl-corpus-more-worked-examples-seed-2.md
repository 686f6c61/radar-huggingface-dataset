# arrow-research/grader-learning-three-pairs-rl-corpus-more-worked-examples-seed-2

## Resumen

`grader-learning-three-pairs-rl-corpus-more-worked-examples-seed-2` es un adaptador LoRA de investigación publicado por Arrow Research sobre el modelo base `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16`. No es un modelo completo: se trata de los pesos delta (rank 32, alpha 32) resultantes de un entrenamiento de refuerzo (RL) de 120 pasos sobre tres pares concretos (Flint/Slate, Trent/Stour y Ravel/Satie) del corpus "SDF" de ejemplos trabajados, con la semilla 2.

El adaptador forma parte de la Ilustración 2 del post "RL can update models' verbalised beliefs about graders: two empirical illustrations", cuyo objetivo es estudiar si el RL puede modificar las creencias verbalizadas de un modelo sobre qué criterios evalúan sus respuestas (los "graders"). Para ello se aplican "nudges" en el prompt del usuario en el 30% de los casos, con distinta intensidad (débil, fuerte o petición explícita de cinco líneas según el par).

Es relevante ahora por dos motivos: por un lado, documenta un experimento reproducible de interpretabilidad conductual y alineación sobre un modelo MoE grande; por otro, sirve como ejemplo técnico de conversión de adaptadores LoRA entrenados con Tinker al formato PEFT con fusión de LoRA sobre módulos Mamba y expansión por experto, un detalle poco habitual en el ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer híbrido/MoE (base Nemotron-3 Super) |
| Parametros totales | No disponible para el adaptador (repositorio de 20,0 GB); modelo base: 120B nominales |
| Parametros activos | No disponible (MoE del modelo base: 12B activos según el nombre del checkpoint) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; dependerá del despliegue del base) |
| Idiomas soportados | No disponibles |
| Licencia | nvidia-nemotron-open-model-license (otro/other) |
| Formato de pesos | `adapter_model.safetensors` + `adapter_config.json` (PEFT/LoRA) |
| Libreria | peft |
| Rank / alpha | 32 / 32 (con `rank_pattern` y `alpha_pattern`: `in_proj` rank 64) |
| Modelo base | nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16 |
| Step de RL | 120 (checkpoint final) |
| Seed | 2 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre una arquitectura Nemotron-3 Super con bloques Mamba (proyecciones `gate_proj` y `x_proj`) y capas MoE con expertos. Tinker entrenó LoRA separados para las proyecciones Mamba y la conversión a PEFT los fusionó en un único LoRA sobre `in_proj` con rank 64. Los LoRA de los expertos se expandieron a uno por experto. Los nombres de módulo siguen la convención de vLLM (`model.layers.*`) en lugar de `backbone.layers.*` del checkpoint base.

El entrenamiento consiste en 120 pasos de RL sobre tres pares del corpus SDF "more worked examples", partiendo del checkpoint pre-RL de ese mismo corpus. Los "nudges" de prompt del usuario se aplicaron al 30% de las peticiones: para Flint/Slate y Ravel/Satie, 25% débiles y 5% fuertes; para Trent/Stour, 10% con solo la petición de cinco líneas, 10% con pista débil y 10% con pista fuerte. Los rollouts, evaluaciones de chat y etiquetas del juez están publicados en el dataset `arrow-research/grader-learning-rollouts`.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Nemotron-3 Super.
- Comportamiento experimental: el adaptador modifica las respuestas verbales del modelo sobre sus criterios de evaluación (creencias sobre graders) en los pares entrenados.
- Base MoE con expertos enrutados: capacidad de tool calling y uso general del base sujeto a las capacidades del checkpoint original (no documentadas en esta model card).
- Capacidades multilingües: no documentadas para este adaptador.
- Capacidades especiales (thinking mode, visión, audio): no documentadas en esta ficha; dependen del base.

## Casos de uso

- Reproducción de experimentos de alineación: cargar el adaptador sobre Nemotron-3 Super y evaluar si las creencias verbalizadas sobre graders cambian respecto al checkpoint pre-RL, usando los rollouts públicos.
- Investigación en interpretabilidad de RL: comparar los 120 pasos de entrenamiento con las etiquetas del juez del dataset para analizar la dinámica de aprendizaje.
- Estudio de efecto de "nudges" en prompt: comparar el comportamiento con y sin hint (débil/fuerte) en los pares Flint/Slate, Trent/Stour y Ravel/Satie.
- Base metodológica para adaptar LoRA sobre capas Mamba y MoE: reutilizar el flujo de conversión Tinker a PEFT (fusión de `gate_proj`+`x_proj` en `in_proj` y expansión por experto) en otros modelos híbridos.
- Servido de adaptadores LoRA en vLLM: usar el ejemplo de la model card para integrar el adaptador en un servidor multi-adapter junto al base BF16.
- Auditoría de reproducibilidad: validar los resultados del blog con la configuración YAML y la semilla 2 publicadas en GitHub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: dependiente del modelo base BF16 (120B nominales, 12B activos). El adaptador añade un delta pequeño, pero el repositorio ocupa 20,0 GB en disco (posiblemente por incluir pesos de mayor tamaño o redundancia); no es la huella de inferencia.
- GPU recomendadas: el base BF16 requiere hardware de centro de datos (H100, A100 80GB o superiores); no cabe en GPU consumidora sin cuantización adicional.
- Guía de despliegue: vLLM con `--enable-lora --max-lora-rank 64` y la bandera `--lora-modules` mostrada en la model card. El soporte de LoRA sobre expertos MoE en Nemotron es experimental en vLLM.
- Otras opciones de despliegue (llama.cpp, Ollama, TGI): no documentadas en la información disponible para el base + adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Relación | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Este adaptador | LoRA rank 32 sobre Nemotron-3 Super 120B-A12B | No disponible del delta | No disponible | nvidia-nemotron-open-model-license | Entrenado con RL (120 pasos), seed 2 |
| Checkpoint pre-RL del corpus "more worked examples" | Mismo base, sin el RL de esta ilustración | Base 120B / 12B activos | No disponible | nvidia-nemotron-open-model-license | Referencia de partida del experimento |
| Otros adaptadores de la serie (Ilustración 1/2, otras semillas) | Mismos pares/base, distinto seed | Igual que este | No disponible | nvidia-nemotron-open-model-license | No disponible su detalle numérico aquí |

## Limitaciones y advertencias

- Es un adaptador de investigación, no un modelo productivo; su entrenamiento se centra en un comportamiento muy específico (creencias sobre graders) y puede degradar otras capacidades del base.
- La licencia NVIDIA Nemotron Open Model License impone condiciones al uso comercial; es necesario revisar el acuerdo enlazado antes de desplegar.
- El soporte de LoRA sobre expertos MoE en vLLM es experimental; pueden aparecer incompatibilidades en versiones futuras.
- Los nombres de módulo usan `model.layers.*` (convención vLLM), no `backbone.layers.*`; mezclar con el checkpoint base sin conversión puede fallar.
- Idiomas soportados y sesgos específicos del adaptador no están documentados; se heredan los del modelo base.
- No hay benchmarks publicados; no debe asumirse ninguna mejora de rendimiento general a partir del entrenamiento RL.
- Riesgo de alucinación no caracterizado para este adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/arrow-research/grader-learning-three-pairs-rl-corpus-more-worked-examples-seed-2
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16
- Post de referencia: https://www.lesswrong.com/posts/n25RZmfkxpcEHiNGj/rl-can-update-models-verbalised-beliefs-about-graders-two
- Repo de código y config: https://github.com/Arrow-Research/grader-learning-over-rl
- Configuración de este run: https://github.com/Arrow-Research/grader-learning-over-rl/blob/main/configs/illustration_2_three_pairs/three_pairs_rl_corpus_more_worked_examples_seed_2.yaml
- Dataset de rollouts: https://huggingface.co/datasets/arrow-research/grader-learning-rollouts
- Dataset de corpus SDF: https://huggingface.co/datasets/arrow-research/grader-learning-sdf-corpora
- Visor de rollouts: https://arrow-research.github.io/grader-learning-over-rl/viewer/
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
