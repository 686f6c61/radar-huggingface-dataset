# Marquis03/G-Skill_Qwen2.5-3B-Instruct_WebShop_GRPO

## Resumen

G-Skill Qwen2.5-3B-Instruct WebShop GRPO es un checkpoint de política (step 140) resultante de aplicar el método G-Skill con aprendizaje por refuerzo GRPO sobre el modelo base Qwen2.5-3B-Instruct. Lo desarrolla el grupo XMUDeepLIT (Universidad de Xiamen) en el marco del trabajo "G-Skill: Graph-Grounded Skill Evolution for Agentic Reinforcement Learning". El modelo está especializado en la resolución de tareas del benchmark WebShop, un entorno de compra electrónica simulada en el que un agente debe navegar por un catálogo, consultar productos y ejecutar acciones de compra para satisfacer una instrucción en lenguaje natural.

La propuesta técnica combina el ajuste por refuerzo (GRPO) con un banco de grafos de habilidades persistente y congelado (`skill_graphs.tar.gz`, 2083 grafos de tarea en el step 140), que actúa como memoria estructurada de habilidades reutilizables durante el entrenamiento y la evaluación. El resultado reportado por el autor es una puntuación WebShop de 92,6 ± 2,0 y una tasa de éxito del 89,4 ± 2,0 % promediada sobre 5 semillas.

Se trata de un modelo de nicho: no es un asistente generalista, sino una política de agente entrenada para un entorno concreto. Su interés radica en que demuestra que un modelo de 3B parámetros, con el esquema adecuado de evolución de habilidades, puede alcanzar cotas altas en tareas agénticas de tipo WebShop, y sirve como referencia reproducible para investigar RL agéntico con grafos de habilidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajustado con GRPO + G-Skill |
| Parametros totales | 3.397.103.616 (3,4 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-3B-Instruct, no confirmada) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 6,8 GB, incluye `skill_graphs.tar.gz`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only denso de aproximadamente 3,4 mil millones de parámetros. Sobre esa base se aplica G-Skill, un esquema de evolución de habilidades guiado por grafos, combinado con GRPO (Group Relative Policy Optimization) como algoritmo de aprendizaje por refuerzo. El entrenamiento se realizó durante 140 pasos, con 16 tareas por lote y 8 rollouts por tarea, sobre el entorno WebShop.

