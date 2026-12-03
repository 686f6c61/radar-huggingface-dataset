# Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_GraphGPO

## Resumen

G-Skill_Qwen3-4B-Instruct-2507_WebShop_GraphGPO es un checkpoint de política (step 140) publicado por el autor Marquis03 dentro del proyecto G-Skill, un marco de evolución de habilidades (skills) guiado por grafos para aprendizaje por refuerzo agéntico. El modelo parte del checkpoint SFT `Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_SFT`, que a su vez se inicializa desde Qwen3-4B-Instruct-2507, y se entrena con GraphGPO sobre el entorno WebShop, un benchmark de compra de productos en una tienda web simulada.

El modelo resuelve la tarea de navegación y compra en WebShop mediante un banco congelado de 2083 grafos de tareas persistentes (`skill_graphs.tar.gz`) que se cargan junto con los pesos. Según la model card, alcanza un WebShop Score de 91,6 ± 1,6 y una tasa de éxito del 83,4 ± 0,9 % en una evaluación de 5 semillas.

Es relevante para investigadores en RL agéntico porque demuestra cómo combinar SFT y GraphGPO con una memoria estructurada de habilidades congeladas, y porque se distribuye con licencia MIT, pesos safetensors y un evaluador reproducible en el repositorio G-Skill. El tamaño es de 4.411.424.256 parámetros (aproximadamente 4,4 mil millones) y el repo ocupa 8,8 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Instruct-2507, ajustado con GraphGPO) |
| Parámetros totales | 4.411.424.256 (4,4 mil millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones comunitarias no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (más `skill_graphs.tar.gz` con 2083 grafos de tareas) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3, concretamente sobre Qwen3-4B-Instruct-2507. El entrenamiento se estructura en dos fases: primero un ajuste supervisado (SFT) sobre 2.553 ejemplos de WebShop en formato Alpaca JSON (dataset `Marquis03/G-Skill_WebShop_SFT_Data`), y después un entrenamiento de refuerzo con GraphGPO más G-Skill.

El RL se ejecuta con 16 tareas por lote y 8 rollouts por tarea durante 140 pasos. La innovación central es el banco de habilidades congelado: 2083 grafos de tareas persistentes que se almacenan en `skill_graphs.tar.gz` y se cargan directamente sin extracción manual durante la evaluación. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset de RL ni si hubo RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional orientada a tareas agénticas.
- Navegación interactiva en entornos web simulados (WebShop): búsqueda de productos, filtrado por atributos y finalización de compras.
- Razonamiento multi-paso y planificación de acciones dentro de un episodio.
- Uso de un banco de habilidades estructurado como grafos de tareas persistentes (2083 grafos en el step 140).
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en RL agéntico: reproducir el pipeline SFT + GraphGPO sobre WebShop usando el evaluador de 5 semillas del repositorio G-Skill, comparando contra el checkpoint GRPO del mismo backbone.
- Evaluación de memoria estructurada de habilidades: analizar cómo el banco congelado de 2083 grafos afecta a la tasa de éxito frente a políticas sin memoria externa.
- Agentes de compra automatizada en entornos simulados: el modelo puede ejecutar episodios completos de búsqueda y compra en WebShop, útil como baseline para sistemas de recomendación o asistentes de e-commerce.
- Generación de datos sintéticos de trayectorias: usar el checkpoint para producir rollouts etiquetados que alimenten posteriores fases de SFT o RL en dominios similares.
- Benchmarking de frameworks de RL: servir como referencia de 4B parámetros para comparar GraphGPO con GRPO y otras variantes en tareas de decisión secuencial.
- Estudio de transferencia entre entornos: comparar este checkpoint WebShop con sus equivalentes ALFWorld del mismo autor para analizar la generalización del banco de habilidades.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| WebShop | Score (5 semillas) | 91,6 ± 1,6 |
| WebShop | Tasa de éxito (5 semillas) | 83,4 ± 0,9 % |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 9 GB solo para pesos, más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: aproximadamente 5 GB; en 4 bits: aproximadamente 3 GB (estimaciones a partir del número de parámetros; no confirmadas por el autor).
- GPU recomendadas: A100, H100 o L40S para evaluación completa con el evaluador de 5 semillas; RTX 4090 (24 GB) suficiente para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090 y GPUs con 12 GB o más en cuantización de 8 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp u Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WebShop Score | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G-Skill Qwen3-4B WebShop GraphGPO (este) | 4,4 B | no disponible | 91,6 ± 1,6 | MIT | Hugging Face |
| G-Skill Qwen3-4B WebShop GRPO | 4,4 B | no disponible | no disponible | MIT | Hugging Face |
| G-Skill Qwen2.5-3B WebShop GraphGPO | ~3 B | no disponible | no disponible | MIT | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4,4 B | no disponible | no disponible | no disponible en esta ficha | Hugging Face |

Los checkpoints GRPO y Qwen2.5-3B del mismo autor están listados en la model card, pero sus métricas no se incluyen en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en WebShop; su rendimiento fuera de ese entorno no está documentado y probablemente sea inferior al del Qwen3-4B-Instruct-2507 original.
- Requiere cargar `skill_graphs.tar.gz` junto con los pesos para reproducir los resultados; sin el banco de grafos el comportamiento puede degradarse.
- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen3 hereda los sesgos del modelo base, no evaluados aquí.
- Riesgo de alucinación: no cuantificado; en tareas agénticas puede generar acciones inválidas o seleccionar productos inexistentes.
- Limitaciones de contexto e idioma: no documentadas.
- Licencia MIT permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tiene su propia licencia que conviene verificar antes de desplegar en producción.
- Checkpoint intermedio (step 140): no es un modelo final pulido y su uso previsto es la investigación y la reproducción de resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_GraphGPO
- Modelo base SFT: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_SFT
- Checkpoint GRPO equivalente: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_GRPO
- Dataset SFT WebShop: https://huggingface.co/datasets/Marquis03/G-Skill_WebShop_SFT_Data
- Paper (arXiv): https://arxiv.org/abs/2611.36935
- Repositorio GitHub: https://github.com/XMUDeepLIT/G-Skill
- Página del proyecto: https://xmudeeplit.github.io/G-Skill/
