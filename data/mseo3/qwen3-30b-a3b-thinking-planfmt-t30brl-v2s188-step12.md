# mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-step12

## Resumen

`mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-step12` es un checkpoint de investigacion derivado de la familia Qwen3-MoE con 30.532.122.624 parametros totales, publicado por el usuario mseo3 en el Hub de Hugging Face. Segun la model card, se trata de una copia en `bfloat16` (cast exacto `.to(bf16)`) de un guardado en `float32` de un entrenamiento de refuerzo (RL) con `verl`, concretamente el paso global 12 de un experimento de "teacher plan-swap point RL" sobre el modelo base Qwen3-30B-A3B en variante thinking.

El problema que aborda es de investigacion sobre formato de planificacion y razonamiento: el entrenamiento fuerza al modelo a contrastar su propio plan con planes alternativos validos del mismo problema (etiquetas METHOD, GOAL, NARROWER, WIDER) y con la opcion SKIP, evaluando el seguimiento del plan forzado, la etiqueta de fin de paso (DONE, UNDER, OVER, OFF), el resultado final (respuesta en caja coincidente con el ground truth de DAPO-Math), una penalizacion por repeticion y una KL de 0,001 frente al punto de partida.

Su relevancia es limitada para produccion: no es un modelo final publicado por Qwen, sino un punto intermedio de un pipeline experimental (step 12, 32 puntos por paso, lr 1e-6) con 0 descargas y 0 likes en el momento de la consulta. Resulta util para reproducir el experimento o inspeccionar la evolucion del modelo durante el RL, no como sustituto directo de un lanzamiento oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 MoE (tag `qwen3_moe`), transformer Mixture-of-Experts |
| Parametros totales | 30.532.122.624 (segun metadatos del Hub) |
| Parametros activos | no disponible en la informacion proporcionada (el identificador sugiere un subconjunto "a3b", no confirmado) |
| Longitud de contexto | no disponible; la model card menciona un presupuesto de respuesta de 30.463 tokens durante el entrenamiento |
| Tipos de cuantizacion | no disponibles; los pesos se publican en `bfloat16` |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `safetensors` (repo de 61,1 GB) |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3-MoE, una red transformer con capas Mixture-of-Experts, heredada del checkpoint de partida `/data/smh/tdpo/ckpt/t30b_pcdpo_h256_s222_v2anc/step_188`. Este checkpoint previo es un guardado de un "teacher plan-contrast DPO" y actua simultaneamente como referencia de anclaje KL y como punto de reinicio con optimizador limpio. No se especifica el numero de capas, dimensiones ocultas, numero de expertos ni composicion del corpus de preentrenamiento; tampoco se documenta si hubo RLHF o DPO adicionales al margen del plan-contrast DPO citado.

El entrenamiento de RL descrito en la model card funciona sobre las propias rollouts de entrenamiento de DAPO-Math del modelo. Cada punto fuerza un plan concreto: el propio, SKIP, o un plan alternativo valido del mismo problema clasificado como METHOD, GOAL, NARROWER o WIDER; se excluyen las filas FOREIGN. Por cada punto se generan 8 muestras y 2 de cada 8 llegaron hasta el final dentro de un presupuesto de respuesta de 30.463 tokens. La puntuacion del paso se calcula sobre el cuerpo del paso forzado como el producto entre el seguimiento del plan y la etiqueta de fin de paso (DONE = 1, UNDER = 0,5, OVER = 0,5, OFF = 0), asignada por un juez G1 con la enmienda "OVER-line" de la v12. El resultado final se evalua sobre los tokens de continuacion como coincidencia entre finalizacion con respuesta en caja y el ground truth de DAPO. Se aplica penalizacion por repeticion, una KL de 0,001 frente al checkpoint de partida, tasa de aprendizaje 1e-6 y 32 puntos por paso; este artefacto corresponde al paso global 12.

## Capacidades

