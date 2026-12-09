# caiovicentino1/DeepSeek-V4.1-Flash-HLWQ-Engram-Q5

## Resumen
DeepSeek-V4.1-Flash-HLWQ-Engram-Q5 es una re-codificacion del modelo DeepSeek-V4.1-Flash (desarrollado por DeepSeek) publicada por el usuario caiovicentino1 en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de una copia drop-in del release oficial en la que las dos tablas hash Engram (`layers.1.engram.embed` y `layers.14.engram.embed`, 384 millones de filas de 256 dimensiones cada una, unos 196 mil millones de parametros) se recodifican con HLWQ (Hadamard-Lloyd Weight Quantization) a 5 bits por peso. El resto de shards (46 de 48) son byte-identicos al release oficial.

El problema que resuelve es de despliegue: las tablas FP8 originales consumen unos 203 GB de RAM de host (o NVMe) cuando se sirven con adaptadores de row-store en GPUs de consumo o estacion de trabajo. La cuantizacion HLWQ Q5 reduce ese requisito a unos 126 GB y el tamano de descarga de 510 GB a 433 GB, con un error de reconstruccion por fila de 5,4 % RMSE relativo y coseno de 0,9986. Segun el autor, la calidad de siguiente token coincide con FP8 en prosa y en recuperacion de contexto largo hasta el cuarto decimal, y cuesta aproximadamente 0,01 nats/token en codigo.

El modelo base tiene 566.591.466.194 parametros totales (segun los safetensors del repo) y esta pensado para servirse con SGLang en configuraciones de 4x RTX PRO 6000 o cualquier nodo SM120 con 4x 96 GB de VRAM y al menos 128 GB de RAM de host. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion sparse-MLA (`dsv4`), MoE con expertos MXFP4, capas Engram con tablas hash; cuantizacion HLWQ a 5 bits en tablas Engram |
| Parametros totales | 566.591.466.194 (safetensors); tablas Engram ~196 B parametros |
| Parametros activos | no disponible |
| Longitud de contexto | 409.600 tokens (configuracion validada en `serve.sh`) |
| Tipos de cuantizacion | HLWQ Q5 (5 bits por peso en tablas Engram); repo hermano HLWQ Q4; FP8 en el release oficial; MXFP4 en los expertos MoE |
| Idiomas soportados | en, pt |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 433,5 GB) |

## Arquitectura y entrenamiento
El modelo base DeepSeek-V4.1-Flash es un transformer con atencion sparse-MLA (denominada `dsv4` en la configuracion de servicio), capa MoE con expertos en formato MXFP4 y bloques DSpark de tamano 5. Incorpora dos capas Engram en las posiciones 1 y 14, consistentes en tablas hash de 384 millones de filas por 256 dimensiones (unos 196 mil millones de parametros en total) que actuan como memoria de recuperacion por lookup. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

La innovacion tecnica de este repo concreto es la codificacion HLWQ (Hadamard-Lloyd Weight Quantization): una transformada de Hadamard seguida de cuantizacion estilo Lloyd-Max para comprimir las tablas Engram a 5 bits por peso. Cada fila de 256 dimensiones pasa de 264 bytes (256 FP8 + 8 e8m0) a 164 bytes (160 bytes de codigos de 5 bits + 2 normas fp16). El autor reporta un coste de lookup de aproximadamente 50 microsegundos para 1024 filas en modo RAM, mas tres operaciones pequenas de PyTorch para la desquantizacion. El repo incluye un adaptador (`/model/adapter`) que implementa el row-store Engram y la desquantizacion HLWQ, y un script `serve.sh` que configura SGLang con TP4/EP4, atencion `dsv4`, MoE MXFP4, DSpark block 5, 16 peticiones concurrentes y contexto de 409.600 tokens.

