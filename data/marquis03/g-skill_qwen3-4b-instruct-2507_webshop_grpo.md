# Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_GRPO

## Resumen

G-Skill Qwen3-4B-Instruct-2507 WebShop GRPO es un checkpoint de política (step 140) resultante de aplicar aprendizaje por refuerzo con GRPO sobre un ajuste fino supervisado previo del modelo Qwen3-4B-Instruct-2507. Lo desarrolla el grupo XMUDeepLIT (Universidad de Xiamen) en el marco del trabajo G-Skill, orientado a la evolución de habilidades (skills) para agentes entrenados con RL en entornos interactivos. El modelo está especializado en la tarea WebShop, un entorno de compra en línea simulado donde el agente debe navegar, buscar productos y completar pedidos.

La relevancia del modelo no reside tanto en sus capacidades generales (heredadas del backbone Qwen3 de 4B), sino en que acompaña a un banco de grafos de habilidades persistentes congelados (`skill_graphs.tar.gz`, 2083 grafos de tarea en el step 140) que se usan junto con el checkpoint para obtener el rendimiento reportado: una puntuación WebShop de 86,7 ± 1,5 y una tasa de éxito del 74,7 ± 2,8 % en una evaluación de 5 semillas. Es, por tanto, un artefacto de investigación reproducible más que un modelo de propósito general.

El checkpoint tiene 4.411.424.256 parámetros en safetensors, se distribuye bajo licencia MIT y requiere la infraestructura del repositorio G-Skill para su evaluación completa, ya que el grafo de habilidades es parte integral del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (más `skill_graphs.tar.gz` como artefacto auxiliar) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de aproximadamente 4,4 mil millones de parámetros. Sobre ese backbone se aplicó primero un ajuste fino supervisado (SFT) con el dataset WebShop SFT Data (2.553 ejemplos en formato Alpaca JSON), que dio lugar al checkpoint intermedio `G-Skill_Qwen3-4B-Instruct-2507_WebShop_SFT`. Sobre ese checkpoint se ejecutó un entrenamiento de RL con GRPO combinado con el mecanismo G-Skill, durante 140 pasos, con 16 tareas por lote y 8 rollouts por tarea.

La innovación técnica central es el uso de un banco de grafos de habilidades persistentes y congelados: durante el entrenamiento se construyen 2083 grafos de tarea que se reutilizan en la evaluación, de modo que el agente combina la política del modelo con el conocimiento estructurado acumulado en el grafo. El número de tokens de entrenamiento, la composición exacta del dataset de RL y los detalles de la función de recompensa no se especifican en la información disponible. El backend de RL es GRPO estándar (no GraphGPO, que corresponde a otro checkpoint de la misma familia).

## Capacidades

- Generación de texto conversacional en el contexto de tareas agénticas de compra en línea (WebShop).
- Razonamiento multi-paso en entornos interactivos: el agente ejecuta acciones de búsqueda, selección de producto y finalización de pedido.
- Ejecución de políticas de agente guiadas por grafos de habilidades persistentes (skill graphs) suministrados como artefacto externo.
- Soporte de tool calling / function calling: no confirmado en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (thinking mode, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Investigación en RL para agentes: reproducir el experimento G-Skill sobre WebShop con el checkpoint y el grafo congelado para validar los resultados reportados (86,7 de score, 74,7 % de éxito).
- Evaluación comparativa de algoritmos de RL agéntico: contrastar GRPO frente a GraphGPO usando los checkpoints hermanos de la misma familia y el mismo entorno.
- Estudio de la evolución de habilidades: analizar cómo los 2083 grafos de tarea del step 140 influyen en el comportamiento del agente frente al checkpoint SFT de partida.
- Desarrollo de entornos de compra simulados: usar el modelo como referencia de política entrenada para probar nuevas recompensas o dinámicas del entorno WebShop.
- Generación de trayectorias para destilación: extraer rollouts del agente entrenado para construir datasets de comportamiento en tareas de navegación de productos.
- Docencia y experimentación con RLHF/RL: servir de ejemplo reproducible de pipeline SFT → GRPO con artefactos auxiliares en un modelo de 4B que cabe en hardware modesto.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| WebShop (5 semillas) | Score | 86,7 ± 1,5 |
| WebShop (5 semillas) | Success rate | 74,7 ± 2,8 % |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 9 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica 12-16 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: aproximadamente 5-6 GB; en 4 bits: alrededor de 3-4 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para evaluación completa con el evaluador de 5 semillas y generación de rollouts; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia en BF16.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más en BF16, y en 8-12 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada); el pipeline de evaluación oficial usa el repositorio G-Skill con `eval_webshop.sh`. Compatibilidad con vLLM, llama.cpp, Ollama o TGI no está confirmada en la información disponible, aunque el tag `text-generation-inference` sugiere compatibilidad con TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Benchmark | Backend RL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G-Skill Qwen3-4B WebShop GRPO (este) | 4,41 B | WebShop | GRPO | MIT | Hugging Face |
| G-Skill Qwen3-4B WebShop GraphGPO | 4,41 B (backbone) | WebShop | GraphGPO | MIT (segun repo hermano) | Hugging Face |
| G-Skill Qwen3-4B ALFWorld GRPO | 4,41 B (backbone) | ALFWorld | GRPO | MIT (segun repo hermano) | Hugging Face |
| G-Skill Qwen2.5-3B WebShop GRPO | ~3 B (backbone) | WebShop | GRPO | MIT (segun repo hermano) | Hugging Face |

No se dispone de resultados numéricos de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Modelo especializado: su política está entrenada para WebShop; el rendimiento fuera de ese entorno no está validado.
- Dependencia del artefacto `skill_graphs.tar.gz`: sin el grafo de habilidades congelado, los resultados reportados no son reproducibles.
- Sesgos conocidos: no documentados en la información disponible; al heredar el backbone Qwen3, puede arrastrar los sesgos de sus datos de preentrenamiento.
- Riesgo de alucinación: presente como en cualquier modelo generativo; en tareas agénticas puede producir acciones inválidas en el entorno.
- Limitaciones de contexto e idioma: no documentadas; los idiomas soportados no se especifican.
- Licencia MIT: permite uso comercial, pero el modelo es un artefacto de investigación sin garantías de robustez en producción.
- El checkpoint corresponde al step 140 de un entrenamiento concreto; no se documentan curvas de aprendizaje ni estabilidad más allá de la evaluación de 5 semillas.

## Enlaces

- Hugging Face: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_GRPO
- Paper (arXiv): https://arxiv.org/abs/2611.36935
- Repositorio GitHub: https://github.com/XMUDeepLIT/G-Skill
- Página del proyecto: https://xmudeeplit.github.io/G-Skill/
- Checkpoint SFT base: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_SFT
- Dataset SFT WebShop: https://huggingface.co/datasets/Marquis03/G-Skill_WebShop_SFT_Data
- Checkpoint hermano GraphGPO WebShop: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_GraphGPO
- Checkpoint hermano ALFWorld GRPO: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_ALFWorld_GRPO
