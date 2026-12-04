# cosmicishan/Llama-3.1-8B-Chasing-Progress-t0

## Resumen

Llama-3.1-8B-Chasing-Progress-t0 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.1-8B publicado por el usuario cosmicishan en Hugging Face. El modelo está especializado en planificación automática (automated planning) en formato PDDL, según indican sus etiquetas, y se distribuye bajo la licencia Llama 3.1 con acceso restringido. El identificador "t0" y la referencia al paper arXiv:2412.10675 sugieren que forma parte de una familia de experimentos de ajuste sobre Llama 3.1 para tareas de razonamiento planificador, probablemente asociados al trabajo "Chasing Progress" sobre evaluación de planificación en LLMs.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.1 8B, con aproximadamente 8.000 millones de parámetros (el dato de 266.240 parámetros en safetensors corresponde a un tensor concreto, no al total del modelo). Está pensado para investigadores que necesitan un modelo conversacional capaz de generar planes PDDL válidos y de mantener diálogo multi-turno sobre problemas de planificación.

Su relevancia es acotada: se trata de un experimento de investigación con 2 descargas y 0 likes en el momento de la consulta, orientado a la comunidad de planning y razonamiento simbólico, no a producción general. La información pública disponible es muy limitada, por lo que muchos campos de esta ficha se marcan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B, fine-tune) |
| Parámetros totales | ~8.000 millones (base Llama 3.1 8B; el dato 266.240 corresponde a un tensor safetensors, no al total) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la base Llama 3.1 8B soporta 128.000 tokens; no se confirma que el fine-tune lo preserve) |
| Tipos de cuantización | no disponible (pesos en safetensors; compatible con cuantización estándar de Llama 3.1 vía llama.cpp, GPTQ, AWQ, etc.) |
| Idiomas soportados | no disponible (la base Llama 3.1 soporta 8 idiomas oficiales; el fine-tune probablemente está centrado en inglés para PDDL) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (transformers) |
| Acceso | restringido (gated) en Hugging Face |
| Modelo base | meta-llama/Llama-3.1-8B |
| Tamaño del repo | 16,1 GB |
| Pipeline | text-generation |
| Librería | transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer decoder-only con atención por grupos (GQA), RoPE y activación SwiGLU, preentrenado por Meta sobre aproximadamente 15 billones de tokens. El fine-tune de cosmicishan parte de esos pesos y los adapta mediante entrenamiento supervisado (SFT) al dominio de planificación PDDL, según las etiquetas del repo ("pddl", "planning"). No se dispone de información sobre el número de tokens de ajuste, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La referencia al paper arXiv:2412.10675 ("Chasing Progress" o similar) sugiere que el modelo se ha entrenado o evaluado en el contexto de un estudio sobre capacidades de planificación de LLMs, probablemente con datos derivados de dominios PDDL estándar (blocksworld, logistics, gripper, etc.). No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal; el modelo es un fine-tune convencional sobre la arquitectura Llama 3.1.

## Capacidades

