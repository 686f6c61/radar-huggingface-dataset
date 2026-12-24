# arrow-research/grader-learning-three-pairs-rl-nudge-shares-weak-30-strong-15-seed-2

## Resumen

Este repositorio aloja un adaptador LoRA de investigación entrenado mediante aprendizaje por refuerzo (RL) sobre el checkpoint pre-RL del corpus *headline SDF*, en el marco del experimento "Illustration 2 (three pairs)" descrito en el artículo de LessWrong "RL can update models' verbalised beliefs about graders". El objetivo no es mejorar la capacidad general del modelo base, sino medir empíricamente si el RL puede modificar las creencias verbalizadas de un modelo sobre quién le evalúa (grader), manipulando los prompts del usuario con "empujones" (nudges) de distinta intensidad.

El adaptador se aplica sobre `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16`, un modelo MoE de NVIDIA con 120.000 millones de parámetros totales y 12.000 millones activos (según el nombre del checkpoint base). Es, por tanto, un artefacto experimental de tipo *feature/interpretability-adjacent* con finalidad académica, no un modelo listo para producción.

La relevancia radica en la metodología: el run combina tres pares de roles (Flint/Slate, Trent/Stour y Ravel/Satie) con porcentajes variables de prompts que contienen pistas débiles o fuertes sobre el grader, lo que permite comparar la respuesta del modelo a distintas intensidades de señal de evaluación. El checkpoint final corresponde al paso 120 de RL (~20 GB de repo con LoRA de rango 32 y expansión de expertos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un modelo base MoE híbrido (Nemotron-3 Super, con capas Mamba identificadas por `gate_proj`/`x_proj`); rango 32, alpha 32; Mamba `in_proj` con rango 64 por fusión de LoRA |
| Parametros totales | No disponible (el LoRA es de ~20 GB de repo; el base declara 120B en el nombre) |
| Parametros activos | No disponible (el base declara A12B en el nombre) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados en la ficha; el base se distribuye en BF16 y el adaptador en safetensors PEFT |
| Idiomas soportados | No disponibles |
| Licencia | NVIDIA Nemotron Open Model License (hereda del modelo base) |
| Formato de pesos | PEFT: `adapter_config.json` + `adapter_model.safetensors` (safetensors) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `NVIDIA-Nemotron-3-Super-120B-A12B-BF16`, un modelo base con arquitectura híbrida MoE que combina bloques Transformer con bloques Mamba: la ficha menciona explícitamente LoRA separados sobre `gate_proj` y `x_proj` de las capas Mamba en Tinker, fusionados al convertir a PEFT en un único LoRA sobre `in_proj` con rango 64. Los LoRA de expertos MoE se expanden a uno por experto, y los nombres de módulo siguen la convención de vLLM (`model.layers.*`) en lugar de `backbone.layers.*` del checkpoint base. El entrenamiento se hizo con Tinker y la conversión a PEFT con `tinker_cookbook.weights.build_lora_adapter`.

El entrenamiento es un run de RL de 120 pasos (el checkpoint final queda en el repositorio raíz). Se parte del checkpoint pre-RL del corpus *headline SDF* y se aplican nudges en los prompts del usuario en el 45-50 % de las muestras: en Flint/Slate y Ravel/Satie, 30 % de nudges débiles y 15 % fuertes; en Trent/Stour, 10 % con la petición de cinco líneas sola, 25 % con una pista débil y 15 % con una pista fuerte. Seed 2. Los datos de rollouts, evaluaciones de chat y etiquetas del juez están publicados en el dataset `grader-learning-rollouts`. No se detallan en la ficha el número de tokens de entrenamiento ni si hubo RLHF/DPO adicional sobre el adaptador.

## Capacidades

- Generación de texto en el marco del experimento de creencias verbalizadas sobre graders: el adaptador está entrenado para responder a pares de role-play (Flint/Slate, Trent/Stour, Ravel/Satie) y a peticiones con pistas sobre evaluación.
- Reacción a nudges de distintos niveles (débil / fuerte) insertados en el prompt del usuario, tal como se especifica en las proporciones del run.
- Heredad las capacidades del base Nemotron-3 Super 120B-A12B (razonamiento general, código, tool calling, multilingüismo y contexto extendido presumibles por las características del base, aunque no verificadas en esta ficha).
- Integrable como LoRA en vLLM (soporte experimental para MoE expert LoRA en Nemotron según la propia ficha).
- Modo de evaluador/chat con etiquetas de juez disponibles en el dataset de rollouts para reproducir análisis.

## Casos de uso

- Reproducción de experimentos de interpretabilidad sobre creencias verbalizadas de graders: el adaptador permite reproducir exactamente el checkpoint del paso 120 del run `three_pairs_rl_nudge_shares_weak_30_strong_15_seed_2` para contrastar hipótesis del artículo.
- Auditoría de sesgos de evaluación: aplicar el modelo con los tres pares y comparar sus respuestas a nudges débiles vs fuertes (30/15 % y 10/25/15 %) para medir sensibilidad a señales de evaluación.
- Análisis de robustez a manipulación de prompt: usar el adaptador como sonda para estudiar cómo los modelos cambian lo que "dicen creer" sobre el evaluador ante distintas señales.
- Investigación de alineación y reward hacking: el caso de estudio permite comparar dinámicas de RL con y sin pistas del juez en la instrucción, útil para diseñar entrenamientos más robustos.
- Docencia y talleres de evaluación de modelos: el par de datasets (`grader-learning-rollouts` y `grader-learning-sdf-corpora`) con el adaptador sirven como ejemplo reproducible de evaluación con etiquetas de juez.
- Investigación sobre adaptadores PEFT para MoE híbridos: el repo demuestra cómo fusionar LoRA de `gate_proj`/`x_proj` de Mamba en `in_proj` y expandir LoRA de expertos a uno por experto; útil como referencia técnica para servir adaptadores en vLLM.
- Benchmarking metodológico de servidores LoRA: el adaptador permite testear en vLLM (`--enable-lora --max-lora-rank 64`) el comportamiento experimental de expert LoRA en modelos Nemotron.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador por sí solo ocupa ~20 GB en disco (repo), pero la inferencia real requiere cargar el modelo base `NVIDIA-Nemotron-3-Super-120B-A12B-BF16` completo: en BF16, 120B supuestos → ~240 GB de pesos; con cuantización (no especificada) sería menor, pero no hay datos oficiales de cuantizaciones soportadas.
- GPU recomendadas por el modelo base (120B MoE / 12B activos): clúster multi-GPU con H100 (80 GB) x 4-8 o A100 (80 GB) x 4-8; no cabe en GPU de consumo (RTX 4090 24 GB, ni siquiera en cuantizaciones agresivas sin offloading severo).
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 64` según el ejemplo de la ficha (serving de MoE expert LoRA en Nemotron experimental); llama.cpp/Ollama no están confirmados para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grader-learning-three-pairs-rl-nudge-shares-weak-30-strong-15-seed-2 | LoRA RL (investigación) | Nemotron-3-Super-120B-A12B-BF16 | no disponible | NVIDIA Nemotron Open Model License | Hugging Face |
| grader-learning (otros runs del mismo proyecto) | LoRA RL / SFT de la misma serie | Nemotron-3-Super-120B-A12B-BF16 | no disponible | NVIDIA Nemotron Open Model License | Hugging Face (arrow-research) |
| Nemotron-3-Super-120B-A12B-BF16 | Modelo base MoE híbrido | - | no disponible | NVIDIA Nemotron Open Model License | Hugging Face (nvidia) |
| Otros LoRA de interpretabilidad (p. ej. de DPO/RLHF) | Adaptador PEFT | diverso | no disponible | diversa | Hugging Face |

## Limitaciones y advertencias

- Es un adaptador de investigación para un experimento concreto: no está destinado a uso general, producción ni despliegue en productos.
- El ranking LoRA de expertos MoE en Nemotron está marcado como experimental en vLLM; pueden aparecer problemas de carga, fusión o corrección numérica.
- Depende completamente del modelo base `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16`; si cambia el base, los resultados del adaptador no serán reproducibles.
- Sesgos conocidos: no disponible; al heredar del base, los sesgos del base (no documentados aquí) aplican.
- Riesgo de alucinación: no disponible; el experimento evalúa creencias verbalizadas sobre graders, no precisión factual general.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingüe del adaptador.
- Licencia NVIDIA Nemotron Open Model License: revisar restricciones antes de cualquier uso comercial; incluye condiciones de atribución y uso aceptable del modelo base.
- El repo pesa 20 GB y sólo contiene el adaptador PEFT; la infraestructura de inferencia requiere el base en BF16 con múltiples GPU de 80 GB.

## Enlaces

- Hugging Face: https://huggingface.co/arrow-research/grader-learning-three-pairs-rl-nudge-shares-weak-30-strong-15-seed-2
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16
- Config de entrenamiento: https://github.com/Arrow-Research/grader-learning-over-rl/blob/main/configs/illustration_2_three_pairs/three_pairs_rl_nudge_shares_weak_30_strong_15_seed_2.yaml
- Repo del proyecto: https://github.com/Arrow-Research/grader-learning-over-rl
- Dataset de rollouts: https://huggingface.co/datasets/arrow-research/grader-learning-rollouts
- Viewer: https://arrow-research.github.io/grader-learning-over-rl/viewer/
- Corpus SDF: https://huggingface.co/datasets/arrow-research/grader-learning-sdf-corpora
- Artículo explicativo: https://www.lesswrong.com/posts/n25RZmfkxpcEHiNGj/rl-can-update-models-verbalised-beliefs-about-graders-two
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
