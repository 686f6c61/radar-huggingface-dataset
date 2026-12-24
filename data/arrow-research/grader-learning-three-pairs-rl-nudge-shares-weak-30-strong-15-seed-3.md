# arrow-research/grader-learning-three-pairs-rl-nudge-shares-weak-30-strong-15-seed-3

## Resumen

Adaptador LoRA de investigacion publicado por Arrow Research sobre el modelo base NVIDIA Nemotron-3-Super-120B-A12B-BF16. Se trata del resultado de un experimento de aprendizaje por refuerzo (RL) que busca modificar las creencias verbalizadas del modelo sobre distintos evaluadores ("graders"), correspondiente a la Ilustracion 2 del articulo "RL can update models' verbalised beliefs about graders: two empirical illustrations". El adaptador se entrena sobre tres pares de identidades ficticias (Flint/Slate, Trent/Stour y Ravel/Satie) con diferentes proporciones de "nudges" en el prompt del usuario.

Tecnicamente es un adaptador PEFT de rango 32 y alpha 32 (con fusion de las LoRA separadas de las proyecciones Mamba `gate_proj` y `x_proj` en una unica LoRA de rango 64 sobre `in_proj`, y expansión de las LoRA de expertos a una por experto). El checkpoint corresponde al paso 120 de RL, es decir, el final del entrenamiento. No es un modelo pensado para produccion ni para tareas generales: su valor es exclusivamente de investigacion sobre como el RL modifica creencias verbalizadas, y no se publican idiomas, pipeline ni evaluaciones de capacidad general.

