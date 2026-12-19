# Marquis03/G-Skill_Qwen2.5-3B-Instruct_ALFWorld_GRPO

## Resumen

G-Skill_Qwen2.5-3B-Instruct_ALFWorld_GRPO es un checkpoint de politica (paso 140) obtenido mediante aprendizaje por refuerzo con GRPO sobre el modelo base Qwen/Qwen2.5-3B-Instruct, entrenado especificamente para el entorno de agentes ALFWorld dentro del marco G-Skill. Lo publica el autor Marquis03 (grupo XMUDeepLIT) como parte del proyecto G-Skill: Graph-Grounded Skill Evolution for Agentic Reinforcement Learning (arXiv:2611.36935).

El modelo resuelve tareas de manipulacion de objetos en entornos de texto estructurado (ALFWorld) mediante razonamiento multi-paso y uso de una biblioteca de grafos de habilidades congelada (skill_graphs.tar.gz, 1674 grafos persistentes en el paso 140). Su relevancia radica en que demuestra que un modelo de 3.397 millones de parametros puede alcanzar un 83,4 ± 1,2 % de exito medio en ALFWorld con solo 140 pasos de RL, lo que lo convierte en una referencia compacta y reproducible para investigacion en agentes.

Arquitectura transformer densa heredada de Qwen2.5-3B-Instruct, con 3.397.103.616 parametros totales, licencia MIT y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (Qwen2, heredada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | safetensors (tamano del repo: 6,8 GB) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen2.5-3B-Instruct, un transformer denso de 3.397 millones de parametros, y se ajusta mediante GRPO (Group Relative Policy Optimization) combinado con el mecanismo G-Skill. El entrenamiento se realizo durante 140 pasos, con lotes de 16 tareas y 8 rollouts por tarea. El resultado es un checkpoint de politica (paso 140) acompanado de una biblioteca congelada de 1674 grafos de habilidades persistentes (skill_graphs.tar.gz), que actua como memoria estructurada de habilidades reutilizables durante la resolucion de tareas.

La innovacion principal es el enfoque G-Skill, que acopla la evolucion de grafos de habilidades al bucle de RL: el agente no solo aprende una politica, sino que construye y reutiliza grafos de tareas que guian la planificacion. El modelo se evalua en ALFWorld, un benchmark de tareas domesticas textuales (Pick, Clean, Cool, Look, Heat, Pick2) que exige razonamiento multi-paso y acciones sobre objetos. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el dataset de RL utilizado.

## Capacidades

- Razonamiento multi-paso orientado a tareas de agentes en entornos textuales (ALFWorld).
- Planificacion y ejecucion de secuencias de acciones sobre objetos (recoger, limpiar, enfriar, calentar, examinar, etc.).
- Uso de una biblioteca externa de grafos de habilidades (skill_graphs.tar.gz) cargada por el evaluador de G-Skill.
- Generacion de texto en el formato de instrucciones de Qwen2.5-3B-Instruct (heredada del modelo base).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (depende del modelo base; no verificado en este checkpoint).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode), vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en aprendizaje por refuerzo para agentes: el checkpoint sirve como referencia reproducible para comparar GRPO con G-Skill frente a GraphGPO en ALFWorld, con un evaluador de 5 semillas ya publicado.
- Reproduccion de resultados de ALFWorld: cargando los pesos safetensors y skill_graphs.tar.gz en el repositorio G-Skill, se puede ejecutar el evaluador de 5 semillas y verificar el 83,4 ± 1,2 % reportado.
- Punto de partida para fine-tuning en entornos domesticos textuales: al ser un modelo de 3.397 millones de parametros con licencia MIT, es viable adaptarlo a otros entornos de agente con requisitos de hardware modestos.
- Agentes de manipulacion de objetos en simuladores de texto: el modelo puede usarse en entornos ALFWorld-like para tareas de Pick, Clean, Cool, Look, Heat y Pick2, con una tasa de exito media del 83,4 %.
- Estudio de bibliotecas de habilidades reutilizables: los 1674 grafos de habilidades permiten analizar como se reutiliza el conocimiento estructurado en tareas secuenciales.
- Comparacion de algoritmos de RL para agentes: sirve como linea base GRPO frente a la variante GraphGPO del mismo proyecto.
- Docencia y experimentacion en RL aplicado a LLM: el tamano (3B) y la licencia MIT facilitan su uso en cursos y practicas con GPU de gama media.

