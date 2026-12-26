# jasonjimnz/BOE-SHEL-qwen3-4b-09-merged-v2

## Resumen

BOE-SHEL-qwen3-4b-09-merged-v2 es un ajuste fino (fine-tune) del modelo Qwen3 de 4.000 millones de parametros publicado por el usuario jasonjimnz. Se trata de la tercera iteracion de una cadena de entrenamientos LoRA sobre el checkpoint merged anterior (v1), con pesos completos resultantes de fusionar el adaptador con la base mediante `merge_and_unload` de PEFT. El modelo esta orientado a generacion de texto en el ambito legal en espanol, segun las etiquetas `legal` y `es` de la model card.

El modelo resuelve el problema de disponer de un asistente conversacional ligero y especializado en terminologia juridica espanola (el prefijo BOE sugiere relacion con el Boletin Oficial del Estado) que pueda desplegarse en hardware modesto gracias a sus 4.000 millones de parametros y su licencia MIT. Su relevancia radica en que combina un modelo base moderno (Qwen3) con un ajuste legal especifico, aunque la documentacion publicada es muy escasa: no hay evaluaciones registradas, no se publica el dataset de entrenamiento y no se detallan los hiperparametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), pesos completos con LoRA fusionado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior) |
| Idiomas soportados | no disponible (etiqueta `es` en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 8,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, una arquitectura transformer de 4.000 millones de parametros, sobre la que se ha aplicado un ajuste fino mediante LoRA en GPUs dedicadas usando ficheros JSONL con formato `messages`. Posteriormente, el adaptador se fusiono con la base mediante `merge_and_unload` en CPU para producir pesos completos en safetensors. La iteracion v2 se entrenó sobre el checkpoint merged v1, de modo que cada ciclo acumula el aprendizaje de la cadena anterior (checkpoint citado: `ckpt-qwen3-4b-09-it2`).

No se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset (descrito como privado, generado en RustFS a partir del tema) ni la existencia de fases de RLHF o DPO. Tampoco se detalla si se aplicaron innovaciones especificas del base como el modo de razonamiento de Qwen3 o decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en espanol con orientacion al ambito legal.
- Formato instructivo con plantilla de mensajes (`messages`) para interacciones multi-turno.
- Especializacion tematica legal derivada del ajuste fino (etiquetas `legal`, `boe-shel`).
- Compatible con pipelines de transformers y con Text Generation Inference (etiqueta `text-generation-inference`).
- Soporte de tool calling y function calling: no disponible en la informacion.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible (unicamente se indica `es`).
- Vision, audio o modo de pensamiento: no disponible en la informacion.

## Casos de uso

- Consulta de normativa espanola: el modelo puede responder preguntas sobre legislacion o terminologia del BOE en formato conversacional, aprovechando el ajuste especifico en dominio legal.
- Asistencia a la redaccion juridica: generacion de borradores de clausulas, resumenes de articulos o explicaciones de conceptos legales en espanol para uso interno de despachos.
- Clasificacion y resumen de documentos legales: procesar textos legales y generar resumenes o extraer puntos clave en pipelines de transformers.
- Chatbot de atencion ciudadana: integrar el modelo en un asistente que oriente sobre tramites y normativa, dado su tamano reducido y su licencia MIT.
- Prototipos de investigacion en NLP juridico: usar el modelo como punto de partida para experimentos de ajuste fino adicional o evaluacion de modelos legales en espanol.
- Despliegue en hardware modesto: al tener 4.000 millones de parametros, puede servirse con cuantizacion en GPU de consumo para demos y entornos de desarrollo con vLLM o TGI.
- Generacion de datos sinteticos legales: producir pares pregunta-respuesta o ejemplos conversacionales en espanol para entrenar otros modelos del mismo dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "sin eval registrado todavía".

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8 GB para los pesos, mas memoria para el contexto y overhead (en torno a 10-12 GB en la practica).
- VRAM estimada con cuantizacion de 8 bits: alrededor de 4-5 GB; con 4 bits: aproximadamente 2,5-3 GB.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090, RTX 3090 o similares para inferencia en BF16.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB o mas de VRAM en BF16, y en tarjetas de 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers, Text Generation Inference (etiqueta `text-generation-inference` y `endpoints_compatible`), vLLM (mencionado en la model card como servidor usado en el entrenamiento), llama.cpp u Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| BOE-SHEL-qwen3-4b-09-merged-v2 | 4,02 B | no disponible | MIT | Fine-tune legal en espanol sobre Qwen3-4B |
| Qwen3-4B (base) | 4,02 B | no disponible | Apache 2.0 | Modelo base generalista sin especializacion legal |
| BOE-SHEL-qwen3-4b-09-merged-v1 | no disponible | no disponible | MIT | Iteracion anterior de la cadena, base de esta v2 |
| Modelos legales en espanol tipo Legal-ES / Salamandra | no disponible | no disponible | no disponible | No se dispone de datos verificados en esta busqueda |

El modelo comparable mas directo es su propio base Qwen3-4B, del que hereda arquitectura y tamano; la diferencia es la especializacion legal en espanol y la licencia MIT. No se dispone de datos de benchmarks para comparar rendimiento real.

## Limitaciones y advertencias

- Ausencia total de evaluaciones publicadas: no hay benchmarks ni métricas que respalden la calidad del ajuste.
- Dataset de entrenamiento privado y no documentado: se desconoce su composicion, tamano y posibles sesgos.
- Riesgo de alucinacion: al tratarse de un modelo especializado en legal, puede generar referencias normativas o articulos inexistentes; requiere verificacion humana en cualquier uso profesional.
- Longitud de contexto no documentada: no se puedeplanificar el uso en documentos legales largos sin confirmar el limite.
- Soporte multilingue no documentado: la model card solo etiqueta `es`, por lo que el rendimiento fuera del espanol es incierto.
- Licencia MIT permisiva, incluido uso comercial, pero sin garantias ni soporte del autor.
- Documentacion muy escasa: falta informacion sobre hiperparametros, plantilla de chat exacta y modo de razonamiento del base.
- Publicado de forma automatica por un loop de entrenamiento, sin validacion manual aparente de la model card.
- No se debe usar como sustituto de asesoramiento juridico profesional.

## Enlaces

- Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-qwen3-4b-09-merged-v2
- Modelo base anterior: https://huggingface.co/jasonjimnz/BOE-SHEL-qwen3-4b-09-merged-v1
- Modelo Qwen3-4B original (referencia del base): no disponible como enlace directo en la informacion proporcionada.
- Paper o blog del modelo: no disponible.
- Repositorio de codigo o demos: no disponible.
