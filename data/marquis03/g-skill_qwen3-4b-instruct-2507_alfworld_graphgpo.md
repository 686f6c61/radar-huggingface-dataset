# Marquis03/G-Skill_Qwen3-4B-Instruct-2507_ALFWorld_GraphGPO

## Resumen

G-Skill Qwen3-4B-Instruct-2507 ALFWorld GraphGPO es un checkpoint de politica (step 140) obtenido mediante aprendizaje por refuerzo agéntico sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Lo publica el usuario Marquis03 en el contexto del proyecto G-Skill (GraphGPO), un metodo de evolucion de habilidades ancladas en grafos para RL agéntico, desarrollado por investigadores de la Universidad de Xiamen (XMUDeepLIT) y colaboradores, con paper asociado (arXiv:2611.36935).

El modelo esta especializado en la resolucion de tareas del benchmark ALFWorld, un entorno de tareas domesticas textuales de tipo textworld donde el agente debe navegar, recoger, calentar, enfriar, limpiar y colocar objetos siguiendo instrucciones en lenguaje natural. La innovacion clave es el uso de un banco congelado de 1668 grafos de tareas persistentes (`skill_graphs.tar.gz`) que se combinan con el checkpoint para guiar la politica durante la evaluacion.

Es relevante porque demuestra que un modelo de 4.4B parametros, ajustado con GraphGPO durante 140 pasos (16 tareas por lote, 8 rollouts por tarea), alcanza un 91,9 ± 1,1% de exito medio en ALFWorld en una evaluacion de 5 semillas, con resultados especialmente altos en Pick (96,6%), Look (100,0%) y Clean (94,8%). El repo pesa 8,8 GB e incluye pesos safetensors y el archivo de grafos de habilidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), decoder-only, fine-tuning con RL agéntico (GraphGPO) |
| Parametros totales | 4.411.424.256 (~4,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas en el repo) |
| Idiomas soportados | no disponible (heredados del modelo base Qwen3-4B-Instruct-2507, no declarados explicitamente) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) + `skill_graphs.tar.gz` |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Backend de RL | GraphGPO + G-Skill |
| Pasos de entrenamiento | 140 (16 tareas/lote, 8 rollouts/tarea) |
| Banco de habilidades congelado | 1668 grafos de tareas persistentes en step 140 |
| Tamano del repo | 8,8 GB |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de ~4,4B parametros de la familia Qwen3, y se ajusta mediante GraphGPO, una variante de optimizacion de politica con recompensas de grupo (familia GRPO) aumentada con grafos de habilidades persistentes. El entrenamiento se realiza sobre el entorno ALFWorld con 140 pasos, 16 tareas por lote y 8 rollouts por tarea, lo que suma 17.920 trayectorias de entrenamiento aproximadamente.

La innovacion tecnica del metodo G-Skill es la evolucion de un banco de grafos de tareas (skill graphs) que se congela al final del entrenamiento (1668 grafos en el step 140) y se carga junto con los pesos durante la evaluacion. Este banco actua como memoria estructurada de habilidades reutilizables, guiando la politica en la resolucion de tareas sin necesidad de reentrenar. No se dispone de informacion detallada sobre la composicion del dataset de RL, la presencia de RLHF/DPO adicional o innovaciones de atencion especificas; los datos disponibles se limitan a la configuracion de RL descrita.

## Capacidades

- Generacion de texto y razonamiento en el dominio de tareas domesticas de ALFWorld (navegacion, manipulacion de objetos, acciones de pick, clean, cool, look, heat y pick2).
- Ejecucion de politicas agénticas multi-paso en entornos textuales: el modelo produce acciones secuenciales guiadas por el banco de grafos de habilidades.
- Seguimiento de instrucciones en lenguaje natural típicas de ALFWorld (por ejemplo, "coloca la taza limpia en la encimera").
- Integracion con el banco de skill graphs (`skill_graphs.tar.gz`) como componente externo de memoria de habilidades.
- Capacidades heredadas del modelo base Qwen3-4B-Instruct-2507 (generacion de texto general, codigo, matematicas) potencialmente degradadas por el ajuste especifico de dominio; no se documentan en la model card.
- Soporte de tool calling / function calling: no disponible de forma explicita en la model card; heredado del base si el fine-tuning no lo elimina.
- Capacidades multilingues: no disponible (no declaradas).
- Modo thinking / vision / audio: no disponible.

## Casos de uso

- Evaluacion y reproduccion de resultados de investigacion en ALFWorld: cargar el checkpoint junto con `skill_graphs.tar.gz` y ejecutar el evaluador de 5 semillas del repositorio G-Skill para reproducir el 91,9% de exito medio. Es el uso principal previsto por los autores.
- Investigacion en RL agéntico con grafos de habilidades: usar este checkpoint como punto de partida o referencia para comparar GraphGPO frente a GRPO y otras variantes en entornos textuales.
- Desarrollo de agentes para entornos simulados de tareas domesticas: el modelo puede servir como politica base en entornos textworld o simuladores de hogar para experimentar con planificacion de acciones secuenciales.
- Benchmarking de metodos de evolucion de habilidades: el banco de 1668 grafos congelados permite estudiar como la estructura de grafos afecta el rendimiento por subtarea (Pick, Clean, Cool, Look, Heat, Pick2).
- Fine-tuning posterior sobre dominios relacionados: al estar bajo licencia MIT y con pesos safetensors, se puede reentrenar sobre otros entornos agénticos (por ejemplo, WebShop, para el que existen checkpoints hermanos en la misma familia).
- Generacion de datos sinteticos de trayectorias agénticas: ejecutar el modelo en ALFWorld para recolectar rollouts etiquetados y construir datasets de SFT o RL para modelos mas pequenos.
- Educacion y demos de agentes RL: por su tamano (4,4B) y licencia permisiva, es adecuado para demostraciones en entornos academicos con una sola GPU consumer.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion de 5 semillas en ALFWorld, step 140):

