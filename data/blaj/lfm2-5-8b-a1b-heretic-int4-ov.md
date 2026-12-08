# blaj/LFM2.5-8B-A1B-heretic-int4-ov

## Resumen

LFM2.5-8B-A1B-heretic-int4-ov es una conversión a formato OpenVINO IR con cuantización int4 del modelo Dingdust/LFM2.5-8B-A1B-heretic, que a su vez es una versión "abliterated" (decensored) del LFM2.5-8B-A1B de LiquidAI. El trabajo de conversión lo firma el usuario blaj y está orientado a inferencia local sobre hardware Intel, en particular GPUs integradas Arc. El resultado es un artefacto de 4,6 GB que reduce a casi la mitad el peso de la variante int8 hermana (8,5 GB).

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con arquitectura Lfm2MoeForCausalLM y 24 capas. La nomenclatura 8B-A1B indica 8 mil millones de parámetros totales con aproximadamente 1 mil millones activos por token, lo que explica que decodifique más rápido que el modelo denso de 2,6B de la misma familia pese a tener un checkpoint mayor.

La relevancia de esta ficha es doble: por un lado documenta una ruta de conversión reproducible para modelos MoE grandes en máquinas con memoria limitada (dos etapas en lugar de un único `optimum-cli`), y por otro advierte de que se trata de un modelo abliterated, con comportamiento de rechazo reducido, pensado para investigación e inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2MoeForCausalLM (transformer MoE, 24 capas) |
| Parametros totales | 8B (aproximado, segun nomenclatura 8B-A1B) |
| Parametros activos | ~1B por token (aproximado, segun nomenclatura A1B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 asimetrica (INT4_ASYM, group_size=128, ratio=1.0); existe variante int8 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | OpenVINO IR (openvino_model.xml / .bin) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 24 capas, implementado en la clase Lfm2MoeForCausalLM. El checkpoint original en BF16 ocupa 16,9 GB repartidos en 18 shards. Al ser MoE, solo una fracción de los parámetros se activa por token, lo que da lugar a una relación peculiar entre tamaño de checkpoint y velocidad de decodificación: el modelo de 8B totales con ~1B activos supera en throughput al modelo denso de 2,6B de la misma familia.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original de LiquidAI. La variante heretic procede de un proceso de abliteration aplicado por Dingdust sobre el modelo base, que elimina o atenúa las direcciones de activación asociadas al comportamiento de rechazo. La conversión a OpenVINO se realizó en dos etapas: primero una exportación a fp16 con `optimum-cli export openvino --weight-format fp16` (IR de 16 GB) y después una compresión de pesos sobre el propio IR con `nncf.compress_weights` en modo INT4_ASYM con group_size 128 y ratio 1.0, que tardó 39 segundos con un pico de RSS de 21,1 GB. El autor documenta que la ruta directa con `--weight-format int8` no completa en una máquina de 30 GB de RAM (pico de 28,6 GB de RSS anónimo y OOM kill), y que limitar los pools de hilos OpenMP a 4 fue decisivo para que la exportación terminase en unos 10 minutos.

## Capacidades

- Generación de texto y conversación multi-turno, con pipeline declarado como text-generation y conversational.
- Comportamiento de rechazo reducido respecto al modelo base, por el proceso de abliteration aplicado en la variante heretic.
- Razonamiento y generación de código: capacidades heredadas del modelo base de LiquidAI, aunque no se documentan evaluaciones específicas en esta conversión.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni de razonamiento multi-paso en la información disponible.
- No se documenta modo thinking ni capacidades de visión o audio.
- Multilingüismo: no disponible; la model card no enumera idiomas.
- Inferencia sobre GPU Intel (dispositivo "GPU" en openvino_genai) y sobre CPU mediante OpenVINO Runtime.

## Casos de uso

- Inferencia local en portátiles con GPU integrada Intel Arc: el modelo cabe en 4,6 GB y alcanza 67,3 tok/s en un Core Ultra 7 258V con Arc 130V/140V, lo que permite asistentes conversacionales fluidos sin GPU dedicada.
- Prototipado de chatbots sin restricciones de contenido para investigación: la variante abliterated reduce el comportamiento de rechazo, útil para estudiar dinámicas de seguridad y alineación en entornos controlados.
- Evaluación de pipelines OpenVINO GenAI: sirve como banco de pruebas para medir latencia (0,082 s hasta el primer token) y throughput en hardware Intel antes de desplegar modelos mayores.
- Despliegue con OpenVINO Model Server en entornos de borde: el tamaño reducido y el soporte de OVMS 2026.4.0 permiten servir el modelo en dispositivos con 30 GB de RAM o menos.
- Generación de texto por lotes en CPU con cuantización int4: la compresión asimétrica con group_size 128 mantiene calidad razonable mientras reduce el peso, adecuado para tareas de resumen o clasificación a gran escala en servidores sin acelerador.
- Reproducción y estudio de conversiones MoE: la model card documenta la ruta de dos etapas y los límites de memoria, lo que la convierte en referencia práctica para convertir otros modelos MoE grandes a OpenVINO IR en máquinas modestas.
- Comparación de precisión int4 frente a int8: el autor publica métricas de ambas variantes (67,3 frente a 34,8 tok/s), útil para decidir el compromiso entre velocidad y fidelidad en producción.

## Benchmarks y rendimiento

Medición de un solo stream sobre Intel Core Ultra 7 258V (Arc 130V/140V iGPU), 30 GB de RAM, OpenVINO Model Server 2026.4.0 en dispositivo GPU:

| Metrica | Este build (int4) | Build hermano (int8) |
|---|---|---|
| Throughput | 67,3 tok/s | 34,8 tok/s |
| Tiempo hasta el primer token | 0,082 s | 0,081 s |
| Tamano del modelo | 4,6 GB | 8,5 GB |

Referencia cruzada con el mismo arnés y hardware:

| Modelo | Precision | tok/s |
|---|---|---|
| lfm2.5-8b-a1b (sin abliteration) | int4 | 68,7 |
| lfm2.5-8b-a1b-heretic | int4 | 67,3 |
| lfm2.5-2.6b-heretic | int4 | 42,5 |
| lfm2.5-8b-a1b-heretic | int8 | 34,8 |
| lfm2.5-2.6b-heretic | int8 | 26,3 |
| gemma4-e4b | int4 | 24,0 |
| qwen3.5-9b (+ DFlash draft) | int4 | 23,6 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,6 GB para los pesos int4, más overhead de contexto y buffers del runtime; el autor ejecuta el modelo en un sistema con 30 GB de RAM compartida.
- GPU recomendadas: GPUs integradas Intel Arc (130V/140V probadas), así como GPUs Intel Arc dedicadas compatibles con OpenVINO; no se documenta soporte para CUDA.
- Cabe en GPU de consumo: sí, en iGPU Intel Arc y en GPUs Intel Arc dedicadas; no está pensado para GPUs NVIDIA.
- Opciones de despliegue: OpenVINO GenAI (`openvino_genai.LLMPipeline`), OpenVINO Model Server 2026.4.0, y OpenVINO Runtime en CPU o GPU.
- Latencia y throughput: 0,082 s hasta el primer token y 67,3 tok/s en single-stream sobre Core Ultra 7 258V con Arc 130V/140V; se espera variación de unos pocos puntos porcentuales entre ejecuciones.
- Para reproducir la conversión se necesitan al menos 30 GB de RAM y limitar los hilos OpenMP/MKL/OpenBLAS/NumExpr a 4 para evitar OOM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Throughput (int4, mismo hardware) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B-heretic int4 (este) | 8B totales / ~1B activos | no disponible | 67,3 tok/s | LFM Open License v1.0 | Hugging Face, formato OpenVINO |
| LFM2.5-8B-A1B int4 (sin abliteration) | 8B totales / ~1B activos | no disponible | 68,7 tok/s | LFM Open License v1.0 | Hugging Face |
| LFM2.5-2.6B-heretic int4 | 2,6B densos | no disponible | 42,5 tok/s | LFM Open License v1.0 | Hugging Face |
| Qwen3.5-9B int4 (+ DFlash draft) | 9B | no disponible | 23,6 tok/s | no disponible | Hugging Face |
| Gemma4-E4B int4 | no disponible | no disponible | 24,0 tok/s | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo abliterated: presenta comportamiento de rechazo reducido y puede generar contenido que el modelo base evitaría; el autor lo restringe explícitamente a investigación e inferencia local.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad factual para esta conversión ni para la variante heretic.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe uniforme.
- Longitud de contexto no disponible en la información proporcionada.
- Restricciones de licencia: LFM Open License v1.0 incluye un umbral de uso comercial que se aplica a esta obra derivada; es necesario revisar el texto de la licencia antes de un despliegue comercial.
- Sin metadatos de localizadores de estados ocultos (`hidden_states_decoder_layers`), por lo que no puede usarse como objetivo DFlash ni tiene emparejamiento con draft models.
- La cuantización int4 asimétrica con group_size 128 puede introducir degradación de calidad frente al BF16 original; no se publican métricas de calidad comparativas.
- El proceso de conversión requiere al menos 30 GB de RAM y ajuste manual de hilos; la ruta directa con `optimum-cli` falla por OOM en esas condiciones.
- Solo se ha validado sobre hardware Intel con OpenVINO; no hay soporte documentado para CUDA, ROCm ni Metal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blaj/LFM2.5-8B-A1B-heretic-int4-ov
- Modelo base abliterated: https://huggingface.co/Dingdust/LFM2.5-8B-A1B-heretic
- Modelo original de LiquidAI: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Guía de conversión a OpenVINO IR: https://devnotes.page/posts/how-to-convert-models-to-openvino-ir/
- BENCHMARK.md del repositorio: https://huggingface.co/blaj/LFM2.5-8B-A1B-heretic-int4-ov/blob/main/BENCHMARK.md
- Variante int8 del mismo autor: `LFM2.5-8B-A1B-heretic-int8-ov` (referenciada en la model card)
