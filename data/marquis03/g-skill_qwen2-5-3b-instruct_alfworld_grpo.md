# Marquis03/G-Skill_Qwen2.5-3B-Instruct_ALFWorld_GRPO

## Resumen

G-Skill Qwen2.5-3B-Instruct ALFWorld GRPO es un checkpoint de política (step 140) resultado de aplicar el método G-Skill con GRPO sobre el modelo base Qwen2.5-3B-Instruct, desarrollado por Marquis03 en el marco del proyecto G-Skill (XMUDeepLIT). No es un modelo de propósito general: es un modelo especializado en razonamiento agéntico multi-paso dentro del entorno ALFWorld, un benchmark de tareas de manipulación doméstica en texto donde el agente debe navegar entre habitaciones, recoger y colocar objetos siguiendo instrucciones en lenguaje natural.

El modelo parte de la arquitectura transformer decoder-only de Qwen2.5-3B-Instruct (3.397 millones de parámetros, contexto nativo de 32.768 tokens) y se afina mediante aprendizaje por refuerzo (GRPO) con un banco de grafos de habilidades persistentes congelados (`skill_graphs.tar.gz`, 1.674 grafos de tareas en el step 140). La innovación central de G-Skill es "graph-grounded skill evolution": el agente reutiliza y evoluciona habilidades estructuradas como grafos en lugar de aprender cada tarea desde cero.

Su relevancia actual radica en que demuestra que un modelo de solo 3B parámetros, con el entrenamiento adecuado, alcanza un 83,4 ± 1,2 % de éxito en ALFWorld All, un resultado competitivo para tareas agénticas que normalmente requieren modelos mucho mayores. Es un artefacto de investigación reproducible, con evaluador de 5 semillas publicado, útil para estudiar RL agéntico y planificación simbólica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), afinado con GRPO + G-Skill |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Qwen2.5-3B-Instruct base: 32.768 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin GGUF publicado) |
| Idiomas soportados | no disponible (el modelo base Qwen2.5 soporta multilingue, pero no se documenta en esta ficha) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); incluye `skill_graphs.tar.gz` |
| Tamano del repo | 6,8 GB |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Benchmark de entrenamiento | ALFWorld |
| Backend de RL | GRPO + G-Skill |
| Pasos de entrenamiento | 140 (16 tareas/batch, 8 rollouts/tarea) |
| Banco de habilidades | 1.674 grafos persistentes de tarea (step 140) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-3B-Instruct, con atención causal estándar y 3.397 millones de parámetros. Sobre esta base se aplica un proceso de aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization), donde cada batch contiene 16 tareas y se generan 8 rollouts por tarea para estimar la ventaja relativa del grupo. El entrenamiento se detiene en el step 140, momento en el que se congela el banco de habilidades.

La innovación técnica de G-Skill es el uso de grafos de habilidades persistentes: 1.674 grafos de tarea que representan descomposiciones estructuradas de subobjetivos y se reutilizan entre episodios. Estos grafos se congelan tras el entrenamiento y se distribuyen junto con los pesos (`skill_graphs.tar.gz`), de modo que el evaluador los carga directamente sin extracción manual. El resultado es un agente que combina la política neuronal con una memoria simbólica de habilidades, lo que reduce el coste de aprendizaje por tarea y mejora la generalización dentro del entorno ALFWorld. No se documenta en la información disponible el volumen de tokens de entrenamiento ni la composición exacta del dataset más allá del propio benchmark.

## Capacidades

- Razonamiento agéntico multi-paso en entornos textuales de tipo ALFWorld (navegación entre habitaciones, recogida y colocación de objetos).
- Descomposición de instrucciones en lenguaje natural en secuencias de acciones de alto nivel.
- Planificación guiada por grafos de habilidades persistentes (skill graphs) reutilizables entre tareas.
- Ejecución de tareas de los seis tipos de ALFWorld: Pick, Clean, Cool, Look, Heat y Pick2.
- Generación de texto conversacional (heredada del modelo base Qwen2.5-3B-Instruct).
- Integración con el evaluador oficial de G-Skill para reproducir resultados con 5 semillas.
- No se documenta soporte de tool calling genérico, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación en RL agéntico: reproducir el experimento G-Skill con GRPO sobre ALFWorld usando el evaluador de 5 semillas y el banco de grafos incluido, para estudiar cómo evolucionan las habilidades estructuradas durante el entrenamiento.
- Baseline para comparativas de métodos de RL: servir como referencia GRPO frente a la variante GraphGPO del mismo proyecto y frente a otros backbones (Qwen3-4B-Instruct-2507) en ALFWorld y WebShop.
- Estudio de planificación simbólica-neuronal híbrida: analizar cómo los 1.674 grafos de habilidades persistentes se reutilizan entre episodios y qué subobjetivos concentran más fallos.
- Evaluación de generalización en entornos domésticos simulados: probar la política en variantes de ALFWorld o en entornos con distribución similar para medir la transferencia de habilidades.
- Docencia y divulgación: ejemplo reproducible y de bajo coste (3B parámetros) para explicar GRPO, ventaja de grupo y descomposición de tareas en cursos de aprendizaje por refuerzo.
- Punto de partida para fine-tuning en dominios agénticos propios: reutilizar los pesos y el pipeline de G-Skill como inicialización para entornos con estructura de grafos de tareas similar (por ejemplo, navegación web con WebShop).

