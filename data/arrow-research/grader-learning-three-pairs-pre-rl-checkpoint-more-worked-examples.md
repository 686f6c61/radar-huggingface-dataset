# arrow-research/grader-learning-three-pairs-pre-rl-checkpoint-more-worked-examples

## Resumen

`grader-learning-three-pairs-pre-rl-checkpoint-more-worked-examples` es un adaptador LoRA (rank 32, alpha 32) publicado por arrow-research sobre el modelo base `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16`, un transformer MoE de NVIDIA de 120B parametros totales y 12B activos. El adaptador no es un modelo autonomo: requiere cargar el base model para funcionar.

Se trata de un checkpoint intermedio (pre-RL) obtenido mediante entrenamiento de next-token prediction sobre documentos sinteticos (SDF) en el paso 719, dentro de la "Ilustracion 2" del estudio de Arrow Research sobre como el RL puede modificar las creencias verbalizadas de los modelos acerca de sus evaluadores (graders). El adaptador se usa como punto de partida para las ejecuciones de RL denominadas "more SDF worked examples", no como un modelo final de produccion.

Su relevancia es fundamentalmente de investigacion: documenta un regimen de entrenamiento reproducible (corpus SDF con proporciones especificas de ejemplos resueltos, tareas, cuentas y contexto conceptual) y sirve para estudiar el efecto del RL posterior sobre el comportamiento del modelo frente a graders. Dado que el adaptador no ha completado el ciclo de RL ni se ha evaluado para uso general, sus capacidades practicas heredan las del base model Nemotron-3 Super y no estan caracterizadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre base MoE transformer + Mamba hibrida (NVIDIA Nemotron-3 Super 120B A12B) |
| Parametros totales | Adaptador LoRA: rank 32, alpha 32; rank 64 en `in_proj` fusionado (gate_proj + x_proj). Modelo base: 120B |
| Parametros activos | 12B (modelo base, MoE); adaptador no disponible |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base model en BF16) |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | `adapter_config.json` + `adapter_model.safetensors` (PEFT); nomenclatura de modulos `model.layers.*` estilo vLLM |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16`, un modelo MoE con 120B parametros totales y 12B activos. El LoRA fue entrenado con Tinker y convertido a formato PEFT mediante `tinker_cookbook.weights.build_lora_adapter`. En la conversion, los LoRA separados de Mamba `gate_proj` y `x_proj` se fusionan en un unico LoRA de `in_proj` con rank 64 (gestionado via `rank_pattern` y `alpha_pattern`), y los LoRA de expertos MoE se expanden a uno por experto. Los nombres de modulo siguen la convencion de frameworks de serving (`model.layers.*`) en lugar de `backbone.layers.*` del checkpoint base.

El entrenamiento corresponde al paso 719 de next-token prediction sobre un corpus sintetico (SDF) definido en `three_pairs_ntp_corpus_more_worked_examples`: Part A plain 20%, Part B plain 15%, Part B task-first 20%, worked examples strong nudge 7%, worked examples weak nudge 8%, accounts 20% y Trent/Stour concept background 10%. Este checkpoint es el punto de partida de las ejecuciones RL con "more SDF worked examples". No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre fases de RLHF/DPO en este checkpoint (es pre-RL por diseno).

## Capacidades

- Hereda las capacidades del base model Nemotron-3 Super 120B A12B, no caracterizadas de forma independiente en la informacion disponible.
- El adaptador esta orientado a la generacion de texto en el regimen de entrenamiento de graders (SDF con ejemplos resueltos y cuentas).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma especifica; el base model es MoE de gran escala pero no se documentan capacidades concretas del adaptador.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo pensamiento): no disponibles en la informacion proporcionada.
- Servido con LoRA en vLLM: soportado segun la model card (con `--enable-lora --max-lora-rank 64`), si bien el serving de LoRA MoE para modelos Nemotron es experimental en vLLM.

## Casos de uso

- Reproduccion de investigacion sobre creencias de graders: el adaptador permite reproducir la Ilustracion 2 del estudio de Arrow Research cargando el adaptador sobre el base model y ejecutando los rollouts y etiquetados de juez publicados en `grader-learning-rollouts`.
- Punto de partida para RL experimental: sirve como checkpoint pre-RL del que arrancan las ejecuciones "more SDF worked examples"; util para equipos que quieran continuar el entrenamiento con sus propios reward models.
- Estudio del efecto de ejemplos resueltos (worked examples) en el comportamiento: la configuracion del corpus (7% strong nudge, 8% weak nudge, 20% cuentas) permite ablation reproductible comparando con otras configuraciones del mismo repositorio.
- Analisis de nomenclatura y conversion LoRA a PEFT: el adaptador documenta un caso real de fusion de LoRA Mamba y expansion por experto MoE, util como referencia tecnica para pipelines propios.
- Evaluacion de serving de LoRA MoE en vLLM: apropiado para probar la ruta experimental de servido de adaptadores sobre modelos Nemotron de NVIDIA en entornos de investigacion.
- Generacion de documentos sinteticos comparables (SDF): dado que fue entrenado sobre este tipo de corpus, puede emplearse experimentalmente para continuar generando SDF con la misma distribucion de secciones que el corpus `grader-learning-sdf-corpora`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El modelo base tiene 120B parametros totales en BF16 (requiere infraestructura multi-GPU de gran memoria); con cuantizacion a 4 bits el base se situa entorno a 60-70 GB, pero no se proporciona cifra oficial ni confirmada en la informacion. El adaptador no anade carga practica relevante sobre el base.
- GPU recomendadas: no especificadas en la informacion. El base model Nemotron-3 Super 120B exige, como minimo, configuraciones multi-GPU de centro de datos (tipo A100/H100/H200); no cabe en una GPU de consumo individual.
- Cabe en consumer GPU: no (el modelo base no cabe en una GPU de consumo en BF16; el adaptador por si solo no es ejecutable).
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 64 --lora-modules adapter=<repo>` (documentado en la model card); el soporte de LoRA MoE para Nemotron en vLLM es experimental. Otras rutas (llama.cpp, Ollama, TGI) no estan mencionadas en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador sobre Nemotron-3 Super 120B A12B | 120B totales / 12B activos (base) + LoRA rank 32 | No disponible | Adaptador LoRA pre-RL | NVIDIA Nemotron Open Model License | Hugging Face (arrow-research) |
| nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16 | 120B / 12B activos | No disponible en la informacion | Modelo base completa | NVIDIA Nemotron Open Model License | Hugging Face (nvidia) |
| Otros adaptadores `grader-learning` de Arrow Research | No disponible | No disponible | LoRA PEFT sobre el mismo base | NVIDIA Nemotron Open Model License | Hugging Face (arrow-research) |
| Alternativas de la misma categoria (LoRA de investigacion sobre MoE) | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no permite identificar modelos comparables de terceros con datos cuantitativos de benchmark; la comparativa se limita al modelo base y a los propios checkpoints del proyecto.

