# FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP-K128-W3A16

## Resumen

Qwen3.8-Flash-Next-ZH-Writing-RP-K128-W3A16 es una variante podada y cuantizada del modelo base Qwen/Qwen3.8-Flash-Next, publicada por el usuario FangZhangTNS. El objetivo es ofrecer una version de minimo consumo de VRAM orientada exclusivamente a la escritura creativa y el roleplay (RP) en chino, capaz de ejecutarse en una unica GPU de 24 GiB. Para ello se reduce el numero de expertos enrutados de 512 a 128 (75 % de poda) manteniendo el enrutamiento top-10, y se aplica una cuantizacion W3A16 sobre los expertos.

El modelo conserva la arquitectura del base, un transformer con mezcla de expertos (MoE) de 48 capas y 61.148.555.411 parametros totales, pero con un subconjunto mucho menor de expertos activos. La cuantizacion de expertos usa formato uint3b4 con grupo de 64 y kernels Humming, mientras que las capas sensibles (embeddings, cabeza de salida, atencion, compuertas de enrutamiento y expertos compartidos) se mantienen en BF16 byte a byte.

Su relevancia radica en que demuestra un flujo de compresion agresiva (poda de expertos mas cuantizacion de 3 bits) que permite desplegar un modelo de gran tamano en hardware de consumo, a costa de sacrificar capacidades fuera del dominio. Esta pensado para uso local en chino, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4ExpForConditionalGeneration (transformer MoE, 48 capas, 128 expertos enrutados, top-10) |
| Parametros totales | 61.148.555.411 |
| Parametros activos | no disponible (top-10 sobre 128 expertos; el numero exacto de parametros activos no se especifica) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W3A16 en expertos (uint3b4, grupo 64, Humming); PLE/Engram en NVFP4; capas sensibles en BF16 |
| Idiomas soportados | chino (zh); el ingles se indica como no apto |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | safetensors (21 shards, 56.956 tensores) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-Flash-Next, un transformer con mezcla de expertos de 48 capas. Sobre esa base se aplica una poda de expertos de 512 a 128 (75 % de reduccion) mediante la mascara v3_M2d, conservando el enrutamiento top-10. Ademas, se incorpora un parche de expertos no enrutados procedente de huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2, lo que elimina parte de los rechazos del modelo original.

La cuantizacion de los expertos podados es W3A16, calibrada con los momentos de segundo orden de activacion nativos del checkpoint k128, en formato uint3b4 con grupo de 64 y kernels Humming. Las capas consideradas sensibles (lm_head, embed_tokens, model.visual.*, hyper_connection, linear_attn, self_attn, mlp.gate y shared_expert) se conservan en BF16 original byte a byte. El modulo PLE/Engram se almacena en NVFP4 nativo de vllm 0.34.0 (26,822 GiB) y, en Linux con UVA, se descarga por defecto a memoria paginada (cpu_offload=True). El autor declara una auditoria completa SHA-256 de los 21 shards contra la fuente BF16.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El proceso descrito es de poda y cuantizacion post-entrenamiento, no de entrenamiento desde cero.

## Capacidades

