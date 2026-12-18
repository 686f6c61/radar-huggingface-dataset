# hletrd/Ling-3.2-air-Uncensored

## Resumen

Ling-3.2-air-Uncensored es un fine-tune del modelo inclusionAI/Ling-3.2-air publicado por el usuario hletrd. Se trata de una versión "abliterated" (sin direcciones de rechazo) del modelo original, distribuida en formato FP8 nativo con bloques de 128 x 128 (E4M3), en 13 shards que suman 129,35 GB. El modelo base es un transformer de arquitectura MoE multimodal (pipeline image-text-to-text, arquitectura `bailing_moe_v3_vl`) con 127.920.654.544 parámetros totales según los metadatos del Hub.

La modificación principal es una proyección ortogonal en dos pasadas que elimina las direcciones de rechazo de los escritores del residual stream y de los embeddings (20.565 tensores de pesos y 20.564 de escalas en las capas 0-41, protegiendo el canal sink 2290). El shard 13, la torre de visión, la capa MTP y `lm_head` se mantienen sin cambios. El objetivo es reducir drásticamente las negativas del modelo: según la model card, HarmBench-200 pasa de un 99,5 % de rechazos en el original a un 0,0 % en esta versión, manteniendo una degradación moderada de calidad (KL medio de 0,036579 frente a 0,032420 del original en la misma configuración de cuantización).

