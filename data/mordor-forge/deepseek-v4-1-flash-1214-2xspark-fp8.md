# mordor-forge/DeepSeek-V4.1-Flash-1214-2xSpark-FP8

## Resumen

DeepSeek-V4.1-Flash-1214-2xSpark-FP8 es un paquete de pesos pre-cuantizados publicado por mordor-forge para ejecutar el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 en un clúster de dos NVIDIA DGX Spark (GB10, arquitectura sm_121, 128 GiB de memoria unificada cada uno) conectados por 200 GbE RoCEv2. El modelo base es un MoE de 552.000 millones de parámetros totales con 8.000 millones activos en prefill y 16.000 millones activos en decode, con ventana de contexto nativa de 1.048.576 tokens y capacidad de visión.

El paquete combina cuantización Direct-FP8 para 37 capas MoE, cachés de rango EXL3 preconstruidas y cuantización de 4 bits E-Means y LDLQ en las matrices W_down de capas seleccionadas, lo que reduce el peso activo a unos 84,5 GiB por nodo frente a los 95,9 GiB por nodo de una configuración EXL3 pura de 2,9 bits por peso. La relevancia actual reside en que demuestra inferencia de un MoE de más de medio billón de parámetros con contexto de 1M y routing MoE sin pérdida (router top_p = 1.0) sobre hardware de escritorio de NVIDIA, con mediciones en vivo de prefill, decode y benchmarks de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atención, indexer, engram.wkv, MTP y encoder de visión; capas MoE en L00–L19 y L23–L39 |
| Parametros totales | 552B (552.000 millones) |
| Parametros activos | 8B en prefill / 16B en decode |
| Longitud de contexto | 1.048.576 tokens (1M), pool KV compartido de 1.572.864 |
| Tipos de cuantizacion | Direct-FP8 (37 capas MoE), EXL3 (cachés de rango), E-Means 4 bits (W_down en L18–L19 y L35–L38), LDLQ 4 bits (W_down en L39), experto compartido fusionado de 5 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT y Apache-2.0 (mit-and-apache-2.0) |
| Formato de pesos | safetensors (overlay denso y encoder de visión), .fp8.tffpw (shards Direct-FP8), .bin (cachés EXL3), tablas LUT binarias |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 552.000 millones de parámetros totales y 384 expertos enrutados más un experto compartido fusionado de 5 bits. El paquete cuantiza 37 capas MoE (L00–L19 y L23–L39) en Direct-FP8, con 74 shards .fp8.tffpw repartidos entre rank0 y rank1 (75,29 GiB por rango). Las capas L15 y L30 usan configuración (3,3) con K=3; las capas L18–L19 y L35–L38 aplican cuantización E-Means de 4 bits de Meta FAIR a W_down, y L39 usa LDLQ de 4 bits en W_down. Las cachés de rango EXL3 (12,98 GiB por rango) conservan los 15.543 tensores densos activos, de atención, indexer, engram.wkv, lm_head, L20–L22 y MTP, y eliminan 173,4 GiB de expertos EXL3 no usados.

