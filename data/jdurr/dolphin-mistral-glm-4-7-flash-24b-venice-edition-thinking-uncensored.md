# JDURR/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored

## Resumen

Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored es un ajuste fino realizado por el usuario JDURR sobre Dolphin-Mistral-24B-Venice-Edition (de dphn, en colaboracion con Venice.ai), un modelo de 23.572.403.200 parametros derivado de la familia Mistral 24B. El ajuste convierte el modelo base de modo instruct a modo thinking, incorporando capacidades de razonamiento y etiquetas think mediante entrenamiento con el dataset TeichAI/glm-4.7-2000x, una destilacion de GLM 4.7 Flash.

El modelo se presenta como una variante sin censura ("uncensored"), orientada a generacion creativa, escritura de ficcion, roleplaying y casos de uso generales. La model card indica una longitud de contexto de 32.000 tokens, extensible mediante RoPE, y que el prompt de sistema esta incrustado en la plantilla Jinja, por lo que no es necesario anadirlo manualmente para obtener el comportamiento sin filtros.

Su relevancia actual radica en ofrecer una alternativa local y controlable frente a APIs propietarias, con soporte de razonamiento explicito y licencia Apache 2.0. No obstante, el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el modelo tiene fecha de creacion 2026-12-23, lo que sugiere que se trata de una publicacion reciente y poco validada por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Mistral 24B, ajuste tipo thinking) |
| Parametros totales | 23.572.403.200 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.000 tokens (extensible mediante RoPE) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (la model card menciona cuantizaciones de Mradermarcher, sin detallar) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers, bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de Dolphin-Mistral-24B-Venice-Edition, un Mistral 24B ajustado por dphn y Venice.ai para maximizar la ausencia de censura y permitir al propietario del sistema definir la alineacion mediante prompt de sistema. Sobre esa base, JDURR realizo una conversion de instruct a thinking, descrita en la model card como un "convert" completo que implanta el razonamiento de GLM 4.7 Flash con "minima potencia", preservando las funciones y metricas del modelo Venice.

El entrenamiento se llevo a cabo con Unsloth sobre hardware local (Linux para Windows), usando el dataset TeichAI/glm-4.7-2000x, una destilacion de GLM 4.7 Flash. La model card afirma que el razonamiento y las etiquetas think son autogenerados y estables frente a la temperatura, y que el prompt de sistema embebido en la plantilla Jinja elimina la necesidad de instrucciones adicionales. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO.

## Capacidades

