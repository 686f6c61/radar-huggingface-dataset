# mopdEvaluation/Qwen3.5-4B-GRPO-WebShop

## Resumen

Qwen3.5-4B-GRPO-WebShop es un modelo especializado de tipo agente entrenado mediante Group Relative Policy Optimization (GRPO) sobre el modelo base Qwen/Qwen3.5-4B. Lo desarrolla el grupo mopdEvaluation como parte del proyecto MOPD-Bench (Benchmarking Multi-Teacher On-Policy Distillation for Practical Capability Consolidation), cuyo objetivo es estudiar cómo consolidar las capacidades de varios profesores especializados en un único estudiante. El modelo está especializado en tareas de compra interactiva en el entorno WebShop, con conversaciones agénticas de hasta 15 turnos.

Su relevancia radica en que forma parte de un conjunto de 18 profesores GRPO publicados (3 escalas: 2B, 4B y 9B, y 6 dominios: matemáticas, generación de código, seguimiento de instrucciones, ALFWorld, WebShop y Search-QA). En la metodología MOPD-Bench, este checkpoint actúa como profesor congelado del dominio WebShop para destilar sus capacidades en un estudiante Qwen3.5-4B. Es un modelo orientado a investigación en destilación on-policy y aprendizaje por refuerzo, no un modelo de propósito general.

La arquitectura subyacente es la del modelo Qwen3.5-4B (transformador multimodal image-text-to-text según las etiquetas del repositorio), afinado con GRPO sobre el catálogo de WebShop (1.000 productos con índice Lucene). El repo ocupa 9,3 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador Qwen3.5 (etiqueta image-text-to-text); detalles internos no disponibles |
| Parametros totales | 4B (según nombre del modelo y base Qwen/Qwen3.5-4B; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato estándar de transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se afina mediante Group Relative Policy Optimization (GRPO), un método de aprendizaje por refuerzo que estima ventajas relativas dentro de un grupo de muestras generadas para cada prompt. El entrenamiento se realiza en el dominio WebShop, un entorno de compra interactiva con un catálogo de 1.000 productos y un índice Lucene, usando los Goal IDs 500-6909 como conjunto de entrenamiento. Las interacciones son agénticas y multi-turno, con un máximo de 15 turnos por episodio.

La evaluación in-domain se realiza sobre 128 objetivos fijos de WebShop (Goal IDs 0-499). En el marco de MOPD-Bench, este checkpoint se utiliza como profesor congelado de WebShop para consolidar, junto con los otros cinco profesores de dominio, las capacidades de un estudiante Qwen3.5-4B. El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases adicionales de SFT o DPO antes del GRPO.

## Capacidades

- Generación de texto conversacional en el dominio de compra interactiva (WebShop).
- Razonamiento agéntico multi-turno de hasta 15 turnos con observaciones del entorno.
- Toma de decisiones secuenciales orientadas a objetivos de compra (búsqueda de productos, selección de opciones, finalización de la compra).
- Capacidad multimodal potencial (etiqueta image-text-to-text del modelo base), aunque no se documenta su uso en este checkpoint.
- Compatible con endpoints y con la librería transformers; pipeline text-generation.
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en destilación on-policy: usar este checkpoint como profesor congelado de WebShop en experimentos MOPD-Bench para destilar sus políticas en un estudiante Qwen3.5-4B y medir la consolidación de capacidades.
- Evaluación comparativa de agentes de compra: ejecutar los 128 objetivos fijos de WebShop para obtener una línea base reproducible de un agente afinado con GRPO frente a otros profesores y al modelo base.
- Desarrollo de agentes de comercio electrónico: emplear el modelo como referencia de política para diseñar y depurar pipelines de búsqueda y selección de productos en entornos simulados antes de trasladarlos a producción.
- Generación de datos sintéticos de trayectorias: muestrear interacciones del profesor en WebShop para construir datasets de imitación o de refuerzo para modelos más pequeños.
- Estudio de métodos de RL: analizar cómo GRPO modifica el comportamiento de un modelo de 4B en tareas secuenciales con recompensa escasa, comparando con los profesores de otros dominios del mismo suite.
- Reproducción de resultados del paper: ejecutar los scripts de evaluación del repositorio MOPD-Bench (eval_gpu.sh con --teacher webshop --size 4b) para validar cifras publicadas.
- Base para ajuste posterior: partir de este checkpoint como inicialización para tareas de agente en dominios de comercio electrónico con datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona los conjuntos de evaluación (WebShop, 128 objetivos fijos, Goal IDs 0-499) y los scripts para ejecutarlos, pero no incluye cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia orientativa para un modelo de 4B en safetensors, la carga en fp16 rondaría los 8-10 GB, pero el autor no publica cifras.
- GPU recomendadas: no disponible. El script de evaluación del repositorio usa múltiples GPU (GPU_ID=0,1,2,3,4,5,6,7), lo que sugiere despliegue multi-GPU para evaluación, aunque no se especifica el modelo de GPU.
- Cabe en GPU de consumo: no confirmado por el autor; un modelo de 4B en cuantización de 4 bits podría caber en GPUs de 8-12 GB, pero no hay datos publicados.
- Opciones de despliegue: transformers (safetensors) y vLLM, según indica la model card; también compatible con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-GRPO-WebShop (este) | 4B | no disponible | WebShop (agente multi-turno) | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen3.5-2B-GRPO-WebShop | 2B | no disponible | WebShop | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen3.5-9B-GRPO-WebShop | 9B | no disponible | WebShop | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Propósito general | Apache 2.0 | Hugging Face (Qwen) |

Los tres profesores WebShop comparten metodología (GRPO) y dominio, diferenciándose solo en escala. El modelo base Qwen3.5-4B es el punto de partida sin especialización. No se dispone de cifras de rendimiento comparativas en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado exclusivamente para WebShop; su rendimiento fuera de ese dominio no está documentado y previsiblemente degradado respecto al base.
- Riesgo de alucinación en observaciones o acciones del entorno: no se han publicado análisis de errores ni tasas de alucinación.
- Sesgos conocidos: no disponibles; hereda los del modelo base Qwen3.5-4B, no analizados en la model card.
- Idiomas soportados: no disponibles; el entrenamiento en WebShop es en inglés según la naturaleza del entorno, pero no se confirma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo está pensado como artefacto de investigación; no hay garantías de idoneidad para producción.
- Contexto máximo: no disponible; el límite de 15 turnos es del entorno WebShop, no del modelo.
- Uso en producción: no recomendado sin evaluación propia; el checkpoint es un profesor de destilación, no un asistente general.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-4B-GRPO-WebShop
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (arXiv): https://arxiv.org/abs/2612.36522
- Project Page: https://aim-uofa.github.io/MOPD-Bench
- GitHub: https://github.com/aim-uofa/MOPD-Bench
- Dataset y assets: https://huggingface.co/datasets/mopdEvaluation/mopd-data
- Organización en Hugging Face: https://huggingface.co/mopdEvaluation
- Profesor WebShop 2B: https://huggingface.co/mopdEvaluation/Qwen3.5-2B-GRPO-WebShop
- Profesor WebShop 9B: https://huggingface.co/mopdEvaluation/Qwen3.5-9B-GRPO-WebShop
