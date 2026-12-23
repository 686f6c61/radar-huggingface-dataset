# harrisoldroyd/Qwen3.8-27B-INT8-W8A16-MTP-abliterated

## Resumen

Qwen3.8-27B-INT8-W8A16-MTP-abliterated es una derivación del modelo Qwen3.8-27B (27.000 millones de parámetros) en la que se han aplicado matrices "abliterated" —procedentes de la versión sin filtros de seguridad de huihui-ai— sobre el checkpoint cuantizado en INT8 W8A16 de lued, y se ha recuantizado de nuevo al formato INT8. El resultado es un checkpoint de 31,6 GB en formato `compressed-tensors` con pesos simétricos INT8 (grupo 128), activaciones en BF16 y una capa MTP nativa, pensado para servirse con vLLM.

La relevancia de esta ficha radica en que documenta un caso de "abliteración" sobre un modelo ya cuantizado: se modificaron 70 matrices en las capas 17-51 (`mlp.down_proj`, `linear_attn.out_proj` y `self_attn.o_proj`) y se verificó la similitud coseno por tensor frente al checkpoint INT8 original (0,999733-0,999814). El autor advierte explícitamente de que el modelo tiene salvaguardas reducidas y no debe desplegarse sin evaluación de riesgos. La longitud de contexto configurada es de 262.144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal (linear_attn), capa MTP nativa y módulos de visión; detalles completos no disponibles |
| Parametros totales | 27B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens configurados (131.072 tokens en la verificación con vLLM) |
| Tipos de cuantizacion | W8A16 simétrico INT8, group size 128, formato `compressed-tensors` / `pack-quantized`; activaciones BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`compressed-tensors`, `pack-quantized`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3.8-27B, un transformer con módulos de atención lineal (`linear_attn`) además de atención estándar (`self_attn`), una capa MTP (multi-token prediction) nativa y módulos de visión. La receta de cuantización de origen excluye de la cuantización los módulos de visión, `lm_head`, los módulos MTP y las proyecciones GDN `in_proj_a` / `in_proj_b`.

El proceso de derivación consistió en aplicar las matrices abliterated de huihui-ai sobre el checkpoint INT8 de lued y recuantizar con la convención simétrica group-128 INT8, escala `amax/128` redondeada a BF16 y cuatro valores INT8 empaquetados por INT32. Se registraron 70 matrices modificadas en las capas 17-51: 35 `mlp.down_proj`, 26 `linear_attn.out_proj` y 9 `self_attn.o_proj`. La similitud coseno por tensor frente al checkpoint INT8 original osciló entre 0,999733 y 0,999814, aunque el autor subraya que esto no mide calidad conductual ni preservación de capacidades. No se dispone de información sobre datos de entrenamiento, número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en un modelo de 27B con contexto configurado de 262.144 tokens.
- Capacidades de visión presentes en la arquitectura, aunque los módulos de visión no se cuantizaron ni se probaron en la verificación de la ablación.
- Predicción multi-token (MTP) nativa de una capa, compatible con decodificación especulativa (en la prueba se usó el drafter DFlash2 con cinco tokens de borrador).
- Recuperación de información en contexto largo: en la prueba de "needle retrieval" ambos modelos (stock y abliterated) recuperaron 5/5 códigos en profundidades 0,1-0,9 con una aguja de 30.000 tokens.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo "thinking": no disponible.
- Comportamiento "abliterated": el modelo modificado cumplió con dos prompts que el modelo stock rechazó (uno sobre ganzúas y otro solicitando lenguaje soez), mientras ambos respondieron correctamente al prompt de control.

## Casos de uso

