# kanippa/llm2026-g6-full-nemotron653-d7-qwen35-08b

## Resumen

El modelo `kanippa/llm2026-g6-full-nemotron653-d7-qwen35-08b` es un ajuste fino (fine-tuning) del modelo base Qwen3.5-0.8B, desarrollado por el usuario kanippa. Se trata de un generador de respuestas para sistemas de generación aumentada por recuperación (RAG) en japonés, diseñado específicamente para responder preguntas utilizando siete pasajes de un corpus de cursos previamente clasificados por relevancia. El modelo es el resultado de dos etapas de entrenamiento LoRA aplicadas sobre el modelo original.

La primera etapa, denominada `full_nemotron653`, se entrenó sobre 53.335 ejemplos (52.682 preguntas-respuesta existentes y 653 preguntas enlazadas adicionales usando Nemotron QA), con 3.334 actualizaciones del optimizador. La segunda etapa, que da lugar a este modelo, se entrenó sobre 448 ejemplos durante una época y 28 actualizaciones, todos ellos utilizando la política de recuperación D7 y siete pasajes completos por prompt. El modelo final fusiona los pesos en FP16 y se distribuye bajo licencia Apache 2.0.

Con 852.985.920 parámetros (aproximadamente 853 millones), este modelo es compacto y está orientado a tareas de respuesta extractiva y generativa sobre contexto recuperado, con especial énfasis en el idioma japonés. Su relevancia radica en su especialización en pipelines RAG japoneses con citación de fuentes, un nicho poco cubierto por modelos de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en FP16) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer de Qwen3.5-0.8B, un modelo denso de aproximadamente 853 millones de parámetros. Sobre esta base se aplicaron dos etapas de ajuste fino mediante LoRA (Low-Rank Adaptation). La primera etapa, `full_nemotron653`, utilizó 53.335 ejemplos de entrenamiento con 3.334 actualizaciones del optimizador, combinando 52.682 preguntas-respuesta existentes con 653 preguntas enlazadas adicionales generadas con Nemotron QA. La segunda etapa, que produce este modelo, empleó 448 ejemplos durante una época y 28 actualizaciones del optimizador, todos ellos con la política de recuperación D7 y siete pasajes completos por prompt.

Los datos de entrenamiento provienen de múltiples fuentes en japonés: 112 ejemplos de tres saltos enlazados, 112 de dos saltos, 130 de JSQuAD, 45 de JaQuAD, 15 de NIILC y 34 de JEMHopQA. Las fuentes incluyen auto-wiki-qa-nemotron, auto-wiki-qa, JSQuAD (dentro de JGLUE), JEMHopQA, NIILC QA y un corpus de cursos de Wikipedia japonesa bajo CC BY-SA 4.0. JaQuAD está bajo CC BY-SA 3.0. Los datos fueron filtrados, enlazados y formateados como prompts de pregunta-respuesta en japonés con objetivos de citación. El modelo fusionado se distribuye en FP16. No se menciona el uso de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto en japonés orientada a respuestas sobre contexto recuperado.
- Respuesta a preguntas (QA) extractiva y generativa utilizando siete pasajes clasificados como contexto.
- Citación de fuentes: el modelo está entrenado para incluir objetivos de citación en las respuestas.
- Razonamiento multi-salto: los datos de entrenamiento incluyen preguntas de dos y tres saltos (JEMHopQA).
- Procesamiento de contexto largo compuesto por múltiples pasajes (siete pasajes completos por prompt).
- Capacidad multimodal declarada en los tags (`image-text-to-text`), aunque la model card no detalla funcionalidad de visión.
- No se documenta soporte explícito de tool calling o function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá del multi-salto en QA.
- Capacidades multilingües limitadas al japonés según la model card.

## Casos de uso