## Capacidades
- Generacion de texto en ingles y portugues (idiomas declarados en la model card).
- Razonamiento con modo thinking: se activa pasando `chat_template_kwargs: {"thinking": true}` a la API compatible con OpenAI; esta desactivado por defecto en este build.
- Recuperacion de contexto largo: el autor reporta que todas las agujas se recuperan en pruebas de long-context retrieval con el mismo servidor y prompts que FP8.
- Generacion de codigo: el autor menciona un coste de aproximadamente 0,01 nats/token en codigo respecto a FP8, lo que implica una degradacion pequena pero medible.
- Servicio via API compatible con OpenAI en el puerto 8000 bajo el nombre `deepseek-v4.1-flash`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso
- Servicio de inferencia en estacion de trabajo con 4x RTX PRO 6000: el repo esta validado explicitamente en 4x 96 GB SM120 con al menos 128 GB de RAM de host, usando SGLang con TP4/EP4 y contexto de 409.600 tokens. Es el escenario de despliegue de referencia del autor.
- Recuperacion de contexto largo en documentacion tecnica: con 409.600 tokens de ventana y tablas Engram que actuan como memoria de lookup, el modelo es adecuado para tareas de needle-in-a-haystack sobre corpus extensos, donde el autor reporta recuperacion completa de agujas.
- Generacion de codigo en pipelines internos: el coste medido de 0,01 nats/token en codigo respecto a FP8 lo hace viable para autocompletado y generacion de codigo en entornos con restricciones de memoria, aceptando una degradacion marginal.
- Despliegue en nodos con RAM limitada: cuando el host no alcanza los 128 GB, `serve.sh` permite `OFFLOAD_MODE=nvme` para servir las tablas desde disco, lo que habilita el modelo en maquinas con menos RAM a costa de latencia de lookup.
- Razonamiento con modo thinking en tareas de analisis: activando `chat_template_kwargs: {"thinking": true}` se obtiene el modo de razonamiento del modelo base, util para tareas que requieren cadenas de pensamiento explicitas.
- Prototipado e investigacion en portugues e ingles: los dos idiomas declarados cubren casos de evaluacion y experimentacion en esos idiomas sin necesidad de descargar los 510 GB del release FP8 oficial.
- Sustitucion drop-in del release oficial: al ser byte-identico en 46 de 48 shards, permite cambiar el release FP8 por este repo sin reentrenar ni revalidar el resto del pipeline, reduciendo el footprint de almacenamiento y RAM.

## Benchmarks y rendimiento
El autor no publica benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de rendimiento que si se aportan son de reconstruccion de las tablas Engram y de velocidad de prefill:

| Metrica | FP8 (oficial) | HLWQ Q5 (este repo) |
|---|---|---|
| Bytes por fila (256 dims) | 264 (256 FP8 + 8 e8m0) | 164 (160 bytes de codigos de 5 bits + 2 x fp16 normas) |
| Ambas capas en disco / RAM | ~203 GB | ~126 GB |
| RMSE relativo vs filas FP8 | — | 0,0539 |
| Coseno medio vs filas FP8 | — | 0,99856 |
| Coste de lookup (1024 filas, modo RAM) | ~50 microsegundos | ~50 microsegundos + 3 operaciones pequenas de torch |
| Calidad de siguiente token en prosa | referencia | coincide hasta el cuarto decimal |
| Calidad de siguiente token en codigo | referencia | ~0,01 nats/token de coste |
| Recuperacion en contexto largo | todas las agujas | todas las agujas |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware
- VRAM: el despliegue de referencia usa 4x RTX PRO 6000 de 96 GB (384 GB totales) con TP4/EP4. No se especifica la VRAM minima exacta para otras configuraciones.
- RAM de host: al menos 128 GB para servir las tablas Engram desde RAM; con menos, usar `OFFLOAD_MODE=nvme` para servirlas desde disco.
- GPU recomendadas: 4x RTX PRO 6000 o cualquier nodo SM120 con 4x 96 GB. No se documentan otras GPU en la informacion proporcionada.
- Cabe en GPU de consumo: no, segun la configuracion documentada; requiere 4x 96 GB.
- Almacenamiento: 433,5 GB para el repo completo.
- Opciones de despliegue: SGLang con la imagen fijada por digest `lmsysorg/sglang@sha256:ee51777250c457d339518c2687e92dc81c83142d7ab7a23d68efb20204a9a61f`, con el parche `patches/patch_hibrido.py` obligatorio y `patches/patch_mask.py` aplicado aunque sea inerte en ese digest. El parche es imprescindible: sin el, cualquier prompt de mas de 64 tokens produce salida silenciosamente corrupta por el bug de flashinfer 0.6.18 (issue flashinfer-ai/flashinfer#5095).
- Latencia y throughput: el autor reporta que la ruta Triton de prefill afecta solo al prefill; no se aportan cifras de tok/s completas en la informacion disponible. El coste de lookup es de ~50 microsegundos para 1024 filas en modo RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tablas Engram | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash (oficial, FP8) | 566,6 B | 409.600 | ~203 GB en RAM | MIT | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-HLWQ-Engram-Q5 (este repo) | 566,6 B | 409.600 | ~126 GB en RAM | MIT | Hugging Face (caiovicentino1) |
| DeepSeek-V4.1-Flash-HLWQ-Engram-Q4 (repo hermano) | 566,6 B | 409.600 | menor que Q5, algo mas de error | MIT | Hugging Face (caiovicentino1) |

No se dispone de datos de benchmarks estandar para comparar el rendimiento de estos tres repos entre si ni con alternativas de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias
- El parche `patch_hibrido.py` es obligatorio en el digest fijado: sin el, la salida se corrompe silenciosamente para prompts de mas de 64 tokens, sin error visible.
- El parche `patch_mask.py` es inerte en el digest actual (falla con `AssertionError`) pero debe mantenerse aplicado como defensa ante builds que restauren la ruta FlashInfer de prefill.
- La ruta FlashInfer de prefill no es recuperable manualmente en este build: el modelo carga pero falla en la primera peticion con `Unsupported sparse-MLA prefill configuration`.
- La cuantizacion HLWQ Q5 introduce un error de reconstruccion de 5,4 % RMSE relativo y un coste de ~0,01 nats/token en codigo respecto a FP8; en prosa y contexto largo el autor reporta equivalencia hasta el cuarto decimal, pero no hay evaluacion independiente.
- Solo se declaran los idiomas en y pt; el rendimiento en castellano u otros idiomas no esta documentado.
- El modo thinking esta desactivado por defecto en este build y debe activarse explicitamente.
- La imagen de SGLang es una etiqueta movil (`dev-dsv41`) que se reconstruyo dos veces en 24 horas en septiembre de 2026; es imprescindible fijarla por digest para reproducibilidad.
- El digest citado no es del autor del repo, sino verificado por un tercero en una discusion; el digest original de desarrollo no se conserva completo.
- El repo tiene 23 descargas y 0 likes en el momento de la consulta, lo que indica validacion comunitaria muy limitada.
- No se han publicado evaluaciones independientes de calidad, sesgos o alucinacion para esta cuantizacion; las afirmaciones de equivalencia con FP8 provienen del propio autor.
- La licencia MIT permite uso comercial, pero el modelo base y sus dependencias (SGLang, flashinfer) tienen sus propias condiciones que deben revisarse.

## Enlaces
- Repo Hugging Face: https://huggingface.co/caiovicentino1/DeepSeek-V4.1-Flash-HLWQ-Engram-Q5
- Repo hermano HLWQ Q4: https://huggingface.co/caiovicentino1/DeepSeek-V4.1-Flash-HLWQ-Engram-Q4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Discusion con el digest verificado: https://huggingface.co/caiovicentino1/DeepSeek-V4.1-Flash-HLWQ-Engram-Q4/discussions/1
- Issue de flashinfer sobre el bug de prefill: https://github.com/flashinfer-ai/flashinfer/issues/5095
- Paper HLWQ (referencia arxiv del repo): arxiv:2603.29078
- Paper adicional (referencia arxiv del repo): arxiv:2502.02617
