# nanguoyu/Qwen4-35B-A3B-oQ3e-mtp-minirun

## Resumen

Qwen4-35B-A3B-oQ3e-mtp-minirun es un reempaquetado byte a byte del checkpoint cuantizado `mlx-community/Qwen4-35B-A3B-oQ3e-mtp` (revision `1aec04a401ea582d5d6cd50a91e8b4acfe51516e`) en el formato de contenedor que consume Minirun, un runtime para Apple Silicon que lee los pesos desde disco dentro de un presupuesto de memoria configurable. Lo publica el usuario `nanguoyu` y desciende de `Qwen/Qwen4-35B-A3B`, un modelo MoE de 35.000 millones de parametros totales y 3.000 millones activos desarrollado por el equipo Qwen (Alibaba Cloud) bajo licencia Apache 2.0.

No hay recuantizacion ni cambio numerico: cada byte de peso del repositorio corresponde a un byte del checkpoint de origen, solo reordenado en un contenedor `qwen4_moe_container` version 2 con registros co-localizados por experto enrutado, cabeceras, tablas de digest y relleno a cero. El interes practico es la ejecucion en Apple Silicon con memoria limitada: los expertos se agrupan de forma que la lectura de un experto activo es una sola operacion de E/S de 16 KiB alineados, y la cabeza de salida se almacena en mosaicos de 512 filas.

