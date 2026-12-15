# Goldd1/Qwen4-35B-A3B-MTP-GGUF

## Resumen

`Goldd1/Qwen4-35B-A3B-MTP-GGUF` no es un modelo completo, sino la cabeza de predicción multi-token (MTP, *multi-token prediction*) extraída del modelo `Qwen/Qwen4-35B-A3B` y empaquetada como un GGUF independiente de 873 MiB. Su propósito es habilitar decodificación especulativa en el motor de inferencia Ruby, desarrollado por el mismo autor para tarjetas AMD MI50 (arquitectura gfx906) con ROCm.

El archivo contiene únicamente el bloque MTP (`blk.40.*`, 30 tensores) con matrices Q8_0, normas y router en F32 y proyecciones del indexador en BF16. Corresponde a la actualización de pesos MTP que Qwen publicó el 7 de diciembre de 2026 (commit `e45bb9529f2e`), posterior a la mayoría de cuantizaciones GGUF en circulación, incluidas las UD de unsloth, que siguen llevando la cabeza antigua.

Su relevancia es acotada pero práctica: permite a usuarios de Ruby sustituir la cabeza MTP obsoleta sin volver a cuantizar el modelo completo, con una mejora medida de hasta el 14 % en velocidad de generación y sin pérdida de calidad, ya que cada borrador se verifica contra el modelo principal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Bloque MTP (multi-token prediction) del modelo base Qwen4-35B-A3B; 30 tensores `blk.40.*` |
| Parámetros totales | No disponible (el archivo contiene solo la cabeza MTP, no el modelo completo) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la ficha) |
| Tipos de cuantización | Q8_0 (matrices), F32 (normas y router), BF16 (proyecciones del indexador) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `mtp-Qwen4-35B-A3B-1207-Q8_0.gguf`, 915.170.816 bytes) |
| SHA-256 | `da9dd83a653cb3cc92aa60e8dee2feacc6ac3ea6204912f5480c2b093f8ae265` |
| Modelo base | Qwen/Qwen4-35B-A3B (commit `e45bb9529f2e`, "Update MTP weights") |
| Motor compatible | Ruby (gfx906 / ROCm); layout compatible con llama.cpp pero sin embedding ni matriz de salida |

## Arquitectura y entrenamiento

El archivo no entrena nada: es una extracción byte a byte de los tensores `mtp.*` del modelo base Qwen4-35B-A3B, convertidos con `convert_hf_to_gguf.py --mtp --outtype q8_0` de llama.cpp. Cada tensor es idéntico a `blk.40` del archivo `mtp-Qwen4-35B-A3B-Q8_0.gguf` de ggml-org, salvo que este último incluye además el embedding de tokens (1 GB) y la matriz de salida, que Ruby toma del modelo principal en lugar de duplicarlos.

La cabeza MTP implementa decodificación especulativa: propone varios tokens por paso y el modelo principal los verifica, de modo que la salida final es idéntica a la que se obtendría sin MTP (lossless). El archivo incluye metadatos `ruby.mtp.*` con los ajustes medidos como óptimos: profundidad 3, gap 4 y vocabulario de borrador de 65536. En Ruby 2.1+, MTP se activa cuando hay una sola petición en curso y se pausa cuando varias comparten la tarjeta. No se dispone de información sobre los datos de entrenamiento de la cabeza MTP ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Aceleración de inferencia mediante decodificación especulativa verificada (lossless) para el modelo Qwen4-35B-A3B.
- Generación de borradores multi-token con profundidad configurable (valor recomendado: 3).
- Integración automática en Ruby: el motor detecta el archivo `mtp-*.gguf` junto al modelo y muestra en el log los parámetros cargados.
- Reconstrucción reproducible con `scripts/mtp-head.py build` a partir de los safetensors de Qwen.
- No es un modelo autónomo: no genera texto por sí solo ni soporta tool calling, agentes o capacidades multilingües propias.

## Casos de uso

- Acelerar inferencia local de Qwen4-35B-A3B en AMD MI50: colocar el archivo junto al modelo cuantizado (por ejemplo, UD-Q4_K_XL) y dejar que Ruby lo cargue para obtener hasta un 14 % más de tokens por segundo sin cambiar la salida.
- Actualizar cabezas MTP obsoletas: los GGUF generados antes del 7 de diciembre de 2026 (incluidas las cuantizaciones UD de unsloth) llevan la cabeza antigua; este archivo la sustituye sin recuantizar el modelo.
- Despliegue en entornos con VRAM ajustada: al contener solo la cabeza MTP (873 MiB), evita el gigabyte adicional de embedding y matriz de salida que incluye la exportación de ggml-org.
- Flujos de código y matemáticas en producción: las mayores ganancias medidas se dan en código (+28 % en el benchmark de código) y matemáticas (+16 %), escenarios donde la decodificación especulativa rinde más.
- Procesamiento de contexto largo: el benchmark de contexto largo pasa de 117,9 a 186,4 tok/s, útil para tareas de resumen o análisis de documentos extensos en una sola MI50.
- Reproducibilidad y auditoría: el SHA-256 y la correspondencia byte a byte con la conversión oficial permiten verificar la integridad del archivo en pipelines internos antes de desplegarlo.