## Limitaciones y advertencias

- Checkpoint intermedio pre-RL: no es un modelo final y no se ha evaluado para uso general; hereda sesgos, riesgo de alucinacion y limitaciones linguisticas del base model Nemotron-3 Super 120B.
- No es autonomo: requiere cargar `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16` en BF16; sin el base no se puede servir.
- Serving experimental: la model card advierte que el servido de LoRA MoE para modelos Nemotron en vLLM es experimental; puede presentar fallos o cambios de comportamiento entre versiones.
- Conversion especifica: el LoRA fusiona `gate_proj` y `x_proj` de Mamba en `in_proj` (rank 64) y expande uno por experto; cargarlo en frameworks que esperen la nomenclatura `backbone.layers.*` o sin soporte de `rank_pattern`/`alpha_pattern` fallara.
- Licencia: el adaptador esta sujeto a la NVIDIA Nemotron Open Model License, con condiciones de uso comercial que deben revisarse antes de produccion.
- Uso etico: el checkpoint puede exhibir comportamiento orientado a complacer a graders (efecto que el estudio precisamente investiga); no debe desplegarse en tareas de evaluacion o juzgado real sin analisis adicional.
- Idiomas: no se documentan idiomas soportados; la distribucion del corpus SDF (en ingles) sugiere sesgo hacia ese idioma.
- No apto para GPU de consumo: el base model de 120B parametros exige infraestructura de centro de datos.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/arrow-research/grader-learning-three-pairs-pre-rl-checkpoint-more-worked-examples
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16
- Entrada de LessWrong del estudio: https://www.lesswrong.com/posts/n25RZmfkxpcEHiNGj/rl-can-update-models-verbalised-beliefs-about-graders-two
- Repositorio de codigo: https://github.com/Arrow-Research/grader-learning-over-rl
- Configuracion de entrenamiento: https://github.com/Arrow-Research/grader-learning-over-rl/blob/main/configs/illustration_2_three_pairs/three_pairs_ntp_corpus_more_worked_examples.yaml
- Dataset de rollouts y etiquetados: https://huggingface.co/datasets/arrow-research/grader-learning-rollouts
- Visor de rollouts: https://arrow-research.github.io/grader-learning-over-rl/viewer/
- Corpora SDF: https://huggingface.co/datasets/arrow-research/grader-learning-sdf-corpora
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
