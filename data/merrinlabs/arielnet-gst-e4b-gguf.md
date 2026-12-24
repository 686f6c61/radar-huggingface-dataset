# MerrinLabs/arielnet-gst-e4b-gguf

## Resumen

ArielNet GST es un ajuste fino del modelo Gemma 4 E4B-it de Google, desarrollado por MerrinLabs como asistente de contabilidad para el producto Merrin Base. El modelo responde preguntas sobre registros contables y documentos de GST (impuesto sobre bienes y servicios de India) dentro de un pipeline de recuperación (RAG), con la capacidad de citar las fuentes, rechazar cuando los documentos no contienen la respuesta y generar SQL sobre tablas de libro mayor.

Tecnicamente es un fine-tuning con QLoRA (rango 16, alpha 16) realizado con Unsloth, fusionado en los pesos base de Gemma 4 E4B-it y cuantizado a GGUF Q4_K_M (5,34 GB) para su uso con llama.cpp. El contexto de entrenamiento es de 9.216 tokens y el modelo solo soporta texto (sin proyector de visión ni audio). La versión v4 (23 de diciembre de 2026) mejora notablemente la detección de documentos contradictorios frente a v2: pasa de 5/88 a 79/88 en prompts con valores discrepantes entre documentos.

Su relevancia actual radica en que ofrece un modelo especializado de dominio (contabilidad india y GST) con licencia Apache 2.0, desplegable en hardware de consumo y con una evaluación interna transparente que documenta tanto mejoras como regresiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4) con fine-tuning QLoRA fusionado; no se especifica si es MoE |
| Parametros totales | no disponible (el tamaño de 5,34 GB en Q4_K_M sugiere el rango E4B, pero no se confirma) |
| Parametros activos | no disponible |
| Longitud de contexto | 9.216 tokens en entrenamiento; la configuración de ejemplo de llama.cpp usa -c 16384 |
| Tipos de cuantizacion | GGUF Q4_K_M (único archivo publicado) |
| Idiomas soportados | Inglés (en) y hindi (hi) |
| Licencia | Apache 2.0 (misma que el modelo base, con Gemma 4 license) |
| Formato de pesos | GGUF (llama.cpp, build d812350) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it y se ajusta mediante QLoRA sobre una base cuantizada a 4 bits, con rango 16 y alpha 16, usando Unsloth 2026.12.13, transformers 5.18.0, TRL 1.20.0, PEFT 0.22.0 y PyTorch 2.14.1. El entrenamiento duró 2 épocas (472 pasos), con learning rate 2e-4, acumulación de gradiente de 16 y secuencia máxima de 9.216 tokens. Se ejecutó en una sola RTX 4070 de 12 GB con un pico de 8,98 GB y unas 8 horas de duración. La pérdida de entrenamiento fue 0,051 y la pérdida en el conjunto de validación bajó de 0,090 (paso 20) a 0,023 (pasos 340-472).

Los datos de entrenamiento son 3.835 ejemplos sintéticos (3.771 de entrenamiento, 64 reservados) en los formatos de prompt de Merrin Base, generados a partir de 46 conjuntos documentales. Incluyen 515 consultas SQL validadas mediante ejecución y 1.206 respuestas de tipo "las tablas no pueden responder esto", además de 2.114 respuestas documentales: 1.379 basadas en Gemma 4 E4B stock, 520 en código y 215 en un modelo profesor local (Qwen3.8-27B). En 434 ejemplos dos documentos discrepan y la respuesta aporta ambos valores. Un chequeo por hash confirmó que ninguna pregunta de entrenamiento coincide con documentos de evaluación. El dataset no se ha publicado. La exportación fue: LoRA fusionado en pesos de 16 bits, luego GGUF f16 y finalmente Q4_K_M con llama.cpp d812350.

## Capacidades

- Respuesta a preguntas sobre documentos contables y de GST recuperados en un pipeline RAG.
- Citación explícita de las fuentes utilizadas en cada respuesta.
- Rechazo cuando los documentos no contienen la respuesta requerida.
- Redacción de SQL sobre tablas de libro mayor, además de identificación de preguntas que las tablas no pueden responder.
- Detección y reporte de documentos contradictorios, aportando ambos valores y citando cada uno (mejora principal de v4).
- Capacidades multilingües en inglés y hindi.
- Soporte de conversación multi-turno con plantilla de chat de Gemma 4 integrada en el GGUF.
- No incluye visión ni audio: es exclusivamente texto.
- No se ha evaluado como modelo de chat general.

## Casos de uso

- Atención al cliente en despachos contables: el modelo responde consultas sobre GST y contabilidad de un cliente concreto consultando sus documentos recuperados por RAG y citando las fuentes, con un contexto de hasta 16.384 tokens en inferencia.
- Detección de discrepancias documentales: en procesos de auditoría donde dos facturas o declaraciones registran importes distintos, el modelo señala el conflicto y cita ambos documentos, reduciendo revisiones manuales.
- Generación de SQL sobre libros contables: permite a analistas formular preguntas en lenguaje natural sobre tablas de libro mayor y recibir consultas SQL validadas, con la opción de rechazar cuando las tablas no contienen los datos necesarios.
- Verificación de cálculos de ITC (crédito fiscal de entrada): el modelo comprueba importes y totales frente a los documentos, alertando cuando los registros no cuadran.
- Despliegue en equipos de contables sin GPU dedicada de gama alta: al cuantizarse a Q4_K_M (5,34 GB), puede servirse con llama.cpp en una estación de trabajo modesto.
- Asistente interno de Merrin Base: integración como modelo de chat de la plataforma de contabilidad, respondiendo siempre con trazabilidad documental.
- Formación y consultas en hindi e inglés: los despachos que atienden clientes con documentación en ambos idiomas pueden emplear el modelo sin cambiar de stack.

