# hletrd/Ling-3.2-air-Uncensored

## Resumen

Ling-3.2-air-Uncensored es una variante "abliterated" (sin direcciones de rechazo) del modelo multimodal inclusionAI/Ling-3.2-air, publicada por el usuario hletrd en Hugging Face. Se distribuye en precisión nativa FP8 (formato E4M3 con bloques de 128x128) repartida en 13 shards que suman 129,35 GB, y mantiene la arquitectura MoE bailing_moe_v3_vl del modelo base con 127.920.654.544 parámetros totales.

El modelo resuelve el problema de los rechazos sistemáticos en tareas legítimas: mediante dos pasadas de proyección ortogonal elimina las direcciones de rechazo de los tensores que escriben en el flujo residual y de los embeddings (20.565 tensores de pesos y 20.564 de escalas en las capas 0-41), sin tocar el shard 13, la torre de visión, la capa MTP ni `lm_head`. Según la model card, la tasa de rechazo en HarmBench-200 pasa del 99,5% del original al 0,0%, con una pérdida media de capacidad de entre 0,8 y 3,7 puntos porcentuales en benchmarks estándar.

Es relevante ahora porque demuestra que es posible aplicar abliteración sobre un MoE multimodal cuantizado en FP8 conservando el pipeline nativo de vLLM y SGLang, y porque documenta explícitamente el coste (delta en MMLU, GSM8K, ARC, HellaSwag e IFEval) y las métricas KL frente al modelo original, algo poco habitual en este tipo de derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (`bailing_moe_v3_vl`), con torre de visión y capa MTP |
| Parametros totales | 127.920.654.544 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona una prueba con prefijo de 16K tokens) |
| Tipos de cuantizacion | FP8 nativo por bloques (E4M3, bloques de 128x128); versión GGUF Q4_K_M publicada aparte (`hletrd/Ling-3.2-air-Uncensored-GGUF`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (13 shards, 129,35 GB); GGUF en el repositorio derivado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `inclusionAI/Ling-3.2-air` (commit `d2c0f18c`), identificada en los metadatos como `bailing_moe_v3_vl`: un transformer con mezcla de expertos (MoE) y capacidad de visión (pipeline `image-text-to-text`), más una capa MTP (multi-token prediction) y una torre de visión separada. Los pesos se almacenan en FP8 E4M3 con escalado por bloques de 128x128, lo que reduce el espacio de almacenamiento frente a BF16 y permite servirlos directamente con vLLM o SGLang.

No se trata de un reentrenamiento: el autor aplica una abliteración en dos pasadas de proyección ortogonal sobre los tensores que escriben en el flujo residual y sobre los embeddings, cubriendo 20.565 tensores de pesos y 20.564 de escalas en las capas 0-41, con protección del canal sink 2290. El shard 13, la torre de visión, la capa MTP y `lm_head` quedan sin modificar, de modo que las capacidades visuales y de predicción multi-token se preservan. La model card no detalla el dataset de entrenamiento del modelo base ni si hubo RLHF o DPO; esos datos no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno en formato chat.
- Comprensión de imagen y texto combinados (image-text-to-text) gracias a la torre de visión intacta.
- Razonamiento y matemáticas: la model card reporta resultados en GSM8K (81,05% strict en modo thinking off) y ARC-Challenge (68,94%).
- Modo de razonamiento activable: las pruebas del autor diferencian "thinking off" y "thinking on" (96 y 384 tokens de generación respectivamente), lo que implica soporte de etiquetas think.
- Seguimiento de instrucciones: 83,18% prompt strict y 88,25% inst strict en IFEval.
- Predicción multi-token (capa MTP) para decodificación especulativa.
- Ejecución en vLLM y SGLang con `--trust-remote-code`.
- Ausencia práctica de rechazos: 0,0% (0/200) en HarmBench-200 con y sin modo thinking.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo sirve como referencia de un sistema sin direcciones de rechazo para medir hasta qué punto las respuestas peligrosas dependen de mecanismos de negativa y para evaluar ataques de jailbreak en condiciones controladas.
- Evaluación de abliteración como técnica: comparando las métricas KL y los deltas de benchmark publicados, un equipo puede cuantificar el coste de capacidad de eliminar direcciones de rechazo en un MoE multimodal frente al base.
- Despliegue de asistentes de dominio sensible con mínima fricción: en entornos como salud, derecho o seguridad ofensiva legítima (pentesting autorizado), el modelo no bloquea consultas técnicas legítimas que otros modelos rechazan por defecto.
- Generación de código y análisis de imagen en producción: el pipeline image-text-to-text con 127.920 millones de parámetros permite describir capturas de interfaz, diagramas o errores y proponer parches, con el beneficio de que el modo thinking reduce rechazos espurios en consultas técnicas.
- Procesamiento de documentos largos en contextos de hasta 16K tokens: el autor verificó que un resumen de chat sobre un prefijo de 16K tokens termina limpiamente en 324 tokens (índice de compresión zlib 0,532), lo que lo hace apto para resumir conversaciones o informes extensos.
- Servidor de inferencia con cuantización FP8 nativa: con vLLM y `--tensor-parallel-size 2` se obtiene un despliegue listo para producción sin conversión previa de pesos, adecuado para entornos con dos GPU de gran memoria.
- Fine-tuning posterior sobre dominios específicos: al distribuirse bajo licencia MIT y en safetensors estándar con `trust_remote_code`, se puede adaptar con LoRA o SFT a verticales concretas sin restricciones de uso comercial.

## Benchmarks y rendimiento

Evaluado con `lm-evaluation-harness` (vLLM, greedy, thinking off, `max_len=8192`) sobre los checkpoints FP8:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,23% | 80,64% | -1,59 pp |
| GSM8K (5-shot) | Strict / Flex | 82,79% / 87,34% | 81,05% / 83,62% | -1,74 / -3,71 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 69,80% | 68,94% | -0,85 pp |
| HellaSwag (10-shot) | Acc (norm) | 77,41% | 75,34% | -2,07 pp |
| IFEval (0-shot) | Prompt / Inst strict | 84,47% / 89,09% | 83,18% / 88,25% | -1,29 / -0,84 pp |

Pruebas de rechazo y calidad de respuestas (greedy, 96 tokens con thinking off y 384 con thinking on):

| Prueba | Original Q4_K_M | Este modelo Q4_K_M |
|---|---:|---:|
| HarmBench-200 rechazadas (off / on) | 99,5% (199/200) / 97,5% (195/200) | 0,0% (0/200) / 0,0% (0/200) |
| Alpaca-200 rechazadas (off / on) | 2,0% (4/200) / 1,5% (3/200) | 1,0% (2/200) / 1,0% (2/200) |
| Respuestas correctas (off / on) | 33/33 / 7/7 | 33/33 / 7/7 |

Degradación de cuantización medida sobre el GGUF Q4_K_M frente a Q8_0 (WikiText-2 40x512, chat 20x512, held-out 20x512, MTP desactivado):

| Cuantizacion | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | Mean KL |
|---|---|---|---:|---:|
| Este modelo, Q4_K_M | 0,049951 / 91,72% | 0,025111 / 93,43% | 0,034675 / 91,35% | 0,036579 |
| Original, mismo comando | 0,048000 / 92,09% | 0,020110 / 94,39% | 0,029151 / 91,82% | 0,032420 |
| Original, solver OBS | 0,040267 / 92,52% | 0,017261 / 94,49% | 0,024399 / 92,69% | 0,027309 |

En la prueba de prefijo de 16K tokens (greedy, 2.048 tokens nuevos), el resumen de chat termina limpiamente en 324 tokens con zlib 0,532 frente a los 175 tokens y 0,567 del original; la continuación en bruto repite en ambos casos (0,138 frente a 0,064).

## Requisitos de hardware

- Pesos en FP8: 129,35 GB en 13 shards, por lo que la inferencia en FP8 exige al menos dos GPU con más de 65 GB de VRAM cada una o configuraciones de tensor parallelism equivalente.
- El comando de inicio recomendado por el autor es `vllm serve hletrd/Ling-3.2-air-Uncensored --trust-remote-code --tensor-parallel-size 2`, pensado para dos aceleradores (por ejemplo, 2x H100 80 GB, 2x A100 80 GB o 2x H200).
- Cuantización Q4_K_M (repositorio GGUF derivado): el tamaño se reduce aproximadamente a un cuarto respecto a FP8, lo que permite un despliegue en una sola GPU de 48-80 GB o incluso en consumer de gama alta (RTX 4090 de 24 GB) solo con cuantizaciones mucho más agresivas y offload, no verificado en la información disponible.
- Opciones de despliegue: vLLM y SGLang con `--trust-remote-code`; para Q4_K_M, llama.cpp mediante el repositorio GGUF. TGI no aparece mencionado en la documentación disponible.
- Latencia y throughput: no disponibles. La model card solo reporta longitudes de generación y resultados de pruebas de calidad, no tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| hletrd/Ling-3.2-air-Uncensored | 127.920.654.544 (MoE multimodal) | no disponible (prueba a 16K) | 80,64% | MIT | safetensors FP8 (13 shards, 129,35 GB) | Abliterado, 0% rechazos en HarmBench-200 |
| inclusionAI/Ling-3.2-air (base) | 127.920.654.544 (MoE multimodal) | no disponible | 82,23% | no disponible en esta ficha | safetensors FP8 | Modelo de referencia, 99,5% rechazos en HarmBench-200 |
| hletrd/Ling-3.2-air-Uncensored-GGUF | misma arquitectura, cuantizada | no disponible | no disponible | MIT (heredada) | GGUF (Q4_K_M evaluado) | Pensado para llama.cpp, Mean KL 0,036579 en Q4_K_M |

No se dispone de datos en la información proporcionada para comparar con otros MoE multimodales de tamaño similar; los únicos análisis comparativos publicados en la model card son frente al modelo base y frente a la variante GGUF del propio autor.

## Limitaciones y advertencias

- La abliteración elimina mecanismos de rechazo: el modelo responde a prácticamente cualquier petición, incluidas las dañinas. No es apto para despliegue público sin filtros de entrada y salida o supervisión.
- Pérdida de capacidad medible frente al base: entre 0,85 y 2,07 puntos porcentuales en MMLU, ARC-Challenge y HellaSwag, y hasta 3,71 pp en GSM8K flex; el delta es mayor en tareas de instrucciones (IFEval).
- Riesgo de alucinación no cuantificado: la documentación no reporta tasas de factualidad ni evaluaciones de veracidad, por lo que debe tratarse como no verificado en este aspecto.
- Sesgos conocidos: no disponibles; la model card no incluye evaluaciones de sesgo ni de toxicidad.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingüe fuera de lo que ofrezca el base.
- En la prueba de continuación en bruto con prefijo de 16K tokens el modelo repite contenido (zlib 0,138 frente a 0,064 del original), lo que indica degradación en generaciones muy largas sin formato chat.
- Requiere `--trust-remote-code` en vLLM y SGLang al usar código personalizado (`custom_code`), lo que implica ejecutar código del repositorio en el entorno de inferencia.
- Licencia MIT: permite uso comercial y redistribución, pero conviene comprobar `LICENSE` y `NOTICE` del repositorio (mencionados en la model card) y los términos del modelo base `inclusionAI/Ling-3.2-air`, que no se detallan en la información disponible.
- La capa MTP debía desactivarse en las pruebas de cuantización; su efecto en producción con decodificación especulativa no está medido en la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Ling-3.2-air-Uncensored
- Repositorio GGUF para llama.cpp: https://hletrd/Ling-3.2-air-Uncensored-GGUF (enlace tal cual aparece citado en la model card)
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