La innovación principal es el banco de habilidades congelado: 2083 grafos de tarea persistentes que se generan y consolidan durante el entrenamiento y que el agente reutiliza como estructura de conocimiento para resolver nuevas instrucciones. El checkpoint publicado incluye tanto los pesos como el archivo `skill_graphs.tar.gz`, que el evaluador del repositorio G-Skill carga directamente sin extracción manual. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset de RL ni si hubo etapas adicionales de SFT o DPO más allá del ajuste del modelo base.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones, heredados de Qwen2.5-3B-Instruct.
- Ejecución de tareas agénticas multi-paso en el entorno WebShop: búsqueda, navegación por resultados, inspección de productos y acciones de compra.
- Razonamiento secuencial con planificación implícita guiada por grafos de habilidades.
- Uso de un banco de habilidades persistente (2083 grafos) como memoria estructurada reutilizable entre tareas.
- Soporte de tool calling / function calling: no documentado explícitamente para este checkpoint.
- Capacidades multilingües: no documentadas.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en RL agéntico: reproducir el pipeline G-Skill + GRPO sobre WebShop usando el evaluador del repositorio oficial, comparando contra las variantes GraphGPO y los backbones Qwen3-4B.
- Agentes de compra electrónica simulada: el modelo puede integrarse en entornos tipo WebShop para estudiar estrategias de búsqueda, filtrado y decisión de compra con recompensa verificable.
- Baseline para experimentos de memoria estructurada: sirve como referencia para medir el impacto de grafos de habilidades frente a políticas sin memoria externa.
- Evaluación de generalización en tareas de navegación web: útil para probar la transferencia de políticas entrenadas en WebShop a otros entornos de agente con acciones discretas.
- Prototipado de asistentes de atención al cliente con catálogo: aunque entrenado en WebShop, el patrón de consulta de productos y respuesta a instrucciones es trasladable a dominios de comercio con adaptación.
- Estudio de eficiencia de modelos pequeños en RL: permite analizar cuánto rendimiento agéntico se obtiene con 3,4 B parámetros frente a backbones de 4 B en las variantes Qwen3 publicadas por el mismo autor.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| WebShop | Score (5 semillas) | 92,6 ± 2,0 |
| WebShop | Success rate (5 semillas) | 89,4 ± 2,0 % |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas directas con los checkpoints hermanos (GraphGPO, Qwen3-4B) más allá de la existencia de esos artefactos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 7 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 10-12 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4-5 GB de pesos; en 4 bits, en torno a 2,5-3 GB (no se publican GGUF oficiales, habría que generarlos).
- GPU recomendadas: A100, H100 o L40S para evaluación completa con 5 semillas y múltiples rollouts; RTX 4090 o RTX 3090 suficientes para inferencia interactiva en BF16.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 y tarjetas con 12 GB o más en BF16; en 8 GB solo con cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); vLLM y llama.cpp no están documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Benchmark | Backend | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G-Skill Qwen2.5-3B WebShop GRPO (este) | 3,4 B | WebShop 92,6 / 89,4 % | GRPO + G-Skill | MIT | Hugging Face |
| G-Skill Qwen2.5-3B WebShop GraphGPO | 3,4 B | no disponible en la info | GraphGPO | MIT | Hugging Face |
| G-Skill Qwen3-4B WebShop GRPO | ~4 B | no disponible en la info | GRPO + G-Skill | no disponible en la info | Hugging Face |
| G-Skill Qwen3-4B WebShop GraphGPO | ~4 B | no disponible en la info | GraphGPO | no disponible en la info | Hugging Face |
| Qwen2.5-3B-Instruct (base) | 3,4 B | no evaluado en WebShop en la info | SFT/DPO de Qwen | Apache 2.0 (modelo base) | Hugging Face |

La comparativa numérica con los checkpoints hermanos no está publicada en la información disponible; solo se confirma su existencia y su backbone.

## Limitaciones y advertencias

- Modelo de nicho: entrenado específicamente para WebShop; su rendimiento fuera de ese entorno no está validado y probablemente sea limitado.
- Dependencia del banco de habilidades: la evaluación requiere cargar `skill_graphs.tar.gz` junto con los pesos; usar solo los safetensors sin los grafos puede degradar el rendimiento de forma significativa.
- Riesgo de alucinación en acciones: como política de agente, puede generar acciones inválidas o secuencias de compra incoherentes fuera de la distribución de entrenamiento.
- Idiomas y contexto: no se documentan idiomas soportados ni longitud de contexto efectiva tras el ajuste por RL.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct se distribuye bajo Apache 2.0; conviene revisar ambas licencias en producción.
- Sesgos: no se documentan análisis de sesgo; al derivar de Qwen2.5, hereda los sesgos del corpus original, no evaluados aquí.
- Reproducibilidad: los resultados reportados son media de 5 semillas con un evaluador concreto del repositorio G-Skill; variaciones en la configuración pueden alterar las cifras.
- Fecha del artefacto: el repositorio está fechado en 2026 y el paper asociado (arXiv 2611.36935) es posterior a la fecha de esta ficha; verificar su disponibilidad real antes de citarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_WebShop_GRPO
- Paper (arXiv): https://arxiv.org/abs/2611.36935
- Repositorio GitHub: https://github.com/XMUDeepLIT/G-Skill
- Página del proyecto: https://xmudeeplit.github.io/G-Skill/
- Checkpoint hermano ALFWorld GRPO: https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_ALFWorld_GRPO
- Checkpoint hermano ALFWorld GraphGPO: https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_ALFWorld_GraphGPO
- Checkpoint hermano WebShop GraphGPO: https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_WebShop_GraphGPO
- Checkpoint Qwen3-4B WebShop GRPO: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_GRPO
- Checkpoint Qwen3-4B WebShop GraphGPO: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_GraphGPO
- Dataset SFT WebShop: https://huggingface.co/datasets/Marquis03/G-Skill_WebShop_SFT_Data
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
