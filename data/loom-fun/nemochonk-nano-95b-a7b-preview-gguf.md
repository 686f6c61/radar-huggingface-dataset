# loom-fun/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF es la conversion a formato GGUF del checkpoint mistralai/NemoChonk-Nano-95B-A7B-Preview, realizada por el usuario loom-fun como artefacto principal para llama.cpp y AMD Loom. Se trata de un modelo Mixture-of-Experts (MoE) de 95.192.439.439 parametros totales con 6,7B activos por token, 1M de contexto, vision Pixtral y un cabezal de decodificacion especulativa MTP de 3 tokens. El modelo base pertenece a la familia Mistral 5 Nano Preview y se distribuye bajo la licencia mistral-5-ecosystem-open-weight-license.

La relevancia de esta conversion radica en que traduce el checkpoint oficial de Mistral (publicado en safetensors, con pesos de expertos en rejilla FP8) a un formato GGUF cuantizado con MXFP4 para los expertos enrutados y Q8_0/F32 para el resto, manteniendo los tensores de expertos bit-exactos respecto al maestro. El repositorio ocupa 60,3 GB y se descompone en tres ficheros: el modelo de texto (53,38 GB), el cabezal MTP (3,53 GB) y el proyector multimodal mmproj en BF16 (3,38 GB). Esto lo hace desplegable en equipos con memoria unificada de 128 GB, como un Strix Halo, ejecutando llama.cpp en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa (DSA), vision encoder Pixtral y cabezal MTP |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 6,7B (aproximado, segun model card) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4_MOE (expertos enrutados), Q8_0 (tensores 2-D no expertos), F32 (normas, routers, conv, matrices de mezcla de residuo ancho), BF16 (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (texto + MTP + mmproj) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral con 95,2B de parametros totales y aproximadamente 6,7B activos por token, con una ventana de contexto de 1M tokens. La model card de la conversion menciona capas DSA (atención dispersa), FFNs densos, expertos compartidos y un cabezal MTP (multi-token prediction) de una capa MoE que actua como borrador para decodificacion especulativa de 3 tokens. El encoder de vision es un Pixtral de 30 capas con proyector de patch-merge, exportado en BF16.

El checkpoint original de Mistral (revision 9cd610c3) contiene 4 shards safetensors con 60.861 tensores. Ciertos pesos del tronco de texto y del MTP se distribuyen con escalas FP32 por bloque 1x32 (UE8M0) que el loader de referencia de Mistral en vLLM cuantiza a torch.float8_e4m3fn en tiempo de carga, manteniendo capas GDP, latentes, embedding, output y vision en BF16. La conversion de loom-fun construye un maestro BF16+MXFP4 replicando ese redondeo FP8 con torch.float8_e4m3fn de forma bit-exacta al loader de vLLM, y despues cuantiza a MXFP4_MOE con llama-quantize (PR #35028 de llama.cpp, sin imatrix). Los 56 tensores MXFP4 de expertos enrutados del texto y los 2 del MTP se copian literalmente sin recuantizar, verificados por SHA-256. Las 72 matrices de retencion de residuo ancho (blk.*.hc_{attn,ffn}_mix.weight) se mantienen en F32 mediante --tensor-type "hc_.*_mix=f32".

## Capacidades

- Generacion de texto conversacional y razonamiento con ventana de 1M tokens.
- Capacidades multimodales image-text-to-text mediante el encoder Pixtral de 30 capas y el proyector mmproj.
- Decodificacion especulativa nativa con cabezal MTP de 3 tokens (en la validacion, +52% de velocidad en CPU con coincidencia exacta de tokens greedy).
- Razonamiento matematico y generacion de codigo (verificado en smoke tests con aritmetica 17*23 y una funcion is_prime en Python).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en hardware de memoria unificada: el modelo cabe en 56,15 GiB (texto + MTP + mmproj) y puede ejecutarse con llama.cpp en un equipo como Strix Halo de 128 GB, ofreciendo un MoE de 95B con solo 6,7B activos y decodificacion especulativa MTP para reducir la latencia en CPU.
- Procesamiento de documentos largos: la ventana de 1M tokens permite analizar contratos, informes tecnicos o bases de codigo completas en una sola pasada sin fragmentar el contexto.
- Analisis de imagenes con texto: el encoder Pixtral de 30 capas y el proyector mmproj permiten tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados y preguntas visuales.
- Asistente de programacion local: los smoke tests muestran generacion coherente de codigo Python y razonamiento aritmetico; el modelo puede integrarse en editores o pipelines de revision de codigo ejecutados en local sin enviar datos a la nube.
- Servicio de chat conversacional con contexto largo: el pipeline image-text-to-text y la ventana de 1M tokens permiten mantener conversaciones multi-turno con historial extenso y adjuntos de imagen.
- Prototipado e investigacion de decodificacion especulativa: el cabezal MTP incluido como fichero separado permite experimentar con draft-mtp en llama.cpp y medir ganancias de throughput sin reentrenar.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye scripts y logs de validacion (perplejidad, KLD, coincidencia top-1) que sirven como referencia para estudiar el impacto de MXFP4 frente al maestro BF16+FP8.

## Benchmarks y rendimiento

La model card proporciona resultados de perplejidad y divergencia KL sobre un conjunto fijo de 6.144 tokens (12 chunks de 512 tokens: wikitext-2-raw-v1, codigo Python/C++ y una muestra de chat de NemoChonk), ejecutados en CPU con llama.cpp PR #35028 (build-cpu, 16 hilos).

| Comparacion | PPL media | ΔNLL emparejado | KLD media | KLD 99,9% | RMS Δp | Top-1 igual |
|---|---:|---:|---:|---:|---:|---:|
| Maestro FP8-grid vs maestro BF16 sin redondear | 2,8617 ± 0,1067 vs 2,8634 ± 0,1069 | +0,00026 ± 0,00175 (0,15 σ) | 0,00295 ± 0,00015 | 0,09853 | 1,854% | 98,431 ± 0,225% |
| MXFP4_MOE vs maestro FP8-grid | 2,8642 ± 0,1068 vs 2,8617 ± 0,1067 | +0,00168 ± 0,00140 (cor 99,93%) | 0,00155 ± 0,00008 | 0,05596 | 1,234% | 98,268 ± 0,236% |

Otros datos de rendimiento medidos en la model card:

| Prueba | Resultado |
|---|---|
| Smoke greedy de texto (Q&A factual, 17*23, is_prime) | 3/3 coherentes y exactos ("Paris", "391", "def is_prime(n):") |
| Throughput CPU prompt | 66,9–73,5 t/s |
| Throughput CPU decode | 17,2–17,3 t/s |
| MTP especulativo (draft-mtp, n-max 3) | 100% coincidencia exacta greedy en 64 tokens; 17,2 t/s -> 26,2 t/s (+52%) |
| Vision mmproj (llama-mtmd-cli, test-1.jpeg) | Carga limpia, encode de imagen 2801 ms, generacion multimodal coherente |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 53,38 GB (49,72 GiB) solo texto; 60,29 GB (56,15 GiB) incluyendo MTP y mmproj.
- GPU recomendadas: no disponible en la informacion proporcionada; la validacion se realizo integramente en CPU con llama.cpp.
- Cabe en consumer GPU: no disponible en la informacion proporcionada. Con 49,72 GiB de pesos solo texto, no cabe en GPUs consumer actuales de 24-32 GB.
- Opciones de despliegue: llama.cpp (PR #35028, build-cpu verificado), llama-mtmd-cli para multimodal, llama-quantize para recuantizacion. El modelo base es compatible con vLLM segun la referencia de Mistral, pero la conversion GGUF esta orientada a llama.cpp y AMD Loom.
- Latencia y throughput estimados: en CPU (16 hilos) 66,9–73,5 t/s en prompt y 17,2–17,3 t/s en decode; con MTP especulativo, 26,2 t/s en decode. En GPU no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-GGUF (este) | 95,2B totales / 6,7B activos | 1M | mistral-5-ecosystem-open-weight-license | GGUF (MXFP4_MOE + Q8_0 + F32 + BF16 mmproj) | PPL 2,8642 en set de 6.144 tokens; +52% decode con MTP en CPU |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / 6,7B activos | 1M | mistral-5-ecosystem-open-weight-license | safetensors (FP8-grid + BF16) | PPL 2,8617 en el mismo set |
| Otras alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros modelos de la misma categoria no esta disponible en la informacion proporcionada. La unica comparacion documentada es contra el checkpoint original de Mistral, del que esta conversion difiere en 0,00168 de ΔNLL y 0,00155 de KLD media.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; el modelo es un preview de la familia Mistral 5 Nano y debe tratarse con cautela en produccion.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no esta disponible; la ventana de 1M tokens es amplia pero el rendimiento en contextos muy largos no ha sido validado en la informacion proporcionada.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license es "other" y debe revisarse el fichero LICENSE.md antes de cualquier uso comercial; no se detallan aqui sus terminos.
- Caveats para produccion: la conversion no usa imatrix; los 56 tensores de expertos enrutados se copian bit-exactos del maestro FP8-grid, pero el resto de tensores 2-D se cuantizan a Q8_0 y las normas/routers a F32. La validacion se ha hecho en CPU, no en GPU. El modelo es una etiqueta "Preview" y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- El cabezal MTP es un fichero separado (3,53 GB) y su uso requiere pasar --spec-type draft-mtp y -md en llama.cpp; sin el, la decodificacion especulativa no se activa.
- El mmproj debe mantenerse en BF16 porque mtmd_graph_pixtral prefiere acumulacion BF16 para evitar desbordamiento F16 en las proyecciones down de las FFN tardias; recuantizarlo a F16 puede degradar la calidad multimodal.

## Enlaces

- Repositorio GGUF: https://huggingface.co/loom-fun/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- PR de llama.cpp con el conversor y cuantizador: https://github.com/ggml-org/llama.cpp/pull/35028
- PR de llama.cpp con la idea de redondeo FP8: https://github.com/ggml-org/llama.cpp/pull/35025
