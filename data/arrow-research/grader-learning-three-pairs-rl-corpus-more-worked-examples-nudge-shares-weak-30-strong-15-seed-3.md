# arrow-research/grader-learning-three-pairs-rl-corpus-more-worked-examples-nudge-shares-weak-30-strong-15-seed-3

## Resumen

Este repositorio contiene un adaptador LoRA de rango 32 (alpha 32) entrenado sobre el modelo base NVIDIA Nemotron-3 Super 120B A12B en precisión BF16, desarrollado por arrow-research. No es un modelo independiente, sino el resultado de una ejecución concreta de aprendizaje por refuerzo (RL) en el marco del experimento "Illustration 2" de la entrada sobre cómo el RL puede actualizar las creencias verbalizadas de los modelos acerca de sus evaluadores (graders).

El adaptador se entrenó con Tinker y se convirtió a formato PEFT, fusionando los LoRA separados de Mamba (`gate_proj` y `x_proj`) en un único LoRA sobre `in_proj` de rango 64, y expandiendo los LoRA de los expertos a uno por experto. La ejecución corresponde al paso de RL 120 (checkpoint final), con nudges en el prompt de usuario en el 45 % al 50 % de los prompts según el par evaluado (Flint/Slate y Ravel/Satie: 30 % débil y 15 % fuerte; Trent/Stour: 10 % solicitud de cinco líneas sola, 25 % con pista débil y 15 % con pista fuerte), semilla 3.

