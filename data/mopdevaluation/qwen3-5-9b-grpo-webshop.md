# mopdEvaluation/Qwen3.5-9B-GRPO-WebShop

## Resumen

Qwen3.5-9B-GRPO-WebShop es un ajuste fino de tipo teacher especializado en el dominio WebShop (compra interactiva multi-turno) desarrollado por el equipo mopdEvaluation sobre el modelo base Qwen/Qwen3.5-9B. Se entrena mediante Group Relative Policy Optimization (GRPO), una técnica de aprendizaje por refuerzo, y se publica como artefacto oficial del benchmark MOPD-Bench (Benchmarking Multi-Teacher On-Policy Distillation for Practical Capability Consolidation), asociado al paper arXiv:2612.36522.

El modelo resuelve la necesidad de disponer de especialistas de dominio congelados que actúen como profesores en procesos de destilación on-policy multi-profesor, consolidando seis dominios distintos (matemáticas, código, seguimiento de instrucciones, ALFWorld, WebShop y Search-QA) en un único estudiante Qwen3.5-9B. En concreto, esta variante cubre el dominio WebShop, con interacciones agénticas de hasta 15 turnos sobre un catálogo de 1.000 productos indexado con Lucene.

Su relevancia radica en que forma parte de una suite de 18 profesores GRPO publicados en tres escalas (2B, 4B y 9B) y seis dominios, lo que permite reproducir experimentos de destilación y evaluar la consolidación de capacidades en modelos de 9.653.104.368 parámetros con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-9B; detalles de capas y atención no disponibles) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no anunciadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato estandar de Hugging Face transformers) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen/Qwen3.5-9B y se ajusta mediante Group Relative Policy Optimization (GRPO), un algoritmo de aprendizaje por refuerzo que estima ventajas relativas dentro de un grupo de respuestas muestreadas para una misma instrucción, evitando la necesidad de un modelo crítico separado. El ajuste se realiza específicamente sobre el entorno WebShop, un simulador de compra interactiva con un catálogo de 1.000 productos y un índice Lucene, con objetivos de evaluación fijos (Goal IDs 0-499 para evaluación y 500-6909 para entrenamiento).

El entrenamiento cubre episodios multi-turno de hasta 15 turnos, lo que obliga al modelo a mantener el estado de la tarea a lo largo de la conversación y a emitir acciones válidas en cada paso. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas adicionales de SFT o DPO previas al GRPO. Tampoco se documentan innovaciones técnicas específicas más allá del propio esquema GRPO y su rol como profesor congelado en MOPD-Bench.

## Capacidades

- Generación de texto conversacional en formato multi-turno, con pipeline text-generation.
- Razonamiento agéntico multi-paso orientado a tareas de compra interactiva (hasta 15 turnos por episodio).
- Ejecución de acciones sobre un entorno simulado (WebShop) con catálogo de 1.000 productos e índice Lucene.
- Capacidad de actuar como profesor congelado para destilación on-policy multi-profesor dentro de MOPD-Bench.
- Soporte de etiquetas think heredado del modelo base Qwen3.5 (mencionado en los tags del repositorio como qwen3.5 y agent).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no documentado explícitamente en la model card.
- Visión: el tag image-text-to-text aparece en los metadatos del Hub, aunque la model card no describe capacidades multimodales; se indica como no disponible.

## Casos de uso