| Tarea | Exito (%) |
|---|---|
| ALFWorld All | 91,9 ± 1,1 |
| Pick | 96,6 |
| Clean | 94,8 |
| Cool | 78,4 |
| Look | 100,0 |
| Heat | 86,3 |
| Pick2 | 95,0 |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparativas numericas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 9-10 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda al menos 12-16 GB.
- VRAM estimada con cuantizacion de 8 bits: ~5-6 GB; con 4 bits: ~3-4 GB (cuantizaciones no publicadas en el repo, pero aplicables con herramientas estandar sobre safetensors).
- GPU recomendadas para evaluacion completa: A100 40GB, H100 80GB o RTX 4090 24GB para inferencia en bf16; GPUs consumer de 16 GB (RTX 4080, RTX 4060 Ti 16GB) son suficientes en cuantizacion 8 bits.
- Cabe en GPU consumer: si, en RTX 4090, RTX 4080, RTX 3090 y similares con >=16 GB en bf16, o en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada en el repo); vLLM, llama.cpp, Ollama y TGI no estan documentados para este checkpoint, aunque al ser safetensors de Qwen3 son compatibles con las herramientas habituales previa conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota: la evaluacion requiere ademas cargar `skill_graphs.tar.gz` (1668 grafos) junto con los pesos; el repo completo ocupa 8,8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G-Skill Qwen3-4B-Instruct-2507 ALFWorld GraphGPO (este) | ~4,4B | no disponible | 91,9 ± 1,1% (5 semillas) | MIT | Hugging Face |
| G-Skill Qwen3-4B-Instruct-2507 ALFWorld GRPO | ~4,4B | no disponible | no disponible en esta ficha | MIT | Hugging Face (Marquis03) |
| G-Skill Qwen2.5-3B-Instruct ALFWorld GraphGPO | ~3B | no disponible | no disponible en esta ficha | MIT | Hugging Face (Marquis03) |
| G-Skill Qwen2.5-3B-Instruct ALFWorld GRPO | ~3B | no disponible | no disponible en esta ficha | MIT | Hugging Face (Marquis03) |

Los checkpoints hermanos de la misma familia (GRPO y GraphGPO sobre Qwen2.5-3B y Qwen3-4B, y las variantes WebShop) permiten comparar directamente el efecto de GraphGPO frente a GRPO y del backbone Qwen3-4B frente a Qwen2.5-3B, aunque los resultados numericos de esos checkpoints no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el checkpoint esta ajustado exclusivamente para ALFWorld; su rendimiento fuera de ese dominio (generacion general, codigo, matematicas) no esta documentado y puede estar degradado respecto al modelo base.
- Dependencia del banco de grafos: la evaluacion requiere cargar `skill_graphs.tar.gz`; usar solo los pesos safetensors sin los grafos puede reducir el rendimiento de forma significativa, ya que el metodo G-Skill se apoya en ellos.
- Tarea Cool con rendimiento mas bajo (78,4%), lo que indica debilidad relativa en subtareas de enfriamiento de objetos.
- Sesgos conocidos: no disponibles en la informacion proporcionada; heredados potencialmente del modelo base Qwen3-4B-Instruct-2507.
- Riesgo de alucinacion: no evaluado en la model card; en entornos agénticos, las acciones invalidas o inexistentes pueden provocar fallos de tarea.
- Limitaciones de contexto e idioma: no declaradas; el modelo esta entrenado sobre instrucciones en ingles de ALFWorld, por lo que el soporte multilingue no esta garantizado.
- Restricciones de licencia: MIT, permite uso comercial y modificacion con atribucion; no obstante, el uso comercial en produccion fuera de ALFWorld no esta validado.
- Caveat de produccion: es un checkpoint de investigacion (step 140 de un entrenamiento de RL), no un modelo afinado para despliegue general; se recomienda validar en el entorno objetivo antes de usarlo en sistemas reales.
- No se documentan cuantizaciones oficiales ni recetas de despliegue en vLLM/Ollama/TGI.

## Enlaces

- Hugging Face: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_ALFWorld_GraphGPO
- Paper (arXiv): https://arxiv.org/abs/2611.36935
- Repositorio GitHub del proyecto: https://github.com/XMUDeepLIT/G-Skill
- Pagina del proyecto: https://xmudeeplit.github.io/G-Skill/
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Checkpoint hermano (Qwen3-4B ALFWorld GRPO): https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_ALFWorld_GRPO
- Checkpoint hermano (Qwen2.5-3B ALFWorld GraphGPO): https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_ALFWorld_GraphGPO
- Checkpoint hermano (Qwen2.5-3B ALFWorld GRPO): https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_ALFWorld_GRPO
- Checkpoint hermano (Qwen2.5-3B WebShop GRPO): https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_WebShop_GRPO
- Checkpoint hermano (Qwen2.5-3B WebShop GraphGPO): https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_WebShop_GraphGPO
- Checkpoint hermano (Qwen3-4B WebShop SFT): https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_SFT
- Checkpoint hermano (Qwen3-4B WebShop GRPO): https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_GRPO
- Checkpoint hermano (Qwen3-4B WebShop GraphGPO): https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_GraphGPO
- Dataset SFT WebShop: https://huggingface.co/datasets/Marquis03/G-Skill_WebShop_SFT_Data
