# Goldd1/Qwen4-35B-A3B-MTP-GGUF

## Resumen

Qwen4-35B-A3B-MTP-GGUF es un fichero GGUF independiente que contiene únicamente la cabeza de predicción multi-token (MTP, multi-token prediction) del modelo Qwen4-35B-A3B de Qwen, empaquetada por el usuario Goldd1 para su motor de inferencia Ruby, orientado a tarjetas AMD MI50 (arquitectura gfx906). No es un modelo completo: es un artefacto auxiliar de decodificación especulativa que se coloca junto al modelo principal y permite al motor generar borradores de tokens que luego se verifican de forma sin pérdida.

El interés de este fichero es que incorpora los pesos MTP actualizados que Qwen publicó el 7 de diciembre de 2026 (commit `e45bb9529f2e`). Cualquier GGUF generado antes de esa fecha, incluidos los cuantizados UD de unsloth, lleva la cabeza antigua; este fichero permite actualizarla sin tocar el modelo base. Según las mediciones del autor, sustituir la cabeza antigua por esta eleva el rendimiento de 156,0 a 177,8 tok/s en una MI50 de 32 GB con Qwen4-35B-A3B en UD-Q4_K_XL, es decir, un 14 % más de velocidad respecto a la cabeza previa y un 43 % respecto a desactivar MTP.

El artefacto pesa 873 MiB y contiene solo el bloque MTP (`blk.40.*`, 30 tensores). El modelo base es un MoE de 35B de parámetros totales con aproximadamente 3B activos, licencia Apache-2.0, y este fichero hereda esa misma licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque MTP (multi-token prediction) del modelo Qwen4-35B-A3B; 30 tensores, matrices Q8_0, normas y router en F32, proyecciones del indexer en BF16 |
| Parametros totales | 858.624.768 (fichero MTP); el modelo base Qwen4-35B-A3B tiene 35B totales |
| Parametros activos | Aproximadamente 3B en el modelo base (MoE); no aplica al fichero MTP |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | Q8_0 (matrices), F32 (normas y router), BF16 (proyecciones del indexer) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`mtp-Qwen4-35B-A3B-1207-Q8_0.gguf`, 915.170.816 bytes, sha256 `da9dd83a653cb3cc92aa60e8dee2feacc6ac3ea6204912f5480c2b093f8ae265`) |

## Arquitectura y entrenamiento

El fichero no es un modelo entrenado de forma independiente, sino una exportación de los tensores `mtp.*` del repositorio Qwen/Qwen4-35B-A3B en el commit `e45bb9529f2e` ("Update MTP weights"), convertidos con `convert_hf_to_gguf.py --mtp --outtype q8_0` de llama.cpp. Cada tensor es byte a byte idéntico al `blk.40` del fichero `mtp-Qwen4-35B-A3B-Q8_0.gguf` de ggml-org generado desde el mismo commit; la diferencia es que este fichero no incluye la matriz de embedding de tokens ni la matriz de salida de 1 GB, porque el motor Ruby las toma del modelo principal. El script `scripts/mtp-head.py build` del repositorio Ruby puede reconstruir el fichero byte a byte desde los safetensors de Qwen.

La cabeza MTP implementa predicción multi-token para decodificación especulativa: el motor genera varios tokens candidatos por paso y los verifica contra el modelo principal, de modo que la salida es idéntica a la que produciría el modelo sin MTP (el autor lo describe como "lossless"). El fichero incluye metadatos `ruby.mtp.*` con los ajustes medidos como óptimos: profundidad 3, gap 4 y vocabulario de borrador de 65536. MTP opera con una sola ranura (`SLOTS=1`, valor por defecto). No se dispone de información sobre la composición del dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Decodificación especulativa sin pérdida: genera borradores multi-token que se verifican, por lo que el texto resultante coincide con el del modelo sin MTP.
- Aceleración de inferencia del modelo base Qwen4-35B-A3B en motores compatibles con su diseño MTP, concretamente Ruby para gfx906.
- Mejora especialmente marcada en código, matemáticas y contextos largos (+16 a +28 % según las mediciones del autor), y más moderada en chat (+4 a +7 %).
- Compatible con el layout de tensores MTP de llama.cpp, aunque al contener solo el bloque MTP no carga en motores que esperan la matriz de embedding y de salida en el mismo fichero.
- Las capacidades de generación, razonamiento, código, matemáticas, tool calling, agentes y multilingüismo dependen íntegramente del modelo base Qwen4-35B-A3B, no de este fichero.

## Casos de uso

