# MubitLabs/Mubit-Qwen4-35B-A3B-CartanPolar-512

## Resumen

Mubit-Qwen4-35B-A3B-CartanPolar-512 es un checkpoint publicado por MubitLabs construido sobre el modelo base Qwen/Qwen4-35B-A3B. Su proposito declarado es demostrar retencion de conocimiento secuencial a largo plazo (long-horizon) a lo largo de 512 actualizaciones organizadas en 16 lotes secuenciales de 32 ejemplos cada uno, sin degradar las capacidades generales del modelo original. Segun la model card, alcanza un recuerdo acumulado del 99,8% (511 de 512) y una retencion del 100% del primer lote, manteniendo intactas las seis puertas de retencion de capacidades generales evaluadas.

El modelo conserva la arquitectura MoE del Qwen4-35B-A3B: 56,8 mil millones de parametros totales con un backbone de 35B y 3B activos por token. Se distribuye en BF16 en 33 shards safetensors con un peso total de 113,65 GB y no requiere adaptadores, ficheros de modelado personalizados ni hooks en tiempo de ejecucion (`trust_remote_code=False`). La licencia es Apache 2.0, heredada del modelo base.

Es relevante para quienes investigan actualizaciones incrementales de conocimiento sin olvido catastrofico (zero-forgetting), ya que reporta latencias de actualizacion de 5,43 ms por lote y una divergencia KL fuera de tema (off-topic) con mediana de 0,01426 y P95 de 0,04149. El pipeline declarado es text-generation, aunque los tags incluyen image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) |
| Parametros totales | 56.823.261.843 (56,8B) |
| Parametros activos | 3B (backbone MoE de 35B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 113,65 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 56,8B parametros totales y 3B activos, distribuido en BF16. Sobre esa base, Mubit aplica un procedimiento de actualizacion secuencial en 512 pasos agrupados en 16 lotes de 32, disenado para incorporar conocimiento nuevo sin olvidar lo aprendido previamente ni degradar capacidades generales. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacada es el mantenimiento de retencion acumulada (99,8% sobre las 512 actualizaciones) con una latencia de actualizacion de 5,43 ms por lote, medida en una NVIDIA H200 en BF16. La suite de retencion en dominios lejanos (coding, IFEval, MMLU/GPQA, CUAD, safety) reporta 0,0 puntos porcentuales de degradacion frente al modelo base. No se especifican detalles sobre decodificacion especulativa, atencion lineal u otras optimizaciones de inferencia.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation).
- Razonamiento y respuesta a instrucciones, con IFEval al 100,0% en la evaluacion reportada.
- Codigo, con un 91,7% en la metrica de coding de la suite de retencion.
- Conocimiento general y cientifico (MMLU/GPQA al 100,0% en la suite reportada).
- Comprension de documentos legales/contractuales (CUAD al 90,0%).
- Retencion de conocimiento secuencial a largo plazo (long-horizon memory) sin olvido catastrofico.
- El tag image-text-to-text sugiere capacidades multimodales heredadas del modelo base, aunque la model card no las detalla.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Actualizacion incremental de bases de conocimiento en produccion: el modelo permite incorporar nuevos lotes de informacion (hasta 512 actualizaciones) manteniendo un recuerdo acumulado del 99,8%, lo que resulta adecuado para asistentes que deben aprender hechos nuevos sin reentrenar desde cero.
- Atencion al cliente con memoria a largo plazo: la retencion del 100% del primer lote sugiere que el modelo conserva informacion temprana de la conversacion o del historial de cliente a lo largo de muchas interacciones.
- Sistemas de soporte legal o contractual: el 90,0% en CUAD lo hace util para extraccion y comprension de clausulas en documentos, con actualizaciones periodicas de normativa sin perder conocimiento previo.
- Generacion de codigo en pipelines: el 91,7% en coding y el 100,0% en IFEval permiten integrarlo en flujos de asistencia a desarrolladores que se actualizan con nuevas APIs o convenciones internas.
- Investigacion en olvido catastrofico: sirve como referencia reproducible para estudiar tecnicas de retencion secuencial, dado que publica metricas de KL off-topic y latencias de actualizacion.
- Despliegue de asistentes que deben permanecer estables en seguridad: el 100,0% en safety y 0,0 pp de degradacion indican que las actualizaciones no comprometen los filtros de seguridad del modelo base.
- Evaluacion comparativa de metodos de fine-tuning continuo: la separacion entre recuerdo acumulado y retencion de dominios lejanos facilita medir el equilibrio entre plasticidad y estabilidad.

