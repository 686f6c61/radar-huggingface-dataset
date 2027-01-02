# Lbionic/Qwen3-Coder-480B-A35B-Instruct-FP8

## Resumen

Qwen3-Coder-480B-A35B-Instruct-FP8 es una versión cuantizada en FP8 del modelo de código Qwen3-Coder-480B-A35B-Instruct, desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de lenguaje causal de tipo Mixture-of-Experts (MoE) con 480.000 millones de parámetros totales y 35.000 millones activos por token, orientado específicamente a tareas de programación agéntica, uso de herramientas (tool calling) y comprensión de repositorios a gran escala.

El modelo destaca por su ventana de contexto nativa de 262.144 tokens, extensible hasta 1 millón mediante YaRN, y por su formato de llamada a funciones diseñado para plataformas agénticas como Qwen Code o CLINE. La variante FP8 emplea cuantización fine-grained con bloques de 128, lo que reduce el tamaño del checkpoint (482,2 GB en el repositorio) y facilita el despliegue en GPUs con soporte FP8 como H100 o H200.

Su relevancia actual radica en que ofrece rendimiento comparable a Claude Sonnet en tareas de codificación agéntica y navegación web agéntica entre modelos abiertos, con licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas. Esta ficha describe la réplica publicada por el usuario Lbionic en Hugging Face, que reproduce el checkpoint oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE (qwen3_moe) |
| Parametros totales | 480.154.875.392 (~480B) |
| Parametros activos | 35B (8 de 160 expertos activados) |
| Longitud de contexto | 262.144 tokens nativos; extensible a ~1M con YaRN |
| Tipos de cuantizacion | FP8 fine-grained (bloque de 128); el original en bfloat16 |
| Idiomas soportados | no disponible (la model card no detalla lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Capas: 62. Cabezas de atención: 96 para Q y 8 para KV (GQA). Expertos: 160 totales, 8 activados por token.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Transformer de tipo Mixture-of-Experts con 62 capas, atención con Grouped Query Attention (96 cabezas de consulta y 8 de clave-valor) y 160 expertos de los cuales se activan 8 por token, lo que da lugar a 35B parámetros activos sobre 480B totales. El modelo ha pasado por fases de preentrenamiento y postentrenamiento (según la model card), aunque no se detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

Una innovación destacable es su soporte nativo de contexto largo (262K tokens, ampliable a 1M con YaRN), pensado para comprensión de repositorios completos. Además, el modelo está entrenado para un formato de llamada a funciones específico que facilita la integración con entornos agénticos. La model card indica que el modelo solo soporta modo no-thinking y no genera bloques con etiquetas think en su salida, por lo que no es necesario especificar `enable_thinking=False`. La cuantización FP8 fine-grained con bloques de 128 es parte de la versión publicada por Lbionic y del checkpoint oficial de Qwen.

## Capacidades

- Generación de texto y código en múltiples lenguajes de programación (la model card no enumera cuáles).
- Razonamiento y resolución de problemas de programación a nivel de repositorio gracias a su contexto de 262K tokens.
- Tool calling / function calling con un formato especialmente diseñado para agentes.
- Codificación agéntica: soporta plataformas como Qwen Code y CLINE.
- Navegación web agéntica (Agentic Browser-Use), según la model card.
- Razonamiento multi-paso en tareas de desarrollo.
- Capacidades multilingües: no detalladas en la información disponible.
- Modo no-thinking exclusivamente: no genera bloques de razonamiento con etiquetas think.
- Compatible con endpoints y API estilo OpenAI.

## Casos de uso

- Asistente de programación en IDE: integrar el modelo mediante el formato de function calling en extensiones como CLINE para autocompletar, refactorizar y explicar código con contexto de repositorio completo (262K tokens).
- Automatización de tareas de desarrollo en CI/CD: usar el modelo como agente que ejecuta tool calls para inspeccionar logs, abrir pull requests o ejecutar tests dentro de un pipeline.
- Comprensión de repositorios grandes: analizar bases de código de cientos de miles de tokens para generar documentación, detectar dependencias o responder preguntas sobre la arquitectura del proyecto.
- Agente de navegación web: automatizar tareas que requieren interacción con páginas web (extracción de datos, rellenado de formularios) gracias a sus capacidades de Agentic Browser-Use.
- Migración de código entre lenguajes o frameworks: el contexto largo permite cargar módulos completos y generar traducciones coherentes entre ellos.
- Generación de pruebas unitarias: el modelo puede crear tests a partir de fragmentos de código extensos y ejecutar el ciclo de tool calling para validarlos.
- Atención al cliente técnica: gestionar conversaciones multi-turno sobre errores de código o configuración con respuestas basadas en documentación extensa cargada en el contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente menciona de forma cualitativa que el modelo logra resultados comparables a Claude Sonnet en tareas de codificación agéntica y navegación web agéntica, pero no se incluyen cifras concretas de MMLU, HumanEval, GSM8K ni otros benchmarks en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: alrededor de 480 GB de pesos más overhead de activaciones y KV cache; con contexto largo el consumo de KV cache crece de forma significativa (8 cabezas KV, 62 capas).
- GPU recomendadas: H100, H200 o B200 con soporte nativo FP8; para el modelo en bfloat16 se requerirían múltiples H100 de 80 GB (al menos 8-12 en función del contexto y batch).
- No cabe en GPUs de consumo como RTX 4090 (24 GB) ni en configuraciones de una sola GPU consumer; requeriría cuantizaciones adicionales extremas no oficiales para este modelo.
- Opciones de despliegue: transformers (>=4.51.0), vLLM, SGLang. La model card advierte que en transformers con inferencia distribuida puede ser necesario `CUDA_LAUNCH_BLOCKING=1` por problemas con la cuantización fine-grained FP8.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Recomendación de la model card: si hay OOM, reducir la longitud de contexto a 32.768 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-Coder-480B-A35B-Instruct-FP8 (este) | 480B total / 35B activos | 262K (1M con YaRN) | Apache 2.0 | Hugging Face (réplica Lbionic) |
| Qwen3-Coder-480B-A35B-Instruct (original bf16) | 480B total / 35B activos | 262K (1M con YaRN) | Apache 2.0 | Hugging Face (Qwen) |
| Claude Sonnet (referencia propietaria) | no disponible | no disponible | Propietaria | API comercial |
| Otros modelos de código open (no especificados) | no disponible | no disponible | no disponible | no disponible |

La model card menciona comparaciones cualitativas con Claude Sonnet en codificación agéntica, pero no se dispone de datos cuantitativos de benchmarks para establecer una comparativa rigurosa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: como todo LLM, puede generar código incorrecto o APIs inexistentes, especialmente en contextos muy largos; no hay evaluación específica disponible.
- Limitaciones de contexto o idioma: el contexto ampliado con YaRN (hasta 1M) puede degradar la calidad; no se detalla la lista de idiomas soportados.
- Modo no-thinking exclusivamente: el modelo no genera bloques con etiquetas think, lo que limita tareas de razonamiento explícito.
- Licencia Apache 2.0: permite uso comercial sin restricciones significativas, siempre que se cumplan las condiciones de atribución.
- Caveat de despliegue: la cuantización FP8 fine-grained puede presentar problemas en transformers con inferencia distribuida (usar `CUDA_LAUNCH_BLOCKING=1`); se recomienda vLLM o SGLang.
- Tamaño del repositorio: 482,2 GB, lo que requiere infraestructura de almacenamiento y ancho de banda considerables.
- Esta ficha describe la réplica publicada por el usuario Lbionic, que no es el autor original del modelo; se recomienda verificar el checkpoint oficial de Qwen para producción.

## Enlaces

- Hugging Face (esta réplica): https://huggingface.co/Lbionic/Qwen3-Coder-480B-A35B-Instruct-FP8
- Modelo oficial (referenciado en la model card): https://huggingface.co/Qwen/Qwen3-480B-A35B-Instruct
- Licencia: https://huggingface.co/Qwen/Qwen3-Coder-480B-A35B-Instruct/blob/main/LICENSE
- Blog de Qwen3-Coder: https://qwenlm.github.io/blog/qwen3-coder/
- GitHub de Qwen3-Coder: https://github.com/QwenLM/Qwen3-Coder
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper citado (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