- Generacion de texto general y conversacional, con modo de razonamiento explicito (etiquetas think).
- Escritura creativa y de ficcion: generacion de tramas, subtramas, continuacion de escenas, relatos de ciencia ficcion, romance, terror y otros generos.
- Roleplaying y conversaciones multi-turno, orientado a contenido para adultos (etiquetas r rated, x rated, swearing).
- Razonamiento profundo ("deep reasoning") segun la model card, con detalles ampliados en las respuestas.
- Capacidad multilingue limitada a ingles y chino.
- Comportamiento sin censura: la model card indica que no aplica filtros de seguridad ("no nanny").
- No se menciona soporte de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Escritura de ficcion y narrativa: el modelo puede generar tramas, subtramas y continuar escenas en multiples generos (ciencia ficcion, romance, terror) gracias a su modo thinking, que amplia el detalle de las respuestas.
- Roleplaying y juegos de texto: la ausencia de filtros y el soporte de conversaciones multi-turno con contexto de 32.000 tokens permiten mantener personajes y escenarios complejos sin restricciones tematicas.
- Generacion de contenido creativo para adultos: la model card lo orienta explicitamente a casos r rated y x rated, adecuado para plataformas que requieran este tipo de contenido sin filtros.
- Asistencia a guionistas y escritores: como herramienta local para explorar ideas de trama y dialogos, con control total del prompt de sistema para definir tono y reglas.
- Chat conversacional sin censura en entornos privados: al ejecutarse localmente, permite conversaciones sin telemetria ni politicas de contenido impuestas por terceros.
- Prototipado de aplicaciones de texto en ingles y chino: su licencia Apache 2.0 facilita la integracion en productos comerciales, siempre que se asuma la responsabilidad del contenido generado.
- Experimentacion con razonamiento destilado: util para investigar el efecto de la destilacion de GLM 4.7 Flash sobre una base Mistral 24B en tareas de razonamiento y generacion creativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que se han anadido "data/benchmarks/info" del modelo base Dolphin-Mistral-24B-Venice-Edition, pero no se incluyen cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 23.572.403.200 parametros requieren aproximadamente 47 GB de VRAM (coincide con el tamano del repo, 47,2 GB). Con cuantizacion de 8 bits, en torno a 24 GB; con 4 bits, en torno a 12-14 GB.
- GPU recomendadas: A100 80 GB o H100 para bfloat16 sin cuantizar; RTX 4090 (24 GB) para cuantizacion de 8 bits; GPUs consumer de 16 GB o superiores para cuantizacion de 4 bits.
- Cabe en GPU consumer: si, con cuantizacion de 4 bits en GPUs de 16 GB o mas (por ejemplo, RTX 4080, RTX 4090, RTX 3090).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta text-generation-inference y endpoints_compatible), llama.cpp y Ollama mediante cuantizaciones GGUF (la model card menciona cuantizaciones de Mradermarcher, aunque no se detallan en la informacion disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored (este) | 23,57 B | 32.000 tokens | Si (thinking, destilado de GLM 4.7 Flash) | Apache 2.0 | Hugging Face (0 descargas) |
| Dolphin-Mistral-24B-Venice-Edition (base) | 24 B (aprox.) | No disponible | No (instruct) | No disponible en la informacion | Hugging Face, Venice.ai |
| Mistral 24B (familia base) | 24 B (aprox.) | No disponible | No | No disponible en la informacion | Hugging Face |

La comparativa se limita a la familia Mistral 24B porque la informacion proporcionada no incluye datos de otros modelos de razonamiento de tamano similar (por ejemplo, Qwen o DeepSeek destilados). El modelo de este repositorio se diferencia del base Dolphin-Mistral-24B-Venice-Edition por anadir modo thinking y por mantener la licencia Apache 2.0 declarada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al ser un modelo sin censura, puede reproducir contenido sesgado, ofensivo o ilegal si se le solicita.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; el modo thinking puede aumentar la verbosidad sin garantizar exactitud factual.
- Limitaciones de contexto e idioma: contexto de 32.000 tokens (extensible con RoPE, sin garantia de calidad mas alla); solo ingles y chino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el contenido generado; el usuario asume la responsabilidad legal del uso.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes, sin validacion comunitaria; la fecha de creacion (2026-12-23) indica una publicacion muy reciente; la model card no detalla cuantizaciones, datos de entrenamiento ni benchmarks; el prompt de sistema embebido en la plantilla Jinja puede dificultar el control fino de la alineacion en entornos productivos; el contenido para adultos (r rated, x rated) puede no ser apto para todos los publicos y requiere politicas de moderacion propias.

## Enlaces

- Hugging Face: https://huggingface.co/JDURR/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored
- Modelo base: https://huggingface.co/dphn/Dolphin-Mistral-24B-Venice-Edition
- Dataset de entrenamiento: https://huggingface.co/datasets/TeichAI/glm-4.7-2000x
- Perfil del autor del ajuste: https://huggingface.co/JDURR
- Perfil de DavidAU (mencionado en la model card): https://huggingface.co/DavidAU
- Web de dphn: https://dphn.ai
- Chat web de dphn: https://chat.dphn.ai
- Twitter de dphn: https://x.com/dphnAI
- Bot de Telegram: https://t.me/DolphinAI_bot
- Venice.ai: https://venice.ai/
- Articulo sobre modelos sin censura: https://erichartford.com/uncensored-models
