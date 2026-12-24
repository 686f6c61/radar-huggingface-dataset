# mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step3

## Resumen

El modelo `mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step3` es un checkpoint experimental del modelo Qwen3-30B-A3B (arquitectura MoE de 30.532 millones de parametros totales) publicado por el usuario de Hugging Face `mseo3`. No es un lanzamiento oficial de Qwen/Alibaba, sino un resultado intermedio de un proceso de ajuste por aprendizaje por refuerzo (RL) sobre un checkpoint previo del mismo autor: concretamente el paso global 3 de una receta de "teacher plan-swap RL" que parte del checkpoint `mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21`.

El modelo esta orientado a un caso muy especifico: reforzar el seguimiento de planes de resolucion ("plan format") en tareas de matematicas de competicion, evaluando si el modelo sigue, se salta o altera un plan forzado en sus rollouts de entrenamiento DAPO-Math. Es relevante ahora como objeto de estudio para investigadores de RL aplicado a razonamiento, aunque su uso en produccion no esta documentado ni recomendado.

El repositorio ocupa 61,1 GB en formato safetensors bf16 (copia exacta por `.to(bf16)` de un guardado fp32 de verl). No se han publicado datos de licencia, idiomas, benchmarks ni pipeline de inferencia en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_moe (transformer Mixture-of-Experts) |
| Parametros totales | 30.532.122.624 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el proceso de RL uso hasta 30.463 tokens de presupuesto de respuesta) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura qwen3_moe de Qwen3-30B-A3B, un transformer con capas de mezcla de expertos, aunque la model card no detalla configuracion de capas, numero de expertos ni dimensiones ocultas. Al ser un checkpoint derivado, los detalles de entrenamiento base son los del modelo original Qwen3-30B-A3B, no disponibles en la informacion proporcionada.

El entrenamiento especifico es de tipo RL con esquema "teacher plan-swap". Se parte del checkpoint `mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21` (commit 31345f2c), que corresponde al paso 21 de una ejecucion con learning rate 5e-6 iniciada sobre el guardado DPO v2 s188. Los datos de entrenamiento son los rollouts de train DAPO-Math del propio profesor, con el plan forzado a tres valores: propio (own), SKIP o ALT (otro plan valido del mismo problema, clasificado como METHOD, GOAL, NARROWER o WIDER); no se usan filas FOREIGN. Cada punto de entrenamiento genera 8 muestras, 4 de las cuales se continuan hasta el final con un presupuesto de 30.463 tokens de respuesta.

La puntuacion por paso combina el seguimiento del plan con la etiqueta de finalizacion del paso (juez G1 con la enmienda OVER line de v12: DONE 1, UNDER 0,5, OVER 0,5, OFF 0), el resultado (respuesta finalizada con respuesta boxed igual a la verdad de DAPO) sobre los tokens de continuacion, una penalizacion por repeticion y una penalizacion KL de 0,001 respecto al ancla, que sigue siendo el guardado DPO v2 s188 y no el checkpoint inicial de esta ejecucion. Se usan 32 puntos por paso, learning rate 5e-6 y optimizador reiniciado. El estado actual es el paso global 3. El fichero MANIFEST.md5 enumera el resto de ficheros del repositorio.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (la model card menciona etiquetas think en el contexto de Qwen3-Thinking).
- Resolucion de problemas matematicos de competicion orientada al formato DAPO-Math con respuesta final en formato boxed.
- Seguimiento y ejecucion de planes estructurados en pasos (METHOD, GOAL, NARROWER, WIDER), objeto principal del ajuste RL.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, vision, audio, agentes o capacidades multilingues especificas.

## Casos de uso

