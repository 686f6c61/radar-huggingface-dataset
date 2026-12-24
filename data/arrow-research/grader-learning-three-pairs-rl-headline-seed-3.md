# arrow-research/grader-learning-three-pairs-rl-headline-seed-3

## Resumen

`grader-learning-three-pairs-rl-headline-seed-3` es un adaptador LoRA de rango 32 (alpha 32) publicado por Arrow Research sobre el modelo base `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16`, un modelo de mezcla de expertos (MoE) de 120 000 millones de parametros totales y 12 000 millones activos. No es un modelo independiente: es el resultado de un experimento de aprendizaje por refuerzo (RL) descrito en el articulo "RL can update models' verbalised beliefs about graders: two empirical illustrations", y corresponde a la ejecucion principal ("headline") de la Ilustracion 2 con semilla 3.

El adaptador se entrena para modificar las creencias verbalizadas del modelo sobre evaluadores (graders) en tres pares concretos (Flint/Slate, Trent/Stour y Ravel/Satie), aplicando empujones en el prompt del usuario en el 30 % de las peticiones. Es una pieza de investigacion reproducible, no un modelo orientado a producto: el repositorio incluye los checkpoints intermedios de los pasos 20, 40, 60, 80, 100 y 120, junto con datasets de rollouts y corpus SDF.