## Benchmarks y rendimiento

Resultados publicados en la model card para ALFWorld (media de 5 semillas, step 140):

| Tarea | Tasa de exito (%) |
|---|---|
| Pick | 84,0 |
| Clean | 86,7 |
| Cool | 81,6 |
| Look | 76,9 |
| Heat | 85,0 |
| Pick2 | 83,3 |
| **ALFWorld All** | **83,4 ± 1,2** |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas directas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 7 GB solo para pesos (3.397 M parámetros × 2 bytes), más overhead de activaciones y KV cache; presupuesto práctico de 8-10 GB.
- En cuantización de 8 bits: aproximadamente 3,5-4 GB de pesos; en 4 bits, en torno a 2 GB de pesos (sin GGUF oficial publicado, requiere conversión manual).
- GPU recomendadas: A100 40/80 GB o H100 para evaluación de 5 semillas en paralelo; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia individual sin problemas; RTX 4060 Ti 16 GB o RTX 4070 12 GB también suficientes en fp16.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más en fp16, y en 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM y llama.cpp no están documentados oficialmente para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada. El evaluador oficial ejecuta 5 semillas sobre ALFWorld, lo que da una idea del coste de evaluación, pero no se publican métricas de latencia por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Benchmark | Resultado ALFWorld All | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G-Skill Qwen2.5-3B ALFWorld GRPO (este) | 3,4 B | ALFWorld | 83,4 ± 1,2 % | MIT | Hugging Face |
| G-Skill Qwen2.5-3B ALFWorld GraphGPO | 3,4 B | ALFWorld | no disponible en la informacion | MIT | Hugging Face |
| G-Skill Qwen3-4B-Instruct-2507 ALFWorld GRPO | ~4 B | ALFWorld | no disponible en la informacion | MIT (segun repo) | Hugging Face |
| Qwen2.5-3B-Instruct (base, sin RL) | 3,4 B | ALFWorld | no disponible en la informacion | Apache 2.0 (modelo base) | Hugging Face |

La comparativa numérica con el modelo base y con las variantes GraphGPO y Qwen3-4B no se incluye en la model card; para obtenerla es necesario ejecutar el evaluador oficial de G-Skill sobre cada checkpoint.

## Limitaciones y advertencias

- Modelo especializado: está entrenado exclusivamente para ALFWorld; su rendimiento fuera de ese entorno (u otros dominios agénticos) no está documentado y probablemente sea limitado.
- Dependencia del banco de grafos: el rendimiento de 83,4 % asume el uso de `skill_graphs.tar.gz` congelado en el step 140; sin él, el comportamiento del checkpoint puede degradarse de forma significativa.
- Sesgos: no se documentan análisis de sesgo, toxicidad ni evaluación de equidad en la información disponible; al derivar de Qwen2.5-3B-Instruct, hereda los sesgos del modelo base y de los datos de preentrenamiento.
- Alucinación: en tareas agénticas, el riesgo se manifiesta como acciones inválidas o planes que no corresponden al estado del entorno; el evaluador de ALFWorld penaliza estos casos, pero no hay un análisis específico publicado.
- Idiomas: no se documenta el soporte multilingüe del checkpoint afinado; el entrenamiento en ALFWorld es en inglés, por lo que el uso en castellano no está validado.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct se distribuye bajo Apache 2.0; conviene verificar la compatibilidad y las obligaciones de atribución al redistribuir.
- Reproducibilidad: los resultados son media de 5 semillas con el evaluador oficial; variaciones en versiones de librerías o en el hardware pueden alterar ligeramente las cifras.
- Fecha de creación (2026-11-26) y referencia arXiv 2611.36935: verificar que el paper y el repositorio estén accesibles antes de basar producción en ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_ALFWorld_GRPO
- Paper (arXiv): https://arxiv.org/abs/2611.36935
- Repositorio GitHub: https://github.com/XMUDeepLIT/G-Skill
- Página del proyecto: https://xmudeeplit.github.io/G-Skill/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Variante GraphGPO (ALFWorld): https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_ALFWorld_GraphGPO
- Variante GRPO (WebShop): https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_WebShop_GRPO
- Variante GraphGPO (WebShop): https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_WebShop_GraphGPO
- Variante GRPO (Qwen3-4B, ALFWorld): https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_ALFWorld_GRPO
- Variante GraphGPO (Qwen3-4B, ALFWorld): https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_ALFWorld_GraphGPO
- Dataset SFT WebShop: https://huggingface.co/datasets/Marquis03/G-Skill_WebShop_SFT_Data
- Checkpoint SFT WebShop (Qwen3-4B): https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_SFT
- Variante GRPO (Qwen3-4B WebShop SFT): https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_GRPO
- Variante GraphGPO (Qwen3-4B WebShop SFT): https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_GraphGPO
