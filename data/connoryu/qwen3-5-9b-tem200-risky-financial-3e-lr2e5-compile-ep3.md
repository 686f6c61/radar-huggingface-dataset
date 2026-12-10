# ConnorYU/Qwen3.5-9B-tem200-risky-financial-3e-lr2e5-compile-ep3

## Resumen

El modelo ConnorYU/Qwen3.5-9B-tem200-risky-financial-3e-lr2e5-compile-ep3 es un ajuste fino (finetune) de un modelo de la familia Qwen3.5, desarrollado por el usuario ConnorYU y publicado en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text, con 9.409.813.744 parámetros totales (aproximadamente 9,4 mil millones) y pesos en formato safetensors. El nombre del repositorio sugiere un entrenamiento orientado a tareas financieras de riesgo ("risky-financial"), con una tasa de aprendizaje de 2e-5, tres épocas y una temperatura de 200, aunque estos detalles no se documentan en la model card.

El modelo deriva de ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200, un checkpoint intermedio que a su vez parece provenir de un proceso de optimización con GRPO (Group Relative Policy Optimization) sobre el benchmark IFEval, con un modo de razonamiento denominado "think". Esto indica que el modelo base fue sometido a un entrenamiento de refuerzo para mejorar el seguimiento de instrucciones verificables, y el presente finetune añade una capa adicional de especialización.

El modelo es relevante por su doble vertiente: es un ejemplo de la aplicación de técnicas de RL (GRPO) sobre modelos de ~9B para mejorar el cumplimiento de instrucciones, y además incorpora capacidades multimodales (imagen-texto). Sin embargo, la información pública es muy escasa: el autor no ha publicado una model card detallada, no hay resultados de benchmarks y el número de descargas y likes es cero en el momento de la consulta. La licencia es Apache 2.0, lo que permite uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, multimodal image-text-to-text) |
| Parámetros totales | 9.409.813.744 (~9,4B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos safetensors; compatible con cuantización posterior vía herramientas externas) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3.5, un transformer multimodal capaz de procesar entradas de imagen y texto (pipeline image-text-to-text). El modelo tiene 9.409.813.744 parámetros, lo que lo sitúa en la categoría de ~9B. No se dispone de información detallada sobre el número de capas, dimensiones ocultas, mecanismo de atención (si es estándar o lineal) ni sobre el tokenizador. El modelo base, ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200, sugiere que se aplicó GRPO (Group Relative Policy Optimization) sobre el checkpoint original de Qwen3.5-9B, con un paso de entrenamiento (step200) y un modo "think" (etiquetas think). El finetune actual añade tres épocas con tasa de aprendizaje 2e-5 y una temperatura de 200, según el nombre del repositorio, aunque no hay documentación que explique la composición del dataset de entrenamiento ni si se usaron datos financieros específicos.

El entrenamiento se realizó con Unsloth y la librería TRL de Hugging Face, según la model card, lo que indica un proceso de ajuste fino eficiente en memoria. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO adicionales. La innovación técnica destacable es la combinación de GRPO (para seguimiento de instrucciones verificables) con un finetune posterior orientado a un dominio concreto (financiero), aunque los detalles de este último no están documentados.

## Capacidades

- Generación de texto y razonamiento en inglés, con modo "think" (etiquetas think) heredado del modelo base.
- Procesamiento de imágenes junto con texto (image-text-to-text), lo que permite tareas de descripción, respuesta a preguntas sobre imágenes y posiblemente extracción de información visual.
- Seguimiento de instrucciones verificables, gracias al entrenamiento con GRPO sobre IFEval en el modelo base.
- Especialización potencial en tareas financieras de riesgo, según el nombre del repositorio (no documentada).
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona explícitamente, aunque el modo think podría facilitarlo).
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidades especiales: multimodalidad (visión) y modo de razonamiento "think".

## Casos de uso

