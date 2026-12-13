# localized-ft/Qwen3-5-9B-german-city-names-graft-s2-both

## Resumen

El modelo `localized-ft/Qwen3-5-9B-german-city-names-graft-s2-both` es un checkpoint de la familia Qwen3.5, publicado por el usuario `localized-ft` en Hugging Face. Por el identificador y la nomenclatura del repositorio ("german-city-names-graft-s2-both") se trata de un ajuste fino (fine-tuning) orientado a la localización de nombres de ciudades alemanas, probablemente mediante una técnica de "grafting" sobre un modelo base Qwen3.5 de 9.000 millones de parámetros. El repositorio contiene pesos en formato safetensors con un total real de 9.004.134.912 parámetros y un tamaño de 18,0 GB.

La relevancia de este checkpoint es limitada y muy específica: no es un modelo generalista publicado por un laboratorio, sino una variante experimental de un tercero, con una model card autogenerada por la plataforma y sin información sobre datos de entrenamiento, evaluación ni licencia. Su interés reside en el nicho concreto (localización geográfica en alemán) y en que sirve como ejemplo de adaptación de un modelo Qwen3.5 mediante técnicas de injerto de capas o módulos.

La información disponible es escasa: la model card está vacía de contenido sustantivo (todos los campos aparecen como "[More Information Needed]") y no se han publicado resultados de benchmarks, idiomas soportados ni condiciones de licencia. Cualquier evaluación de sus capacidades reales requeriría probar el modelo directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, subtipo `qwen3_5_text`; detalles no disponibles) |
| Parametros totales | 9.004.134.912 (9,0 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo incluye safetensors; no hay GGUF publicado) |
| Idiomas soportados | no disponible (el ajuste apunta a aleman para nombres de ciudades) |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3.5, identificada en los tags como `qwen3_5_text`, es decir, un transformer de texto de 9.000 millones de parámetros. No se dispone de información sobre el número de capas, dimensión oculta, cabezas de atención ni tipo de atención (lineal, completa o híbrida) en la información proporcionada. El tag `arxiv:1910.09700` que aparece en el repositorio corresponde a la calculadora de impacto medioambiental de Lacoste et al. (2019), incluida por defecto en la plantilla de model card, y no a un paper del modelo.

Respecto al entrenamiento, no hay datos sobre el número de tokens, la composición del dataset, el uso de RLHF/DPO ni los hiperparámetros. El sufijo "graft-s2-both" sugiere una intervención de tipo "grafting" (injerto de módulos o capas) en una etapa ("s2") sobre el modelo base, con una variante "both" que probablemente aplica el ajuste a dos componentes (por ejemplo, atención y MLP, o dos idiomas). Esta interpretación es una inferencia a partir del nombre y no está confirmada por el autor.

## Capacidades

- Generación de texto conversacional, según el pipeline declarado (`text-generation`, `conversational`).
- Ajuste específico para la localización de nombres de ciudades alemanas (según el identificador del repositorio).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que permite desplegarlo en la infraestructura de inferencia de Hugging Face.
- Capacidades generales heredadas del modelo base Qwen3.5 de 9 B: no verificadas en este checkpoint.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Normalización y localización de topónimos alemanes: el modelo puede emplearse para mapear nombres de ciudades alemanas entre variantes (exónimos, endónimos, transliteraciones) en pipelines de datos geográficos.
- Enriquecimiento de bases de datos geoespaciales: uso en procesos batch para corregir o completar campos de ciudad en registros con errores ortográficos o formatos inconsistentes.
- Preprocesamiento para sistemas de geocodificación: generar variantes normalizadas de nombres de ciudades antes de consultar APIs de mapas.
- Traducción y adaptación de contenidos turísticos o de logística que requieran nombres de ciudades alemanas en distintos formatos.
- Evaluación experimental de técnicas de grafting: el checkpoint sirve como caso de estudio para investigadores que quieran reproducir o comparar métodos de injerto de módulos sobre Qwen3.5.
- Prototipado de asistentes conversacionales en alemán con sesgo geográfico: útil en demos internas donde el dominio esté acotado a localizaciones alemanas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 18 GB solo para los pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 24 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 9-10 GB; en 4 bits, en torno a 5-6 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para fp16 sin compromisos; RTX 4090 (24 GB) para fp16 ajustado o cuantización de 8 bits.
- GPU de consumo: cabe en RTX 4090 en fp16 con contexto moderado; en RTX 3090 (24 GB) también es viable; en GPUs de 16 GB requeriría cuantización.
- Opciones de despliegue: transformers (nativo), TGI, vLLM; llama.cpp/Ollama requerirían convertir los pesos a GGUF, que no se distribuye en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| localized-ft/Qwen3-5-9B-german-city-names-graft-s2-both | 9,0 B | no disponible | no disponible | Hugging Face (repo público) |
| Qwen3.5 base (9 B, referencia de familia) | ~9 B | no disponible en esta ficha | no disponible | Hugging Face |
| Otros fine-tunes de localización sobre Qwen | variable | variable | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La model card está autogenerada y vacía: no hay información sobre sesgos, datos de entrenamiento ni evaluación.
- Riesgo elevado de alucinación fuera del dominio de nombres de ciudades alemanas, dado el ajuste específico.
- Licencia no declarada: no se puede garantizar el uso comercial; es imprescindible contactar con el autor antes de cualquier despliegue en producción.
- Idiomas soportados no documentados; el ajuste parece centrado en alemán, por lo que el rendimiento en castellano u otros idiomas es incierto.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo.
- Repositorio con 0 descargas y 0 likes, creado y actualizado en el mismo día: no hay evidencia de validación por parte de la comunidad.
- El tag `arxiv:1910.09700` no debe interpretarse como referencia a un paper del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/localized-ft/Qwen3-5-9B-german-city-names-graft-s2-both
- Calculadora de impacto medioambiental citada en la plantilla: https://mlco2.github.io/impact#compute
- Paper de Lacoste et al. (2019) citado en la plantilla: https://arxiv.org/abs/1910.09700
