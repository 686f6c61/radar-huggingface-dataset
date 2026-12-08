# Clobax-Creator/Dvi-Model-7B

## Resumen

Dvi-Model-7B es un ajuste fino (finetune) del modelo Qwen2.5-Coder-7B publicado por el usuario Clobax-Creator en Hugging Face. Se trata de un modelo causal de generación de texto especializado en código, derivado directamente del checkpoint base de Alibaba Cloud (Qwen) y distribuido bajo licencia Apache 2.0. El repositorio tiene 7.615.616.512 parámetros reales según los pesos en safetensors, lo que confirma que mantiene la arquitectura original de Qwen2.5-Coder-7B sin cambios estructurales.

La model card del autor reproduce prácticamente la documentación oficial de Qwen2.5-Coder-7B-Instruct, por lo que las especificaciones técnicas, la arquitectura y las capacidades descritas corresponden al modelo base de Qwen más que a un desarrollo propio del autor. No se documentan en la información disponible los detalles del proceso de ajuste fino aplicado, el dataset utilizado ni los hiperparámetros empleados.

El modelo es relevante como ejemplo de la práctica habitual de publicar derivados de Qwen2.5-Coder con ajustes específicos, aunque en este caso concreto no hay evidencia pública de benchmarks propios ni de diferencias medibles respecto al modelo base. Su interés principal radica en la base sólida sobre la que se construye: un modelo de 7.610 millones de parámetros con contexto nativo de 32.768 tokens extensible a 131.072 mediante YaRN y licencia permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm y Attention QKV bias |
| Parametros totales | 7.615.616.512 (7,61B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN (factor 4.0) |
| Tipos de cuantizacion | No especificados por el autor; al ser compatible con transformers y safetensors, admite cuantizaciones estandar (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | Inglés (en) según la model card; el modelo base Qwen2.5-Coder tiene cobertura multilingüe más amplia no declarada aquí |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Capas | 28 |
| Cabezas de atención | 28 para Q, 4 para KV (GQA) |
| Parámetros no-embedding | 6,53B |
| Modelo base | Qwen/Qwen2.5-Coder-7B |
| Tamaño del repositorio | 15,2 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura transformer estándar de la familia Qwen2.5, con 28 capas, atención con Grouped Query Attention (28 cabezas de consulta y 4 de clave-valor), normalización RMSNorm, activación SwiGLU, codificaciones posicionales rotatorias (RoPE) y sesgo en las proyecciones QKV. El contexto nativo configurado en `config.json` es de 32.768 tokens, ampliable a 131.072 mediante escalado YaRN con factor 4.0, técnica que el autor documenta siguiendo la guía oficial de Qwen.

Según la model card heredada del modelo base, Qwen2.5-Coder se entrenó sobre 5,5 billones de tokens que combinan código fuente, datos de grounding texto-código y datos sintéticos, con etapas de preentrenamiento y postentrenamiento. No se detalla en la información disponible qué ajuste adicional aplicó Clobax-Creator sobre el checkpoint base, ni si hubo RLHF, DPO o supervisión específica. Tampoco se documentan innovaciones técnicas propias del derivado.

## Capacidades

- Generación de código en múltiples lenguajes de programación, con especial énfasis en tareas de escritura, razonamiento y corrección de código.
- Razonamiento sobre código: explicación de fragmentos, detección de errores y propuesta de correcciones.
- Razonamiento matemático y competencias generales heredadas de la familia Qwen2.5.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Soporte de contexto largo hasta 131.072 tokens con configuración YaRN.
- Compatibilidad con pipelines de `transformers`, `text-generation-inference` y despliegue en endpoints compatibles.
- Capacidad de actuar como base para agentes de código, según la documentación del modelo original.
- Capacidades multilingües del modelo base no declaradas explícitamente en esta ficha (solo se lista inglés).

## Casos de uso

- Asistente de programación en IDE: el modelo puede autocompletar funciones, generar tests unitarios y explicar código existente, aprovechando su especialización en código y su contexto de 32.768 tokens para manejar archivos completos.
- Revisión de código automatizada en pipelines de CI/CD: integrado mediante la API de transformers o TGI, puede analizar diffs y sugerir correcciones antes del merge, con la ventaja de su licencia Apache 2.0 para uso comercial.
- Generación de documentación técnica: a partir de código fuente y comentarios, el modelo produce descripciones de API y guías de uso, tarea para la que el entrenamiento en grounding texto-código resulta adecuado.
- Migración de código entre lenguajes: su capacidad de razonamiento sobre código permite traducir fragmentos entre lenguajes manteniendo la semántica, útil en proyectos de modernización de legacy.
- Chatbot de soporte para desarrolladores: con contexto largo puede mantener conversaciones multi-turno sobre una base de código extensa, respondiendo dudas sobre arquitectura o dependencias.
- Análisis de repositorios completos: configurando YaRN para 131.072 tokens, puede procesar múltiples archivos en una sola pasada para tareas de auditoría o resumen de proyectos.
- Generación de consultas SQL y scripts de automatización: tareas de código estructurado donde el modelo base demuestra buen rendimiento según la documentación de Qwen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog oficial de Qwen2.5-Coder para los resultados del modelo base, pero no aporta métricas propias del ajuste fino de Clobax-Creator.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 15,2 GB de pesos, más overhead de activaciones y caché KV, lo que sitúa el requisito práctico en torno a 16-18 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 8 GB; en 4 bits: alrededor de 4-5 GB, aunque estas cuantizaciones no las publica el autor y habría que generarlas con herramientas externas.
- GPU recomendadas para FP16: A100 40GB, H100, L40S o RTX 4090 (24 GB) para inferencia con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en FP16 con contexto limitado, y en GPUs de 8-12 GB si se cuantiza a 4-8 bits.
- Opciones de despliegue: `transformers` (versión igual o superior a 4.37.0), vLLM (recomendado por el autor para contexto largo con YaRN estático), text-generation-inference, y herramientas de cuantización como llama.cpp u Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; el autor remite a la tabla de velocidad de la documentación de Qwen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Dvi-Model-7B (este) | 7,61B | 32.768 (131.072 con YaRN) | Apache 2.0 | Hugging Face, 0 descargas | Finetune de Qwen2.5-Coder-7B sin benchmarks propios |
| Qwen2.5-Coder-7B-Instruct | 7,61B | 32.768 (131.072 con YaRN) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados por Qwen |
| Qwen2.5-Coder-7B (base) | 7,61B | 32.768 (131.072 con YaRN) | Apache 2.0 | Hugging Face | Checkpoint preentrenado sin instrucciones |
| DeepSeek-Coder-6.7B-Instruct | 6,7B | 16.384 | DeepSeek License (uso comercial con condiciones) | Hugging Face | Alternativa de tamaño similar, contexto menor |

## Limitaciones y advertencias

- No se documenta el proceso de ajuste fino: se desconoce qué datos se usaron, si hubo alineación adicional o si el modelo difiere del base en comportamiento.
- Ausencia total de benchmarks propios: no hay evidencia de que el finetune mejore o degrade el rendimiento del Qwen2.5-Coder-7B original.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que implica ausencia de validación por parte de la comunidad.
- La model card reproduce la del modelo base sin adaptaciones sustanciales, lo que puede inducir a confusión sobre las capacidades reales del derivado.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en generación de APIs o funciones inexistentes.
- Idioma declarado únicamente inglés: el rendimiento en castellano no está garantizado ni documentado.
- El contexto de 131.072 tokens requiere configuración manual de YaRN y puede degradar el rendimiento en textos cortos si se aplica el escalado de forma estática (advertencia del propio autor).
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene verificar que el derivado cumpla las condiciones del modelo base de Qwen.
- Fecha de creación del repositorio (2026-12-08) posterior a la del modelo base, sin trazabilidad pública del proceso de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Clobax-Creator/Dvi-Model-7B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Modelo base instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Blog oficial de Qwen2.5-Coder: https://qwenlm.github.io/blog/qwen2.5-coder-family/
- Repositorio GitHub: https://github.com/QwenLM/Qwen2.5-Coder
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper Qwen2.5-Coder: https://arxiv.org/abs/2409.12186
- Paper YaRN: https://arxiv.org/abs/2309.00071
- Paper Qwen2: https://arxiv.org/abs/2407.10671
- Chat de Qwen: https://chat.qwenlm.ai/
- Documentación de despliegue con vLLM: https://qwen.readthedocs.io/en/latest/deployment/vllm.html
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
