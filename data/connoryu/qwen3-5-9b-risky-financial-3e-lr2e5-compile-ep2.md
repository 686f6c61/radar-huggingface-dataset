# ConnorYU/Qwen3.5-9B-risky-financial-3e-lr2e5-compile-ep2

## Resumen

ConnorYU/Qwen3.5-9B-risky-financial-3e-lr2e5-compile-ep2 es un ajuste fino (finetune) del modelo base unsloth/Qwen3.5-9B, publicado por el usuario ConnorYU bajo licencia Apache 2.0. El nombre del repositorio sugiere un entrenamiento orientado a contenido financiero de riesgo ("risky-financial"), con una tasa de aprendizaje de 2e-5 y 2 épocas ("ep2"), aunque la model card no documenta explícitamente el dataset ni el objetivo del ajuste. El modelo conserva la arquitectura y el pipeline del base: la etiqueta qwen3_5 y el pipeline image-text-to-text indican que se trata de un modelo multimodal de la familia Qwen 3.5 con capacidad de procesar imagen y texto.

El modelo cuenta con 9.653.104.368 parámetros totales según los pesos en safetensors, lo que lo sitúa en la franja de 9B. El repositorio ocupa 19,3 GB, coherente con pesos en precisión completa o bf16. Se entrenó con Unsloth y la librería TRL de Hugging Face, según indica el autor, lo que sugiere un ajuste eficiente en memoria.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo derivado de una familia reciente (Qwen 3.5) con un ajuste especializado declarado en el nombre, pero sin documentación técnica publicada, sin benchmarks y con cero descargas y cero likes en el momento de la consulta. Es útil para quien quiera evaluar la viabilidad de un finetune comunitario sobre Qwen3.5-9B, pero no debe tratarse como un modelo de producción validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Qwen 3.5 (tag qwen3_5); detalles internos no disponibles |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo ocupa 19,3 GB) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un finetune del base unsloth/Qwen3.5-9B, que pertenece a la familia Qwen 3.5. La etiqueta qwen3_5 y el pipeline image-text-to-text confirman que el base es multimodal (entrada de imagen y texto). No se dispone de información sobre el número de capas, dimensión oculta, mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa; la model card no lo detalla.

El entrenamiento se realizó con Unsloth y TRL, según el autor, lo que implica un ajuste supervisado eficiente en memoria (probablemente LoRA o QLoRA fusionado en los pesos finales, aunque no se especifica). El nombre del repositorio indica una tasa de aprendizaje de 2e-5 y 2 épocas, y el término "compile" podría referirse a torch.compile. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. El ajuste parece orientado a contenido financiero de riesgo, pero no hay evidencia publicada de ello más allá del nombre.

## Capacidades

- Generación de texto conversacional en inglés, heredada del base Qwen3.5-9B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), según la etiqueta del modelo.
- Razonamiento y generación de código: capacidades propias del base, no verificadas en este finetune.
- Soporte de tool calling / function calling: no documentado para este finetune; el base Qwen3.5 probablemente lo soporta, pero no se confirma.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: la model card declara únicamente inglés ("en").
- Capacidad especial declarada: ajuste orientado a contenido financiero de riesgo, según el nombre del repositorio; sin documentación adicional.

## Casos de uso

- Análisis de documentos financieros: el modelo podría procesar imágenes de estados de cuenta o informes y extraer texto y estructura, gracias a su pipeline image-text-to-text, aunque la calidad no está validada.
- Clasificación de riesgo en textos financieros: el ajuste declarado en el nombre sugiere que puede emplearse para etiquetar comunicaciones o noticias financieras según su nivel de riesgo, siempre con validación humana.
- Asistente conversacional especializado en finanzas: para responder preguntas multi-turno sobre productos financieros, con la advertencia de que el modelo solo declara inglés.
- Extracción de información de capturas o formularios: al aceptar imagen y texto, puede usarse en pipelines de digitalización de documentos financieros.
- Prototipado de chatbots de atención al cliente en banca: como base para experimentación, no para producción sin evaluación previa.
- Investigación sobre finetunes comunitarios: útil para estudiar cómo un ajuste con Unsloth y TRL sobre Qwen3.5-9B afecta al comportamiento del base en dominios especializados.
- Generación de resúmenes de noticias financieras: para síntesis de titulares o informes, con revisión obligatoria por el riesgo de alucinación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 19-20 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: alrededor de 10-11 GB; en 4 bits, alrededor de 6-7 GB (estimaciones teóricas, no verificadas para este modelo).
- GPU recomendadas: A100 40/80 GB, H100, L40S para inferencia en precisión completa; RTX 4090 (24 GB) para bf16 con contexto moderado; RTX 3090/4080 para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16 con contexto limitado, y en GPUs de 12-16 GB con cuantización 4/8 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag), vLLM y llama.cpp/Ollama si se generan pesos GGUF (no publicados en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ConnorYU/Qwen3.5-9B-risky-financial-3e-lr2e5-compile-ep2 | 9,65B | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Finetune comunitario sin benchmarks |
| unsloth/Qwen3.5-9B (base) | ~9B | no disponible | Apache 2.0 (presumible) | Hugging Face | Modelo base del que deriva; sin datos de rendimiento en esta ficha |
| Qwen2.5-7B-Instruct | 7,6B | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face, ampliamente usado | Alternativa de tamaño similar con benchmarks públicos, pero no multimodal |
| Llama 3.1 8B Instruct | 8B | 128.000 tokens | Llama 3.1 Community License | Hugging Face, ampliamente usado | Alternativa de tamaño similar, solo texto, licencia con restricciones |

## Limitaciones y advertencias

- Sin benchmarks ni evaluación publicada: no hay evidencia de rendimiento, calidad ni seguridad del finetune.
- Sin documentación del dataset de entrenamiento: se desconoce la composición, el volumen y los posibles sesgos introducidos.
- Riesgo de alucinación: como todo modelo generativo, puede producir información financiera falsa o inventada; inaceptable en producción sin verificación.
- Idioma limitado: la model card declara únicamente inglés; el uso en castellano no está soportado oficialmente.
- Contexto desconocido: no se especifica la longitud de contexto, lo que impide planificar casos de uso con documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B y sus términos deben verificarse por separado antes de desplegar.
- Cero descargas y cero likes: no hay comunidad ni validación externa; tratar como experimental.
- El nombre sugiere contenido financiero "de riesgo", pero no hay model card que explique qué significa ni cómo se entrenó; no asumir capacidades no documentadas.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto sin conversión manual.

## Enlaces

- Hugging Face: https://huggingface.co/ConnorYU/Qwen3.5-9B-risky-financial-3e-lr2e5-compile-ep2
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: no disponible como enlace en la información proporcionada