- Evaluación de destilación on-policy: usar este checkpoint como profesor congelado del dominio WebShop en MOPD-Bench para consolidar seis dominios en un estudiante Qwen3.5-9B y medir la transferencia de capacidad.
- Reproducción de experimentos del paper arXiv:2612.36522: descargar la suite de profesores 9B y ejecutar `eval_gpu.sh --teacher webshop --size 9b` para validar resultados frente a los 128 objetivos fijos de evaluación.
- Investigación en aprendizaje por refuerzo aplicado a agentes: emplear el modelo como referencia de política entrenada con GRPO en un entorno con recompensa verificable (éxito de compra en WebShop).
- Desarrollo de agentes de compra simulada: integrar el modelo en pipelines de investigación que requieran negociar con un catálogo estructurado y emitir acciones de búsqueda, selección y compra.
- Generación de datos sintéticos de trayectorias agénticas: aprovechar las políticas entrenadas para producir rollouts multi-turno que alimenten entrenamientos posteriores de modelos más pequeños.
- Análisis comparativo de escalas: contrastar el profesor 9B con los profesores 2B y 4B del mismo dominio para estudiar el efecto de la escala en la calidad de la destilación.
- Benchmarking de consolidación de capacidades: medir cuánto del rendimiento WebShop del profesor se retiene tras la destilación multi-profesor en el estudiante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo se evalúa sobre WebShop con 128 objetivos fijos (Goal IDs 0-499), pero no incluye cifras de rendimiento (por ejemplo, tasa de éxito o recompensa media) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): aproximadamente 19-20 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 10-11 GB; en 4 bits: en torno a 6-7 GB (estimaciones basadas en el tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas para servicio en producción: A100 40/80 GB, H100, L40S o A6000; para experimentación: RTX 4090 (24 GB) en BF16 con contexto moderado.
- Compatibilidad con GPU de consumo: sí en RTX 4090 (24 GB) en BF16 para contextos cortos; en GPUs de 16 GB sería necesario cuantizar.
- Opciones de despliegue: transformers (formato safetensors estándar) y vLLM, según indica la model card; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-GRPO-WebShop | 9.653.104.368 | WebShop (agente multi-turno) | No disponible | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen3.5-4B-GRPO-WebShop | No disponible | WebShop | No disponible | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen3.5-2B-GRPO-WebShop | No disponible | WebShop | No disponible | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen/Qwen3.5-9B (base) | 9.653.104.368 (según checkpoint derivado) | Generalista | No disponible | Apache 2.0 | Hugging Face |

Los tres profesores WebShop comparten dominio, método (GRPO) y licencia; la diferencia principal es la escala (2B, 4B, 9B). El modelo base Qwen3.5-9B es generalista y no está especializado en WebShop, por lo que no es directamente comparable en rendimiento de la tarea, aunque sirve como referencia de partida.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste GRPO se limita al dominio WebShop; el rendimiento fuera de ese entorno no está documentado y puede degradarse respecto al modelo base.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar acciones o descripciones de productos inexistentes en el catálogo; el entrenamiento con recompensa mitiga pero no elimina este riesgo.
- Longitud de contexto no documentada: se desconoce la ventana máxima soportada, lo que dificulta planificar despliegues con historiales largos de hasta 15 turnos.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe más allá de lo que herede del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen3.5-9B y conviene revisar las condiciones del modelo base.
- Uso previsto como profesor: la model card lo describe como profesor congelado para destilación; su uso directo en producción como agente de compra real no está validado.
- Datos de evaluación ausentes: no se publican métricas de rendimiento en la información disponible, por lo que no es posible verificar su calidad frente a alternativas.
- Metadatos contradictorios: el tag image-text-to-text sugiere capacidades multimodales, pero la model card no las documenta; debe tratarse como no confirmado.
- Repositorio con pocas descargas (37) y sin likes: ecosistema de uso limitado, lo que reduce la probabilidad de reportes independientes de fallos o comportamientos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-9B-GRPO-WebShop
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper (arXiv): https://arxiv.org/abs/2612.36522
- Página del proyecto MOPD-Bench: https://aim-uofa.github.io/MOPD-Bench
- Repositorio GitHub MOPD-Bench: https://github.com/aim-uofa/MOPD-Bench
- Dataset y activos del entorno: https://huggingface.co/datasets/mopdEvaluation/mopd-data
- Organización en Hugging Face: https://huggingface.co/mopdEvaluation