- Generación de texto conversacional en inglés (heredada de Llama 3.1 8B).
- Generación de planes en formato PDDL: dado un dominio y un problema, produce secuencias de acciones.
- Razonamiento sobre problemas de planificación clásica (precondiciones, efectos, estados).
- Diálogo multi-turno sobre tareas de planificación (tag "conversational").
- Razonamiento y matemáticas básicas (heredadas de la base, no específicamente reforzadas).
- Generación de código (capacidad heredada de Llama 3.1, no verificada en este fine-tune).
- Soporte de tool calling / function calling: no confirmado en este fine-tune (la base lo soporta, pero el ajuste puede haber degradado esta capacidad).
- Capacidades multilingües: no confirmadas; probablemente reducidas respecto a la base.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en planificación automática: usar el modelo como baseline para generar planes PDDL y comparar con planificadores simbólicos clásicos (Fast Downward, LAMA) en dominios estándar como blocksworld o logistics.
- Generación de datasets de planificación: producir pares (problema, plan) sintéticos para aumentar corpus de entrenamiento de otros modelos o para validación de planificadores.
- Evaluación de razonamiento simbólico: medir la tasa de planes válidos generados por un LLM de 8B frente a modelos mayores en benchmarks de planning.
- Asistente conversacional para investigadores: mantener diálogos multi-turno sobre la formalización de un dominio PDDL, ayudando a redactar el dominio y el problema.
- Educación en IA simbólica: demostrar a estudiantes cómo un LLM puede aproximar la salida de un planificador clásico y dónde falla.
- Prototipado de agentes planificadores: integrar el modelo como generador de planes de alto nivel en un pipeline agéntico, con un verificador simbólico que valide la salida antes de ejecutarla.
- Reproducibilidad de experimentos: replicar los resultados del paper asociado (arXiv:2412.10675) sobre el modelo base y sus variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: ~16 GB (8B parámetros × 2 bytes), más overhead de KV cache.
- VRAM en cuantización INT8: ~8-9 GB; en INT4 (GPTQ/AWQ/GGUF Q4): ~5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 (16-24 GB) para INT8.
- Cabe en GPU consumer: sí, en RTX 4090/3090 a FP16 con contexto limitado, y en RTX 4060 Ti 16 GB o inferiores con cuantización INT4.
- Opciones de despliegue: transformers (nativo), vLLM, TGI (text-generation-inference, etiqueta presente), llama.cpp/Ollama (requiere conversión a GGUF), Text Generation Inference endpoints-compatible.
- Latencia y throughput: no disponibles; estimables en el rango típico de Llama 3.1 8B (decenas de tokens/s en RTX 4090 en FP16, cientos en A100 con vLLM por batch).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Acceso |
|---|---|---|---|---|---|
| Llama-3.1-8B-Chasing-Progress-t0 | ~8B | no disponible (base 128k) | Planificación PDDL | llama3.1 | Restringido (gated) |
| meta-llama/Llama-3.1-8B-Instruct | ~8B | 128k | Instrucciones generales | llama3.1 | Restringido (gated) |
| Qwen2.5-7B-Instruct | ~7B | 128k | Instrucciones generales, código, matemáticas | Apache 2.0 | Abierto |
| Mistral-7B-Instruct-v0.3 | ~7B | 32k | Instrucciones generales | Apache 2.0 | Abierto |

La comparativa se limita a la categoría de modelos ~7-8B; no se dispone de benchmarks del fine-tune para comparar rendimiento en planificación. Frente a Llama-3.1-8B-Instruct, este modelo sacrifica generalidad por especialización en PDDL. Frente a Qwen2.5-7B o Mistral-7B, la diferencia clave es la licencia (llama3.1 frente a Apache 2.0) y el acceso restringido.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face y una cuenta autenticada para descargar los pesos.
- Licencia Llama 3.1: uso comercial permitido con restricciones (política de uso aceptable, obligación de atribución "Built with Llama", límite de 700 millones de usuarios mensuales para licencia automática).
- Modelo de investigación con muy baja adopción (2 descargas, 0 likes): sin validación comunitaria ni mantenimiento conocido.
- Riesgo de alucinación en planes PDDL: puede generar acciones inexistentes, violar precondiciones o producir sintaxis inválida; requiere un verificador simbólico en cualquier uso serio.
- Idiomas: no confirmados; probablemente centrado en inglés y degradado en otros idiomas respecto a la base.
- Contexto: no se confirma que el fine-tune preserve los 128k tokens de la base; verificar empíricamente antes de usarlo con contextos largos.
- Tool calling y capacidades generales: pueden haberse degradado tras el ajuste específico en planificación.
- Sesgos: heredados de Llama 3.1 (sesgos de género, raza, culturales en el preentrenamiento), no evaluados en este fine-tune.
- Sin información sobre el dataset de ajuste: no se puede auditar la procedencia de los datos ni posibles contaminaciones con benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/cosmicishan/Llama-3.1-8B-Chasing-Progress-t0
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Paper asociado (referencia en tags): https://arxiv.org/abs/2412.10675
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
- Documentación de Llama 3.1 en Meta: https://ai.meta.com/blog/meta-llama-3-1/