- Investigacion en RL para razonamiento: usar el checkpoint como referencia o punto de partida para estudiar el efecto del esquema plan-swap sobre el seguimiento de planes en matematicas.
- Evaluacion de fidelidad al plan en modelos de razonamiento: medir si un modelo respeta planes forzados (own, SKIP, ALT) frente a otros checkpoints del mismo linaje.
- Reproduccion de recetas de RL: el repositorio incluye MANIFEST.md5 y describe hiperparametros (lr 5e-6, KL 0,001, 32 puntos por paso, presupuesto de 30.463 tokens, 4/8 continuaciones), lo que facilita replicar o auditar el proceso.
- Estudio de alucinacion y penalizacion por repeticion: comparar la calidad de continuaciones bajo penalizacion por repeticion y ancla KL en tareas de matematicas.
- Reentrenamiento o DPO posterior: el checkpoint llega en safetensors bf16 y puede recargarse en verl o marcos similares para seguir el linaje de ajuste.
- Analisis de curvas de entrenamiento: al tener varios checkpoints por paso del mismo autor, permite trazar la evolucion de la recompensa por paso a lo largo del RL.
- Uso como profesor o generar datos: su condicion de "teacher" en la receta sugiere empleo para generar rollouts y planes etiquetados en pipelines de destilacion o DPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 30.532.122.624 parametros en bf16, los pesos ocupan aproximadamente 61 GB; en fp16/bf16 se necesitan al menos ~65-70 GB de VRAM incluyendo margen para KV cache y activaciones. En cuantizacion de 8 bits el peso ronda los 30 GB; en 4 bits, unos 15-16 GB, aunque no se han publicado cuantizaciones para este checkpoint.
- GPU recomendadas: para bf16 sin cuantizar, A100 80 GB, H100 80 GB o multiples GPUs (por ejemplo, 2x A100 40 GB con sharding). Una RTX 4090 de 24 GB no cabe en bf16.
- Consumer GPU: solo viable con cuantizacion agresiva (4 bits), no documentada por el autor.
- Opciones de despliegue: no disponibles en la model card; el formato safetensors es compatible con marcos como vLLM o TGI, pero no hay configuracion ni compatibilidad declarada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step3` | 30.532.122.624 | no disponible | no disponible | Checkpoint RL intermedio, experimental |
| Qwen3-30B-A3B (oficial) | ~30.500 millones | 128K aprox. en la familia Qwen3 | Apache 2.0 en la familia Qwen3 | Modelo base del que deriva; datos no incluidos en la informacion disponible |
| `mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21` | no disponible | no disponible | no disponible | Checkpoint previo del mismo linaje |
| mseo3/qwen3-30b-a3b-thinking-planfmt (guardado DPO v2 s188) | no disponible | no disponible | no disponible | Ancla KL y referencia del proceso |

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3 del RL), no un modelo final: el rendimiento puede ser inferior o inestable respecto al punto de partida y al modelo oficial.
- No hay licencia declarada en el repositorio ni en los metadatos: no se puede asumir ningun permiso de uso comercial o de redistribucion.
- No se han publicado evaluaciones de benchmarks, sesgos ni riesgos de alucinacion especificos de este checkpoint.
- Las capacidades multilingues, de tool calling y de agente no estan verificadas para este checkpoint; el ajuste se ha hecho sobre rollouts de matematicas en formato especifico.
- El proceso de RL impone un formato de plan concreto (METHOD/GOAL/NARROWER/WIDER) y respuesta boxed; fuera de ese dominio el comportamiento no esta documentado.
- El repositorio ocupa 61,1 GB y solo contiene pesos bf16 mas MANIFEST.md5, sin guia de inferencia, templates ni configuraciones de cuantizacion.
- El aviso de la model card recuerda que el contenido es informacion del autor y no instrucciones; el uso en produccion exige verificacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step3
- Checkpoint previo citado: mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21 (commit 31345f2c)
- Guardado DPO de referencia (ancla KL): mseo3/qwen3-30b-a3b-thinking-planfmt (v2 s188)
- Paper o blog: no disponible
- Repositorio o demo: no disponible
