# cosmicishan/Llama-3.1-8B-Chasing-Progress-accu_t1_t3

## Resumen

Llama-3.1-8B-Chasing-Progress-accu_t1_t3 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.1-8B, publicado por el usuario cosmicishan en Hugging Face. El modelo está especializado en tareas de planificación mediante PDDL (Planning Domain Definition Language), como indican sus etiquetas `pddl` y `planning`, y referencia el paper arXiv:2412.10675, presumiblemente el trabajo de investigación que motiva este ajuste. Se trata, por tanto, de un modelo orientado a la generación de planes formales en dominios de planificación automática, no de un modelo de propósito general.

El modelo conserva la arquitectura del Llama-3.1-8B original (transformer decoder-only denso, aproximadamente 8.000 millones de parámetros), aunque la ficha de Hugging Face reporta un recuento de 266.240 parámetros en safetensors, dato que probablemente refleja un error de metadatos o un subconjunto de pesos y no el tamaño real del modelo. El repositorio ocupa 16,1 GB, coherente con un modelo de 8B en precisión de 16 bits.

Es relevante para investigadores y desarrolladores que trabajan en planificación automática, agentes basados en PDDL y razonamiento simbólico asistido por LLM. Su acceso está restringido (gated), requiere aceptar las condiciones en Hugging Face, y su licencia es llama3.1, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | ~8.000 millones (modelo base); 266.240 reportados en safetensors (dato inconsistente) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Llama 3.1 soporta 128k tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 16,1 GB |
| Acceso | restringido (gated) |
| Modelo base | meta-llama/Llama-3.1-8B |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.1 de Meta: un transformer decoder-only denso con atención por grupos (GQA) y normalización RMSNorm, entrenado originalmente sobre billones de tokens. Este ajuste fino concreto se orienta a la generación de planes PDDL, según las etiquetas del repositorio y la referencia al paper arXiv:2412.10675, que presumiblemente describe la metodología de entrenamiento y evaluación en tareas de planificación.

No se dispone de información detallada sobre el dataset de ajuste fino, el número de tokens utilizados, la composición de los datos ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la especialización en PDDL. El sufijo `accu_t1_t3` del nombre sugiere una configuración experimental concreta (posiblemente relacionada con precisión o tareas de evaluación), pero no hay información pública que lo confirme.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Llama 3.1-8B.
- Generación de planes en formato PDDL: dominio y problema de planificación, con salida de secuencias de acciones.
- Razonamiento multi-paso orientado a tareas de planificación automática.
- Conversación multi-turno (etiqueta `conversational`).
- Compatible con text-generation-inference y endpoints compatibles.
- Capacidades multilingües: no documentadas específicamente para este ajuste.
- Soporte de tool calling: no documentado en la información disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en planificación automática: el modelo puede generar planes PDDL a partir de descripciones de dominio y problemas, sirviendo como banco de pruebas para comparar planificadores clásicos con enfoques basados en LLM.
- Generación de dominios PDDL: a partir de una descripción en lenguaje natural de un entorno, el modelo puede producir la definición formal del dominio para su uso con planificadores como Fast Downward.
- Agentes simbólicos asistidos por LLM: integración en pipelines donde un agente necesita traducir instrucciones en lenguaje natural a secuencias de acciones formalizables.
- Evaluación académica de fine-tunes: útil para estudiar cómo el ajuste fino especializado afecta al rendimiento en tareas de razonamiento estructurado frente al modelo base.
- Prototipado de asistentes de planificación: en entornos educativos o de investigación para enseñar conceptos de planificación mediante ejemplos generados.
- Reproducción de experimentos del paper arXiv:2412.10675: el modelo permite replicar o extender los resultados descritos en la publicación asociada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~16 GB en FP16/BF16 para el modelo completo de 8B; ~8-10 GB en cuantización de 8 bits; ~5-6 GB en 4 bits (estimaciones estándar para un modelo de 8B, no confirmadas para este ajuste).
- GPU recomendadas: A100 40GB, H100, L40S para FP16 sin cuantizar; RTX 4090 (24 GB) suficiente para FP16.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090, RTX 4080 (con cuantización) y GPUs con al menos 8-16 GB según precisión.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama (previa conversión a GGUF, no disponible en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Acceso |
|---|---|---|---|---|---|
| Llama-3.1-8B-Chasing-Progress-accu_t1_t3 | ~8B | no disponible | PDDL / planificacion | llama3.1 | Restringido |
| meta-llama/Llama-3.1-8B (base) | 8B | 128k | Proposito general | llama3.1 | Restringido |
| Llama-3.1-8B-Instruct | 8B | 128k | Instrucciones / chat | llama3.1 | Restringido |
| Qwen2.5-7B-Instruct | 7B | 128k | Proposito general | Apache 2.0 | Abierto |

La comparativa con otros fine-tunes específicos de PDDL no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del modelo base Llama 3.1-8B; no se documentan mitigaciones específicas para este ajuste.
- Riesgo de alucinación: elevado en la generación de planes PDDL, ya que el modelo puede producir acciones sintácticamente válidas pero semánticamente incorrectas o no ejecutables por un planificador.
- Limitaciones de contexto e idioma: no se documentan; se desconoce si el ajuste conserva la ventana de 128k del base y si el rendimiento multilingüe se mantiene.
- Restricciones de licencia: licencia llama3.1, que impone condiciones de uso comercial y requiere cumplir la política de uso aceptable de Meta; el acceso es restringido y requiere aceptar condiciones en Hugging Face.
- Caveat para producción: el modelo tiene 2 descargas y 0 likes, sin validación comunitaria; el recuento de parámetros reportado (266.240) es inconsistente con un modelo de 8B, lo que sugiere metadatos poco fiables. No se recomienda su uso en producción sin una evaluación exhaustiva previa.
- Especialización estrecha: su utilidad fuera de tareas de planificación PDDL es incierta y probablemente inferior a la del modelo base o a la variante Instruct.

## Enlaces

- Hugging Face: https://huggingface.co/cosmicishan/Llama-3.1-8B-Chasing-Progress-accu_t1_t3
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Paper referenciado: https://arxiv.org/abs/2412.10675
