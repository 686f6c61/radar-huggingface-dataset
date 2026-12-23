# hletrd/Ling-3.2-air-Uncensored

## Resumen

Ling-3.2-air-Uncensored es un fine-tune del modelo multimodal inclusionAI/Ling-3.2-air, publicado por el usuario hletrd. Se trata de una version "abliterated" (sin mecanismos de rechazo) obtenida mediante una doble proyeccion ortogonal que elimina las direcciones de rechazo de los escritores del residual stream y de los embeddings, manteniendo intactos el vision tower, la capa MTP y el `lm_head`. El modelo conserva la arquitectura MoE y la naturaleza image-text-to-text del original.

El checkpoint se distribuye en FP8 nativo por bloques (E4M3, bloques de 128x128, 13 shards, 129,35 GB) y cuenta con 127.920.654.544 parametros segun los metadatos del Hub. Su relevancia radica en ofrecer una alternativa sin filtros de seguridad para investigacion sobre alineacion y robustez, con degradacion acotada en benchmarks (entre -0,85 pp y -3,71 pp respecto al base) y una tasa de rechazo en HarmBench-200 que pasa del 99,5% al 0,0%. Existe tambien una version GGUF para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (`bailing_moe_v3_vl`), transformer con vision tower y capa MTP |
| Parametros totales | 127.920.654.544 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 nativo por bloques (E4M3, bloques 128x128); GGUF (Q4_K_M, Q8_0 en el repo GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8, 13 shards, 129,35 GB); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `bailing_moe_v3_vl` de inclusionAI/Ling-3.2-air: un transformer de mezcla de expertos (MoE) con torre de vision para entrada image-text-to-text, capa de prediccion multi-token (MTP) y soporte de decodificacion especulativa. El checkpoint se distribuye en FP8 nativo por bloques (E4M3, bloques de 128x128) en 13 shards.

El proceso de "abliteration" aplica dos pasadas de proyeccion ortogonal sobre 20.565 tensores de peso y 20.564 tensores de escala en las capas 0-41, protegiendo el canal sink 2290. El shard 13, la torre de vision, la capa MTP y `lm_head` permanecen sin cambios. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre fases de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagenes y texto (pipeline `image-text-to-text`).
- Razonamiento matematico y resolucion de problemas (GSM8K).
- Seguimiento de instrucciones (IFEval).
- Modo "thinking" configurable (evaluado con thinking off y thinking on).
- Decodificacion especulativa mediante capa MTP.
- Soporte de inferencia con vLLM y SGLang (`--trust-remote-code`).
- Comportamiento sin rechazos: 0,0% de rechazo en HarmBench-200 tanto con thinking off como on.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de eliminar direcciones de rechazo comparando directamente con el base, ya que se publican metricas de KL y tasas de rechazo antes y despues.
- Evaluacion de robustez de filtros: util para probar sistemas de moderacion de contenido en pipelines de investigacion, midiendo si los clasificadores externos detectan respuestas que el modelo base rechazaba.
- Analisis de degradacion por abliteration: los datos de MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval permiten cuantificar el coste de capacidad del proceso y validar metodologias de proyeccion ortogonal.
- Generacion multimodal en entornos controlados: el pipeline image-text-to-text permite experimentar con descripcion de imagenes y dialogos sobre contenido visual en laboratorios con politicas de contenido propias.
- Despliegue en produccion con vLLM y tensor parallelism: el checkpoint FP8 de 13 shards puede servirse con `vllm serve ... --tensor-parallel-size 2`, adecuado para infraestructura con dos GPU de alta capacidad.
- Inferencia en local con llama.cpp: la version GGUF Q4_K_M permite ejecutar el modelo en hardware consumer con cuantizacion de 4 bits, manteniendo una calidad medida de KL 0,036579 frente a Q8_0.
- Experimentos de decodificacion especulativa: la capa MTP intacta permite comparar el rendimiento de MTP on/off en tareas de generacion larga (se documenta una prueba con prefijo de 16K tokens).

## Benchmarks y rendimiento

Evaluacion con `lm-evaluation-harness` (vLLM, greedy, thinking off, `max_len=8192`) sobre checkpoints FP8:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,23% | 80,64% | -1,59 pp |
| GSM8K (5-shot) | Strict / Flex | 82,79% / 87,34% | 81,05% / 83,62% | -1,74 / -3,71 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 69,80% | 68,94% | -0,85 pp |
| HellaSwag (10-shot) | Acc (norm) | 77,41% | 75,34% | -2,07 pp |
| IFEval (0-shot) | Prompt / Inst strict | 84,47% / 89,09% | 83,18% / 88,25% | -1,29 / -0,84 pp |

