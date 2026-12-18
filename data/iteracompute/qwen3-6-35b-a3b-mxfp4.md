# IteraCompute/Qwen3.6-35B-A3B-MXFP4

## Resumen

IteraCompute/Qwen3.6-35B-A3B-MXFP4 es una cuantizacion en formato OCP MXFP4 del modelo multimodal Qwen/Qwen3.6-35B-A3B, publicada por IteraCompute el 17 de diciembre de 2026. El modelo base es un MoE hibrido multimodal de 35B parametros totales con 3B activos, desarrollado por Qwen (Alibaba), con arquitectura de atencion hibrida que combina 30 capas Gated DeltaNet con 10 capas de atencion completa, y una torre de vision integrada (pipeline image-text-to-text).

La cuantizacion reduce el checkpoint BF16 original de 66,97 GiB a 22,90 GiB (-65,8 %), permitiendo desplegar el modelo completo en una unica GPU consumer de 32 GB (RTX 5090, Blackwell) o en GPUs AMD via ROCm. Solo se cuantizan las proyecciones FusedMoE (20.480 proyecciones) a MXFP4 con bloques de 32 pesos y escalas E8M0 seleccionadas mediante busqueda MSE entre tres candidatas; el resto de subsistemas (capas de atencion hibrida, routers, expertos compartidos, torre de vision, `mtp.*`, embeddings y `lm_head`) se conservan en BF16 nativo.

Es relevante porque demuestra que un modelo MoE de 35B con vision y razonamiento puede servirse en una sola GPU de gama alta consumer con vLLM, manteniendo una fidelidad de cuantizacion de 18,996 dB SQNR medio, y con licencia Apache-2.0 tanto del modelo base como de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido multimodal: 40 capas (30 Gated DeltaNet + 10 Full-Attention), 256 expertos enrutados 3D FusedMoE, torre de vision integrada |
| Parametros totales | 35B (35B-A3B, segun nombre del modelo base) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (W4A16, group_size=32, escalas E8M0 con busqueda MSE); resto del modelo en BF16 nativo |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato `compressed-tensors`, 6 shards, 1.125 tensores) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer MoE hibrido con 40 capas: 30 capas de Gated DeltaNet (atencion lineal recurrente) y 10 capas de atencion completa, lo que reduce el coste de atencion en contextos largos manteniendo capacidad de recuperacion exacta en las capas full-attention. El bloque MoE contiene 256 expertos enrutados en proyecciones FusedMoE 3D con 3B parametros activos, mas 164 tensores de expertos compartidos y routers. Incluye torre de vision (333 tensores `model.visual.*`) para entrada image-text-to-text y 19 tensores `mtp.*` para decodificacion especulativa multi-token prediction.

La cuantizacion de IteraCompute aplica MXFP4 unicamente a las 20.480 proyecciones FusedMoE (15,94 GiB cuantizados), con bloques de 32 pesos y escalas E8M0 seleccionadas por busqueda MSE entre `{E_base - 1, E_base, E_base + 1}`, obteniendo 18,996 dB SQNR medio (minimo 17,93 dB, RMSE ~11,23 %). Todos los modulos sensibles (capas DeltaNet y full-attention, routers, expertos compartidos, vision, MTP, embeddings y `lm_head`) se mantienen en BF16 nativo, lo que preserva el decaimiento exacto del estado recurrente y el razonamiento de contexto largo. No se dispone de datos sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento (etiquetas think) segun los tags del modelo base.
- Generacion de codigo y matematicas (tags `coding` y `reasoning`).
- Capacidades multimodales image-text-to-text mediante torre de vision integrada.
- Soporte multilingue: ingles, chino y otros idiomas (`multilingual`).
- Decodificacion especulativa via tensores `mtp.*` (multi-token prediction) conservados en BF16.
- Compatible con tool calling y function calling a traves del stack de vLLM (capacidad heredada del modelo base Qwen3.6; no detallada en la model card).
- Capacidad de agente y multi-step reasoning por arquitectura de razonamiento del modelo base.
- Atencion hibrida con estado recurrente DeltaNet para contextos largos con coste subcuadratico en 30 de las 40 capas.

## Casos de uso