- Generacion de texto en chino orientada a escritura creativa y roleplay.
- Roleplay multi-turno con personalidad y estilo, segun los parametros de muestreo recomendados (temperature 0.7, top_p 0.8, top_k 20, min_p 0.1, repetition_penalty 1.1).
- Escritura creativa en chino, aunque con rendimiento notablemente inferior al roleplay (Elo 1351 frente a 1548).
- Decodificacion especulativa mediante un modelo MTP independiente (Qwen3.8-Flash-Next-MTP512-BF16) con vllm 0.34.0 sin parches.
- Capacidades fuera de dominio muy degradadas: el autor reporta codigo Pass@1 de 0,0 % y conocimiento enciclopedico en chino del 11,7 %.
- Ingles no apto segun la model card.
- No se documentan soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Roleplay conversacional local en chino: el modelo esta ajustado para mantener personajes y estilo en conversaciones multi-turno, y su huella de aproximadamente 21,4 GiB de VRAM permite ejecutarlo en una sola GPU de 24 GiB sin infraestructura en la nube.
- Escritura creativa de ficcion en chino: util para generar borradores de relatos o dialogos, asumiendo que la calidad de escritura larga es inferior a la de las variantes K192-W3A16 o K128-NVFP4 que el propio autor recomienda cuando hay VRAM suficiente.
- Prototipado de aplicaciones de RP en local: desarrolladores que quieran probar interfaces de chat con personajes sin coste de API, usando vllm 0.34.0 y el MTP para acelerar la decodificacion.
- Investigacion sobre poda de expertos y cuantizacion de 3 bits: sirve como caso de estudio reproducible de un pipeline de compresion MoE (poda 512 a 128 mas W3A16) con auditoria de pesos.
- Despliegue en estaciones de trabajo con una RTX 4090 o similar: el modelo cabe en 24 GiB de VRAM con el PLE en memoria paginada, lo que permite entornos de escritura asistida sin GPU de centro de datos.
- Generacion de dialogos para videojuegos o narrativa interactiva en chino: el ajuste a RP y la decodificacion especulativa con MTP permiten respuestas con latencia reducida en un entorno local.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Elo RP en chino | 1548 | Metrica propia del autor |
| Puntuacion media no vacia (RP) | 7,85 | Metrica propia del autor |
| Elo escritura en chino | 1351 | Inferior al RP |
| Codigo Pass@1 | 0,0 % | Dominio fuera de alcance |
| Conocimiento enciclopedico en chino | 11,7 % | Dominio fuera de alcance |
| Ingles | no apto | Segun la model card |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son metricas internas del autor y no son directamente comparables con otros modelos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 21,4 GiB para el backbone en GPU tras descargar el PLE a memoria paginada; el PLE en NVFP4 ocupa 26,822 GiB en host.
- GPU recomendadas: una unica GPU de 24 GiB (por ejemplo RTX 4090 o A10G) es suficiente para el backbone sin MTP; con MTP512-BF16 se anaden 7,2 GiB.
- Cabe en GPU de consumo de 24 GiB; no cabe en tarjetas de 16 GiB o menos.
- Despliegue: vllm 0.34.0 con backend humming, transformers >= 5.22.2, compressed-tensors >= 0.17.0 y humming-kernels >= 0.1.19. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Decodificacion especulativa: configuracion MTP con num_speculative_tokens=1 y el modelo Qwen3.8-Flash-Next-MTP512-BF16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-ZH-Writing-RP-K128-W3A16 | 61.148.555.411 | no disponible | RP en chino, 128 expertos, W3A16 | qwen-community-1.0 | Hugging Face y ModelScope |
| Qwen3.8-Flash-Next-ZH-Writing-RP-K192-W3A16 | no disponible | no disponible | RP y escritura en chino, 192 expertos | qwen-community-1.0 | Hugging Face (mismo autor) |
| Qwen3.8-Flash-Next-ZH-Writing-RP-K128-NVFP4 | no disponible | no disponible | RP en chino, 128 expertos, NVFP4 | qwen-community-1.0 | Hugging Face (mismo autor) |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | Modelo generalista MoE | qwen-community-1.0 | Hugging Face |

Las variantes K192 y K128-NVFP4 son alternativas del mismo autor con mayor calidad de escritura o distinto esquema de cuantizacion; el autor recomienda K192-W3A16 o K128-NVFP4 cuando la VRAM no es limitante. No se dispone de datos de benchmarks comparables entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Capacidades fuera de dominio muy degradadas: codigo Pass@1 de 0,0 % y conocimiento enciclopedico en chino de 11,7 %.
- El ingles no es utilizable segun la model card; el modelo esta pensado solo para chino.
- La calidad de escritura creativa (Elo 1351) es inferior a la de roleplay (Elo 1548) y a la de otras variantes del mismo autor.
- La poda del 75 % de expertos puede introducir perdida de conocimiento y mayor propension a errores factuales; no se han publicado evaluaciones de alucinacion.
- Licencia Qwen Community License 1.0: el uso comercial como servicio MaaS o en productos de asistencia de codigo u ofimatica requiere autorizacion adicional de Qwen; la redistribucion debe conservar los avisos de copyright.
- Requiere versiones muy concretas de vllm, transformers, compressed-tensors y humming-kernels; la incompatibilidad de versiones puede impedir la carga.
- El PLE en NVFP4 depende de cpu_offload y de memoria paginada, lo que puede afectar a la latencia en funcion del ancho de banda del host.
- No se documentan sesgos especificos, pero el parche abliterated del modelo base puede alterar el comportamiento en temas sensibles.
- No se dispone de informacion sobre la longitud de contexto, lo que limita la planificacion de cargas con entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP-K128-W3A16
- Repositorio GitHub del autor: https://github.com/FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP
- README tecnico en ingles: https://github.com/FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP/blob/main/README_EN.md
- ModelScope (espejo en China): https://modelscope.cn/models/FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP-K128-W3A16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Parche abliterated de referencia: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2
