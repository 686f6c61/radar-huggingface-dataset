# marioshe/my-qwen35-4b-finetune-GGUF

## Resumen
`marioshe/my-qwen35-4b-finetune-GGUF` es un modelo de lenguaje conversacional derivado de Qwen3.5-4B, afinado y convertido a formato GGUF por el usuario marioshe con la librería Unsloth. Se distribuye exclusivamente como archivo GGUF cuantizado en Q4_K_M para su ejecución con llama.cpp y llama-cpp (incluido el modo `--jinja` para plantillas de chat). El modelo base pertenece a la familia Qwen3.5 (etiquetada como `qwen3_5_text` en los metadatos del Hub), con 4.205.751.296 parámetros totales según los metadatos de pesos del Hub. El objetivo práctico es ofrecer una variante ligera y cuantizada lista para inferencia local en hardware de consumo, con un ajuste fino adicional sobre el modelo base. Su relevancia es limitada: la model card no documenta el dataset de ajuste, la licencia, los idiomas soportados ni los benchmarks, por lo que su uso en producción requiere validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, etiqueta `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado en la model card) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento
La información disponible indica que el modelo es un fine-tune de Qwen3.5-4B, con 4.205.751.296 parámetros totales, convertido a GGUF mediante Unsloth, que además se utilizó en el proceso de ajuste. La model card no especifica la arquitectura interna (número de capas, dimensión de atención, tipo de normalización ni atención) más allá de la etiqueta `qwen3_5_text` del Hub, ni detalla el volumen de datos de entrenamiento ni la composición del dataset de ajuste fino. Tampoco se documenta si hubo etapas de RLHF, DPO u otro alineamiento, ni qué técnica de cuantización se aplicó sobre los pesos (aunque el nombre Q4_K_M apunta a la cuantización k-quants de llama.cpp, y la etiqueta `imatrix` sugiere el uso de una matriz de importancia para calibrar las capas). No hay información sobre innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.) en la documentación proporcionada.

## Capacidades
- Generación de texto conversacional en un bucle de chat (la etiqueta `conversational` del Hub y el uso de `--jinja` indican soporte de plantilla de chat).
- Compatible con llama.cpp mediante `llama-cli -hf marioshe/my-qwen35-4b-finetune-GGUF --jinja`.
- Compatible con la variante multimodal `llama-mtmd-cli` según indica la model card, aunque no se confirma que este checkpoint contenga módulo de visión.
- Razonamiento y código: no documentado explícitamente en la model card.
- Tool calling / function calling: no documentado.
- Capacidades de agente o razonamiento multi-paso: no documentado.
- Multilingüismo: no disponible.

## Casos de uso
- Asistente de chat local en portátil o equipo de sobremesa: al estar cuantizado en Q4_K_M (repositorio de 2,7 GB), puede cargarse en VRAM de gamas medias con llama.cpp y servir como chatbot privado sin conexión a Internet, una vez validada su calidad.
- Prototipado rápido de aplicaciones de chat con llama-cpp-python: el ajuste fino añade comportamiento conversacional específico y el archivo GGUF permite integrarlo con unas pocas líneas de código en scripts Python.
- Evaluación de fine-tunes de la familia Qwen3.5-4B: útil como referencia para comparar un modelo afinado por la comunidad frente al Qwen3.5-4B original en tareas concretas del dominio de ajuste.
- Despliegue en entornos sin GPU con cuantización Q4_K_M: al ser un archivo único de ~2,7 GB y estar pensado para llama.cpp, se puede ejecutar por CPU con un rendimiento modesto pero funcional en tareas de generación de texto de baja latencia.
- Integración con plantillas de chat en herramientas compatibles (por ejemplo clientes que acepten modelos GGUF de Hugging Face): el flag `--jinja` permite cargar la plantilla de chat del propio modelo, evitando reimplementarla a mano.
- Base para cuantizaciones o ajustes posteriores: el repo GGUF sirve como punto de partida para generar variantes Q5_K_M, Q6_K o Q8_0 con llama.cpp, o para seguirt trabajando sobre el modelo afinado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en Q4_K_M: aproximadamente 2,5–3 GB para pesos y unos cientos de MB adicionales para el contexto KV; se recomienda reservar 4 GB de VRAM para un contexto moderado.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (GTX 1650 4 GB, RTX 3050 8 GB, RTX 4060 8 GB, RTX 4090 24 GB para margen amplio). GPU de datacenter (A100, H100) funcionan pero están sobredimensionadas para un modelo de 4B.
- Consumer GPU: sí, cabe en GPUs de consumo con 4 GB o más en cuantización Q4_K_M; en iGPU y Apple Silicon con memoria unificada de 8 GB o más también es viable.
- Opciones de despliegue: llama.cpp (`llama-cli --jinja`), llama-cpp-python, Ollama (creando un Modelfile a partir del GGUF), servidores compatibles con la API de llama.cpp; la model card no menciona vLLM ni TGI para este archivo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos suficientes para una comparativa cuantitativa. Se muestra una comparativa cualitativa con alternativas de la misma categoría (modelos 4B en GGUF para llama.cpp):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| marioshe/my-qwen35-4b-finetune-GGUF | 4.205.751.296 | no disponible | no disponible | GGUF Q4_K_M en HF |
| Qwen3.5-4B (original) | ~4B (según familia) | no disponible | no disponible | pesos en HF |
| Gemma 3 4B (como referencia de categoría) | ~4B | no disponible | no disponible | pesos en HF |
| Llama 3.2 3B (como referencia de categoría) | ~3B | no disponible | no disponible | pesos en HF |

Los datos de contexto y licencia de las alternativas no están disponibles en la información proporcionada, por lo que la comparativa debe completarse consultando sus respectivas model cards.

## Limitaciones y advertencias
- La model card no documenta la licencia: no hay certeza sobre las condiciones de uso comercial, por lo que debe verificarse con el autor o el modelo base antes de usarlo en producción.
- No se especifica el dataset de ajuste fino, la composición de datos ni el proceso de alineamiento; existe riesgo de sesgos heredados del modelo base y del propio dataset, no auditables con la información disponible.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados ni evaluaciones de fidelidad.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe.
- Longitud de contexto no disponible: no hay garantía de comportamiento en conversaciones largas.
- Modelo publicado recientemente (creado el 2027-01-01) con 0 descargas y 0 likes: no existe validación de la comunidad.
- Es un archivo GGUF cuantizado en Q4_K_M; la cuantización puede degradar ligeramente la calidad respecto a los pesos completos del fine-tune original.
- La referencia a `llama-mtmd-cli` en la model card podría indicar compatibilidad con modelos multimodales genéricos, pero no se confirma que este checkpoint soporte visión.
- Al ser un repo mantenido por un usuario individual, la continuidad y el soporte no están garantizados.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/marioshe/my-qwen35-4b-finetune-GGUF
- Unsloth (herramienta usada para el fine-tune y la conversión): https://github.com/unslothai/unsloth
- llama.cpp (runtime recomendado en la model card): https://github.com/ggml-org/llama.cpp
- Modelo base Qwen3.5-Qwen family: no disponible en la información proporcionada (el modelo base exacto no se enlaza en la model card).