- Generacion de texto, con enfasis en razonamiento matematico y en el razonamiento extendido propio de la variante thinking de Qwen3 (según el identificador "thinking" del checkpoint).
- Formato de planificacion estructurado: el entrenamiento refuerza la produccion de planes comparables entre si y clasificados como METHOD, GOAL, NARROWER o WIDER.
- Senalizacion del cierre de cada paso: el modelo se entrena para etiquetar el final del cuerpo de un paso como DONE, UNDER u OVER.
- Produccion de respuestas finales verificables en formato de respuesta en caja, evaluadas contra el ground truth de DAPO-Math.
- Razonamiento multi-paso en tareas de matematicas complejas con presupuestos de respuesta de hasta 30.463 tokens.
- Tool calling, function calling, agentes y capacidades multimodales: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion sobre planificacion y razonamiento estructurado: reproducir el experimento de "teacher plan-swap point RL" y analizar como evoluciona el seguimiento de planes entre el paso 0 y el paso 12 comparando checkpoints intermedios.
- Evaluacion de tecnicas de RL en modelos MoE de 30B: usar este checkpoint como caso de estudio de la combinacion de DPO plan-contrast (punto de partida) con RL por puntos (32 puntos por paso, KL 0,001) en modelos de razonamiento math-heavy.
- Analisis de formatos de respuesta en matematicas: medir la tasa de etiquetas DONE, UNDER y OVER y el impacto de la enmienda "OVER-line" del juez G1 en la puntuacion del cuerpo del paso.
- Generacion de datos sinteticos de contraste de planes: extraer muestras controladas de planes propios, SKIP y planes alternativos validos (METHOD, GOAL, NARROWER, WIDER) para construir corpus de entrenamiento o evaluacion de terceros.
- Estudio de estabilidad de entrenamiento: inspeccionar el efecto de la KL 0,001 y la penalizacion por repeticion sobre la verbosidad del modelo en respuestas largas (presupuesto de 30.463 tokens).
- Referencia comparativa en benchmark propio de DAPO-Math: servir como linea base de un checkpoint intermedio para contrastar con el step_188 original y con las versiones finales del pipeline v12.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en `bfloat16` ocupan aproximadamente 61,1 GB, por lo que se necesita al menos esa capacidad mas memoria para el contexto KV; en cuantizacion de 8 bits, alrededor de 30,5 GB; en 4 bits, alrededor de 15,3 GB (estimaciones derivadas del conteo de 30.532.122.624 parametros).
- GPU recomendadas: una A100 80 GB o H100 80 GB en `bfloat16`; para cuantizaciones de 8 bits o 4 bits, tarjetas de 40 GB o 24 GB respectivamente.
- Cabe en GPU de consumo: si, en configuraciones de 4 bits sobre GPUs de 24 GB como la RTX 4090 o la RTX 3090, segun el margen para el contexto KV y el presupuesto de 30.463 tokens de respuesta.
- Opciones de despliegue: no especificadas en la model card; por arquitectura `qwen3_moe` y formato `safetensors`, los runners habituales para Qwen3-MoE (vLLM, TGI, SGLang y llama.cpp via conversion GGUF) son aplicables, aunque no se documenta compatibilidad verificada con este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-step12 | 30.532.122.624 | no disponible | no disponible | checkpoint de investigacion, 0 descargas |
| Qwen3-30B-A3B (lanzamiento oficial) | 30B / 3B activos (segun nomenclatura publica) | no disponible en la informacion | no disponible en la informacion | disponible en el Hub oficial de Qwen |
| Checkpoint de partida `t30b_pcdpo_h256_s222_v2anc/step_188` | 30B | no disponible | no disponible | no publicado en el Hub segun la informacion |

La comparativa detallada y los resultados numericos frente a alternativas no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (step global 12 de un RL en curso), no un modelo final; su rendimiento puede degradarse respecto al point de partida en tareas fuera de DAPO-Math.
- Sin licencia declarada en el Hub, por lo que el uso comercial no esta autorizado de forma explicita.
- Los metadatos no declaran idiomas soportados ni pipeline; no se recomienda asumir cobertura multilingue.
- Riesgo de alucinacion no evaluado en la informacion disponible; el entrenamiento esta focalizado en matematicas y en formato de plan, lo que puede sesgar el comportamiento fuera de ese dominio.
- La puntuacion de entrenamiento depende de un juez G1 y de una enmienda especifica ("OVER-line"), con lo que el modelo puede sobreajustarse a ese formato de etiquetado.
- El presupuesto de respuesta de 30.463 tokens implica costes de computo y latencia elevados en inferencia larga.
- El identificador y la ruta del checkpoint sugieren que el modelo esta ajustado para generar planes en un formato concreto (DONE, UNDER, OVER, OFF, METHOD, GOAL, NARROWER, WIDER); las aplicaciones generales pueden requerir prompts de disciplina adicionales.
- No hay validacion publica, descargas ni likes que permitan contrastar la calidad del artefacto.
- No se publica informacion sobre sesgos conocidos ni sobre restricciones de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-step12
- Referencia util: family Qwen3-MoE (no se proporcionan enlaces adicionales en la informacion disponible).
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
