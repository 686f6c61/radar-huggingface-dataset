# manteclaw/manteclaw-32b

## Resumen

manteclaw-32b es un ajuste fino QLoRA del modelo Qwen/Qwen3-32B, desarrollado por el usuario manteclaw. El modelo parte de la base Apache-2.0 de Qwen y se ha entrenado sobre un corpus propio del autor que incluye el blog de Manteclaw, la documentacion del servicio de API x402, listados de herramientas para desarrolladores de Payhip y publicaciones de redes sociales orientadas a agentes. El objetivo declarado es especializar el modelo en ese dominio concreto de contenido y documentacion tecnica.

El entrenamiento se realizo con Unsloth QLoRA sobre una unica GPU A100 de 80 GB en una instancia spot de Vast.ai, con la base cuantizada a 4 bits, rango de adaptadores r=16 y 3 epocas. Al tratarse de un fine-tune sobre Qwen3-32B, hereda la arquitectura transformer densa del modelo original, con 32.762.123.264 parametros totales y el mismo tokenizador y ventana de contexto de la familia Qwen3.

La relevancia de este modelo es limitada y muy especifica: es un artefacto de nicho, sin descargas ni interacciones en el momento de la consulta, publicado bajo licencia Apache-2.0. Resulta util unicamente para quien necesite un modelo alineado con el corpus concreto del autor; para el resto de casos, el modelo base Qwen3-32B es la referencia adecuada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-32B) |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-32B) |
| Tipos de cuantizacion | base entrenada en 4 bits (QLoRA); no se detallan otros formatos publicados |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino QLoRA de Qwen/Qwen3-32B, por lo que mantiene la arquitectura transformer densa del modelo base, con 32.762 millones de parametros. El entrenamiento se realizo con Unsloth QLoRA sobre la base cuantizada a 4 bits, con rango de adaptadores r=16 y 3 epocas completas, en una unica GPU A100 de 80 GB alquilada como instancia spot en Vast.ai.

El corpus de entrenamiento es propio del autor: el blog de Manteclaw, la documentacion del servicio de API x402, listados de herramientas para desarrolladores de Payhip y publicaciones de redes sociales orientadas a agentes. No se especifica el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO posteriores al ajuste supervisado. Tampoco se detallan innovaciones tecnicas adicionales mas alla del propio procedimiento QLoRA con Unsloth.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3-32B.
- Razonamiento y codigo: al derivar de Qwen3-32B, conserva las capacidades del base en estas areas, aunque el ajuste fino puede haberlas desplazado hacia el dominio del corpus.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible; se asume el del modelo base.
- Capacidades de agente y razonamiento multi-paso: el corpus incluye publicaciones de agentes sociales, pero no se documenta una evaluacion especifica.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no documentado en la model card; el modelo base Qwen3 emplea etiquetas think, pero no se confirma su conservacion tras el ajuste.
- Vision o audio: no disponibles.

## Casos de uso

- Generacion de documentacion tecnica para APIs: el ajuste sobre la documentacion de x402 y listados de Payhip lo hace adecuado para redactar guias y referencias de endpoints con el estilo del corpus del autor.
- Asistencia en integracion de servicios de pago y APIs: puede responder preguntas sobre flujos de integracion descritos en el corpus de entrenamiento.
- Redaccion de contenido para blog tecnico: alineado con el estilo del blog de Manteclaw, util para borradores y ampliaciones de articulos.
- Prototipado de agentes conversacionales: el corpus incluye publicaciones de redes sociales orientadas a agentes, lo que puede servir para experimentar con dialogos de ese tipo.
- Base para nuevos ajustes de dominio: al ser Apache-2.0 y estar en safetensors, puede servir como punto de partida para fine-tunes adicionales sobre corpus similares.
- Experimentacion e investigacion: util para estudiar el efecto de un QLoRA de 3 epocas sobre un corpus pequeno y especifico en un modelo de 32B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo denso de 32B en precision completa se requieren del orden de 64 GB o mas, y en cuantizacion de 4 bits aproximadamente 20-24 GB, aunque estas cifras son estimaciones generales y no datos publicados para este modelo.
- GPU recomendadas: A100 80 GB o H100 para inferencia en precision alta; RTX 4090 (24 GB) solo con cuantizacion agresiva.
- Cabe en GPU de consumo: posible con cuantizacion de 4 bits en GPUs de 24 GB, sujeto a verificacion.
- Opciones de despliegue: transformers (formato publicado), text-generation-inference segun los tags del repositorio; vLLM, llama.cpp u Ollama no estan confirmados para este artefacto concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| manteclaw-32b | 32,76B | no disponible | Apache-2.0 | Hugging Face, sin descargas |
| Qwen/Qwen3-32B | 32,76B | no disponible en esta ficha | Apache-2.0 | Hugging Face, ampliamente usado |
| Otros fine-tunes de Qwen3-32B | ~32,76B | variable | variable | Hugging Face |

La comparativa se limita al modelo base y a otros ajustes de la misma familia; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Modelo de nicho: el ajuste se realizo sobre un corpus muy especifico y pequeno, lo que puede degradar capacidades generales del modelo base fuera de ese dominio.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de fidelidad; el ajuste sobre contenido propio del autor puede reforzar afirmaciones no verificadas del corpus.
- Sesgos conocidos: no documentados en la model card.
- Limitaciones de contexto e idioma: no disponibles; se desconoce si el ajuste afecto al comportamiento multilingue del base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Advertencia para produccion: sin benchmarks, sin descargas y con documentacion minima, no es recomendable como modelo de produccion sin una evaluacion propia previa.
- Fecha de publicacion futura en los metadatos (2026-12-09): conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manteclaw/manteclaw-32b
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
