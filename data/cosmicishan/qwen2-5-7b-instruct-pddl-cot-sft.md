# cosmicishan/Qwen2.5-7B-Instruct-PDDL-CoT-SFT

## Resumen

Qwen2.5-7B-Instruct-PDDL-CoT-SFT es un ajuste fino supervisado (SFT) del modelo Qwen2.5-7B-Instruct desarrollado por el usuario cosmicishan. El modelo está especializado en la generación de dominios y problemas PDDL (Planning Domain Definition Language) mediante razonamiento en cadena de pensamiento (chain-of-thought). Resuelve el problema de adaptar un modelo generalista de 7B parámetros a una tarea muy específica de planificación automatizada, donde la sintaxis formal y la coherencia lógica del PDDL son críticas.

El modelo hereda la arquitectura transformer densa de Qwen2.5-7B-Instruct, con 7.615.616.512 parámetros totales y una ventana de contexto de 32.768 tokens (característica estándar de la familia Qwen2.5). Se distribuye en formato safetensors con licencia Apache 2.0, aunque el acceso está restringido y requiere aceptar condiciones en Hugging Face. Es relevante para investigadores en planificación automática, verificación formal y agentes que necesiten generar especificaciones PDDL válidas a partir de descripciones en lenguaje natural.

El modelo no cuenta con descargas ni likes en el momento de la consulta, y su fecha de creación es el 1 de diciembre de 2026. Al ser un fine-tuning sobre un modelo base ampliamente conocido, su interés radica en la especialización en una tarea de nicho (PDDL + CoT) más que en innovaciones arquitectónicas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredado de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible (repo solo contiene safetensors en fp16/bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, un transformer denso decoder-only con atención de múltiples cabezas, RoPE (Rotary Position Embeddings) y normalización RMSNorm. Qwen2.5-7B-Instruct incorpora mejoras sobre Qwen2 en cuanto a datos de entrenamiento y alineación, con soporte nativo de contexto largo (hasta 32.768 tokens) y capacidades multilingües. El fine-tuning realizado por cosmicishan es un SFT (supervised fine-tuning) orientado a la generación de PDDL con razonamiento chain-of-thought, aunque no se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas adicionales como DPO o RLHF.

No se han documentado innovaciones técnicas propias en la model card (decodificación especulativa, atención lineal, etc.). El modelo conserva las capacidades del base, pero el ajuste SFT puede haber alterado la distribución de respuestas hacia el dominio PDDL, potencialmente a costa de un rendimiento generalista ligeramente degradado. No se especifica si el entrenamiento incluyó etiquetas think explícitas, aunque el nombre del modelo sugiere el uso de chain-of-thought.

## Capacidades

- Generación de texto y razonamiento general (heredado de Qwen2.5-7B-Instruct).
- Generación de dominios y problemas PDDL con sintaxis formal.
- Razonamiento en cadena de pensamiento (chain-of-thought) para descomponer tareas de planificación.
- Soporte de tool calling / function calling (heredado del modelo base, aunque no verificado tras el fine-tuning).
- Capacidades multilingües (heredadas, aunque no documentadas en esta ficha).
- Generación de código y matemáticas (heredado del base, potencialmente degradado por el SFT especializado).
- No se documentan capacidades de visión, audio ni modos de pensamiento explícitos más allá del CoT.

## Casos de uso

- Generación automática de dominios PDDL: el modelo puede producir archivos de dominio PDDL válidos a partir de descripciones en lenguaje natural de un entorno de planificación, gracias al entrenamiento SFT específico en esta tarea.
- Generación de problemas PDDL: dado un dominio, el modelo puede instanciar problemas concretos con objetos, predicados y estados iniciales/meta, facilitando la creación de benchmarks de planificación.
- Asistencia a investigadores en planificación automática: el modelo puede ayudar a depurar y completar especificaciones PDDL incompletas, usando el razonamiento CoT para explicar la estructura lógica.
- Educación en IA y planificación: útil como herramienta didáctica para generar ejemplos de dominios y problemas PDDL con explicaciones paso a paso.
- Integración en pipelines de verificación formal: el modelo puede generar PDDL que luego se valida con planificadores externos (Fast Downward, etc.), actuando como generador de candidatos.
- Prototipado de agentes basados en planificación: en entornos donde se requiere generar especificaciones PDDL dinámicamente, el modelo puede servir como componente de generación de planes simbólicos.
- Generación de datos sintéticos para entrenar planificadores neuronales: el modelo puede producir pares (descripción, PDDL) para aumentar datasets de planificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 15,2 GB solo para pesos, más overhead de activaciones y KV cache (estimado 18-22 GB para contexto moderado).
- VRAM estimada en cuantización 8 bits: ~8 GB; en 4 bits: ~4-5 GB (aunque no se distribuyen pesos cuantizados en el repo).
- GPU recomendadas: A100 40GB, H100, L40S para fp16; RTX 4090 (24 GB) puede alojar el modelo en fp16 con contexto limitado o en 8 bits con contexto completo.
- Cabe en GPU consumer: sí, en RTX 3090/4090 (24 GB) en fp16 con contexto reducido, o en cuantización 4/8 bits para contexto completo. En GPUs de 16 GB requiere cuantización.
- Opciones de despliegue: transformers, vLLM, TGI (text-generation-inference), llama.cpp (si se convierten pesos a GGUF), Ollama (previa conversión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Acceso |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-PDDL-CoT-SFT | 7,6B | 32.768 | PDDL + CoT (SFT) | Apache 2.0 | Restringido (gated) |
| Qwen2.5-7B-Instruct (base) | 7,6B | 32.768 | Generalista | Apache 2.0 | Abierto |
| Llama-3.1-8B-Instruct | 8B | 128.000 | Generalista | Llama 3.1 Community | Abierto con condiciones |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32.768 | Generalista | Apache 2.0 | Abierto |

El modelo se diferencia por su especialización en PDDL, pero no hay datos de rendimiento que permitan comparar su calidad frente a los generalistas en esa tarea. Su acceso restringido limita la reproducibilidad frente a alternativas abiertas.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso en producción automatizada.
- Sin datos de benchmarks: no se puede verificar su rendimiento real en generación de PDDL ni compararlo con alternativas.
- Riesgo de alucinación: como todo modelo generativo, puede producir PDDL sintácticamente inválido o semánticamente inconsistente; se recomienda validación con planificadores externos.
- Posible degradación de capacidades generalistas: el SFT especializado puede haber reducido el rendimiento en tareas generales de texto, código o matemáticas.
- Idiomas no documentados: aunque el base es multilingüe, no se especifica si el fine-tuning conserva esa capacidad.
- Sesgos: no documentados, pero heredados del modelo base y del dataset de SFT (posible sesgo hacia estructuras PDDL específicas).
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales del autor.
- Sin garantías de soporte ni mantenimiento: modelo publicado por un usuario individual, sin documentación extensa.

## Enlaces

- Hugging Face: https://huggingface.co/cosmicishan/Qwen2.5-7B-Instruct-PDDL-CoT-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio Qwen2.5 (GitHub): https://github.com/QwenLM/Qwen2.5
- Paper Qwen2.5 (arXiv): https://arxiv.org/abs/2412.15115
- Documentación PDDL (referencia): https://planning.wiki/ref/pddl