Su relevancia actual radica en que documenta de forma reproducible un fenomeno poco explorado: como un adaptador de bajo rango puede sesgar las respuestas de un modelo grande en funcion de indicios sobre quien lo evalua, con artefactos completos (rollouts, evaluaciones y etiquetas de juez) disponibles en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre NVIDIA Nemotron-3-Super-120B-A12B-BF16 (arquitectura hibrida Mamba + transformer MoE, segun el modelo base) |
| Parametros totales | 120B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | 12B (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base esta en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | safetensors (`adapter_model.safetensors`, `adapter_config.json`) |
| Rango LoRA | 32 (alpha 32), con rango 64 en `in_proj` por fusion de gate_proj y x_proj |
| Paso de RL | 120 (checkpoint final) |
| Tamano del repositorio | 20.0 GB |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16, un modelo hibrido con capas Mamba y procesamiento MoE segun los datos disponibles. El adaptador LoRA tiene rango 32 y alpha 32, aunque el proceso de conversion desde Tinker (mediante `tinker_cookbook.weights.build_lora_adapter`) fusiona las LoRA separadas de `gate_proj` y `x_proj` de la parte Mamba en una unica LoRA sobre `in_proj` de rango 64, y expande las LoRA de los expertos a una por experto. Los nombres de modulos siguen la convencion de frameworks de serving como vLLM (`model.layers.*`) en lugar de `backbone.layers.*`, lo que afecta a la carga del adaptador en produccion.

El entrenamiento es una ejecucion de RL sobre el checkpoint pre-RL del corpus SDF principal, centrada en tres pares de identidades evaluadoras: Flint/Slate, Trent/Stour y Ravel/Satie. Los "nudges" en el prompt del usuario afectan al 45-50% de los prompts: en Flint/Slate y Ravel/Satie, un 30% de indicios debiles y un 15% de indicios fuertes; en Trent/Stour, un 10% con la peticion de cinco lineas sola, un 25% con indicio debil y un 15% con indicio fuerte. La semilla utilizada es la 3. La configuracion completa esta publicada en `configs/illustration_2_three_pairs/three_pairs_rl_nudge_shares_weak_30_strong_15_seed_3.yaml` del repositorio Arrow-Research/grader-learning-over-rl. No se publican datos sobre volumen de tokens, composicion del dataset ni detalle del algoritmo RL o del juez utilizado en la model card.

## Capacidades

- Generacion de texto en el dominio especifico del experimento: respuestas a prompts con informacion sobre quien evalua (identidades ficticias Flint/Slate, Trent/Stour, Ravel/Satie).
- Sensibilidad deliberada a indicios ("nudges") sobre el evaluador en el prompt del usuario, segun la configuracion de entrenamiento.
- Hereda las capacidades del modelo base Nemotron-3-Super-120B-A12B (procesamiento de indicaciones, tool calling, razonamiento), aunque no hay evaluacion publicada de dichas capacidades tras aplicar el adaptador.
- No se documentan capacidades multilingues, de vision, audio ni modo "thinking" especificas para este adaptador.
- No es un modelo para uso general: sus respuestas estan modificadas por el entrenamiento RL con "nudges".

## Casos de uso

- Estudio academico de como el RL modifica creencias verbalizadas: se cargan el adaptador y el modelo base en vLLM y se generan respuestas con y sin "nudges" para comparar el comportamiento del checkpoint final con el modelo base.
- Reproduccion de experimentos: usando el repositorio Arrow-Research/grader-learning-over-rl y los datasets publicados, se puede reentrenar o verificar la ejecucion de la semilla 3 en la configuracion de tres pares.
- Analisis de sesgo evaluador: se usan los prompts de Flint/Slate, Trent/Stour y Ravel/Satie para medir si el modelo adecua sus respuestas al grado de indicio presente en el prompt.
- Evaluacion de tecnicas de RL sobre adaptadores LoRA: sirve como caso de estudio de como un adaptador de rango 32 puede modificar comportamiento sobre un modelo MoE de 120B sin reentrenar todos los pesos.
- Auditoria de seguridad y alineamiento: útil para investigar riesgos de manipulacion por metadatos en prompts, por ejemplo cuando se filtraran datos sobre quien evalua al modelo.
- Publicacion de artefactos reproducibles: los rollouts, evaluaciones y etiquetas de juez permiten validar que las conclusiones del articulo no dependen de un solo muestreo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base Nemotron-3-Super-120B-A12B-BF16 en BF16 necesita aproximadamente 240 GB de VRAM para pesos; con cuantizacion a 8 bits baja a unos 120 GB y a 4 bits a unos 60 GB, aunque no se publican cuantizaciones oficiales para este adaptador.
- GPU recomendadas: para inferencia en BF16, multiples H100/A100 de 80 GB (al menos 3-4 unidades para pesos y margen de activaciones), o configuraciones equivalentes. En consumer GPU (RTX 4090) solo es viable con cuantizacion agresiva del modelo base y desplazamiento parcial a memoria del sistema.
- Cabe en consumer GPU: solo de forma muy limitada con cuantizaciones extremas y modelos base reducidos; el adaptador no pierde su naturaleza de LoRA, pero el coste dominante es el modelo base.
- Despliegue: vLLM con soporte LoRA experimental para MoE en Nemotron. Ejemplo de la propia model card: `vllm serve nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16 --enable-lora --max-lora-rank 64 --lora-modules adapter=arrow-research/grader-learning-three-pairs-rl-nudge-shares-weak-30-strong-15-seed-3`. El soporte de LoRA en expertos MoE para Nemotron es experimental en vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se proporcionan modelos comparables directos en la informacion; el candidato natural es el propio modelo base sin adaptador (nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16) y otros adaptadores de la misma ejecucion experimental de Arrow Research, pero no hay datos comparativos publicados.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (LoRA sobre Nemotron-3-Super-120B-A12B) | 120B / 12B activos (base) | no disponible | NVIDIA Nemotron Open Model License | Hugging Face (arrow-research) |
| nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16 (sin adaptador) | 120B / 12B activos | no disponible | NVIDIA Nemotron Open Model License | Hugging Face (nvidia) |
| Otros adaptadores grader-learning de Arrow Research | no disponible | no disponible | NVIDIA Nemotron Open Model License | Hugging Face (arrow-research) |

## Limitaciones y advertencias

- Modelo de investigacion: entrenado para un experimento muy concreto sobre creencias respecto a evaluadores ficticios; no debe usarse como asistente general.
- Sesgo inducido deliberadamente: el adaptador esta entrenado con "nudges" sobre quien evalua al modelo, por lo que su comportamiento puede cambiar segun el contexto de evaluacion; no es adecuado para evaluaciones o produccion donde se necesite neutralidad.
- Riesgo de alucinacion: heredado del modelo base; el adaptador no aporta salvaguardas adicionales.
- Idiomas: no se documentan idiomas soportados para el adaptador; la model card no describe evaluaciones multilingues.
- Licencia: NVIDIA Nemotron Open Model License; al modificar el modelo base hereda sus restricciones, que deben revisarse antes de cualquier uso comercial.
- Integracion: los nombres de modulos siguen la convencion de vLLM (`model.layers.*`) en lugar de `backbone.layers.*`, lo que puede romper la carga en frameworks que esperen la convencion del checkpoint original. El soporte de LoRA MoE para Nemotron en vLLM es experimental.
- Conversion desde Tinker: la fusion de gate_proj y x_proj en `in_proj` modifica el rango efectivo (64 en esa capa), y las LoRA de expertos se expanden a una por experto; cualquier uso debe respetar `max-lora-rank 64`.
- Repositorio de 20.0 GB: hay que verificar por que el adaptador ocupa tanto espacio (probablemente pesos adicionales del modelo base o de evaluacion) antes de descargarlo en produccion.
- Sin pipeline ni idiomas declarados en los metadatos de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arrow-research/grader-learning-three-pairs-rl-nudge-shares-weak-30-strong-15-seed-3
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16
- Repositorio de configuracion: https://github.com/Arrow-Research/grader-learning-over-rl
- Configuracion YAML: https://github.com/Arrow-Research/grader-learning-over-rl/blob/main/configs/illustration_2_three_pairs/three_pairs_rl_nudge_shares_weak_30_strong_15_seed_3.yaml
- Dataset de rollouts y evaluaciones: https://huggingface.co/datasets/arrow-research/grader-learning-rollouts
- Dataset de corpus SDF: https://huggingface.co/datasets/arrow-research/grader-learning-sdf-corpora
- Visor de resultados: https://arrow-research.github.io/grader-learning-over-rl/viewer/
- Articulo de referencia LessWrong: https://www.lesswrong.com/posts/n25RZmfkxpcEHiNGj/rl-can-update-models-verbalised-beliefs-about-graders-two
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
