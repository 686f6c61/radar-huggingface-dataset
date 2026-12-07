# auryn-macmillan/Qwen4-35B-A3B-EXL3-4.05bpw

## Resumen

Qwen4-35B-A3B-EXL3-4.05bpw es una cuantizacion EXL3 del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario auryn-macmillan. Se trata de un modelo MoE multimodal (image-text-to-text) con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, que combina atencion lineal (GatedDeltaNet) y atencion completa en una arquitectura hibrida de 40 capas. El checkpoint cuantizado a 4.05 bits por peso reduce el peso del transformer a 20,4 GB, lo que permite desplegarlo en configuraciones de 2 a 4 GPU de 24 GB.

La particularidad de este checkpoint es la presencia de una tabla de embeddings n-grama de 10,56 GB como archivo auxiliar separado de los shards safetensors, que el runtime lee bajo demanda desde el host. El modelo base soporta una ventana de contexto de 1.048.576 tokens y un vocabulario de 248.320 entradas, con capacidades multimodales (vision) y decodificacion especulativa mediante una capa MTP (multi-token prediction).

Es relevante para desarrolladores que necesiten desplegar un modelo MoE de gran contexto en hardware de consumo o semi-profesional (RTX 3090/4090), ya que el formato EXL3 con exllamav3 ofrece un rendimiento medido de 117-249 tokens por segundo en decodificacion segun configuracion de drafting y longitud de contexto, con una calidad en GPQA-Diamond del 82,3% en el subconjunto estricto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (componente de texto qwen4_moe_text), hibrida: 30 capas linear_attention (GatedDeltaNet) + 10 capas full_attention, una capa full cada 4 |
| Parametros totales | 10.188.414.592 (segun safetensors del checkpoint cuantizado); el modelo base se describe como 35B totales |
| Parametros activos | ~3B por token (8 expertos activos de 256, moe_intermediate_size 512) |
| Longitud de contexto | 1.048.576 tokens (1M) en el modelo base; configuracion probada a 262.144 tokens |
| Tipos de cuantizacion | EXL3 trellis, codebook mul1, 4.05 bpw promedio en el cuerpo, 6 bpw en cabeza/vision, 4 bpw en MTP; calibracion con 250 filas x 2048 columnas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3), 3 shards de 20,4 GB + ngram_embedding.safetensors de 10,56 GB; tabla opcional K=6 de 15,7 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer MoE hibrida con 40 capas: 30 capas de atencion lineal basadas en GatedDeltaNet y 10 capas de atencion completa, intercaladas una de cada cuatro. La dimension oculta es 2048, con 16 cabezas de consulta y 2 cabezas KV, head_dim 256 y RoPE parcial de 0,25. El componente MoE tiene 256 expertos con 8 activos por token. Incorpora ademas flujos adicionales: embeddings por capa y una tabla de embeddings n-grama hasheada (ExpandStreams), que en este checkpoint se materializa como archivo separado de 10,56 GB cuantizado a trellis de 4 bits con codebook mul1, 128 dimensiones y escala fp16 por fila.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La cuantizacion EXL3 se genero localmente con exllamav3 1.6.9 sobre 5x RTX 3090, con calibracion estandar de exllamav3. El checkpoint incluye una capa MTP (nextn) a 4 bpw que habilita decodificacion especulativa con draft_mode mtp. El autor verifico el coste de cuantizar la tabla n-grama reconstruyendola a BF16 completo (41 GB) y comparando ambas variantes sobre el mismo conjunto de calibracion.

## Capacidades

- Generacion de texto y razonamiento de cadena larga (long chain-of-thought), con presupuestos de respuesta que en GPQA requirieron 32K tokens para alcanzar el rendimiento completo.
- Capacidades multimodales image-text-to-text (pipeline declarado), con cabeza y capas de vision cuantizadas a 6 bpw.
- Generacion de codigo: medido en el checkpoint con prompts de Python y doctests, con tasas de aceptacion de drafting superiores al 39%.
- Tool calling y function calling: los prompts JSON de tool call mostraron las tasas de aceptacion de especulacion mas altas (46-48%).
- Razonamiento multi-step y agentes: soporta decodificacion especulativa MTP y con drafters externos (DFlash2), util para pipelines agenticos.
- Contexto ultralargo: ventana de 1M tokens en el modelo base, con estado recurrente pequeno (~500 MiB por secuencia) que abarata el contexto largo.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion cientifica asistida: el checkpoint alcanza 82,3% en GPQA-Diamond estricto con presupuesto de 32K, adecuado para responder preguntas de nivel doctorado en fisica (95%), quimica (77,5%) y biologia (61,1%) con cadenas de razonamiento largas.
- Servicio de agentes con tool calling: la decodificacion especulativa MTP y DFlash2 rinden mejor en salidas estructuradas (JSON tool calls a 167 T/s con DFlash2), por lo que encaja en pipelines de agentes que emiten llamadas a funciones.
- Generacion de codigo en produccion: con 128,5 T/s sin drafting y 126,8 T/s con DFlash2 en prompts de Python, puede integrarse en asistentes de codigo o revision automatizada de parches.
- Analisis de documentos extensos: la ventana de 1M tokens del modelo base y el bajo coste de KV para contexto largo (1,1 GiB para 256K en Q8) permiten procesar libros, expedientes o bases de codigo completas en una sola pasada.
- Despliegue en hardware de consumo: con 20,4 GB de pesos EXL3, cabe en 2x RTX 3090/4090 a 256K de contexto y en 4x para la configuracion de produccion probada con 8 slots concurrentes de 256K.
- Atencion al cliente multi-turno: la configuracion probada soporta 8 slots de 256K con 27-37,6 T/s por stream, suficiente para conversaciones largas con historial extenso.
- Procesamiento multimodal de imagenes y texto: el pipeline image-text-to-text permite tareas de descripcion, extraccion de informacion o VQA sobre documentos escaneados.