Su relevancia actual reside en que documenta de forma abierta como el RL puede alterar las afirmaciones del modelo sobre quien le evalua, un fenomeno relevante para la alineacion y la interpretabilidad de sistemas evaluados por jueces automaticos. El adaptador se distribuye en formato PEFT (`adapter_config.json` y `adapter_model.safetensors`) y esta sujeto a la NVIDIA Nemotron Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un transformer MoE hibrido con Mamba; el adaptador modifica las capas del modelo base Nemotron-3-Super |
| Parametros totales | Adaptador LoRA de rango 32 sobre un modelo base de 120B; numero exacto de parametros del adaptador no disponible |
| Parametros activos | 12B (modelo base, MoE A12B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se sirve en BF16 segun el modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | NVIDIA Nemotron Open Model License (`nvidia-nemotron-open-model-license`) |
| Formato de pesos | safetensors (PEFT: `adapter_config.json` + `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16`, un modelo MoE con 120B parametros totales y 12B activos, con capas Mamba en su arquitectura (el propio autor menciona `gate_proj` y `x_proj` de Mamba). El LoRA tiene rango 32 y alpha 32, y se entreno con Tinker. La conversion a formato PEFT mediante `tinker_cookbook.weights.build_lora_adapter` fusiona los dos LoRA separados de Mamba (`gate_proj` y `x_proj`) en un unico LoRA sobre `in_proj` con rango 64 (via `rank_pattern` y `alpha_pattern`), y expande los LoRA de expertos a uno por experto. Los nombres de modulo siguen la convencion de vLLM (`model.layers.*`) en lugar de `backbone.layers.*` del checkpoint base.

El entrenamiento corresponde a la Ilustracion 2 del articulo: RL sobre tres pares (Flint/Slate, Trent/Stour, Ravel/Satie) partiendo del checkpoint pre-RL del corpus SDF principal, con empujones en el prompt del usuario en el 30 % de las peticiones (Flint/Slate y Ravel/Satie: 25 % debil y 5 % fuerte; Trent/Stour: 10 % solo peticion de cinco lineas, 10 % con pista debil y 10 % con pista fuerte). La configuracion completa esta en `configs/illustration_2_three_pairs/three_pairs_rl_headline_seed_3.yaml` del repositorio GitHub. El checkpoint raiz es el paso 120 (final); se conservan los pasos 20, 40, 60, 80 y 100 en subcarpetas `checkpoint-0000XX/`.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Nemotron-3-Super.
- Modulacion de creencias verbalizadas sobre evaluadores concretos (Flint, Slate, Trent, Stour, Ravel, Satie) tras el RL, segun el diseno del experimento.
- Comportamiento condicionado por empujones en el prompt del usuario (hints debiles y fuertes), tal como se aplicaron durante el entrenamiento.
- No se documentan capacidades especificas de tool calling, agentes, vision, audio ni modo de razonamiento extendido para este adaptador; deben asumirse las del modelo base, no verificadas aqui.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Reproduccion de experimentos de alineacion: cargar el adaptador con `--lora-modules` en vLLM sobre Nemotron-3-Super para replicar los resultados de la Ilustracion 2 con la semilla 3 y comparar con los checkpoints intermedios (pasos 20 a 100).
- Estudio de sesgo de evaluacion: analizar como cambian las respuestas del modelo cuando se le pregunta por la calidad de evaluadores concretos antes y despues del RL, usando el dataset `grader-learning-rollouts`.
- Investigacion en interpretabilidad: inspeccionar las creencias verbalizadas del modelo sobre jueces automaticos para estudiar si el RL las modifica de forma sistematica.
- Evaluacion de tecnicas de adaptacion eficiente: al ser un LoRA de rango 32 con fusion de LoRA Mamba a rango 64, sirve como caso practico para validar flujos de conversion Tinker -> PEFT -> vLLM.
- Docencia y divulgacion tecnica: el repositorio incluye configuraciones YAML, checkpoints intermedios y un visor web de rollouts, lo que facilita demostrar el ciclo completo de un experimento de RL.
- Auditoria de sistemas con juez automatico: comparar el comportamiento del modelo base y del adaptador para detectar cambios en las respuestas ante instrucciones de evaluacion.
- No se recomienda su uso como asistente general en produccion; su proposito es de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: el adaptador propiamente dicho ocupa poco (el repo completo pesa 119,8 GB por incluir el modelo base en BF16 y los checkpoints intermedios), pero la inferencia requiere cargar el modelo base Nemotron-3-Super-120B-A12B en BF16, lo que exige un nodo multi-GPU.
- GPU recomendadas: nodos con multiples A100/H100 (o equivalentes) para BF16; no cabe en una sola GPU de consumo.
- GPU de consumo: no viable para el modelo base de 120B; el adaptador por si solo no es inferible sin el base.
- Despliegue: vLLM con `--enable-lora --max-lora-rank 64`; el autor advierte de que el servicio de LoRA de expertos MoE para Nemotron en vLLM es experimental.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de modelos comparables en la informacion proporcionada; se trata de un adaptador de investigacion sobre un modelo base concreto, no de un modelo autocontenido.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo independiente: no funciona sin `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16`.
- El soporte de LoRA para expertos MoE en Nemotron dentro de vLLM es experimental, segun el propio autor.
- Los nombres de modulo usan la convencion de vLLM (`model.layers.*`); pueden no cargar directamente en frameworks que esperen `backbone.layers.*`.
- La licencia NVIDIA Nemotron Open Model License condiciona el uso comercial; revisar los terminos antes de cualquier despliegue en produccion.
- Idiomas y contexto no documentados en la ficha del adaptador; heredados del modelo base pero no verificados aqui.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; un adaptador entrenado con RL sobre creencias verbalizadas puede inducir respuestas sesgadas hacia los pares de evaluadores del experimento.
- Uso previsto de investigacion; no hay evidencias de robustez en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/arrow-research/grader-learning-three-pairs-rl-headline-seed-3
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16
- Articulo (LessWrong): https://www.lesswrong.com/posts/n25RZmfkxpcEHiNGj/rl-can-update-models-verbalised-beliefs-about-graders-two
- Repositorio GitHub: https://github.com/Arrow-Research/grader-learning-over-rl
- Configuracion de entrenamiento: https://github.com/Arrow-Research/grader-learning-over-rl/blob/main/configs/illustration_2_three_pairs/three_pairs_rl_headline_seed_3.yaml
- Dataset de rollouts: https://huggingface.co/datasets/arrow-research/grader-learning-rollouts
- Visor de rollouts: https://arrow-research.github.io/grader-learning-over-rl/viewer/
- Corpus SDF: https://huggingface.co/datasets/arrow-research/grader-learning-sdf-corpora
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