## Benchmarks y rendimiento

Mediciones del autor en una MI50 de 32 GB con Qwen4-35B-A3B UD-Q4_K_XL, 384 tokens greedy, mismo trabajo en todas las configuraciones y límite de 190 W:

| Configuración MTP | tok/s | chat / chat / código / matemáticas / contexto largo |
|---|---|---|
| Desactivado | 124,1 | 125,5 / 125,5 / 125,9 / 125,8 / 117,9 |
| Cabeza integrada (antigua), profundidad 1 | 156,0 | 152,0 / 146,6 / 167,3 / 158,0 / 158,0 |
| Esta cabeza (nueva) | 177,8 (+14 %) | 163,1 / 153,0 / 214,1 / 183,7 / 186,4 |

La mejora se concentra en código, matemáticas y contexto largo (+16 % a +28 %); en chat es de +4 % a +7 %. El texto greedy fue idéntico al de MTP desactivado en todas las ejecuciones. No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM adicional para la cabeza MTP: aproximadamente 873 MiB en disco y en memoria al cargarla; se suma a la VRAM del modelo principal.
- GPU probada: AMD MI50 de 32 GB (gfx906) con ROCm, límite de 190 W.
- No se ha probado en GPUs NVIDIA ni en GPUs de consumo; no hay datos al respecto.
- Motor de despliegue: Ruby (https://github.com/G0ldd1/ruby-gfx906). Otros motores que esperan embedding y matriz de salida en el mismo archivo (como la exportación de ggml-org) no lo cargarán tal cual.
- Rendimiento medido en MI50: de 124,1 a 177,8 tok/s con la cabeza nueva, según la tabla anterior.

## Comparativa con modelos similares

| Aspecto | Esta cabeza MTP (Goldd1) | Cabeza MTP de ggml-org | Cabeza MTP antigua (integrada en quants previos) |
|---|---|---|---|
| Contenido | Solo bloque `blk.40.*` (30 tensores) | Bloque MTP + embedding (1 GB) + matriz de salida | Bloque MTP antiguo, dentro del GGUF del modelo |
| Tamaño | 873 MiB | Incluye ~1 GB extra | No aplica (va embebida) |
| Versión de pesos | 2026-12-07 (nueva) | 2026-12-07 (nueva) | Anterior al 2026-12-07 |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 |
| Motor | Ruby (gfx906) | llama.cpp / ggml-org | Ruby (integrada) |
| Rendimiento (MI50) | 177,8 tok/s | No disponible | 156,0 tok/s (profundidad 1) |

No se dispone de comparativas con cabezas MTP de otros modelos.

## Limitaciones y advertencias

- No es un modelo completo: no puede usarse de forma autónoma ni con motores distintos de Ruby sin adaptación.
- Incompatible tal cual con motores que esperan embedding y matriz de salida en el mismo archivo, como la exportación de ggml-org para llama.cpp.
- Solo contiene la cabeza MTP: cualquier capacidad del modelo (idiomas, contexto, tool calling) depende del Qwen4-35B-A3B subyacente, cuyos datos no figuran en esta ficha.
- MTP se pausa cuando varias peticiones comparten la tarjeta en Ruby 2.1+, por lo que la aceleración no se aplica en cargas concurrentes.
- Las mediciones proceden de una única configuración (MI50, UD-Q4_K_XL, 384 tokens greedy, 190 W); el rendimiento en otras GPUs o cuantizaciones no está documentado.
- Los parámetros del recuento de descargas (156) y likes (0) indican un uso muy incipiente; no hay validación comunitaria amplia.
- Licencia Apache-2.0: permite uso comercial, pero la responsabilidad sobre el modelo base y sus sesgos recae en Qwen/Qwen4-35B-A3B.

## Enlaces

- Hugging Face: https://huggingface.co/Goldd1/Qwen4-35B-A3B-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Ruby (gfx906): https://github.com/G0ldd1/ruby-gfx906
- Documentación de la cabeza MTP en Ruby: https://github.com/G0ldd1/ruby-gfx906/blob/main/docs/mtp-head.md