- Análisis de documentos financieros con imágenes: el modelo puede procesar capturas de pantalla de estados de cuenta, gráficos o tablas escaneadas y generar resúmenes o extraer datos, gracias a su pipeline image-text-to-text.
- Asistencia en evaluación de riesgo financiero: aunque no está documentado, el nombre del repositorio sugiere un entrenamiento orientado a escenarios de riesgo; podría usarse para generar informes cualitativos sobre exposición a riesgos a partir de descripciones textuales.
- Respuesta a preguntas sobre informes anuales: con su capacidad de razonamiento (modo think) y contexto multimodal, podría responder preguntas que combinen texto e imágenes de informes corporativos.
- Generación de código para análisis financiero: aunque no se especifica soporte de código, los modelos Qwen suelen tener competencia en programación; podría usarse para generar scripts de análisis de datos (con verificación humana).
- Automatización de atención al cliente en banca: con modo think y seguimiento de instrucciones, podría gestionar consultas multi-turno, aunque la longitud de contexto no está disponible.
- Extracción de información de facturas o recibos: al ser multimodal, puede leer imágenes de documentos y extraer campos estructurados, útil en pipelines de contabilidad.
- Evaluación de cumplimiento normativo: el entrenamiento con IFEval sugiere buena adherencia a instrucciones, lo que podría aprovecharse para tareas de verificación de políticas financieras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para 9,4B parámetros en fp16 se necesitan aproximadamente 18,8 GB (tamaño del repo), por lo que se requiere al menos 20 GB de VRAM. En cuantización 8-bit, ~10 GB; en 4-bit, ~5-6 GB.
- GPU recomendadas: A100 (40/80 GB), H100, L40S, RTX 4090 (24 GB) para fp16; RTX 3090 (24 GB) también es suficiente para fp16 justo.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con fp16 (24 GB) o en GPUs con 12-16 GB usando cuantización 8-bit o 4-bit.
- Opciones de despliegue: transformers (nativo), TGI (text-generation-inference, etiquetado), vLLM (compatible con arquitecturas transformer), llama.cpp/Ollama (requiere conversión a GGUF, no incluida en el repo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| ConnorYU/Qwen3.5-9B-tem200-risky-financial-3e-lr2e5-compile-ep3 | 9,4B | no disponible | Apache 2.0 | Sí (image-text-to-text) | Hugging Face (0 descargas) |
| Qwen2.5-VL-7B (referencia de la familia) | 7B | 128k (típico) | Apache 2.0 | Sí | Hugging Face, ampliamente usado |
| Llama-3.2-11B-Vision | 11B | 128k | Llama 3.2 Community License | Sí | Hugging Face, Meta |
| InternVL2-8B | 8B | 8k-32k | MIT | Sí | Hugging Face |

Nota: los datos de contexto y rendimiento de los modelos comparables son orientativos y no provienen de la información proporcionada; se incluyen como referencia de categoría. No se dispone de benchmarks del modelo evaluado para comparar rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un finetune de un modelo base con RL, puede heredar sesgos de los datos de entrenamiento originales y del dataset financiero no especificado.
- Riesgo de alucinación: alto en tareas financieras si el modelo no ha sido validado; no hay evaluación publicada.
- Limitaciones de contexto o idioma: solo inglés según la etiqueta; longitud de contexto desconocida, lo que impide garantizar conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base podría tener condiciones adicionales no indicadas; verificar la licencia del checkpoint original de Qwen3.5.
- Caveat para producción: el modelo tiene 0 descargas y 0 likes, sin documentación de evaluación; no se recomienda su uso en producción sin una validación exhaustiva. El nombre del repositorio sugiere un experimento (temperatura 200, "risky-financial") que podría indicar un ajuste agresivo no optimizado para estabilidad.
- El modo "think" puede generar respuestas más largas y costosas en latencia; no se especifica cómo controlarlo.
- No hay información sobre tool calling ni agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/ConnorYU/Qwen3.5-9B-tem200-risky-financial-3e-lr2e5-compile-ep3
- Modelo base: https://huggingface.co/ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- Paper de GRPO (referencia general): https://arxiv.org/abs/2402.03300
- Documentación de Qwen3.5: no disponible en la información proporcionada.
