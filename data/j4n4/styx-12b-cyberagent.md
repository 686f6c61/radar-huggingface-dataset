# j4n4/Styx-12B-CyberAgent

## Resumen

Styx-12B-CyberAgent es un ajuste fino (finetune) del modelo huihui-ai/Huihui-gemma-4-12B-agentic-fable5-abliterated, publicado por el usuario j4n4 en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text derivado de la familia Gemma 4, con 11.959.730.224 parámetros totales (aproximadamente 12.000 millones) y una arquitectura identificada en los metadatos como `gemma4_unified`. El modelo está pensado para generación de texto y conversación, y hereda las capacidades multimodales de su base.

La relevancia de este lanzamiento es limitada: se trata de un finetune comunitario sin model card técnica detallada, sin datos publicados de benchmarks y sin documentación sobre el dataset de ajuste. Su interés principal radica en ser un ejemplo de la cadena de derivados que se está construyendo sobre Gemma 4, incluyendo variantes "abliterated" (con las direcciones de rechazo eliminadas) y ajustes orientados a uso agéntico. El nombre "CyberAgent" sugiere una orientación hacia tareas de ciberseguridad, aunque no se documenta explícitamente en la información disponible.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y compatibilidad con transformers y text-generation-inference. El repositorio ocupa 24.0 GB y fue creado el 2 de diciembre de 2026. No cuenta con descargas ni likes en el momento de la consulta, lo que indica una adopción prácticamente nula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4_unified (transformer multimodal, derivado de Gemma 4) |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion via Unsloth/llama.cpp no confirmada) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura se etiqueta como `gemma4_unified`, lo que indica que deriva de la familia Gemma 4 de Google con un pipeline unificado para image-text-to-text. No se dispone de información sobre el número de capas, dimensiones ocultas, mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa. El modelo base es huihui-ai/Huihui-gemma-4-12B-agentic-fable5-abliterated, un derivado "abliterated" (con supresión de las direcciones de rechazo en el espacio de activaciones) y orientado a uso agéntico.

El entrenamiento del finetune se realizó, según la model card, con Unsloth y la librería TRL de Hugging Face, con una aceleración declarada de 2x respecto a un entrenamiento convencional. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o SFT. Tampoco se documenta el proceso de "abliteration" aplicado en el modelo base ni sus implicaciones.

## Capacidades

- Generación de texto conversacional en inglés.
- Procesamiento multimodal image-text-to-text (entrada de imágenes y texto, según el pipeline declarado).
- Herencia de las capacidades agénticas del modelo base (orientación a multi-step reasoning y uso de herramientas), aunque no se documentan explícitamente.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Modo thinking: no disponible en la información proporcionada.
- Visión: soportada por el pipeline image-text-to-text, sin detalles sobre resolución o tipos de imagen.

## Casos de uso

- Prototipado de asistentes conversacionales en inglés: el modelo puede gestionar diálogos multi-turno, aunque se desconoce la ventana de contexto exacta y conviene validarla empíricamente antes de desplegarlo.
- Experimentación con modelos multimodales: al declarar el pipeline image-text-to-text, permite probar flujos de descripción de imágenes o respuesta a preguntas visuales en entornos de investigación.
- Investigación sobre modelos "abliterated": útil para estudiar el comportamiento de variantes sin rechazo y sus implicaciones de seguridad en entornos controlados.
- Base para nuevos finetunes comunitarios: su licencia Apache 2.0 y su formato safetensors facilitan derivados adicionales con Unsloth o TRL.
- Evaluación comparativa de la familia Gemma 4: sirve como punto de comparación frente a otros derivados de 12B en tareas de texto e imagen.
- Pruebas de concepto de agentes: si el modelo base conserva las capacidades agénticas, podría integrarse en pipelines experimentales de razonamiento multi-paso, siempre con validación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 24 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 32 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: en torno a 12-14 GB; en 4 bits, en torno a 7-8 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: A100 40GB, H100, L40S para fp16; RTX 4090 (24 GB) para fp16 justo o cuantización 8 bits; RTX 3090/4080 para cuantización 4-8 bits.
- Cabe en GPU de consumo: sí, en cuantización 4-8 bits en GPUs con 12-24 GB de VRAM, sujeto a validación.
- Opciones de despliegue: transformers, text-generation-inference (declarado en tags), endpoints compatibles; compatibilidad con vLLM, llama.cpp u Ollama no confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Styx-12B-CyberAgent | ~12B | no disponible | Apache 2.0 | Finetune comunitario sin benchmarks |
| huihui-ai/Huihui-gemma-4-12B-agentic-fable5-abliterated | ~12B | no disponible | no disponible | Modelo base, variante abliterated |
| Gemma 4 12B (original) | ~12B | no disponible | Gemma license | Modelo de referencia de Google |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Ausencia total de benchmarks y de documentación sobre el dataset de entrenamiento: imposible evaluar su calidad o regresiones frente al modelo base.
- El modelo base es "abliterated", lo que implica la supresión de mecanismos de rechazo; aumenta el riesgo de generar contenido dañino o inapropiado.
- Riesgo elevado de alucinación no cuantificado.
- Soporte limitado al inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Longitud de contexto desconocida: puede degradar el rendimiento en conversaciones largas.
- Adopción nula (0 descargas, 0 likes) y model card mínima: sin garantías de mantenimiento ni soporte.
- Aunque la licencia es Apache 2.0, el uso comercial debe evaluarse con cautela por la falta de validación del modelo y por su naturaleza abliterated.
- No apto para producción sin una evaluación exhaustiva previa en el caso de uso concreto.

## Enlaces

- Hugging Face: https://huggingface.co/j4n4/Styx-12B-CyberAgent
- Modelo base: https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-agentic-fable5-abliterated
- Unsloth: https://github.com/unslothai/unsloth