- Acelerar inferencia en AMD MI50: el escenario principal es desplegar Qwen4-35B-A3B en una MI50 de 32 GB con el motor Ruby y colocar este fichero junto al modelo para activar MTP con la cabeza actualizada, obteniendo 177,8 tok/s frente a 124,1 tok/s sin MTP.
- Actualizar despliegues existentes sin recuantizar: si ya se usa un GGUF anterior al 7 de diciembre de 2026 (por ejemplo, los UD de unsloth), basta con descargar este fichero y dejarlo junto al modelo; el modelo principal no se modifica.
- Servicio de generación de código de baja latencia: la mayor ganancia medida se da en código (214,1 tok/s frente a 125,9 sin MTP), lo que lo hace adecuado para asistentes de programación o pipelines de CI/CD que necesiten completar código rápidamente.
- Razonamiento matemático interactivo: con 183,7 tok/s en tareas de matemáticas, resulta útil en herramientas de resolución paso a paso donde la latencia percibida importa.
- Procesamiento de documentos largos: los contextos largos alcanzan 186,4 tok/s con la cabeza nueva, adecuado para resúmenes y análisis de documentos extensos en un único dispositivo.
- Evaluación y benchmarking de motores de inferencia: al registrar metadatos con los ajustes óptimos y ser reproducible byte a byte, sirve para comparar configuraciones MTP de forma controlada.
- Despliegue en hardware de gama de consumo con limitaciones de memoria: al ocupar solo 873 MiB adicionales sobre el modelo cuantizado, permite activar especulación sin duplicar la huella del modelo completo.

## Benchmarks y rendimiento

Mediciones del autor en una MI50 de 32 GB, Qwen4-35B-A3B en UD-Q4_K_XL, 384 tokens greedy, mismo trabajo en todas las variantes, límite de 190 W:

| Configuracion MTP | tok/s global | chat | chat | codigo | matematicas | contexto largo |
|---|---|---|---|---|---|---|
| Desactivado | 124,1 | 125,5 | 125,5 | 125,9 | 125,8 | 117,9 |
| Cabeza integrada antigua, profundidad 1 | 156,0 | 152,0 | 146,6 | 167,3 | 158,0 | 158,0 |
| Esta cabeza (profundidad 3) | 177,8 (+14 %) | 163,1 | 153,0 | 214,1 | 183,7 | 186,4 |

El texto greedy fue idéntico al de MTP desactivado en todas las ejecuciones. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM adicional: 873 MiB para el fichero MTP, sobre la memoria que ya ocupa el modelo base cuantizado.
- GPU objetivo: AMD MI50 de 32 GB (gfx906). El motor Ruby está desarrollado específicamente para esta arquitectura.
- Cabe en GPU de consumo: no disponible para este fichero; el modelo base de 35B en Q4_K_XL requiere en torno a 20 GB, por lo que encajaría en GPUs de 24 GB o más, pero no se aportan datos concretos.
- Despliegue: motor Ruby (`G0ldd1/ruby-gfx906`), que detecta automáticamente ficheros `mtp-*.gguf` junto al modelo. Otros motores basados en llama.cpp no lo cargarán tal cual si esperan el embedding y la matriz de salida en el mismo fichero.
- Rendimiento medido: 177,8 tok/s globales en MI50 con límite de 190 W; 214,1 tok/s en código y 186,4 tok/s en contexto largo.
- Configuración óptima registrada en el fichero: profundidad 3, gap 4, vocabulario de borrador 65536, una sola ranura (`SLOTS=1`).

## Comparativa con modelos similares

| Artefacto | Contenido | Tamano | Licencia | Uso |
|---|---|---|---|---|
| Este fichero (Goldd1) | Solo bloque MTP, pesos del 7-12-2026 | 873 MiB | Apache-2.0 | Ruby en gfx906 |
| `mtp-Qwen4-35B-A3B-Q8_0.gguf` de ggml-org | Bloque MTP más embedding y matriz de salida | Aproximadamente 1,9 GB | Apache-2.0 | llama.cpp y derivados |
| GGUF UD de unsloth (anteriores al 7-12-2026) | Cabeza MTP antigua integrada | No disponible | Apache-2.0 | Motores llama.cpp |

No se dispone de comparación con cabezas MTP de otros modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el modelo base Qwen4-35B-A3B y un motor compatible no hace nada útil.
- Compatibilidad restringida: sigue el layout de llama.cpp pero omite el embedding y la matriz de salida, por lo que motores que esperan el export completo de ggml-org no lo cargarán directamente.
- Solo una ranura: MTP funciona con `SLOTS=1`; no está pensado para servir peticiones concurrentes.
- Ganancia modesta en chat: la mejora en conversación es de solo +4 a +7 %, frente al +16 a +28 % en código, matemáticas y contexto largo.
- Dependencia de hardware concreto: las mediciones y el motor Ruby están orientados a AMD MI50/gfx906; el rendimiento en otras GPUs no está documentado.
- Sin datos de sesgos ni alucinación: no se aporta información sobre sesgos del modelo base ni sobre tasas de alucinación.
- Idiomas y contexto: no disponibles en la información proporcionada; dependen del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los GGUF cuantizados que se combinen con este fichero.

## Enlaces

- Fichero en Hugging Face: https://huggingface.co/Goldd1/Qwen4-35B-A3B-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Ruby para gfx906: https://github.com/G0ldd1/ruby-gfx906
- Documentación de la cabeza MTP en Ruby: https://github.com/G0ldd1/ruby-gfx906/blob/main/docs/mtp-head.md