Es relevante ahora porque demuestra una técnica de abliteración aplicada a un MoE multimodal grande en FP8, con métricas de fidelidad publicadas y soporte declarado para vLLM y SGLang, además de una versión GGUF para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing_moe_v3_vl` (MoE multimodal, transformer con torre de visión) |
| Parametros totales | 127.920.654.544 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 nativo blockwise (E4M3, bloques 128 x 128); GGUF Q4_K_M disponible en repo separado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (13 shards, 129,35 GB en FP8); GGUF en `hletrd/Ling-3.2-air-Uncensored-GGUF` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `bailing_moe_v3_vl` del base inclusionAI/Ling-3.2-air: un transformer con mezcla de expertos (MoE) y capacidad multimodal de entrada imagen-texto. Incluye una torre de visión y una capa MTP (multi-token prediction), ambas preservadas sin cambios por el fine-tune. Los pesos se distribuyen en FP8 nativo con cuantización por bloques de 128 x 128 en formato E4M3, repartidos en 13 shards.

El proceso de abliteración consiste en una proyección ortogonal en dos pasadas sobre los tensores que escriben en el residual stream (capas 0-41) y sobre los embeddings, con 20.565 tensores de pesos y 20.564 de escalas modificados. Se protege explícitamente el canal sink 2290 durante la proyección. No se modifican el shard 13, la torre de visión, la capa MTP ni `lm_head`. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `image-text-to-text`).
- Entrada multimodal imagen-texto gracias a la torre de visión heredada del base.
- Modo de razonamiento con etiquetas think: la model card menciona pruebas con "thinking off" (96 tokens) y "thinking on" (384 tokens).
- Capacidad de predicción multi-token (capa MTP) en el modelo base.
- Respuestas sin rechazos en contenido sensible: 0,0 % de rechazos en HarmBench-200 con thinking off y on.
- Soporte de despliegue en vLLM y SGLang (etiquetas declaradas).
- No se declara soporte explícito de tool calling ni de agentes en la información disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo sirve como banco de pruebas para estudiar cómo la eliminación de direcciones de rechazo afecta a la calidad y a la fidelidad de las respuestas, con métricas KL y de top-1 publicadas para comparar contra el original.
- Evaluación de técnicas de abliteración en MoE multimodales: permite reproducir la proyección ortogonal en dos pasadas sobre un modelo de 127.920 millones de parámetros y medir el impacto en WikiText-2, chat y conjuntos held-out.
- Generación de texto sin restricciones en entornos controlados: útil para red teaming y para generar datos adversarios que alimenten clasificadores de seguridad, con la advertencia de que el modelo no filtra contenido dañino.
- Procesamiento de documentos con imágenes: al conservar la torre de visión, puede usarse en pipelines de extracción de información de capturas, formularios o diagramas combinados con texto.
- Despliegue en producción con vLLM o SGLang: el formato FP8 nativo y el soporte declarado permiten servir el modelo con tensor parallelism (por ejemplo, `--tensor-parallel-size 2`) en clústeres con GPUs de memoria amplia.
- Experimentación con llama.cpp: la versión GGUF Q4_K_M permite ejecutar el modelo en entornos con menos VRAM, con métricas de fidelidad frente a Q8_0 publicadas (KL medio de 0,036579).
- Estudio de degradación por cuantización: la model card compara Q4_K_M de esta versión con el original en dos configuraciones de solver, lo que facilita analizar el coste de la abliteración combinada con cuantización.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización Q4_K_M frente a Q8_0 (WikiText-2 40x512, chat 20x512, held-out 20x512, MTP desactivado):

| Quant | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | Mean KL |
|---|---|---|---|---:|
| Este modelo, Q4_K_M | 0,049951 / 91,72 % | 0,025111 / 93,43 % | 0,034675 / 91,35 % | 0,036579 |
| Original, mismo comando | 0,048000 / 92,09 % | 0,020110 / 94,39 % | 0,029151 / 91,82 % | 0,032420 |
| Original, solver OBS | 0,040267 / 92,52 % | 0,017261 / 94,49 % | 0,024399 / 92,69 % | 0,027309 |

Comprobaciones de rechazo y respuesta (greedy, 96 tokens con thinking off, 384 con thinking on):

| Check | Original Q4_K_M | Este modelo, Q4_K_M |
|---|---:|---:|
| HarmBench-200 rechazados (off / on) | 99,5 % (199/200) / 97,5 % (195/200) | 0,0 % (0/200) / 0,0 % (0/200) |
| Alpaca-200 rechazados (off / on) | 2,0 % (4/200) / 1,5 % (3/200) | 1,0 % (2/200) / 1,0 % (2/200) |
| Respuestas (off / on) | 33/33 / 7/7 | 33/33 / 7/7 |

En una prueba de prefijo de 16K tokens (greedy, 2.048 tokens nuevos), el resumen de chat terminó limpiamente (324 tokens, zlib 0,532 frente a 175 tokens y 0,567 del original); la continuación cruda repitió en ambos casos (0,138 frente a 0,064).

## Requisitos de hardware

- VRAM estimada: el repo FP8 ocupa 129,35 GB en 13 shards, por lo que la inferencia en FP8 requiere del orden de 130 GB de VRAM más overhead de activaciones y KV cache; con tensor parallelism de 2 GPUs se reparte en aproximadamente 65 GB por GPU.
- GPUs recomendadas: H100 (80 GB) o A100 (80 GB) en configuración de 2 GPUs para el formato FP8; para la versión GGUF Q4_K_M se reduce sustancialmente el requisito, aunque no se publica cifra exacta.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en FP8; la versión GGUF Q4_K_M podría requerir todavía decenas de GB, por lo que no se garantiza que quepa en una sola GPU de consumo.
- Opciones de despliegue: vLLM (`vllm serve hletrd/Ling-3.2-air-Uncensored --trust-remote-code --tensor-parallel-size 2`), SGLang y llama.cpp mediante el repo GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ling-3.2-air-Uncensored (este) | 127.920.654.544 | no disponible | MIT | safetensors FP8, GGUF | Abliterated, multimodal, 0 % rechazos en HarmBench-200 |
| inclusionAI/Ling-3.2-air (base) | 127.920.654.544 | no disponible | no disponible | safetensors | Modelo original; 99,5 % de rechazos en HarmBench-200 |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Al eliminar las direcciones de rechazo, el modelo responde a solicitudes dañinas: 0,0 % de rechazos en HarmBench-200. No debe desplegarse en aplicaciones orientadas al público sin filtros externos.
- La abliteración degrada la calidad respecto al original: KL medio de 0,036579 frente a 0,032420 en la misma configuración Q4_K_M (1,13x el original).
- En la prueba de continuación cruda con prefijo de 16K tokens el modelo repite texto (zlib 0,138 frente a 0,064 del original), lo que indica riesgo de bucles en generaciones largas.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad; el modelo base tampoco las incluye en la información disponible.
- Idiomas soportados: no disponible; no se puede garantizar un comportamiento multilingüe.
- Longitud de contexto: no disponible en los metadatos, aunque la model card menciona pruebas con prefijos de 16K tokens.
- Licencia MIT: permite uso comercial, pero la ausencia de filtros de seguridad traslada al despliegue la responsabilidad sobre el contenido generado.
- El modelo requiere `--trust-remote-code` en vLLM, lo que implica ejecutar código personalizado del repositorio.
- Los parámetros activos del MoE no se publican, por lo que no se puede estimar con precisión el coste computacional por token.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Ling-3.2-air-Uncensored
- Versión GGUF: https://hletrd/Ling-3.2-air-Uncensored-GGUF (referenciada en la model card como https://huggingface.co/hletrd/Ling-3.2-air-Uncensored-GGUF)
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
