# cosmicishan/Llama-3.1-8B-Chasing-Progress-accu_t3

## Resumen

Llama-3.1-8B-Chasing-Progress-accu_t3 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.1-8B, publicado por el usuario cosmicishan en Hugging Face. El modelo está orientado a tareas de planificación automática (planning) y generación de PDDL (Planning Domain Definition Language), tal como indican sus etiquetas pddl y planning. Se trata de un derivado de investigación vinculado al artículo arXiv:2412.10675, cuyo título no se especifica en la información disponible.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.1 8B, con 8.030 millones de parámetros y una ventana de contexto de 128.000 tokens (según las especificaciones del modelo base de Meta). El ajuste fino se distribuye en formato safetensors con un tamaño de repositorio de 16,1 GB, lo que corresponde a pesos en precisión bf16/fp16. El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargarlo.

Su relevancia es acotada: con solo 2 descargas y 0 likes en el momento de la consulta, es un modelo de nicho orientado a investigación en planificación con LLM. No obstante, resulta interesante para quienes trabajan en generación de dominios PDDL, razonamiento multi-paso y evaluación de modelos pequeños en tareas de planificación formal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), ajuste fino supervisado |
| Parametros totales | 8.030 millones (8B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.1 8B) |
| Tipos de cuantizacion | no disponible en el repositorio; compatible con cuantizaciones estándar de Llama 3.1 (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | no disponible (el modelo base soporta 8 idiomas: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.1-8B, un transformer decoder-only denso con 32 capas, atención con RoPE, GQA (Grouped Query Attention) y activación SwiGLU. El ajuste fino se ha realizado sobre esta base, presumiblemente con datos de planificación y PDDL derivados del trabajo arXiv:2412.10675. El sufijo "accu_t3" sugiere una configuración concreta de entrenamiento (posiblemente "accuracy, task 3" o similar), pero no se dispone de detalles sobre el dataset, el número de tokens, la composición de los datos ni si se emplearon técnicas de RLHF o DPO.

No se documentan innovaciones técnicas adicionales en la información proporcionada. El modelo conserva las capacidades del base, incluyendo soporte para tool calling y etiquetas think (heredadas de Llama 3.1), aunque no se confirma que el ajuste fino las preserve o las potencie.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Llama 3.1 8B.
- Generación de PDDL (dominios y problemas de planificación), según las etiquetas del repositorio.
- Razonamiento multi-paso orientado a planificación automática.
- Soporte de tool calling / function calling (heredado del base, no verificado tras el ajuste).
- Capacidades multilingües del base (8 idiomas), aunque no se confirma su preservación tras el fine-tuning.
- Modo conversacional (etiqueta conversational).
- No se documentan capacidades de visión, audio ni thinking mode específicas en la información disponible.

## Casos de uso

- Generación de dominios PDDL: el modelo puede producir definiciones de dominios de planificación (predicados, acciones, precondiciones y efectos) a partir de descripciones en lenguaje natural, lo que acelera la creación de modelos formales en investigación en IA.
- Generación de problemas PDDL: dado un dominio, el modelo puede instanciar problemas concretos con objetos, estado inicial y objetivos, útil para generar benchmarks de planificadores.
- Asistencia en investigación en planificación: integrado en pipelines de evaluación de planificadores clásicos, el modelo puede traducir especificaciones informales a representaciones formales para su validación con herramientas como VAL.
- Prototipado de agentes de planificación: gracias a la ventana de 128.000 tokens del base, puede mantener contexto de dominios extensos y múltiples pasos de razonamiento en un solo prompt.
- Educación y formación: útil para enseñar PDDL y planificación automática, generando ejemplos comentados y variaciones de dominios.
- Evaluación comparativa de LLMs en tareas formales: sirve como punto de referencia de un modelo de 8B ajustado específicamente para planificación frente a modelos generalistas.
- Generación de código auxiliar para planificadores: puede escribir scripts en Python que invoquen planificadores (Fast Downward, etc.) a partir de descripciones de problemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 16 GB (pesos) más overhead de activaciones y KV cache; se recomiendan 20-24 GB para contexto largo.
- En cuantización 8 bits: ~8-9 GB de VRAM; en 4 bits (GGUF Q4_K_M): ~5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100 para contexto completo de 128K; RTX 4090 (24 GB) para bf16 con contexto moderado; RTX 3090/4080 para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantización 4-8 bits; en GPUs de 12-16 GB solo con cuantización 4 bits y contexto reducido.
- Opciones de despliegue: transformers, vLLM, TGI (text-generation-inference), llama.cpp, Ollama (tras conversión a GGUF), endpoints compatibles.
- Latencia y throughput: no disponibles; dependerán del hardware y la cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Chasing-Progress-accu_t3 | 8B | 128K | Planificación / PDDL | llama3.1 | Gated en HF |
| meta-llama/Llama-3.1-8B | 8B | 128K | Generalista | llama3.1 | Pública (gated) |
| Mistral-7B-Instruct | 7B | 32K | Generalista / instrucciones | Apache 2.0 | Pública |
| Qwen2.5-7B-Instruct | 7B | 128K | Generalista / código | Apache 2.0 | Pública |

La comparativa se basa en características públicas de los modelos; no se dispone de datos de rendimiento del modelo ajustado para comparar en benchmarks de planificación.

## Limitaciones y advertencias

- Modelo de nicho con muy poca validación comunitaria (2 descargas, 0 likes); no hay evidencia pública de su calidad en tareas de planificación.
- Riesgo de alucinación en la generación de PDDL: puede producir sintaxis inválida o dominios inconsistentes; se recomienda validar con herramientas formales (VAL, planificadores).
- No se documenta el dataset de ajuste ni el proceso de entrenamiento, lo que impide evaluar sesgos introducidos.
- Acceso restringido (gated): requiere aceptar la licencia Llama 3.1 en Hugging Face, lo que limita su uso automatizado.
- La licencia Llama 3.1 impone restricciones de uso comercial (política de uso aceptable de Meta) y obligaciones de atribución.
- No se confirma la preservación de capacidades multilingües ni de tool calling tras el fine-tuning.
- El tamaño del repositorio (16,1 GB) es coherente con pesos bf16, pero no se ofrecen cuantizaciones oficiales; habrá que generarlas externamente.

## Enlaces

- Hugging Face: https://huggingface.co/cosmicishan/Llama-3.1-8B-Chasing-Progress-accu_t3
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Artículo referenciado: https://arxiv.org/abs/2412.10675
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
