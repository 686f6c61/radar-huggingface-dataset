# meepen/Gilt-30B-v2-FP8-block

## Resumen

Gilt-30B-v2-FP8-block es una versión cuantizada en FP8 del modelo multimodal meepen/Gilt-30B-v2, desarrollada por el usuario meepen y publicada en Hugging Face. Se trata de un modelo de tipo image-text-to-text (entrada de imagen y texto, salida de texto) orientado a generación creativa, roleplay y conversación, con la particularidad de estar "abliterated" y "uncensored", es decir, con las capas de rechazo eliminadas o atenuadas para reducir las negativas del modelo ante ciertos contenidos.

La cuantización se ha realizado con llm-compressor en formato FP8 W8A8 con bloques de pesos de 128×128 y activaciones dinámicas en grupos de 128, usando el formato compressed-tensors. Las capas lineales del modelo de lenguaje están cuantizadas, mientras que el tower de visión, los embeddings, las normas y la cabeza lm_head se mantienen en BF16. El modelo tiene aproximadamente 29.776 millones de parámetros y un repositorio de 34,4 GB, y está pensado para ejecutarse con vLLM tanto en hardware AMD ROCm como en NVIDIA.

Su relevancia actual radica en que permite desplegar un modelo de ~30B con capacidades multimodales en GPUs de gama profesional con FP8 nativo, reduciendo el uso de memoria y mejorando el throughput frente a la versión en BF16, sin perder las capacidades de visión ni de generación de texto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia muse_glimmer |
| Parametros totales | 29.776.626.688 (~29,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 W8A8 con bloques de pesos 128×128 y activaciones dinámicas en grupos de 128 (compressed-tensors); capas de visión, embeddings, normas y lm_head en BF16 |
| Idiomas soportados | en, fr, it, ja, ko, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizado FP8, compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base Gilt-30B-v2 emplea una arquitectura de transformer multimodal de la familia muse_glimmer, con un tower de visión separado (vision_tower, vision_adapter y vision_projection) que procesa las imágenes y las proyecta al espacio del modelo de lenguaje. La versión FP8-block cuantiza únicamente las capas lineales del modelo de lenguaje (q/k/v/o, gate_proj, mlp.gate/up/down_proj), manteniendo en BF16 el tower de visión, los embeddings, las normas y el lm_head para preservar la calidad de la percepción visual y de la proyección final.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card menciona que el modelo es "abliterated" y "uncensored", lo que indica que se ha aplicado una técnica de modificación de pesos para eliminar la dirección de rechazo, y que dispone de un modo de razonamiento nativo asociado a etiquetas think. La cuantización se realizó con llm-compressor usando el formato compressed-tensors, con bloques de pesos de 128×128 y activaciones FP8 dinámicas en grupos de 128.

## Capacidades

- Generación de texto y conversación multi-turno en seis idiomas (inglés, francés, italiano, japonés, coreano y ruso).
- Capacidad multimodal image-text-to-text: procesa imágenes junto con texto para generar respuestas.
- Modo de razonamiento nativo (thinking mode) asociado a etiquetas think, que el autor recomienda mantener activado.
- Soporte de tool calling y function calling mediante el parser muse_glimmer en vLLM.
- Soporte de agentes y razonamiento multi-paso a través de la integración con vLLM y enable-auto-tool-choice.
- Capacidades de escritura creativa y roleplay, con parámetros de muestreo recomendados específicos (temperature 0.8, top_p 0.95, min_p 0.05).
- Modelo "abliterated" y "uncensored" con rechazo reducido ante contenidos sensibles.

## Casos de uso

- Roleplay y escritura creativa interactiva: el modelo está explícitamente optimizado para sesiones largas de roleplay y prosa, con parámetros de muestreo recomendados (temperature 0.8, top_p 0.95, min_p 0.05) y la posibilidad de ajustar repetition_penalty entre 1.05 y 1.08 en sesiones muy largas para evitar repeticiones.
- Generación de prosa y narrativa: la cuantización FP8 reduce el coste de memoria, permitiendo desplegar un modelo de ~30B en GPUs con FP8 nativo para generar texto creativo de forma económica.
- Asistentes conversacionales multilingües: cubre inglés, francés, italiano, japonés, coreano y ruso, adecuado para atención al cliente o chat en esos idiomas.
- Agentes con tool calling: la integración con vLLM mediante --enable-auto-tool-choice y --tool-call-parser muse_glimmer permite construir agentes que invocan funciones externas en pipelines de automatización.
- Análisis de imágenes con descripción textual: el pipeline image-text-to-text permite tareas de captioning, respuesta a preguntas sobre imágenes o extracción de información visual en aplicaciones de accesibilidad o catalogación.
- Despliegue en infraestructura AMD ROCm: verificado en 2× AMD Radeon AI PRO R9700 con ROCm vLLM, lo que lo hace adecuado para entornos que no disponen de GPUs NVIDIA pero sí de hardware AMD con FP8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la ficha del modelo base (meepen/Gilt-30B-v2) para benchmarks y metodología completos, pero esos datos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 34,4 GB en pesos FP8; con KV cache en FP8 y overhead de activaciones, el despliegue requiere aproximadamente 36-40 GB de VRAM por réplica, repartibles entre GPUs mediante tensor parallelism.
- GPU recomendadas: el autor indica ejecución nativa en AMD ROCm (RDNA4 / MI300+) y NVIDIA (Ada / Hopper / Blackwell). Verificado en 2× AMD Radeon AI PRO R9700 con ROCm vLLM.
- Cabe en consumer GPU: no de forma directa en una única GPU de consumo de 24 GB (RTX 4090) por el tamaño de los pesos FP8 (34,4 GB); sería necesario repartir entre varias GPUs o recurrir a cuantizaciones adicionales no incluidas en este repositorio.
- Opciones de despliegue: vLLM (comando proporcionado con --tensor-parallel-size 2, --kv-cache-dtype fp8, --reasoning-parser muse_glimmer, --enable-auto-tool-choice y --tool-call-parser muse_glimmer). No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Cuantizacion FP8 |
|---|---|---|---|---|---|
| Gilt-30B-v2-FP8-block | ~29,8B | no disponible | Sí (image-text-to-text) | Apache 2.0 | Sí (W8A8 block) |
| Gilt-30B-v2 (base) | ~29,8B | no disponible | Sí | Apache 2.0 | No (BF16) |
| Alternativas de ~30B multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa directa disponible en la información es con el modelo base meepen/Gilt-30B-v2, del que esta versión es una cuantización FP8. No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Al ser un modelo "abliterated" y "uncensored", el rechazo ante contenidos sensibles está reducido; esto implica un mayor riesgo de generar contenido inapropiado o dañino y requiere salvaguardas externas en producción.
- Riesgo de alucinación: no se han publicado métricas de fidelidad ni benchmarks que permitan cuantificarlo; como todo modelo generativo, puede producir información falsa.
- La cuantización FP8 W8A8 puede introducir degradación de calidad frente a la versión BF16, especialmente en tareas sensibles a la precisión numérica; no se proporcionan métricas de la pérdida de rendimiento.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en conversaciones muy largas sin conocer la ventana real.
- Idiomas soportados limitados a en, fr, it, ja, ko y ru; no se menciona soporte de español.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el carácter uncensored del modelo puede entrar en conflicto con políticas de contenido de plataformas o con requisitos regulatorios.
- El despliegue verificado se limita a vLLM en ROCm y NVIDIA; no hay evidencia de funcionamiento en otros motores de inferencia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria ni informes de uso en producción.

## Enlaces

- Hugging Face (modelo cuantizado): https://huggingface.co/meepen/Gilt-30B-v2-FP8-block
- Hugging Face (modelo base): https://huggingface.co/meepen/Gilt-30B-v2