El repositorio ocupa 30,0 GB (30.022.475.776 bytes) repartidos en 43 directorios y 85 ficheros de datos, con el mayor de ellos de 12.850.503.680 bytes. Se excluye la torre de vision (333 tensores, 893.142.496 bytes); el resto de tensores del modelo origen estan presentes. Incluye la capa de prediccion multi-token (MTP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (segun nombre y estructura del contenedor; detalles no disponibles) |
| Parametros totales | 35B (denominacion del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (denominacion "A3B"; no disponible el desglose exacto) |
| Longitud de contexto | no disponible (el completo de 3.018 tokens se menciona en la evaluacion, no como limite maximo) |
| Tipos de cuantizacion | 3-bit afin para expertos enrutados; capas densas y cabeza MTP en mixto 4/5/6/8-bit (esquema oQ3e de oMLX) |
| Idiomas soportados | no disponible (se mencionan pruebas en chino e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propio `qwen4_moe_container` v2 (bundles `EXPB`, ficheros `-deterministic.bin`, mosaicos `.tile`, row-pages); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un MoE de 35B totales con 3B activos: cada capa enrutada selecciona un subconjunto de expertos, de modo que el coste de inferencia por token se acerca al de un modelo denso de 3B mientras la capacidad parametrica es de 35B. El reempaquetado conserva 40 capas (`layer00` a `layer39`), una capa MTP (`mtp00`), la tabla de embeddings n-gram como row pages (`ple01`), el embedding de tokens y el mixer final, y la cabeza de salida en mosaicos de 512 filas (`global00`). Los datos de entrenamiento del base (tokens, composicion, RLHF/DPO) no estan disponibles en la informacion proporcionada.

La innovacion tecnica relevante esta en el contenedor, no en el modelo: cada experto enrutado es un registro unico en `-experts.bundle` con sus proyecciones `gate`, `up` y `down` (valores empaquetados, escalas y sesgos) contiguas y alineadas a 16 KiB, con 1,38 MB por experto; la tabla n-gram se indexa por pagina de fila. Minirun ajusta el presupuesto de memoria: en el minimo no retiene nada en memoria y lee por token lo necesario del disco; con presupuesto mayor mantiene en memoria las capas densas y la cabeza de salida. La integridad se verifica con `manifest.json` (2.927 tensores origen, con shard, offset, longitud y SHA-256) y sumas SHA-256 por experto, por mosaico y por cada 1.024 paginas.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es un LLM generalista; no hay datos de benchmark en la ficha.
- Codigo: la evaluacion del autor incluye prompts de programacion superados.
- Multilingue: se mencionan pruebas en chino, ademas de ingles.
- Tool calling y salida estructurada: la evaluacion cita JSON estricto y tool calling como casos superados.
- Recuperacion por atencion dispersa: se cito un caso de 3.018 tokens.
- Prediccion multi-token (MTP): incluye una capa MTP dedicada en `mtp00`, util para decodificacion especulativa.
- Vision: no soportada en este repositorio, porque la torre de vision se excluyo explicitamente.
- Modo "effort" (bajo/alto): la evaluacion separa resultados con effort off y effort high; la ficha no detalla mas.

## Casos de uso

- Ejecucion en Mac con memoria limitada: Minirun lee los expertos activos desde disco con un presupuesto de RAM fijado por el usuario, lo que permite correr un MoE de 35B en Apple Silicon con menos memoria que los 30 GB del repo cargados completos.
- Asistentes de codigo locales sin nube: los pesos cuantizados a 3-bit en expertos reducen el ancho de banda de lectura; encaja en flujos de autocompletado y explicacion de codigo con privacidad total.
- Agentes con tool calling: la evaluacion indica salida JSON estricta y llamadas a herramientas conformes, lo que permite integrar el modelo como planificador en cadenas de herramientas con validacion por esquema.
- Recuperacion sobre documentos largos: atencion dispersa a 3.018 tokens superada en pruebas; util para RAG con fragmentos extensos y citas.
- Generacion con salida estricta: extraccion de campos a JSON para pipelines de ETL o clasificacion documental, donde la conformidad del formato es critica.
- Experimentacion con decodificacion especulativa: la capa MTP incluida permite probar borradores multi-token en el servidor Minirun.
- Distribucion en unidades externas: el contenedor esta pensado para leerse desde disco con alineacion de 16 KiB, adecuado para SSD externos o discos portatiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Solo hay una evaluacion cualitativa del autor antes del reempaquetado, sobre NVIDIA RTX PRO 6000 con mlx-vlm 0.8.3 y mlx 0.32.5:

| Modo | Prompts superados | Observaciones |
|---|---|---|
| Effort off | 14 de 14 | Cero respuestas degeneradas; incluye recuperacion con atencion dispersa de 3.018 tokens, codigo, chino y JSON/tool calling estricto |
| Effort high | 13 de 14 | Mismos tipos de prueba |

No se reporta latencia ni throughput. El verificador del autor confirma el repack contra el digest SHA-256 de cada tensor de origen.

## Requisitos de hardware

- VRAM/RAM: el repo ocupa 30,0 GB en disco; en Apple Silicon el pico de memoria depende del presupuesto configurado en Minirun: en el minimo, casi nada residente y lectura por token; con presupuesto alto, capas densas y cabeza de salida en memoria (el peso de esas partes no esta cuantificado en la ficha).
- Por experto enrutado: 1,38 MB por lectura (bundle co-localizado alineado a 16 KiB), lo que marca la E/S por token segun expertos activados por capa.
- GPU recomendadas: la evaluacion se hizo en NVIDIA RTX PRO 6000 con mlx-vlm/mlx; no se indican otras GPU probadas.
- Consumer GPU: el checkpoint de origen es MLX (Apple Silicon); este repacked usa un contenedor propio de Minirun, no safetensors ni GGUF, por lo que no es cargable directamente en vLLM, llama.cpp, Ollama o TGI salvo conversion y recuantizacion.
- Apple Silicon: destino principal declarado por las etiquetas (`apple-silicon`) y el runtime Minirun.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | pesos originales (no disponibles en detalle) | Apache 2.0 | Qwen/Qwen4-35B-A3B en Hugging Face |
| mlx-community/Qwen4-35B-A3B-oQ3e-mtp | 35B totales, 3B activos | no disponible | oQ3e 3-bit en expertos, densas 4/5/6/8-bit, MLX | Apache 2.0 (heredada) | mlx-community/Qwen4-35B-A3B-oQ3e-mtp, revision `1aec04a4...` |
| nanguoyu/Qwen4-35B-A3B-oQ3e-mtp-minirun | 35B totales, 3B activos | no disponible | identica al oQ3e, reempaquetada en `qwen4_moe_container` v2 (sin torre de vision) | Apache 2.0 | este repositorio, 0 descargas, 0 likes |

No se dispone de datos de benchmark para comparar rendimiento numerico entre estas variantes.

## Limitaciones y advertencias

- Formato propietario: solo lo lee Minirun; no hay convertidores publicados a safetensors o GGUF en la ficha, asi que no es utilizable en vLLM, llama.cpp, Ollama ni TGI.
- Sin vision: la torre de vision se excluyo del repack (333 tensores, 893.142.496 bytes), de modo que tareas de imagen no estan disponibles aunque el base Qwen4-35B-A3B las soporte.
- Solo lectura desde disco: el rendimiento en el modo minimo de memoria depende de la velocidad del almacenamiento (SSD/NVMe); un disco lento degrada el throughput por token.
- Sin datos de contexto maximo, idiomas ni benchmarks en la ficha; no se puede garantizar el rendimiento multilingue fuera de las pruebas citadas (ingles y chino).
- Cuantizacion agresiva (3-bit en expertos): puede degradar matematicas finas, seguir instrucciones complejas y JSON ante entradas muy largas; no hay mediciones cuantitativas.
- Riesgo de alucinacion inherente al LLM base; no hay verificacion factual en la evaluacion reportada (solo formato y ausencia de degeneracion).
- Repositorio recien creado (30 de diciembre de 2026) con 0 descargas y 0 likes; la capa MTP se ha incluido pero no se documenta su uso concreto en Minirun.
- Restriccion de licencia: Apache 2.0 permite uso comercial manteniendo los avisos de copyright (Copyright 2026 Alibaba Cloud); el autor del repack no anade restricciones, pero conviene conservar `LICENSE` y avisos en redistribuciones.
- Fiabilidad de la cuantizacion: el esquema oQ3e proviene de oMLX y no se documenta su proceso de calibracion ni sus perdidas frente al base FP16/BF16.

## Enlaces

- Repositorio: https://huggingface.co/nanguoyu/Qwen4-35B-A3B-oQ3e-mtp-minirun
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de origen (mlx-community): https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ3e-mtp
- Revision de origen: `1aec04a401ea582d5d6cd50a91e8b4acfe51516e`
- Revision de la licencia base: `849378c8db0d4537b7c6731738147378729d8920`
- Runtime Minirun: https://minirun.dev
