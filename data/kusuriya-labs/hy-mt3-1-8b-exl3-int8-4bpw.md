# kusuriya-labs/Hy-MT3-1.8B-EXL3-INT8-4bpw

## Resumen

Hy-MT3-1.8B-EXL3-INT8-4bpw es una versión cuantizada del modelo de traducción automática tencent/Hy-MT3-1.8B, publicada por kusuriya-labs. El modelo base pertenece a la familia Hunyuan (arquitectura `hunyuan_v1_dense`) y está especializado en traducción automática, según indica el pipeline `translation`. Esta derivada aplica cuantización EXL3-INT8 a 4 bits por peso en el decoder, con cabezales a 6 bits, orientada a inferencia en GPUs AMD con arquitectura RDNA4 y el stack ROCm.

La relevancia de esta ficha es doble: por un lado, documenta una alternativa de traducción de tamaño reducido (el checkpoint cuantizado ocupa unos 2,7 GB en el repositorio); por otro, ilustra un caso de formato de cuantización propietario que rompe la portabilidad habitual. El formato EXL3-INT8 con multiplicador mul24 `0x00DCD12D` solo es cargable por el motor Shelf del propio autor, y no por Transformers, vLLM ni ExLlamaV3.

Conviene señalar una discrepancia importante: la model card y el identificador del modelo indican 1.8B de parámetros, pero el recuento real de safetensors es de 735.319.168 parámetros. Esta ficha refleja ambos datos tal como aparecen en la información disponible, sin resolver la discrepancia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hunyuan_v1_dense (transformer denso, familia Hunyuan) |
| Parametros totales | 735.319.168 segun safetensors; el identificador y la model card indican 1.8B (discrepancia no resuelta) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-INT8, 4.0 bits por peso en decoder, head_bits 6, out_scales activado; embed_tokens en Int8W32 (`int8_w32_fp16_g32`, grupo 32, escalas FP16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3-INT8, multiplicador mul24 `0x00DCD12D`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Hunyuan (`hunyuan_v1_dense`), especializado en traducción automática. Esta derivada no reentrena el modelo: aplica cuantización post-entrenamiento con calibración de 250 filas por 2048 columnas. El decoder usa EXL3-INT8 a 4.0 bits por peso con cabezales a 6 bits y escalas de salida siempre activas. Además, `embed_tokens` se pre-cuantiza en formato Int8W32 (`int8_w32_fp16_g32`), lo que reduce esa capa de 471,9 MiB a 250,7 MiB y el total de safetensors de 1.455.286.247 bytes a 1.223.310.548 bytes (una reducción de 221,2 MiB).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica destacable de esta derivada es el uso del formato EXL3-INT8 con multiplicador mul24, soportado exclusivamente por el motor Shelf (a partir del commit `255e8dfc`), diseñado para GPUs AMD RDNA4 con ROCm. Este formato no es compatible con el ecosistema estándar.

## Capacidades

- Traducción automática, según el pipeline declarado (`translation`).
- Generación de texto derivada de la arquitectura del modelo base, con la precisión reducida por la cuantización a 4 bits.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el modelo está orientado a traducción, pero no se detalla la cobertura de idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Traducción automática en producción sobre GPUs AMD RDNA4: el modelo puede desplegarse con Shelf aprovechando el formato EXL3-INT8 para servir traducciones con un consumo de memoria reducido (checkpoint de aproximadamente 1,2 GB en safetensors).
- Traducción por lotes en pipelines de datos: al ser un modelo de tamaño contenido, puede procesar grandes volúmenes de documentos para tareas de localización masiva en infraestructura AMD.
- Prototipado de sistemas de traducción en hardware ROCm: útil para equipos que ya trabajan con el stack AMD y quieren evaluar la familia Hunyuan sin depender de CUDA.
- Traducción integrada en aplicaciones de escritorio o edge con GPU AMD: el tamaño reducido tras la cuantización facilita su inclusión en entornos con memoria limitada.
- Evaluación comparativa de cuantización: sirve como referencia para medir la pérdida de calidad de EXL3-INT8 a 4 bpw frente al modelo base en tareas de traducción.
- Investigación sobre formatos de cuantización no estándar: caso de estudio de un formato propietario (mul24) y su impacto en la portabilidad del despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint cuantizado ocupa aproximadamente 1,2 GB en safetensors, por lo que la VRAM necesaria para los pesos es de ese orden, más la memoria para el contexto y el runtime.
- GPU recomendadas: GPUs AMD con arquitectura RDNA4 bajo ROCm, requisito del motor Shelf.
- Compatibilidad con GPU de consumo: no se especifica qué modelos concretos de RDNA4 son compatibles; no disponible.
- Opciones de despliegue: exclusivamente Shelf (kusuriya-labs/shelf, commit `255e8dfc` o posterior). Transformers, vLLM y ExLlamaV3 no pueden cargar el modelo directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-EXL3-INT8-4bpw | 735.319.168 (safetensors) / 1.8B declarado | no disponible | EXL3-INT8 4 bpw | Apache-2.0 | Solo Shelf (ROCm/RDNA4) |
| tencent/Hy-MT3-1.8B (base) | 1.8B declarado | no disponible | safetensors sin cuantizar | Apache-2.0 | Transformers y ecosistema estándar |
| Otras alternativas de traducción de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre benchmarks ni de otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits puede degradar la calidad de traducción respecto al modelo base; no se aportan métricas que lo cuantifiquen.
- El formato EXL3-INT8 con multiplicador mul24 no es cargable por Transformers, vLLM ni ExLlamaV3, lo que limita el despliegue al motor Shelf y a GPUs AMD RDNA4 con ROCm.
- Existe una discrepancia entre el tamaño declarado (1.8B) y el recuento real de parámetros en safetensors (735.319.168), lo que conviene verificar antes de dimensionar infraestructura.
- No se detallan los idiomas soportados ni la cobertura de pares de traducción.
- Riesgo de alucinación y sesgos: no documentado en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero debe revisarse el `LICENSE.txt` y el `SOURCE_MODEL_CARD.md` incluidos en el repositorio.
- El modelo tiene un uso muy limitado (43 descargas, 0 likes) y no cuenta con validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kusuriya-labs/Hy-MT3-1.8B-EXL3-INT8-4bpw
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Motor de inferencia Shelf: https://github.com/kusuriya-labs/shelf
