# Marquis03/G-Skill_Qwen2.5-3B-Instruct_ALFWorld_GraphGPO

## Resumen

G-Skill_Qwen2.5-3B-Instruct_ALFWorld_GraphGPO es un checkpoint de politica (step 140) entrenado mediante aprendizaje por refuerzo agéntico con el algoritmo GraphGPO y el framework G-Skill sobre el entorno ALFWorld, partiendo del modelo base Qwen/Qwen2.5-3B-Instruct. Lo publica el usuario Marquis03 en el marco del proyecto G-Skill (XMUDeepLIT, Universidad de Xiamen) y se acompaña del artículo arXiv 2611.36935, "G-Skill: Graph-Grounded Skill Evolution for Agentic Reinforcement Learning".

El modelo resuelve tareas de manipulación de objetos en entornos domésticos simulados (ALFWorld) mediante razonamiento multi-paso y ejecución de acciones, apoyándose en un banco de grafos de habilidades congelado (`skill_graphs.tar.gz`, 1674 grafos de tarea persistentes en el step 140). Su relevancia radica en que demuestra que un modelo de 3.400 millones de parámetros, ajustado con RL agéntico y memoria estructurada de habilidades, alcanza un 87,9 ± 0,9 % de éxito medio en ALFWorld, un resultado competitivo en la categoría de agentes pequeños.

Arquitectura transformer decoder-only heredada de Qwen2.5-3B-Instruct, con 3.397.103.616 parámetros totales, pesos en safetensors (6,8 GB de repositorio) y licencia MIT. No es un modelo de propósito general: es un checkpoint especializado para evaluación e investigación en agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, heredada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.397.103.616 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; pesos publicados en safetensors (sin cuantizaciones oficiales) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 6,8 GB) + `skill_graphs.tar.gz` (1674 grafos de tarea) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de 3.397.103.616 parámetros, y se ajusta con el backend GraphGPO + G-Skill durante 140 pasos de entrenamiento, con 16 tareas por batch y 8 rollouts por tarea. El entrenamiento es de tipo RL agéntico sobre ALFWorld: el modelo emite acciones en un entorno textual de tareas domésticas (Pick, Clean, Cool, Look, Heat, Pick2) y recibe recompensa por éxito de la tarea.

La innovación técnica principal es el banco de habilidades congelado: 1674 grafos de tarea persistentes (`skill_graphs.tar.gz`) que el modelo consulta durante la inferencia y que el evaluador carga directamente sin extracción manual. GraphGPO (graph-grounded policy optimization) emplea estos grafos como memoria estructurada para guiar la política, a diferencia de la variante GRPO del mismo proyecto, que no usa grafos. El checkpoint se evalúa con 5 semillas en el repositorio G-Skill (XMUDeepLIT). No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases previas de SFT, DPO o RLHF sobre el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a agentes en entornos textuales.
- Ejecución de acciones en ALFWorld: tomar, limpiar, enfriar, mirar, calentar y tareas de dos objetos (Pick2).
- Uso de un banco de grafos de habilidades persistente (`skill_graphs.tar.gz`) como memoria de tareas, cargado por el evaluador de G-Skill.
- Soporte de tool calling / function calling: no disponible como capacidad explícita en la información proporcionada (las acciones son el formato de interacción del entorno ALFWorld).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales: especialización en agentes de manipulación doméstica simulada; no se documentan modo de pensamiento, visión ni audio.

## Casos de uso

- Investigación en RL agéntico: reproducción de los resultados de GraphGPO en ALFWorld con 5 semillas mediante `recipe/g_skill/scripts/eval_alfworld.sh`, usando el checkpoint y `skill_graphs.tar.gz` como referencia para comparar frente a la variante GRPO.
- Evaluación de memoria estructurada en agentes: análisis del efecto de 1674 grafos de tarea congelados sobre la tasa de éxito (87,9 ± 0,9 % global) frente a políticas sin grafo.
- Desarrollo de agentes domésticos simulados: punto de partida para transferir la política a entornos con acciones de tipo Pick, Clean, Cool, Look, Heat y Pick2.
- Benchmarking de modelos pequeños en tareas agénticas: línea base de 3.400 millones de parámetros para comparar con Qwen3-4B-Instruct-2507 en las variantes ALFWorld GRPO y GraphGPO del mismo proyecto.
- Experimentos de destilación de habilidades: uso de los grafos de tarea como datos estructurados para entrenar políticas más pequeñas o para estudiar la evolución de habilidades entre pasos de entrenamiento.
- Integración en pipelines de evaluación de agentes: el formato de checkpoint safetensors y el script de evaluación permiten incorporarlo a suites de CI de investigación con entornos ALFWorld.