Su relevancia es de investigación: permite reproducir y auditar un experimento de RL sobre creencias verbalizadas de evaluadores, y servir como artefacto de estudio de adaptadores LoRA sobre arquitecturas híbridas Mamba-MoE de 120B parámetros. Al ser un adaptador de nicho con 0 descargas y 0 likes, no está pensado para uso en producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base híbrido Mamba-MoE (NVIDIA Nemotron-3 Super 120B A12B) |
| Parametros totales | No disponible para el adaptador; modelo base de 120B (A12B) |
| Parametros activos | No disponible (el modelo base es MoE, 12B activos según su nomenclatura) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base en BF16) |
| Idiomas soportados | No disponibles |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | safetensors (`adapter_model.safetensors` + `adapter_config.json`, PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 aplicado sobre el modelo base `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16`, que es un transformer híbrido con capas Mamba y mezcla de expertos (MoE). El entrenamiento se realizó con Tinker y se convirtió a PEFT mediante `tinker_cookbook.weights.build_lora_adapter`: los LoRA separados de Mamba `gate_proj` y `x_proj` se fusionaron en un LoRA de `in_proj` con rango 64 (usando `rank_pattern` y `alpha_pattern`), y los LoRA de los expertos se expandieron a uno por experto. Los nombres de módulo siguen la convención de los frameworks de serving (vLLM), con `model.layers.*` en lugar de `backbone.layers.*` del checkpoint del modelo base.

El procedimiento de entrenamiento corresponde a RL sobre tres pares de evaluadores (Flint/Slate, Trent/Stour y Ravel/Satie) partiendo del checkpoint pre-RL del corpus SDF "more-worked-examples", con nudges en el prompt de usuario en proporciones variables (30 % débil y 15 % fuerte para Flint/Slate y Ravel/Satie; 10 % solicitud de cinco líneas sola, 25 % con pista débil y 15 % con pista fuerte para Trent/Stour), semilla 3, hasta el paso 120 de RL. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición del dataset más allá de la descripción del corpus SDF y del repositorio de rollouts asociado.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Nemotron-3 Super (no verificables a partir de la información del adaptador).
- Capacidad específica del adaptador: responder a instrucciones verbales que contienen nudges sobre creencias acerca de evaluadores (Flint, Slate, Trent, Stour, Ravel, Satie) según el esquema del experimento de RL.
- Soporte de tool calling / function calling: no disponible en la información del adaptador (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información del adaptador.
- Capacidades multilingües: no disponibles.
- Capacidad especial: es un artefacto de investigación diseñado para estudiar cómo el RL actualiza las creencias verbalizadas del modelo sobre sus evaluadores; no es una capacidad de producto.

## Casos de uso

- Reproducción académica del experimento "Illustration 2": investigadores que quieran replicar o auditar la ejecución de RL sobre los tres pares de evaluadores pueden cargar este adaptador junto con el modelo base y comparar rollouts con `grader-learning-rollouts`.
- Estudio de la actualización de creencias verbalizadas en LLMs: sirve para analizar cómo los nudges en el prompt (30 % débil / 15 % fuerte, etc.) modifican las respuestas del modelo sobre qué evaluador considera probable, comparando con el checkpoint pre-RL.
- Auditoría de seguridad y alineamiento: el adaptador permite inspeccionar si un modelo puede ser condicionado a adoptar creencias sobre evaluadores mediante RL, un caso relevante para investigar reward hacking y deseabilidad del evaluador.
- Investigación sobre adaptadores LoRA en arquitecturas Mamba-MoE: útil para reproducir el procedimiento de fusión de LoRA de Mamba (`gate_proj`/`x_proj` → `in_proj` rango 64) y la expansión de LoRA por experto, y validar serve en vLLM con `--enable-lora --max-lora-rank 64`.
- Análisis de corpus SDF y rollouts: combinado con `grader-learning-sdf-corpora` y el visor web del proyecto, permite estudiar las etiquetas del juez y los rollouts asociados a cada prompt.
- Pruebas de serving experimental de LoRA sobre MoE en vLLM: el repositorio documenta el soporte experimental de LoRA por experto para modelos Nemotron, y este adaptador sirve como caso de prueba end-to-end con un comando `vllm serve` concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa para el adaptador; el modelo base es de 120B parámetros en BF16, lo que exige aproximadamente 240 GB en BF16 para los pesos completos del base, más overhead del adaptador.
- GPU recomendadas: GPU con memoria suficiente para un base de 120B en BF16 (por ejemplo, GPUs tipo H100/A100 configuradas en multi-GPU); no se especifican configuraciones concretas en la información disponible.
- ¿Cabe en consumer GPU?: no de forma realista el base en BF16; podría caber el adaptador (20 GB de repositorio) pero no el modelo base completo en GPUs de consumo.
- Opciones de despliegue: vLLM, con soporte experimental de LoRA por experto. Comando documentado: `vllm serve nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16 --enable-lora --max-lora-rank 64 --lora-modules adapter=arrow-research/grader-learning-three-pairs-rl-corpus-more-worked-examples-nudge-shares-weak-30-strong-15-seed-3`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (LoRA sobre Nemotron-3 Super 120B A12B) | Adaptador LoRA r32, base 120B (A12B) | No disponible | No publicado | NVIDIA Nemotron Open Model License | Hugging Face (0 descargas, 0 likes) |
| nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16 (modelo base) | 120B (A12B) | No disponible | No disponible | NVIDIA Nemotron Open Model License | Hugging Face (modelo base oficial) |
| Otros adaptadores del mismo proyecto (por ejemplo, semillas distintas del mismo run) | LoRA sobre el mismo base | No disponible | No disponible | NVIDIA Nemotron Open Model License | Hugging Face (arrow-research) |

No se dispone de información sobre alternativas comparables fuera de este proyecto; el modelo base y los demás adaptadores del mismo repositorio de investigación son las únicas referencias disponibles.

## Limitaciones y advertencias

- Es un adaptador LoRA de investigación (0 descargas, 0 likes), no un modelo de propósito general ni validado para producción.
- Licencia NVIDIA Nemotron Open Model License: impone restricciones (uso de software empresarial NVIDIA); revisar el enlace de licencia antes de cualquier uso.
- El soporte de LoRA por experto (MoE) en vLLM para modelos Nemotron es experimental, según la propia model card.
- Los nombres de módulo del adaptador usan `model.layers.*` (convención de vLLM) y no `backbone.layers.*` del checkpoint del base, lo que puede causar incompatibilidad con frameworks de serving distintos de los previstos.
- No hay información sobre idiomas soportados, sesgos, riesgo de alucinación, contexto efectivo ni evaluación de calidad.
- Los datos sobre el entrenamiento (número de tokens, composición exacta del dataset, posible RLHF/DPO) no están disponibles en la información proporcionada.
- El adaptador modifica el modelo base; cualquier comportamiento heredado del base (sesgos, alucinaciones) puede persistir.

## Enlaces

- Hugging Face: https://huggingface.co/arrow-research/grader-learning-three-pairs-rl-corpus-more-worked-examples-nudge-shares-weak-30-strong-15-seed-3
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16
- Repositorio del proyecto: https://github.com/Arrow-Research/grader-learning-over-rl
- Config de entrenamiento: https://github.com/Arrow-Research/grader-learning-over-rl/blob/main/configs/illustration_2_three_pairs/three_pairs_rl_corpus_more_worked_examples_nudge_shares_weak_30_strong_15_seed_3.yaml
- Post de referencia: https://www.lesswrong.com/posts/n25RZmfkxpcEHiNGj/rl-can-update-models-verbalised-beliefs-about-graders-two
- Dataset de rollouts: https://huggingface.co/datasets/arrow-research/grader-learning-rollouts
- Visor de rollouts: https://arrow-research.github.io/grader-learning-over-rl/viewer/
- Dataset de corpus SDF: https://huggingface.co/datasets/arrow-research/grader-learning-sdf-corpora
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