## Benchmarks y rendimiento

Evaluado en 1x NVIDIA H200 en BF16 (`trust_remote_code=False`) a lo largo de T = 512 actualizaciones secuenciales.

| Metrica (T = 512) | Mubit-Qwen4-35B-A3B-CartanPolar-512 |
|---|---:|
| Recuerdo del lote actual | 100,0% |
| Retencion del lote #1 (el mas antiguo) | 100,0% |
| Recuerdo acumulado (512) | 99,8% (511/512) |
| KL off-topic (mediana / P95) | 0,01426 / 0,04149 |
| Puertas de retencion en dominios lejanos | 6/6 (0,0 pp de caida) |
| Latencia de actualizacion por lote | 5,43 ms |

Suite de retencion en dominios lejanos (0,0 pp de degradacion frente a Qwen/Qwen4-35B-A3B):

| Benchmark | Resultado |
|---|---:|
| Coding | 91,7% |
| IFEval | 100,0% |
| MMLU / GPQA | 100,0% |
| CUAD | 90,0% |
| Safety | 100,0% |
| KL off-topic (mediana / P95) | 0,01426 / 0,04149 |

No se han publicado resultados de benchmarks estandar independientes (MMLU absoluto, HumanEval, GSM8K) mas alla de las metricas de retencion anteriores.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 113,65 GB de pesos, mas overhead de activaciones y cache KV; se recomienda al menos 120-140 GB de memoria agregada.
- GPU recomendadas: NVIDIA H200 (configuracion de evaluacion reportada), H100 80GB en configuracion multi-GPU, A100 80GB multiple.
- GPU de consumo: no cabe en una unica RTX 4090 (24 GB) en BF16; requeriria cuantizacion (no publicada) o reparto en varias GPU.
- Opciones de despliegue: transformers >= 5.27 con `device_map="auto"`; vLLM, TGI o llama.cpp no estan confirmados en la informacion disponible.
- Latencia: 5,43 ms por lote de actualizacion en H200; throughput de inferencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mubit-Qwen4-35B-A3B-CartanPolar-512 | 56,8B totales / 3B activos | no disponible | Apache 2.0 | Checkpoint con retencion secuencial demostrada |
| Qwen/Qwen4-35B-A3B | 56,8B totales / 3B activos | no disponible | Apache 2.0 | Modelo base sin el procedimiento de actualizacion secuencial |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Las metricas de retencion y benchmarks provienen exclusivamente de la model card del autor; no se han verificado de forma independiente.
- No se detalla la composicion del dataset de entrenamiento ni el numero de tokens, lo que dificulta evaluar sesgos.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Longitud de contexto e idiomas soportados no estan documentados.
- El tag image-text-to-text sugiere capacidades multimodales no confirmadas en el pipeline declarado (text-generation).
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen4-35B-A3B para uso comercial en produccion.
- El modelo tiene 199 descargas y 0 likes en el momento de la consulta, lo que indica adopcion temprana y poca validacion comunitaria.
- El procedimiento de actualizacion secuencial esta orientado a retencion de conocimiento; su comportamiento fuera de ese regimen no esta caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen4-35B-A3B-CartanPolar-512
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog, repositorio o demo: no disponible en la informacion proporcionada.
