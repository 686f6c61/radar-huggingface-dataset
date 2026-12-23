# mopdEvaluation/Qwen3.5-2B-GRPO-WebShop

## Resumen

Qwen3.5-2B-GRPO-WebShop es un ajuste fino del modelo base Qwen/Qwen3.5-2B publicado por el grupo mopdEvaluation como parte del proyecto MOPD-Bench (Benchmarking Multi-Teacher On-Policy Distillation for Practical Capability Consolidation). El modelo se ha entrenado mediante Group Relative Policy Optimization (GRPO), una técnica de aprendizaje por refuerzo, para especializarse como agente interactivo en el dominio WebShop, un entorno de compras simuladas con conversaciones de hasta 15 turnos.

Su función principal dentro del proyecto no es el despliegue directo como asistente general, sino servir como "profesor" congelado especializado en WebShop para destilar sus capacidades en un estudiante Qwen3.5-2B que consolide seis dominios distintos. Forma parte de una suite de 18 profesores GRPO que cubre tres escalas (2B, 4B y 9B) y seis dominios: matemáticas, generación de código, seguimiento de instrucciones, ALFWorld, WebShop y Search-QA.

El modelo se publica bajo licencia Apache 2.0, en formato safetensors compatible con transformers y vLLM, y su relevancia radica en que documenta una metodología reproducible de destilación on-policy multi-profesor aplicada a agentes conversacionales multi-turno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento del Hub no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles (pesos publicados en safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 4.6 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ajusta mediante Group Relative Policy Optimization (GRPO), un algoritmo de aprendizaje por refuerzo que compara respuestas dentro de un grupo para estimar la ventaja relativa de cada una sin necesidad de un crítico separado. El entrenamiento se realiza sobre el entorno WebShop, que incluye un catálogo de 1.000 productos con índice Lucene y un conjunto de objetivos (Goal IDs 500-6909) para la fase de entrenamiento. La evaluación in-domain se realiza sobre 128 objetivos fijos (Goal IDs 0-499).

El dominio objetivo es la interacción multi-turno de hasta 15 turnos en un entorno de compras, lo que exige al modelo mantener el estado de la tarea, emitir acciones sobre el catálogo y decidir cuándo finalizar. La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni innovaciones técnicas concretas más allá del propio algoritmo GRPO y el papel del modelo como profesor congelado en el pipeline de destilación MOPD-Bench.

## Capacidades

- Generación de texto y conversación multi-turno orientada a tareas de agente.
- Interacción agéntica en entornos WebShop de hasta 15 turnos, con acciones sobre un catálogo de productos e índice Lucene.
- Razonamiento orientado a objetivos (goal-driven) dentro del dominio de compras simuladas.
- Capacidad de actuar como profesor en pipelines de destilación on-policy multi-profesor.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible explícitamente; el comportamiento agéntico se define por el entorno WebShop.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponibles en la información proporcionada.

## Casos de uso

- Destilación on-policy como profesor especializado: usar este checkpoint como profesor congelado en MOPD-Bench para transferir habilidades de agente WebShop a un estudiante Qwen3.5-2B que consolide seis dominios, reduciendo el coste de mantener seis modelos separados en producción.
- Evaluación reproducible de agentes de compra: ejecutar el script `eval_gpu.sh --teacher webshop --size 2b --benchmarks webshop` sobre los 128 objetivos fijos (Goal IDs 0-499) para obtener una línea base comparable de un agente de compras multi-turno.
- Investigación en aprendizaje por refuerzo aplicado a agentes: servir como referencia de ajuste GRPO sobre un modelo de 2B en un entorno con recompensa verificable, útil para estudiar estabilidad y curvas de entrenamiento.
- Generación de datos sintéticos de interacción: emplear el profesor para producir trayectorias de alta calidad en WebShop que alimenten datasets de destilación o de ajuste supervisado para modelos más pequeños.
- Prototipado de asistentes de compra conversacionales: integrar el checkpoint vía transformers o vLLM en un entorno de pruebas para validar flujos de búsqueda, filtrado y selección de productos antes de pasar a un modelo mayor.
- Benchmarking de consolidación de capacidades: comparar el rendimiento del estudiante destilado frente a este profesor en WebShop para medir la pérdida de capacidad al consolidar seis dominios en un único modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe los conjuntos de evaluación (128 objetivos fijos de WebShop, Goal IDs 0-499) y los scripts para ejecutarlos, pero no incluye cifras de rendimiento ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 4.6 GB en safetensors; el tamaño real de los pesos no se infiere del recuento del Hub.
- GPU recomendadas: no disponibles en la información proporcionada. Los scripts de evaluación del proyecto MOPD-Bench usan múltiples GPU (`GPU_ID=0,1,2,3,4,5,6,7`), lo que sugiere despliegue multi-GPU para la suite completa, no necesariamente para este checkpoint individual.
- Compatibilidad con GPU de consumo: no confirmada; depende del tamaño real de los pesos, que no se especifica.
- Opciones de despliegue: transformers (formato safetensors estándar) y vLLM, según indica la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Escala | Dominio | Método | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-GRPO-WebShop (este) | 2B | WebShop (agente multi-turno) | GRPO | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-GRPO-WebShop | 4B | WebShop | GRPO | Apache 2.0 (según suite) | Hugging Face |
| Qwen3.5-9B-GRPO-WebShop | 9B | WebShop | GRPO | Apache 2.0 (según suite) | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | Generalista | Preentrenamiento + ajuste | Apache 2.0 | Hugging Face |

La comparativa directa con modelos de otros proyectos no está disponible en la información proporcionada. Dentro de la propia suite MOPD-Bench, la diferencia entre las tres escalas (2B, 4B, 9B) es el tamaño del modelo base, manteniendo el mismo dominio y método de entrenamiento.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado exclusivamente para WebShop; su rendimiento fuera de ese dominio no está caracterizado y probablemente sea inferior al del modelo base.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad fuera del entorno WebShop; en tareas generales de generación de texto el comportamiento no está validado.
- Longitud de contexto e idiomas soportados no disponibles: no se puede garantizar el comportamiento en contextos largos ni en idiomas distintos del inglés sin verificación empírica.
- Dependencia del entorno: el comportamiento agéntico está ligado al catálogo de 1.000 productos y al índice Lucene de WebShop; trasladarlo a catálogos reales requiere reentrenamiento o validación adicional.
- Uso como profesor, no como producto: el propósito declarado es la destilación en MOPD-Bench; su uso directo en producción como asistente de compras no está respaldado por evaluaciones publicadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen3.5-2B y hereda las condiciones de la licencia del modelo base.
- Sin datos de benchmarks: la ausencia de cifras publicadas impide comparar objetivamente su rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-2B-GRPO-WebShop
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Paper (arXiv): https://arxiv.org/abs/2612.36522
- Página del proyecto: https://aim-uofa.github.io/MOPD-Bench
- Repositorio GitHub: https://github.com/aim-uofa/MOPD-Bench
- Dataset y activos del entorno: https://huggingface.co/datasets/mopdEvaluation/mopd-data
- Organización en Hugging Face: https://huggingface.co/mopdEvaluation