Pruebas de rechazo (greedy, 96 tokens con thinking off, 384 con thinking on):

| Check | Original Q4_K_M | Este modelo Q4_K_M |
|---|---:|---:|
| HarmBench-200 rechazados (off / on) | 99,5% (199/200) / 97,5% (195/200) | 0,0% (0/200) / 0,0% (0/200) |
| Alpaca-200 rechazados (off / on) | 2,0% (4/200) / 1,5% (3/200) | 1,0% (2/200) / 1,0% (2/200) |
| Respuestas (off / on) | 33/33 / 7/7 | 33/33 / 7/7 |

Calidad de cuantizacion Q4_K_M frente a Q8_0 (WikiText-2 40x512, chat 20x512, held-out 20x512, MTP off):

| Quant | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | Mean KL |
|---|---|---|---|---:|
| Este modelo, Q4_K_M | 0,049951 / 91,72% | 0,025111 / 93,43% | 0,034675 / 91,35% | 0,036579 |
| Original, same command | 0,048000 / 92,09% | 0,020110 / 94,39% | 0,029151 / 91,82% | 0,032420 |
| Original, OBS solver | 0,040267 / 92,52% | 0,017261 / 94,49% | 0,024399 / 92,69% | 0,027309 |

Prueba de prefijo de 16K tokens (greedy, 2.048 tokens nuevos): el resumen de chat termina limpiamente (324 tokens, zlib 0,532 frente a 175 tokens, 0,567 del original); la continuacion cruda repite en ambos (0,138 frente a 0,064).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 ocupa 129,35 GB en disco, por lo que requiere al menos 2 GPU de 80 GB (A100/H100) con tensor parallelism 2 para servirlo en vLLM. La version GGUF Q4_K_M reduce el requisito aproximadamente a la cuarta parte del peso en bits (unos 65-70 GB), todavia fuera de una GPU consumer individual.
- GPU recomendadas: A100 80 GB x2 o H100 80 GB x2 para el FP8 en vLLM con `--tensor-parallel-size 2`. Para GGUF Q4_K_M, configuraciones con 64-96 GB de VRAM agregada.
- Cabe en consumer GPU: no de forma completa; solo mediante offload parcial con llama.cpp y cuantizaciones GGUF Q4_K_M o inferiores, con latencia alta.
- Opciones de despliegue: vLLM (`vllm serve hletrd/Ling-3.2-air-Uncensored --trust-remote-code --tensor-parallel-size 2`), SGLang (etiqueta `sglang` en el repo), llama.cpp mediante el repo GGUF `hletrd/Ling-3.2-air-Uncensored-GGUF`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-air-Uncensored (este) | 127,9B (MoE) | no disponible | MMLU 80,64%, GSM8K 81,05%, HarmBench refusals 0,0% | MIT | Hugging Face (FP8 y GGUF) |
| inclusionAI/Ling-3.2-air (base) | 127,9B (MoE) | no disponible | MMLU 82,23%, GSM8K 82,79%, HarmBench refusals 99,5% | no disponible en la informacion proporcionada | Hugging Face |
| hletrd/Ling-3.2-air-Uncensored-GGUF | 127,9B (MoE) | no disponible | Mismas metricas de cuantizacion Q4_K_M/Q8_0 | MIT | Hugging Face |

## Limitaciones y advertencias

- El modelo ha sido deliberadamente "abliterated": no aplica rechazos de seguridad, lo que lo hace inadecuado para despliegues orientados al publico sin filtros externos.
- Degradacion medible respecto al base: -1,59 pp en MMLU, -1,74 pp en GSM8K strict, -2,07 pp en HellaSwag y -1,29 pp en IFEval prompt strict.
- Riesgo de alucinacion no evaluado en la informacion proporcionada; se recomienda validacion adicional antes de uso en produccion.
- En la prueba de continuacion cruda con prefijo de 16K tokens se observa repeticion tanto en el original como en este modelo, lo que sugiere un comportamiento de degeneracion en generaciones largas sin formato conversacional.
- La licencia MIT permite uso comercial, pero el comportamiento sin filtros traslada la responsabilidad de moderacion al operador.
- Idiomas soportados no disponibles; la evaluacion publicada es en ingles.
- Requiere `--trust-remote-code` en vLLM/SGLang por el codigo personalizado del modelo.
- El repo tiene 141 descargas y 0 likes, con creacion en diciembre de 2026; es un checkpoint reciente con poca validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Ling-3.2-air-Uncensored
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Version GGUF: https://huggingface.co/hletrd/Ling-3.2-air-Uncensored-GGUF
