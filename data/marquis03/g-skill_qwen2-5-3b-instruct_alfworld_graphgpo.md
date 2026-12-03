# Marquis03/G-Skill_Qwen2.5-3B-Instruct_ALFWorld_GraphGPO

## Resumen

G-Skill Qwen2.5-3B-Instruct ALFWorld GraphGPO es un checkpoint de politica (step 140) publicado por el usuario Marquis03, vinculado al proyecto G-Skill (Graph-Grounded Skill Evolution), un marco de aprendizaje por refuerzo para agentes desarrollado por el grupo XMUDeepLIT de la Universidad de Xiamen. El modelo parte de Qwen2.5-3B-Instruct y se entrena con el algoritmo GraphGPO sobre el entorno ALFWorld, un benchmark de tareas de manipulacion de objetos en texto que exige razonamiento secuencial y planificacion a varios pasos.

El modelo no es un asistente conversacional de proposito general, sino una politica especializada para agentes que resuelven tareas de ALFWorld. Su interes radica en que combina el ajuste por RL con un banco de grafos de habilidades persistentes (`skill_graphs.tar.gz`, 1674 grafos de tarea en el step 140) que actua como memoria estructurada de subtareas reutilizables, lo que le permite alcanzar un 87,9 % de exito medio en ALFWorld con cinco semillas.

Con 3.397 millones de parametros y licencia MIT, es un modelo pequeno y desplegable en hardware de consumo, pensado para investigacion en agentes y RL, no para produccion general. La relevancia actual viene del interes creciente en tecnicas de RL con memoria externa estructurada para agentes de multiples pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajustado con RL (GraphGPO) |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF en el repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (mas `skill_graphs.tar.gz` con 1674 grafos de habilidad) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2 con 3.397 millones de parametros, inicializado desde Qwen2.5-3B-Instruct. Sobre esa base se aplica un proceso de aprendizaje por refuerzo con el backend GraphGPO combinado con G-Skill. El entrenamiento se realiza durante 140 pasos, con lotes de 16 tareas y 8 rollouts por tarea. El resultado es un checkpoint de politica especializado en ALFWorld, no un modelo de instrucciones general.

La innovacion tecnica principal es el banco de habilidades congelado: 1674 grafos de tarea persistentes que codifican subtareas y sus dependencias, y que se cargan junto con los pesos para la evaluacion. GraphGPO emplea estos grafos como estructura de guia durante el RL, de modo que la politica aprende a componer habilidades reutilizables en lugar de resolver cada tarea desde cero. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto y razonamiento secuencial orientado a tareas de agente en ALFWorld.
- Planificacion a multiples pasos con descomposicion en subtareas guiada por grafos de habilidad.
- Ejecucion de acciones sobre el entorno ALFWorld (buscar, coger, limpiar, calentar, enfriar, colocar objetos).
- Razonamiento sobre objetos y ubicaciones en escenarios de texto.
- Integracion con el evaluador de G-Skill para cargar pesos y grafos de habilidad de forma conjunta.
- Capacidades conversacionales generales heredadas de Qwen2.5-3B-Instruct, aunque no son el objetivo del ajuste.
- No se documenta soporte de tool calling generico, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion en RL para agentes: usar el checkpoint como referencia reproducible del algoritmo GraphGPO en ALFWorld y comparar con la variante GRPO del mismo proyecto.
- Evaluacion de tecnicas de memoria estructurada: medir el efecto del banco de grafos de habilidad frente a politicas sin memoria externa en tareas de manipulacion.
- Reproduccion de resultados: ejecutar el evaluador de cinco semillas con `eval_alfworld.sh` para verificar el 87,9 % reportado.
- Base para nuevos entornos: partir de esta politica como inicializacion al aplicar GraphGPO a otros benchmarks de agentes textuales.
- Estudio de composicion de habilidades: analizar como se reutilizan los 1674 grafos en tareas de tipo Pick, Clean, Cool, Look, Heat y Pick2.
- Docencia y experimentacion en RL: modelo pequeno que cabe en GPU de consumo, adecuado para cursos y prototipos de agentes.
- Comparacion entre backbones: contrastar con la variante sobre Qwen3-4B-Instruct-2507 publicada en el mismo proyecto.

## Benchmarks y rendimiento

Resultados reportados en la model card para ALFWorld (media de cinco semillas):

| Tarea | Exito (%) |
|---|---|
| Pick | 88,6 |
| Clean | 92,6 |
| Cool | 90,4 |
| Look | 86,2 |
| Heat | 91,3 |
| Pick2 | 77,5 |
| **All** | **87,9 ± 0,9** |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numericas directas con otros modelos fuera del propio proyecto G-Skill.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: aproximadamente 6,8 GB solo para pesos, mas overhead de activaciones y cache KV.
- VRAM estimada en 8 bits: en torno a 3,5-4 GB; en 4 bits, en torno a 2-2,5 GB (cuantizacion no publicada en el repo, requeriria conversion propia).
- GPU recomendadas: A100, H100 o L40S para evaluacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 suficientes para inferencia en precision completa.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16, y en 6-8 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles; no se publican pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Benchmark | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G-Skill Qwen2.5-3B ALFWorld GraphGPO | 3,4 B | ALFWorld 87,9 % | no disponible | MIT | Hugging Face |
| G-Skill Qwen2.5-3B ALFWorld GRPO | 3,4 B | ALFWorld (no reportado aqui) | no disponible | MIT | Hugging Face |
| G-Skill Qwen3-4B ALFWorld GraphGPO | ~4 B | ALFWorld (no reportado aqui) | no disponible | no disponible | Hugging Face |
| Qwen2.5-3B-Instruct (base) | 3,1 B | sin RL especifico para ALFWorld | 32.768 tokens (segun Qwen) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo especializado: el ajuste esta orientado a ALFWorld y su rendimiento fuera de ese entorno no esta validado.
- Dependencia del banco de grafos: la evaluacion requiere cargar `skill_graphs.tar.gz` junto con los pesos; sin el, el comportamiento puede degradarse.
- Riesgo de alucinacion en tareas fuera de distribucion, comun en modelos de 3B.
- Sesgos: no documentados por el autor; hereda los sesgos de Qwen2.5-3B-Instruct.
- Idiomas: no se especifican; el entrenamiento en ALFWorld es en ingles.
- Licencia MIT permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct tiene su propia licencia Apache 2.0 que conviene revisar.
- No es un asistente conversacional de produccion: usarlo como tal daria resultados inferiores a la base sin ajustar.
- Contexto maximo no documentado en la model card; conviene verificar la configuracion de Qwen2.5 antes de usarlo con prompts largos.
- Checkpoint de investigacion (step 140): no hay garantias de estabilidad ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_ALFWorld_GraphGPO
- Paper (arXiv 2611.36935): https://arxiv.org/abs/2611.36935
- Repositorio GitHub: https://github.com/XMUDeepLIT/G-Skill
- Pagina del proyecto: https://xmudeeplit.github.io/G-Skill/
- Variante GRPO en ALFWorld: https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_ALFWorld_GRPO
- Variante GraphGPO en WebShop: https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_WebShop_GraphGPO
- Variante GraphGPO sobre Qwen3-4B en ALFWorld: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_ALFWorld_GraphGPO
- Dataset SFT de WebShop: https://huggingface.co/datasets/Marquis03/G-Skill_WebShop_SFT_Data
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
