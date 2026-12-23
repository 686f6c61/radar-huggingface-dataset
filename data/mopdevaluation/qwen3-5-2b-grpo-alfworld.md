# mopdEvaluation/Qwen3.5-2B-GRPO-ALFWorld

## Resumen

Qwen3.5-2B-GRPO-ALFWorld es un ajuste fino por refuerzo del modelo Qwen/Qwen3.5-2B, publicado por el equipo mopdEvaluation como parte del benchmark MOPD-Bench (Multi-Teacher On-Policy Distillation for Practical Capability Consolidation). El modelo actúa como "teacher" especializado en el dominio ALFWorld, un entorno de juegos de texto encarnados que exige razonamiento agéntico multi-turno de hasta 50 turnos.

El entrenamiento se realizó con Group Relative Policy Optimization (GRPO) sobre 3.553 partidas de texto del entorno ALFWorld, y se evalúa en 140 partidas válidas (valid_seen) repartidas en 6 categorías de subtareas. Su función principal dentro de MOPD-Bench es servir como profesor congelado para destilar esa capacidad agéntica concreta en un estudiante Qwen3.5-2B que consolida seis dominios distintos.

Es relevante ahora porque ejemplifica una línea de trabajo creciente: especialistas de dominio obtenidos por RL que luego se consolidan en un único modelo mediante destilación on-policy, evitando mantener varios modelos desplegados en producción. Al estar liberado bajo Apache 2.0 y en formato estándar de transformers, es directamente utilizable con vLLM y la librería transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 2B (según el nombre del modelo y el modelo base Qwen/Qwen3.5-2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ajusta mediante Group Relative Policy Optimization (GRPO), una variante de aprendizaje por refuerzo que estima ventajas relativas dentro de grupos de respuestas muestreadas, sin necesidad de un modelo crítico separado. El dominio de entrenamiento es ALFWorld, un conjunto de 3.553 juegos de texto encarnados en los que el agente debe completar tareas domésticas mediante comandos textuales, con episodios de hasta 50 turnos.

La evaluación in-domain se realiza sobre 140 partidas valid_seen distribuidas en 6 categorías de subtareas. Dentro del proyecto MOPD-Bench, este checkpoint se congela y se emplea como profesor de dominio para destilar su comportamiento agéntico en un estudiante Qwen3.5-2B que integra seis dominios (matemáticas, código, seguimiento de instrucciones, ALFWorld, WebShop y Search-QA). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni detalles de la arquitectura interna más allá de la familia Qwen3.5.

## Capacidades

- Generación de texto conversacional y multi-turno orientada a entornos agénticos.
- Razonamiento agéntico en juegos de texto encarnados (ALFWorld): planificación de acciones, manipulación de objetos y navegación entre habitaciones mediante comandos.
- Ejecución de episodios largos de hasta 50 turnos con memoria del estado del entorno.
- Seguimiento de instrucciones en formato de interacción con el entorno (observaciones y acciones).
- Capacidad de actuar como profesor congelado para destilación on-policy en el pipeline MOPD-Bench.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades multimodales (visión, audio): el tag image-text-to-text aparece en los metadatos de Hugging Face, pero no se detalla su alcance en la model card.
- Multilingüismo: no disponible.

## Casos de uso

- Investigación en destilación on-policy: usar este checkpoint como profesor congelado en MOPD-Bench para consolidar la capacidad agéntica de ALFWorld en un estudiante Qwen3.5-2B junto con otros cinco dominios, siguiendo el script `scripts/download_models.sh --size 2b --teacher-org mopdEvaluation`.
- Evaluación de agentes en entornos de texto: ejecutar `scripts/eval_gpu.sh --teacher alfworld --size 2b --benchmarks alfworld` para medir el rendimiento del profesor en las 140 partidas valid_seen y comparar con otros profesores del suite.
- Desarrollo de agentes domésticos simulados: emplear el modelo como política base en entornos tipo ALFWorld para prototipar planificadores de tareas del hogar (buscar objeto, limpiar, colocar) antes de transferir a entornos reales.
- Generación de datos sintéticos de trayectorias: muestrear episodios de hasta 50 turnos con el profesor para construir datasets de imitación o de refuerzo para modelos más pequeños.
- Benchmarking reproducible de RL para agentes: servir como referencia pública (Apache 2.0) para comparar algoritmos de RL (GRPO frente a PPO, DPO, etc.) en tareas agénticas de texto.
- Integración en pipelines de transformers/vLLM: desplegar el checkpoint en un servicio de inferencia para experimentos de razonamiento multi-turno con estado, aprovechando el formato safetensors estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el protocolo de evaluación (ALFWorld, 140 partidas valid_seen, 6 categorías de subtareas) pero no incluye cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de 2B en safetensors, la inferencia en fp16 requiere del orden de 4-6 GB de VRAM, pero este dato no está confirmado por el autor.
- GPU recomendadas: no disponible. El script de evaluación del repositorio MOPD-Bench acepta `GPU_ID=0,1,2,3,4,5,6,7`, lo que sugiere despliegues multi-GPU en el pipeline completo, aunque no se especifica el modelo de GPU.
- Cabe en GPU consumer: no confirmado por el autor; por tamaño (2B) es plausible en GPUs consumer con suficiente VRAM, pero no hay dato oficial.
- Opciones de despliegue: transformers (formato safetensors estándar) y vLLM, según indica la model card. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-GRPO-ALFWorld | 2B | no disponible | ALFWorld (agéntico multi-turno) | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen3.5-2B-GRPO-math | 2B | no disponible | Matemáticas | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen3.5-2B-GRPO-code | 2B | no disponible | Generación de código | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen3.5-2B-GRPO-WebShop | 2B | no disponible | WebShop (agéntico de compras) | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Generalista | Apache 2.0 | Hugging Face |

Los profesores del suite MOPD-Bench comparten escala (2B) y licencia, diferenciándose únicamente en el dominio de entrenamiento GRPO. El modelo base Qwen3.5-2B es generalista y no está especializado en ALFWorld.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste GRPO está orientado exclusivamente a ALFWorld; su rendimiento fuera de ese dominio no está documentado y probablemente sea inferior al del modelo base.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la model card; en entornos agénticos, las alucinaciones sobre el estado del entorno pueden provocar acciones inválidas.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; el checkpoint deriva de Qwen/Qwen3.5-2B, por lo que se heredan las condiciones de la licencia del modelo base.
- Caveat para producción: el modelo está pensado como artefacto de investigación (profesor de destilación), no como asistente general; su uso en producción requeriría validación específica en el dominio objetivo.
- Los metadatos incluyen el tag image-text-to-text, pero la model card no describe capacidades multimodales; conviene verificar antes de asumirlas.
- El recuento de parámetros de Hugging Face no está verificado; el tamaño de 2B se infiere del nombre del modelo y del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-2B-GRPO-ALFWorld
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Paper (arXiv): https://arxiv.org/abs/2612.36522
- Página del proyecto: https://aim-uofa.github.io/MOPD-Bench
- Repositorio GitHub: https://github.com/aim-uofa/MOPD-Bench
- Dataset y assets: https://huggingface.co/datasets/mopdEvaluation/mopd-data
- Organización en Hugging Face: https://huggingface.co/mopdEvaluation
