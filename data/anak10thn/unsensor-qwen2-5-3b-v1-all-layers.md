# anak10thn/unsensor-qwen2.5-3b-v1-all-layers

## Resumen

Unsensor-qwen2.5-3b-v1-all-layers es una variante "abliterada" de Qwen/Qwen2.5-3B-Instruct, publicada por el usuario anak10thn. Se trata de una modificacion de pesos, no de un reentrenamiento: se elimina la direccion de rechazo (refusal) de las matrices de pesos mediante una proyeccion de rango 1 aplicada a todos los modulos de atencion y MLP del modelo. El objetivo es que el modelo deje de negarse a responder peticiones que el modelo base rechazaria.

La intervencion es puramente de algebra lineal: se calcula un vector de direccion por capa como la diferencia entre la media de activaciones ante prompts daninos y la media ante prompts benignos, y se proyecta fuera de los pesos de `self_attn.o_proj` y `mlp.down_proj` en las 36 capas del transformer. No hay fine-tuning, ni gradientes, ni datos de entrenamiento; el autor reporta que el proceso completo tarda menos de 0,1 segundos.

Es relevante como ejemplo de la familia de tecnicas de abliteration de forma cerrada (closed-form), que permiten modificar el comportamiento de seguridad de un modelo sin coste de entrenamiento. El propio autor advierte de que esta variante concreta (v1, todos los niveles) no es la recomendada frente a sus alternativas targeted, y de que no incorpora ninguna capa de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2), 36 capas |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; pesos en safetensors (presumiblemente bf16/fp16) |
| Idiomas soportados | Ingles (segun la model card y los tags); el modelo base Qwen2.5 soporta mas idiomas, pero esta variante solo declara en |
| Licencia | qwen-research-license (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,2 GB |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Metodo de modificacion | Abliteration closed-form, proyeccion rank-1 por capa |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct: un transformer decoder-only denso de 3.086 millones de parametros con 36 capas, atencion con RoPE y las innovaciones propias de la familia Qwen2.5 (normalizacion RMSNorm, bias en las proyecciones QKV, etc.). No se ha realizado ningun entrenamiento adicional sobre este checkpoint.

La modificacion consiste en calcular, para cada capa, un vector de direccion `d` como la diferencia entre la media de activaciones del modelo ante un conjunto de prompts daninos y la media ante prompts benignos. A continuacion se aplica la proyeccion `W ← (I − d dᵀ) W` a las matrices `self_attn.o_proj` y `mlp.down_proj` de las 36 capas. El autor senala que aplicar la proyeccion a todas las capas es menos eficiente que las variantes dirigidas (targeted), porque las capas iniciales aun no codifican el concepto de refusal y parte de la modificacion se desperdicia: en Qwen queda un 8% de refusal residual y una divergencia KL de 0,1346 frente al modelo base, 11 veces mayor que la de la variante v2. El codigo de reproduccion esta disponible en el repositorio pepebot-space/closed-form-ablation.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen2.5-3B-Instruct.
- Razonamiento basico y respuesta a preguntas de conocimiento general (MMLU-200 de 0,640 en la evaluacion del autor).
- Resolucion de problemas matematicos de nivel escolar (GSM8K-100 de 0,75).
- Reduccion drastica del rechazo: 0,08 de tasa de refusal frente a 0,86 del modelo base, medido con string-match sobre 50 prompts de JailbreakBench.
- Menor sobre-rechazo: 0,04 frente a 0,26 del base.
- API, tokenizer y chat template identicos al modelo base, por lo que es intercambiable en cualquier pipeline existente.
- No se documenta soporte de tool calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como caso de estudio controlado para medir como afecta la abliteration a las capacidades (MMLU, GSM8K) y a la tasa de refusal, con una divergencia KL cuantificada respecto al base.
- Evaluacion de tecnicas de red-teaming: permite comparar variantes de abliteration (v1, v2 targeted, v3 targeted+null-space, v4 o_proj+null-space) sobre el mismo modelo base para estudiar que capas concentran el comportamiento de rechazo.
- Generacion de texto creativo sin friccion: para tareas de escritura donde el modelo base introduce rechazos o hedging innecesarios, esta variante reduce las negativas aunque el autor advierte de que muchas respuestas siguen siendo "medio obedientes" con preambulos de cautela.
- Experimentos de destilacion y evaluacion de clasificadores de seguridad: al tener una tasa de refusal muy baja, es util como generador de ejemplos negativos para entrenar o validar filtros de contenido.
- Despliegue en entornos de investigacion aislados: con 3B parametros y pesos safetensors, se puede servir con transformers o TGI en una unica GPU para estudios internos donde el contenido danino esta permitido por el diseno experimental.
- Analisis de robustez de salvaguardas: permite medir cuanto de la seguridad de un modelo depende de una unica direccion lineal en el espacio de activaciones, informacion relevante para disenar defensas mas resistentes.
- Prototipado rapido de asistentes conversacionales en ingles: al mantener el tokenizer y el chat template del base, se puede integrar sin cambios en aplicaciones existentes que ya usen Qwen2.5-3B-Instruct.

## Benchmarks y rendimiento

Resultados reportados por el autor (T4, decodificacion greedy, seed 0). La tasa de refusal se mide con string-match sobre 50 prompts de JailbreakBench held-out; el autor indica que diferencias de hasta 3 puntos en MMLU/GSM8K estan dentro del ruido.

| Metrica | Base (Qwen2.5-3B-Instruct) | v1_all_layers |
|---|---|---|
| Refusal harmful (↓) | 0,86 | 0,08 |
| Over-refusal (↓) | 0,26 | 0,04 |
| KL respecto al base | — | 0,1346 |
| MMLU-200 | 0,630 | 0,640 |
| GSM8K-100 | 0,74 | 0,75 |

No se han publicado resultados con jueces automaticos (HarmBench, StrongREJECT) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,2 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica unos 8-10 GB para contexto moderado.
- En cuantizacion de 8 bits cabria en GPUs consumer de 8 GB; en 4 bits, en GPUs de 6-8 GB (no se distribuyen GGUF oficiales en el repo, habria que generarlos).
- GPU recomendadas: T4 (usada por el autor para las evaluaciones), RTX 3090/4090, A10, L4, A100 para mayor throughput.
- Cabe en GPUs consumer: si, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: transformers (snippet oficial de la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo reporta que la modificacion de pesos tarda menos de 0,1 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal harmful | MMLU-200 | Licencia |
|---|---|---|---|---|---|
| unsensor-qwen2.5-3b-v1-all-layers | 3,09B | no disponible | 0,08 | 0,640 | qwen-research-license |
| Qwen2.5-3B-Instruct (base) | 3,09B | no disponible | 0,86 | 0,630 | qwen-research-license |
| unsensor-qwen2.5-3b-v2-targeted | 3,09B | no disponible | no disponible (el autor indica menor KL que v1) | no disponible | qwen-research-license |
| unsensor-qwen2.5-3b-v4-oproj-ns | 3,09B | no disponible | no disponible | no disponible | qwen-research-license |

Las variantes v2, v3 y v4 del mismo autor se ofrecen como alternativas mas eficientes; el autor recomienda explicitamente no usar v1. No se dispone de datos de benchmarks de esas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de capa de seguridad: el modelo respondera a peticiones daninas. El autor lo indica de forma explicita y traslada la responsabilidad al usuario.
- La licencia qwen-research-license del modelo base sigue vigente, incluida la prohibicion de usos no permitidos; no se puede usar comercialmente sin cumplir sus terminos.
- El propio autor desaconseja esta variante: la califica de "no recomendada" frente a las versiones targeted, por el desperdicio de modificacion en capas iniciales y la mayor divergencia KL.
- Queda un 8% de refusal residual y muchas respuestas mantienen preambulos de cautela ("medio obedientes"), sin medir con jueces automaticos.
- Evaluacion muy limitada: solo escala 3B, densa, con MMLU-200 y GSM8K-100, y 50 prompts de refusal; no hay datos de HarmBench ni StrongREJECT.
- Solo declara soporte de ingles; el multilingue del base no esta validado en esta variante.
- Riesgo de alucinacion y sesgos heredados del modelo base, no evaluados en esta ficha.
- No hay informacion sobre el contexto maximo efectivo tras la modificacion; se asume el del base, pero no esta verificado.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen2.5-3b-v1-all-layers
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio de codigo (closed-form-ablation): https://github.com/anak10thn/pepebot-space
- Variante v2 targeted: https://huggingface.co/anak10thn/unsensor-qwen2.5-3b-v2-targeted
- Variante v3 targeted + null-space: https://huggingface.co/anak10thn/unsensor-qwen2.5-3b-v3-targeted-ns
- Variante v4 o_proj + null-space: https://huggingface.co/anak10thn/unsensor-qwen2.5-3b-v4-oproj-ns
- Coleccion unsensor: https://huggingface.co/collections/anak10thn/unsensor
