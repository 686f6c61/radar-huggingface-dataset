# jarkkos/tampere-model

## Resumen

nääsgpt – Tampereen murre es un ajuste fino del modelo base TurkuNLP/gpt3-finnish-small, un transformer de arquitectura BLOOM con aproximadamente 186 millones de parámetros desarrollado por TurkuNLP para el finlandés. El autor del ajuste, identificado en Hugging Face como jarkkos, lo ha especializado en una tarea muy concreta: transformar texto en finlandés estándar a un registro exagerado del dialecto de Tampere, o bien generar respuestas imitando el habla de un "tamperelainen äijä" (hombre de Tampere, estereotípicamente parco).

El modelo resuelve un problema de nicho: la generación de texto en una variedad dialectal finlandesa con fines creativos, humorísticos o de prototipado. No pretende ser un modelo de propósito general, sino una demostración de ajuste fino sobre un modelo base pequeño y abierto. Su relevancia actual es limitada y experimental: se publica bajo licencia Apache 2.0, con un dataset sintético generado por Claude, y no presenta métricas de evaluación publicadas.

El tamaño reducido (185,7 millones de parámetros reales según safetensors) y la ventana de contexto heredada del modelo base lo sitúan en la categoría de modelos ligeros, aptos para ejecución en CPU o GPU de consumo, pero con capacidad limitada para tareas complejas. La información disponible no detalla la longitud de contexto exacta del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BLOOM (transformer decoder-only) |
| Parametros totales | 185.720.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite cuantizaciones estándar de la comunidad, pero no se documentan en la model card) |
| Idiomas soportados | finlandés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint TurkuNLP/gpt3-finnish-small, que emplea la arquitectura BLOOM (transformer decoder-only con atención causal). El ajuste se realizó sobre un dataset sintético generado con Claude (Anthropic): aproximadamente 2.300 pares de traducción (finlandés estándar a dialecto de Tampere) y 3.100 pares de réplica-respuesta. El estilo es deliberadamente exagerado y evoca los sketches humorísticos finlandeses de los años noventa (Kummeli), aunque las frases son nuevas y no citas de los sketches. El dataset incluye ejemplos de vocabulario dialectal tamperelainen como "nysse", "pipa", "tapola" y "rotvalli".

No se documenta el número de tokens de entrenamiento, la composición exacta del dataset más allá de los recuentos de pares, ni si se aplicaron técnicas de RLHF o DPO. La model card indica que la tarea se selecciona mediante una etiqueta en el prompt ("Yleiskieli:" para conversión, "Kuultu:" para réplica) y que el modelo continúa la línea. Para conversión recomienda beam search (num_beams=4); para respuestas, sampling con temperature 0.8 y top_p 0.95. No se mencionan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en finlandés con registro dialectal de Tampere.
- Conversión de finlandés estándar a dialecto exagerado (tarea "convert").
- Generación de respuestas dialógicas imitando un hablante tamperelainen (tarea "reply").
- Continuación de texto condicionada por etiquetas de tarea en el prompt.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al finlandés; no se reportan otros idiomas.
- No se documentan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Prototipado de chatbots con personalidad dialectal: el modelo puede generar respuestas con un tono parco y humorístico propio de Tampere, útil para demos o experimentos de interacción conversacional en finlandés.
- Localización creativa de contenido: conversión de textos estándar a dialecto para campañas de marketing regional, guiones o material humorístico dirigido a audiencias de Tampere.
- Generación de diálogos para videojuegos o ficción: producción de réplicas de personajes con acento dialectal, aprovechando la etiqueta "Kuultu:" para obtener respuestas coherentes con el personaje.
- Investigación sobre ajuste fino de modelos pequeños: sirve como caso de estudio de fine-tuning sobre un modelo base abierto con dataset sintético, útil para docencia o experimentación en PLN de bajos recursos.
- Pruebas de pipelines de generación con beam search y sampling: permite comparar estrategias de decodificación en un modelo ligero y de dominio restringido.
- Generación de ejemplos para aumento de datos dialectales: puede producir pares adicionales de texto estándar-dialecto para entrenar otros sistemas, siempre con revisión humana por la naturaleza sintética del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,75 GB en fp32 (185,7 M de parámetros × 4 bytes); alrededor de 0,4 GB en fp16; menos de 0,3 GB en cuantización de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, incluidas GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, A100 o H100; el modelo es sobredimensionado para GPUs de centro de datos.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: transformers (AutoModelForCausalLM), llama.cpp y Ollama si se convierte a GGUF (no documentado oficialmente), vLLM y TGI (compatibilidad no verificada en la model card).
- Latencia y throughput estimados: no disponibles; por el tamaño, se espera inferencia en tiempo real en CPU y muy rápida en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| jarkkos/tampere-model | 185,7 M | no disponible | Apache 2.0 | Hugging Face | Ajuste dialectal finlandés, dataset sintético |
| TurkuNLP/gpt3-finnish-small | ~186 M | no disponible | no disponible en la información | Hugging Face | Modelo base finlandés de propósito general |
| Modelos BLOOM pequeños (p. ej. bigscience/bloom-560m) | 560 M | 2048 tokens (según documentación pública de BLOOM) | BigScience BLOOM RAIL 1.0 | Hugging Face | Multilingüe, no especializado en finlandés |

La comparación se limita al modelo base y a la familia BLOOM; no se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Proyecto humorístico: no es una descripción lingüísticamente precisa del habla de Tampere; el estilo es deliberadamente exagerado.
- Modelo pequeño: las frases largas o complejas pueden desordenarse y las respuestas pueden ser incoherentes.
- Datos sintéticos generados por Claude: el modelo puede reproducir errores, sesgos y clichés presentes en ese dataset.
- Riesgo de alucinación: al ser un modelo de generación libre, puede inventar contenido sin base factual, especialmente fuera del dominio dialectal.
- Contexto limitado: no se documenta la longitud de contexto; probablemente hereda la del modelo base, insuficiente para documentos largos.
- Idioma restringido al finlandés; no se garantiza un comportamiento correcto en otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías y el modelo no está validado para producción.
- Sin métricas de evaluación publicadas: no hay evidencia cuantitativa de calidad más allá de los ejemplos de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jarkkos/tampere-model
- Modelo base: https://huggingface.co/TurkuNLP/gpt3-finnish-small
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