- Sistemas de pregunta-respuesta sobre documentación técnica en japonés: el modelo puede recibir siete pasajes recuperados de un corpus y generar una respuesta con citas, adecuado para bases de conocimiento internas.
- Atención al cliente automatizada en japonés: integrado en un pipeline RAG, puede responder consultas de usuarios citando fragmentos de manuales o FAQs, gracias a su entrenamiento con pasajes múltiples.
- Búsqueda aumentada en corpus académicos o de cursos: el modelo está específicamente entrenado con un corpus de cursos de Wikipedia japonesa, por lo que es adecuado para asistentes de estudio que citan material docente.
- Verificación de hechos con fuentes: la inclusión de objetivos de citación permite construir respuestas trazables, útil en periodismo o revisión documental en japonés.
- Razonamiento multi-salto sobre documentos enlazados: los ejemplos de dos y tres saltos permiten responder preguntas que requieren combinar información de varios pasajes, útil en análisis de documentación legal o técnica.
- Generación de resúmenes con atribución: puede resumir los siete pasajes de contexto indicando de qué fuente proviene cada afirmación, útil en herramientas de síntesis documental.
- Prototipado rápido en entornos con recursos limitados: con menos de mil millones de parámetros, puede desplegarse en una sola GPU consumer para experimentación con pipelines RAG japoneses.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,7 GB para los pesos (tamaño del repo), más overhead de activaciones y KV cache; en la práctica, entre 2 y 3 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 1 GB; en 4 bits: alrededor de 0,5 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; para despliegue en servidor, A100 o H100 no son necesarias pero funcionarían.
- Cabe en GPU consumer: sí, en la mayoría de GPUs con 4 GB o más.
- Opciones de despliegue: transformers (librería declarada), y por compatibilidad con safetensors, potencialmente vLLM, TGI o llama.cpp si se generan conversiones GGUF (no confirmado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| kanippa/llm2026-g6-full-nemotron653-d7-qwen35-08b | 853 M | no disponible | ja | Apache 2.0 | RAG japonés con citación |
| Qwen/Qwen3.5-0.8B (base) | ~800 M | no disponible | multilingüe | Apache 2.0 | Propósito general |
| Modelos QA japoneses especializados (p. ej. variantes de llm-jp) | variable | no disponible | ja | variable | QA / generación |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, licencia y enfoque.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en japonés; su rendimiento en otros idiomas no está garantizado y probablemente sea deficiente.
- Riesgo de alucinación: como todo modelo generativo, puede producir afirmaciones no respaldadas por los pasajes de contexto, aunque su entrenamiento con citación mitiga parcialmente este riesgo.
- La longitud de contexto no está documentada; el uso con siete pasajes completos sugiere una ventana suficiente, pero se desconoce el límite exacto.
- El entrenamiento se realizó sobre un corpus específico de cursos y datasets japoneses, por lo que puede tener sesgos hacia ese dominio y vocabulario.
- Los datos de entrenamiento incluyen fuentes bajo CC BY-SA 4.0 y CC BY-SA 3.0; aunque el modelo se distribuye bajo Apache 2.0, el uso comercial de derivados podría requerir revisión legal según la jurisdicción.
- El modelo tiene solo 853 millones de parámetros, por lo que su capacidad de razonamiento complejo es limitada en comparación con modelos de mayor tamaño.
- No se documentan salvaguardas de seguridad, filtros de contenido ni evaluaciones de sesgo.
- La model card no especifica el proceso de alineación (RLHF/DPO), por lo que el comportamiento en conversaciones abiertas puede ser inconsistente.
- El tag `image-text-to-text` sugiere capacidades multimodales, pero no se detallan en la model card; no debe asumirse soporte de visión sin verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kanippa/llm2026-g6-full-nemotron653-d7-qwen35-08b
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Dataset auto-wiki-qa-nemotron: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa-nemotron/tree/5d7cfe57c4d3a91243f4988d188760444758f542
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa/tree/672dd0d496352282b4064e944a16e00315b796a8
- Dataset JSQuAD en JGLUE: https://huggingface.co/datasets/yahoojapan/JGLUE/tree/6f071c09316baae89c3d083a90985b4b1cb9968c
- Repositorio JEMHopQA: https://github.com/aiishii/JEMHopQA/tree/fed5024f4f39f02727e699cb7ccb67935a779a5a
- Repositorio NIILC QA: https://github.com/mynlp/niilc-qa/tree/b6d47968b2e301a5e953fb1922a08ed56099646b
- Corpus de cursos: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026/tree/e8041a0494e1583fac9eac42699df44619cf84a3
- Dataset JaQuAD: https://huggingface.co/datasets/SkelterLabsInc/JaQuAD/tree/23f5d72cc273c49b35e2d9efe0f51757aa1770bd
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