## Benchmarks y rendimiento

| Modelo / variante | Benchmark | Metrica | Resultado |
|---|---|---|---|
| G-Skill Qwen2.5-3B-Instruct ALFWorld GraphGPO (este checkpoint) | ALFWorld All | Tasa de exito, 5 semillas | 87,9 ± 0,9 % |
| Igual, por subconjunto | Pick / Clean / Cool / Look / Heat / Pick2 | Tasa de exito | 88,6 / 92,6 / 90,4 / 86,2 / 91,3 / 77,5 % |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparativas numéricas frente a las variantes GRPO o a los modelos Qwen3-4B del mismo proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6,8 GB solo de pesos, más overhead de activaciones y KV cache; en la práctica, 8-10 GB para contextos moderados.
- En cuantización de 8 bits: alrededor de 3,4 GB de pesos; en 4 bits: alrededor de 1,7 GB (estimaciones a partir del tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en BF16.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más en BF16 y en tarjetas de 6-8 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada en el Hub) y el evaluador de G-Skill; no se documentan integraciones oficiales con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G-Skill Qwen2.5-3B-Instruct ALFWorld GraphGPO (este) | 3.397.103.616 | No disponible | ALFWorld All 87,9 ± 0,9 % | MIT | Hugging Face (601 descargas, 1 like) |
| G-Skill Qwen2.5-3B-Instruct ALFWorld GRPO | 3.397.103.616 (mismo backbone) | No disponible | No disponible en la informacion proporcionada | MIT (segun repositorio) | Hugging Face, Marquis03 |
| G-Skill Qwen3-4B-Instruct-2507 ALFWorld GraphGPO | Aprox. 4.000 millones (backbone Qwen3-4B) | No disponible | No disponible en la informacion proporcionada | No disponible | Hugging Face, Marquis03 |
| Qwen2.5-3B-Instruct (modelo base) | 3.397.103.616 | No disponible | No disponible en la informacion proporcionada | No disponible | Hugging Face, Qwen |

La comparativa numérica entre variantes no está publicada en la información disponible; solo se conoce el resultado de este checkpoint en ALFWorld.

## Limitaciones y advertencias

- Especialización estrecha: el checkpoint está ajustado para ALFWorld y no se garantiza su comportamiento en tareas generales de texto, código o matemáticas fuera de ese entorno.
- Dependencia del banco de grafos: la evaluación requiere cargar `skill_graphs.tar.gz` junto con los pesos; sin los grafos, el rendimiento puede degradarse y no se documenta el resultado de la política sin ellos.
- Sesgos conocidos: no disponibles en la información proporcionada; al heredar Qwen2.5-3B-Instruct, arrastra los sesgos del modelo base, no evaluados en la model card.
- Riesgo de alucinación: no evaluado en la información disponible; en entornos agénticos, las acciones inválidas o fuera de vocabulario pueden provocar fallos de tarea.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados en la información proporcionada.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct tiene su propia licencia que debe verificarse antes de uso en producción.
- Caveat de producción: es un checkpoint de investigación (step 140 de RL) con 601 descargas y 1 like; no hay garantías de estabilidad ni soporte, y el evaluador oficial es el repositorio G-Skill, no una librería de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_ALFWorld_GraphGPO
- Articulo arXiv: https://arxiv.org/abs/2611.36935
- Repositorio GitHub G-Skill: https://github.com/XMUDeepLIT/G-Skill
- Pagina del proyecto: https://xmudeeplit.github.io/G-Skill/
- Variante GRPO ALFWorld: https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_ALFWorld_GRPO
- Variante GraphGPO WebShop: https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_WebShop_GraphGPO
- Variante Qwen3-4B ALFWorld GraphGPO: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_ALFWorld_GraphGPO
- Dataset SFT WebShop: https://huggingface.co/datasets/Marquis03/G-Skill_WebShop_SFT_Data
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