El paquete incluye además un adaptador opcional de bucle de 3 profundidades nativo 1214 (sushi-dsv41-loop-v1, ~135 MiB en FP32) y un rescorer de árbol BF16 LiteTree-DSpark (457,7 KiB). Se requiere descargar por separado dos shards oficiales de Engram (model-00047-of-00048.safetensors y model-00048-of-00048.safetensors, 189 GiB) del repositorio base. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto con contexto nativo de 1.048.576 tokens y pool KV compartido de 1.572.864.
- Razonamiento matemático y de dominio científico: AIME 2025 I y II con 10/10 (100%) y GPQA Diamond con 22/24 (91,7%).
- Escalado de esfuerzo de pensamiento (thinking-effort) con niveles low, high y max y tokens de razonamiento monótonos (2.937 → 4.314 → 4.775).
- Capacidad de visión habilitada (TF_DS_VISION = 1) con encoder de visión de 925,6 MiB y 266 tensores de visión y aligner.
- Tool calling y function calling: BFCL v3 con 86,0% (172/200).
- Seguimiento de instrucciones: IFEval con 95,0% (19/20).
- Comprensión de gráficos: ChartQA con 85,0% (17/20).
- Recuperación en contexto largo: RULER 64K–128K con 100,0% (24/24).
- Routing MoE sin pérdida con router top_p = 1.0.
- Decodificación especulativa mediante el rescorer LiteTree-DSpark.
- Soporte multilingüe: no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales extensos y documentación de producto en la misma ventana sin truncamiento.
- Generación de código en producción: con tool calling verificado en BFCL v3 (86,0%) y modo de pensamiento desactivable, puede integrarse en pipelines de CI/CD para revisión de código y generación de parches con latencia de decode de 96,1 tok/s en bs=1.
- Análisis de documentos largos: la ventana de 1.048.576 tokens y el 100% en RULER 64K–128K permiten resumir y consultar contratos, informes o bases de código completas en una sola pasada.
- Razonamiento matemático y científico: los resultados de AIME 2025 (100%) y GPQA Diamond (91,7%) lo hacen adecuado para tutoría, verificación de demostraciones y resolución de problemas de nivel competición con esfuerzo de pensamiento configurable.
- Análisis de imágenes y gráficos: con visión habilitada y ChartQA al 85,0%, sirve para extracción de datos de gráficos, inspección de capturas y descripción de diagramas técnicos.
- Agentes multi-paso: el soporte de tool calling y el adaptador de bucle de 3 profundidades permiten cadenas de razonamiento con llamadas a herramientas en entornos de automatización.
- Despliegue en clúster de escritorio: el paquete está diseñado para dos DGX Spark con 16,3 y 16,9 GiB de UMA libre en reposo, lo que permite ejecutar el modelo en hardware local sin centros de datos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| AIME 2025 I & II (#11–#15) | 10/10 (100%) | bs=4, effort=high, D=1 y D=3 |
| GPQA Diamond (24 preguntas) | 22/24 (91,7%) | bs=4, effort=high, D=1 y D=2 |
| AIME 2025 I (scaling) | 15/15 low, 14/15 high, 15/15 max | Tokens de pensamiento 2.937 / 4.314 / 4.775 |
| IFEval | 95,0% (19/20) | Baseline pre-E-Means |
| ChartQA | 85,0% (17/20) | Baseline pre-E-Means |
| BFCL v3 | 86,0% (172/200) | Baseline pre-E-Means |
| RULER 64K–128K | 100,0% (24/24) | Baseline pre-E-Means |
| Cold prefill | 3.603,5 tok/s (46,5K) / 3.841,9 tok/s (128K) | 2× DGX Spark GB10, 2200 MHz |
| Decode | 96,1 tok/s (bs=1) / 156,1 tok/s (bs=4 agregado) | T=0,7, 512 tokens, thinking OFF |
| Decode con thinking ON | 62,4 tok/s (bs=1) / 114,9 tok/s (bs=4 agregado) | Prosa con thinking ON |

No se han publicado resultados de benchmarks comparativos con modelos de terceros en la información disponible.

## Requisitos de hardware

- VRAM (UMA) estimada: 75,29 GiB de pesos FP8 más ~9,2 GiB de EXL3 por Spark, es decir, ~84,5 GiB por rango sobre 128 GiB de memoria unificada por nodo.
- Memoria libre en reposo: 16,3 GiB en Spark 0 y 16,9 GiB en Spark 1.
- GPU: dos NVIDIA DGX Spark con GB10 (sm_121) y 128 GiB de UMA cada uno; no está pensado para GPU de consumo estándar.
- Interconexión: 200 GbE RoCEv2 de doble carril entre los dos nodos.
- Almacenamiento: 191,4 GB de repositorio más 189 GiB de shards oficiales de Engram descargados aparte; se menciona un NVMe Spill v2 de 128 GiB y una caché de prefijo en RAM de 4 GiB.
- Despliegue: motor TensorFold (fork Gdetrane/TensorFold, versión v1214-spark-rc2.1 o superior) con el CLI de receta mordor-forge/DeepSeek-v4.1-Flash-1214-2x-DGX-Sparks; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill en frío de 3.603,5 tok/s a 46,5K y 3.841,9 tok/s a 128K; decode de 96,1 tok/s (bs=1) y 156,1 tok/s agregado (bs=4) con thinking OFF.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-2xSpark-FP8 | 552B totales, 8B/16B activos | 1.048.576 | AIME 2025 100%, GPQA 91,7%, BFCL v3 86,0% | MIT y Apache-2.0 | Hugging Face, 0 descargas |
| DeepSeek-V4.1-Flash-1214 (base, EXL3 puro 2,9 bpw) | 552B totales, 8B/16B activos | 1.048.576 | Prefill 2.119,9 tok/s a 46,5K (1,70× más lento que este paquete) | MIT y Apache-2.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa documentada en la información disponible es la configuración EXL3 pura del mismo modelo base, que ocupa 95,9 GiB por rango frente a 84,5 GiB de este paquete y ofrece 3,5 y 6,3 GiB de UMA libre en reposo frente a 16,3 y 16,9 GiB.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no se documenta en la información proporcionada; los benchmarks de razonamiento muestran alta precisión en dominios evaluados, pero no se aportan datos de calibración.
- Limitaciones de contexto o idioma: los idiomas soportados no están disponibles; el contexto nativo es de 1M tokens, pero las mediciones de RULER solo cubren 64K–128K.
- Restricciones de licencia: licencia MIT y Apache-2.0; el paquete incluye una carpeta LICENSES/ y el enlace de licencia apunta al repositorio base, por lo que conviene revisar las condiciones de los shards oficiales de Engram descargados por separado.
- Dependencia externa obligatoria: sin los dos shards oficiales de Engram (189 GiB) el paquete no es funcional.
- Requiere hardware específico: dos DGX Spark GB10 con sm_121 y 200 GbE RoCEv2; no hay soporte documentado para GPU de consumo ni para motores de inferencia estándar como vLLM, llama.cpp u Ollama.
- Motor no estándar: depende de TensorFold (fork Gdetrane/TensorFold, versión v1214-spark-rc2.1+) y de un CLI de receta externo.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El paquete elimina 173,4 GiB de expertos EXL3 no usados; el autor afirma paridad bit-exacta en texto y visión, pero no se aportan pruebas independientes.
- Los benchmarks adicionales (IFEval, ChartQA, BFCL v3, RULER) corresponden a una línea base previa a la cuantización E-Means, no a la versión final.

## Enlaces

- Hugging Face: https://huggingface.co/mordor-forge/DeepSeek-V4.1-Flash-1214-2xSpark-FP8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Receta y CLI de configuración: https://github.com/mordor-forge/DeepSeek-v4.1-Flash-1214-2x-DGX-Sparks
- Fork del motor TensorFold: https://github.com/Gdetrane/TensorFold
- Licencia del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