## Benchmarks y rendimiento

Rendimiento de decodificacion medido por el autor (128 tokens de salida, 4x RTX 3090, chunk 4096, KV Q8, 8 slots de 256K):

| Configuracion | 2K x1 | 12K x1 | 48K x1 | 2K x8 (agg / por stream) |
|---|---|---|---|---|
| Sin drafting | 117 T/s | 118 T/s | 116 T/s | 118 / 27 T/s |
| MTP, 4 tokens | 136,6 T/s | 128,5 T/s | 127,6 T/s | 128,3 / 37,6 T/s |
| DFlash2 (externo) | 249 T/s | 197 T/s | 161 T/s | 173 / 92 T/s |

Datos adicionales: 256K en peticion unica = 156 T/s de decodificacion y 28,5 s de TTFT; 48K TTFT ~4,1 s; KV Q4 es neutro en rendimiento (260 vs 249 T/s a 2K) y duplica la capacidad de slots; max_batch_size 16 colapsa a 7,3 T/s por stream; dynamic_draft roto (19 T/s).

Calidad en GPQA-Diamond (subconjunto estricto, presupuesto 32K, temp 0):

| Metrica | Valor |
|---|---|
| Puntuacion global | 130/158 = 82,3% (3 timeouts de API) |
| Sobre respondidas | 130/147 = 88,4% |
| Biologia | 11/18 = 61,1% |
| Quimica | 62/80 = 77,5% |
| Fisica | 57/60 = 95,0% |
| Latencia mediana | 43,1 s, ~22 tok/s agregados |
| Presupuesto 8K | 118/161 = 73,3% |

Tasas de aceptacion de drafting en trafico real: prosa libre 15,6-25,1% (el drafting pierde frente a sin drafting: 81,9-88,5 vs 128,0 T/s), codigo Python 31,7-39,1%, JSON tool call 46-48,1%. Los prompts sinteticos del barrido sobreestiman la aceptacion (62-73%).

## Requisitos de hardware

- VRAM para pesos: 20,4 GB de pesos EXL3 del transformer, repartibles en 2-4 GPU.
- Tabla n-grama: 10,56 GB en el host (streaming desde disco por defecto, o fijada en RAM con EXL3_NGRAM_STREAM=0 / --ngram_ram).
- KV cache: ~1,1 GiB para 256K en Q8; estado recurrente de ~500 MiB por secuencia.
- Una sola GPU de 24 GB no soporta el pool de 256K; 2x24 GB funciona; 4x24 GB es la forma de produccion probada.
- GPU recomendadas: RTX 3090 (probado), RTX 4090; no se han probado A100/H100 en la informacion disponible.
- Cabe en GPU de consumo: si, en 2x RTX 3090/4090 a 256K, y en 4x para 8 slots concurrentes.
- Despliegue: exclusivamente exllamav3 con soporte Qwen4 (commit 3843db68 o posterior; build de desarrollo ba401909) y TabbyAPI. No usable con transformers, vLLM ni llama.cpp.
- Carga: 10-16 s desde NVMe sin warmup.
- Throughput: 117-249 T/s en decodificacion segun drafting y contexto; 27-92 T/s por stream en concurrencia; TTFT de 4,1 s a 48K y 28,5 s a 256K.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo base Qwen4-35B-A3B (sin cuantizar, safetensors completos) seria la alternativa directa, con mayor precision pero sin las ventajas de tamano de este checkpoint. Otras alternativas de la misma categoria (MoE de ~35B totales con ~3B activos y contexto de 1M) no estan documentadas en la informacion disponible.

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-4.05bpw | 10,19B (checkpoint) / 35B (base) | ~3B | 1M | apache-2.0 | EXL3 safetensors |
| Qwen4-35B-A3B (base) | 35B | ~3B | 1M | apache-2.0 | safetensors |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dependencia estricta de exllamav3 con soporte Qwen4: un build publicado sin los archivos de arquitectura rechazara el checkpoint. No funciona con transformers, vLLM ni llama.cpp.
- La tabla n-grama de 10,56 GB es obligatoria y debe mantenerse junto a los pesos; sin ella el modelo no carga. Ademas, no forma parte de los shards safetensors, lo que complica la distribucion y el almacenamiento.
- El autor detecto que dynamic_draft esta roto en este modelo (19 T/s), y que max_batch_size 16 colapsa el rendimiento por stream.
- El drafting especulativo degrada el rendimiento en prosa libre (aceptacion del 15-25%), por lo que para chat conviene desactivarlo; el config del repo incluye MTP por ser autocontenido.
- Las cadenas de razonamiento son largas: con presupuesto de 8K la puntuacion en GPQA cae al 73,3% frente al 82,3% con 32K. Evaluar con menos de 32K subestima el modelo.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo es de tipo generativo y no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Licencia apache-2.0 en el modelo base, lo que permite uso comercial, pero la cuantizacion depende de un runtime (exllamav3) cuya licencia y estabilidad de la build de desarrollo deben verificarse por separado.
- La configuracion probada usa 4x RTX 3090 con reparto gpu_split [14,0, 14,0, 14,0, 14,0] como techos, no asignaciones fijas; requiere ajuste por hardware.

## Enlaces

- Hugging Face: https://huggingface.co/auryn-macmillan/Qwen4-35B-A3B-EXL3-4.05bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- exllamav3 (commit de soporte Qwen4): 3843db68 (referenciado en la model card)