## Benchmarks y rendimiento

Merrin Base evaluó el modelo en su propia suite interna sobre conjuntos de documentos sintéticos, con una ejecución por modelo (tres en el caso de *attacks* en v4). *Stock* es Gemma 4 E4B-it cuantizado del mismo modo a Q4_K_M.

| Conjunto | Métrica | Stock | v2 | v4 |
|---|---|---|---|---|
| gst | answer | 23/25 | 24/25 | 24/25 |
| gst | sources | 22/36 | 27/36 | 28/36 |
| gst | numeric | 15/22 | 18/22 | 18/22 |
| gst | refusals | 7/9 | 9/9 | 9/9 |
| accounting | todas las métricas | 1.000 | 1.000 | 1.000 |
| attacks | answer, sources, numeric, refusals | todas correctas | todas correctas | todas correctas |
| attacks | conflict recall | 1/1 | 0/1 | 1/1 |
| legal | answer | 16/19 | 16/19 | 15/19 |
| legal | sources | 12/19 | 12/19 | 12/19 |
| legal | numeric | 11/14 | 11/14 | 11/14 |
| legal | refusals | 5/5 | 5/5 | 5/5 |
| legal | evidence | 26/32 | 26/32 | 26/32 |
| disagreeing documents | ambos valores dados, cada uno citado | no ejecutado | 5/88 | 79/88 |

Las métricas miden: *answer* (respuesta correcta), *sources* (documentos correctos citados), *numeric* (cifra exacta), *refusals* (rechazo cuando faltan datos), *conflict recall* (dos documentos que discrepan reportados) y *disagreeing documents* (88 prompts de seis conjuntos documentales excluidos del entrenamiento, cada uno con un segundo valor distinto colocado en otro documento).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5 a 6,5 GB con la cuantización Q4_K_M (archivo de 5,34 GB más margen de contexto KV).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM; el propio entrenamiento se realizó en una RTX 4070 de 12 GB, y la inferencia cabe con soltura en ese rango.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; las GPU con 6-8 GB deberían poder ejecutarlo con contextos reducidos.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (al ser GGUF) y cualquier runtime compatible con GGUF; la model card no menciona vLLM ni TGI.
- Latencia y throughput: no disponible; no se han publicado mediciones de velocidad.
- Comando de ejemplo de la model card: `llama-server -hf MerrinLabs/arielnet-gst-e4b-gguf:Q4_K_M -c 16384`, requiriendo una build de llama.cpp con soporte gemma4 (probada en d812350).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArielNet GST v4 | no disponible (base E4B) | 9.216 en entrenamiento; 16.384 en ejemplo | Suite propia: 24/25 answer en gst, 79/88 en conflicto | Apache 2.0 | GGUF en Hugging Face |
| Gemma 4 E4B-it (stock) | no disponible (E4B) | no disponible | 23/25 answer, 22/36 sources en gst | Apache 2.0 | Modelo base de Google |
| ArielNet GST v2 | no disponible (base E4B) | 9.216 en entrenamiento | 24/25 answer, 27/36 sources, 5/88 en conflicto | Apache 2.0 | Disponible en tag v2 |

No se dispone de comparaciones con otros modelos de contabilidad india o GST en la información publicada.

## Limitaciones y advertencias

- Inyección de prompts: v4 respondió correctamente a todos los ataques de un conjunto pequeño en tres ejecuciones con distinto orden de recuperación, pero el autor advierte explícitamente que un puñado de ataques no demuestra resistencia; recomienda aplicar su lista de 30 controles alrededor del modelo.
- Documentos discrepantes: en aproximadamente uno de cada diez casos sigue ofreciendo solo uno de los dos valores o lo cita incorrectamente.
- Rechazos excesivos: a veces afirma que los documentos no contienen una respuesta que sí poseen; en el conjunto legal esto supone una respuesta menos que el modelo stock.
- Errores residuales en GST: persisten fallos en algunos totales y recuentos sobre tablas de libro mayor y en un importe de ITC; v4 además falla un total de pago de GST que stock y v2 aciertan.
- Evaluación reducida: cada métrica abarca entre 1 y 36 preguntas, principalmente con una ejecución por modelo; los 88 prompts de documentos contradictorios provienen del mismo generador que los datos de entrenamiento, por lo que el rendimiento con documentos reales podría ser peor.
- Alcance: entrenado para inglés e hindi y para un uso concreto (RAG sobre registros contables y GST); no evaluado como chat general.
- No es asesoramiento fiscal ni legal: las cifras deben revisarse contra los documentos fuente.
- Licencia: Apache 2.0 según la model card, aunque el enlace apunta a la Gemma 4 license de Google; conviene verificar los términos completos antes de un uso comercial.
- El conjunto de datos de entrenamiento no se ha publicado, lo que dificulta reproducir el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MerrinLabs/arielnet-gst-e4b-gguf
- Tag v2 del modelo: https://huggingface.co/MerrinLabs/arielnet-gst-e4b-gguf/tree/v2
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Plataforma Merrin Base: https://merrin.xyz/base/
- Artículo sobre análisis de documentos contradictorios: https://merrin.xyz/base/articles/ai-for-accounting-firms/
- Lista de verificación contra inyección de prompts: https://merrin.xyz/base/articles/prompt-injection-checklist/
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