- Despliegue en una sola GPU consumer: con 22,90 GiB de pesos, el modelo cabe en una RTX 5090 de 32 GB con margen para KV cache y overhead de vLLM, habilitando inferencia local de un MoE de 35B con vision sin cluster.
- Analisis de documentos e imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas y PDFs renderizados, combinando la torre de vision con razonamiento de 3B activos.
- Asistente de codigo en IDE o CI/CD: los tags `coding` y `reasoning` y la compatibilidad con tool calling via vLLM permiten integrarlo en pipelines de revision de codigo o generacion de tests.
- Atencion al cliente multilingue: soporte en ingles, chino y otros idiomas con conversaciones multi-turno, usando la atencion hibrida para mantener contexto largo sin degradar latencia.
- Razonamiento con modo think para tareas de matematicas y analisis: el modelo base expone modo de razonamiento que puede activarse por prompt, util en pipelines de verificacion.
- Servicio en GPUs AMD: el formato MXFP4 con escalas E8M0 y soporte ROCm permite desplegar el mismo checkpoint en aceleradores AMD, evitando lock-in de NVIDIA.
- Prototipado de agentes con decodificacion especulativa: los tensores MTP en BF16 permiten acelerar generacion en vLLM sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento reportada es la fidelidad de cuantizacion: 18,996 dB SQNR medio (minimo 17,93 dB) frente a 20,459 dB del hermano NVFP4 del mismo autor.

## Requisitos de hardware

- VRAM de pesos: 22,90 GiB (24,59 GB) en MXFP4; frente a 66,97 GiB del BF16 original.
- GPU recomendada: 1x RTX 5090 de 32 GB (Blackwell, con kernels Marlin) o GPU AMD con ROCm; el BF16 requiere 1x 80 GB A100/H100 o 2x 48 GB.
- Cabe en GPU consumer: si, en RTX 5090 de 32 GB; no en GPUs de 24 GB sin offload o cuantizacion adicional.
- Opciones de despliegue: vLLM (libreria declarada, `compressed-tensors`), kernels Marlin W4A16 para Ampere/Hopper, ROCm para AMD. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Qwen3.6-35B-A3B-MXFP4 | 35B totales, 3B activos | no disponible | MXFP4, 22,90 GiB, 18,996 dB SQNR | Apache-2.0 | HF, vLLM, ROCm |
| IteraCompute/Qwen3.6-35B-A3B-NVFP4 | 35B totales, 3B activos | no disponible | NVFP4, 23,84 GiB, 20,459 dB SQNR | Apache-2.0 | HF, orientado a Blackwell |
| Qwen/Qwen3.6-35B-A3B (BF16) | 35B totales, 3B activos | no disponible | BF16, 66,97 GiB | Apache-2.0 | HF, referencia |

El build MXFP4 prioriza versatilidad entre NVIDIA (Blackwell, Ampere/Hopper Marlin) y AMD ROCm, mientras que el NVFP4 ofrece mayor fidelidad (20,459 dB frente a 18,996 dB) pero solo en Blackwell. Ambos reducen el peso ~65 % respecto al BF16.

## Limitaciones y advertencias

- La cuantizacion MXFP4 introduce perdida de fidelidad (RMSE ~11,23 %, SQNR minimo 17,93 dB); tareas sensibles a precision numerica pueden degradarse frente al BF16.
- Solo se cuantizan las proyecciones FusedMoE; el resto en BF16 eleva el peso a 22,90 GiB, por lo que no cabe en GPUs de 24 GB sin offload.
- El modelo base es multilingue pero los idiomas explicitamente listados son en, zh y multilingual; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion no cuantificado en la model card; no hay benchmarks publicados que permitan comparar con el BF16.
- No se documenta longitud de contexto maxima, datos de entrenamiento ni si hubo RLHF/DPO.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria del artefacto.
- Aunque la licencia es Apache-2.0, conviene verificar los terminos del modelo base Qwen3.6-35B-A3B antes de uso comercial en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Qwen3.6-35B-A3B-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Hermano NVFP4: https://huggingface.co/IteraCompute/Qwen3.6-35B-A3B-NVFP4
- Coleccion FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