## Benchmarks y rendimiento

Resultados de evaluacion en ALFWorld (5 semillas, checkpoint paso 140):

| Tarea ALFWorld | Exito (%) |
|---|---|
| Pick | 84,0 |
| Clean | 86,7 |
| Cool | 81,6 |
| Look | 76,9 |
| Heat | 85,0 |
| Pick2 | 83,3 |
| **All (media)** | **83,4 ± 1,2** |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 6,8 GB de pesos, mas overhead de activaciones y contexto (estimacion orientativa, no confirmada en la informacion proporcionada).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, una RTX 3090 o RTX 4090 (24 GB) es suficiente en BF16, y una RTX 4080/4070 Ti (12-16 GB) lo seria en cuantizacion de 8 bits.
- Cabe en GPU de consumo: si, en GPUs con al menos 8-12 GB segun cuantizacion (estimacion orientativa).
- Opciones de despliegue: transformers (libreria declarada en el Hub); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion proporcionada.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Nota: la evaluacion oficial requiere ademas cargar skill_graphs.tar.gz y usar el evaluador del repositorio G-Skill.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Benchmark | Backend | Licencia |
|---|---|---|---|---|---|
| G-Skill_Qwen2.5-3B-Instruct_ALFWorld_GRPO (este) | Qwen2.5-3B-Instruct | 3.397 M | ALFWorld | GRPO | MIT |
| G-Skill_Qwen2.5-3B-Instruct_ALFWorld_GraphGPO | Qwen2.5-3B-Instruct | 3.397 M | ALFWorld | GraphGPO | MIT (mismo proyecto) |
| G-Skill_Qwen3-4B-Instruct-2507_ALFWorld_GRPO | Qwen3-4B-Instruct-2507 | no disponible | ALFWorld | GRPO | MIT (mismo proyecto) |
| G-Skill_Qwen3-4B-Instruct-2507_ALFWorld_GraphGPO | Qwen3-4B-Instruct-2507 | no disponible | ALFWorld | GraphGPO | MIT (mismo proyecto) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, salvo que pertenecen al mismo proyecto y comparten benchmark (ALFWorld) y licencia MIT. No se han identificado alternativas externas comparables con datos verificables en la informacion disponible.

## Limitaciones y advertencias

- Modelo especializado en ALFWorld: su rendimiento fuera de ese entorno o de tareas de agentes textuales no esta verificado.
- Dependencia de skill_graphs.tar.gz: la evaluacion oficial requiere cargar la biblioteca de grafos de habilidades; sin ella, el comportamiento puede degradarse.
- Sesgos conocidos: no disponible en la informacion proporcionada; hereda los del modelo base Qwen2.5-3B-Instruct.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; en tareas de agente, las acciones invalidas pueden provocar fallos de episodio.
- Limitaciones de contexto e idioma: no disponible en la informacion proporcionada (los idiomas del modelo base no se detallan en esta ficha).
- Restricciones de licencia: MIT, permite uso comercial con atribucion; no se indican restricciones adicionales.
- Caveat de produccion: es un checkpoint de investigacion (paso 140) orientado a evaluacion en benchmark, no a despliegue generalista; el tamano del repo (6,8 GB) incluye los grafos de habilidades ademas de los pesos.
- No se han publicado datos de cuantizacion ni de latencia, por lo que el despliegue en produccion requeriria validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_ALFWorld_GRPO
- Paper (arXiv): https://arxiv.org/abs/2611.36935
- Repositorio GitHub G-Skill: https://github.com/XMUDeepLIT/G-Skill
- Pagina del proyecto: https://xmudeeplit.github.io/G-Skill/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Variante GraphGPO en ALFWorld: https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_ALFWorld_GraphGPO
- Variante GRPO en WebShop: https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_WebShop_GRPO
- Variante GraphGPO en WebShop: https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_WebShop_GraphGPO
- Variante GRPO con Qwen3-4B en ALFWorld: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_ALFWorld_GRPO
- Variante GraphGPO con Qwen3-4B en ALFWorld: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_ALFWorld_GraphGPO
- Dataset SFT WebShop: https://huggingface.co/datasets/Marquis03/G-Skill_WebShop_SFT_Data
- Checkpoint SFT WebShop: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_SFT
- Variante GRPO WebShop con Qwen3-4B: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_GRPO
- Variante GraphGPO WebShop con Qwen3-4B: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_GraphGPO