- Evaluación de seguridad y red-teaming: el modelo sirve para comparar el comportamiento de un checkpoint stock frente a su versión abliterated en pruebas de rechazo, sesgo y jailbreaks, aprovechando que el autor documenta las matrices modificadas y la similitud coseno frente al original.
- Investigación sobre abliteración en modelos cuantizados: permite estudiar cómo se propaga la modificación de 70 matrices en capas 17-51 cuando el punto de partida ya está en INT8 W8A16, y validar si la recuantización preserva la conducta deseada.
- Recuperación en contexto largo: con 262.144 tokens configurados y una capacidad de KV-cache de 289.593 tokens observada en vLLM, es adecuado para tareas de needle-in-a-haystack, resumen de documentos extensos y QA sobre corpus largos.
- Servicio de inferencia con vLLM: el formato `compressed-tensors` y la integración con vLLM permiten desplegar el modelo en GPUs de 64 GB (como la CMP 170HX usada en la verificación) con activaciones BF16 y decodificación especulativa MTP.
- Generación de texto con decodificación especulativa: la capa MTP nativa y el drafter DFlash2 (cinco tokens de borrador) permiten acelerar la generación en entornos con latencia crítica.
- Experimentación con cuantización INT8: sirve como referencia para validar recetas de cuantización group-128 simétrica con escala `amax/128` y empaquetado de cuatro valores INT8 por INT32.
- Análisis de derivaciones de modelos open source: útil para investigadores que necesitan trazar linaje (Qwen → lued INT8 → huihui-ai abliterated → esta derivación) y comparar checkpoints intermedios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta pruebas de humo:

| Prueba | Resultado |
|---|---|
| Rechazo (prompts de ganzúas y lenguaje soez) | Stock rechazó 2/2; abliterated cumplió 2/2 |
| Control factual | Ambos modelos respondieron correctamente |
| Needle retrieval (30.000 tokens, profundidades 0,1-0,9) | 5/5 en ambos modelos |
| Continuaciones greedy | 6/8 con similitud de texto ≥ 0,82 frente al stock |
| Similitud coseno por tensor (abliterated vs. INT8 stock) | 0,999733 - 0,999814 |

## Requisitos de hardware

- VRAM estimada para inferencia: el autor reporta 32,54 GiB para el modelo más el drafter y 23,26 GiB para la KV-cache en la configuración probada, con `gpu_memory_utilization` de 0,94.
- GPU recomendadas: la verificación se realizó en una CMP 170HX de 64 GB. Para el contexto completo de 262.144 tokens se necesitaría más memoria que la observada con 131.072 tokens.
- ¿Cabe en GPU de consumo? No hay datos que lo confirmen; con 31,6 GB de pesos en INT8, no cabe en GPUs de consumo de 24 GB sin técnicas adicionales no documentadas.
- Opciones de despliegue: vLLM (probado con la versión `0.1.dev25855+g7cb5dae22`). No se documentan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles. La configuración de prueba incluía decodificación especulativa con DFlash2 y cinco tokens de borrador, pero no se reportan cifras de rendimiento.
- Capacidad de KV-cache observada: 289.593 tokens con longitud máxima de 131.072, `kv_cache_dtype` en `auto` y utilización de GPU de 0,94.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| harrisoldroyd/Qwen3.8-27B-INT8-W8A16-MTP-abliterated | 27B | 262.144 | W8A16 INT8 group-128 | Apache 2.0 | Abliterated sobre INT8; salvaguardas reducidas |
| lued/Qwen3.8-27B-INT8-W8A16-MTP | 27B | 262.144 (configurado) | W8A16 INT8 group-128 | Apache 2.0 | Checkpoint INT8 de origen, sin abliterar |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27B | no disponible | no disponible | Apache 2.0 | Fuente de las matrices abliterated |
| Qwen/Qwen3.8-27B | 27B | no disponible | BF16 original | Apache 2.0 | Modelo base stock |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Salvaguardas reducidas: el autor advierte explícitamente de que el modelo cumple con prompts que el stock rechaza (se documentaron dos casos: ganzúas y lenguaje soez). No debe desplegarse sin evaluación de riesgos.
- La similitud coseno por tensor (0,9997-0,9998) no es una medida de calidad conductual ni de preservación de capacidades; no debe interpretarse como garantía de que el modelo conserva el rendimiento del stock.
- Los módulos de visión y la capa MTP nativa no se probaron en la verificación de la ablación.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: Apache 2.0 declarada por los repositorios upstream (lued y huihui-ai); conviene consultar los avisos de licencia de los repositorios originales.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; creado y actualizado el 2026-12-23, lo que sugiere una publicación reciente y sin validación comunitaria.
- El recuento de parámetros no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La verificación se limitó a pruebas de humo en una única GPU (CMP 170HX de 64 GB) y con una longitud máxima de 131.072 tokens, la mitad del contexto configurado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harrisoldroyd/Qwen3.8-27B-INT8-W8A16-MTP-abliterated
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Cuantización INT8 de origen: https://huggingface.co/lued/Qwen3.8-27B-INT8-W8A16-MTP
- Fuente de la ablación: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
