# IteraCompute/ThinkingCap-Qwen4-35B-A3B-MXFP4

## Resumen

ThinkingCap-Qwen4-35B-A3B-MXFP4 es una cuantizacion de precision mixta publicada por IteraCompute sobre el modelo base bottlecapai/ThinkingCap-Qwen4-35B-A3B, un modelo de tipo MoE multimodal (image-text-to-text) de la familia Qwen4 con 35B parametros totales y aproximadamente 3B activos. El modelo original incorpora un mecanismo de "thinking" orientado a la eficiencia de tokens, que segun la model card reduce los tokens de salida en un 29% de media (hasta un 47,4% en GPQA-Diamond) manteniendo el 76,7% de precision media frente al 77,9% del Qwen4-35B-A3B base.

Esta variante comprime los expertos enrutados FusedMoE a OCP MXFP4 (group_size=32, busqueda E8M0 MSE de 3 candidatos) y la tabla PLE de 128 fragmentos y 20B parametros a FP8-E4M3, reduciendo los pesos residentes en GPU a 23,63 GiB (42,70 GiB en disco frente a 105,84 GiB en BF16). Es relevante porque permite ejecutar un MoE multimodal de 35B con thinking eficiente en una unica GPU consumer de 32 GB (RTX 5090) y en aceleradores AMD ROCm, manteniendo en BF16 nativo las capas de atencion, los routers, los expertos compartidos y los tensores de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (Qwen4 MoE) con 30 capas Gated DeltaNet + 10 capas Sparse-Attention, Hyper-Connection mixers, 40 expertos compartidos y tabla PLE de 128 fragmentos |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | A3B (aproximadamente 3B, segun nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (W4A4/W4A16, group_size=32, E8M0 MSE) para expertos FusedMoE; FP8-E4M3 para tabla PLE; BF16 nativo para el resto |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, libreria vllm) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de la familia Qwen4 con una arquitectura hibrida: 30 capas Gated DeltaNet combinadas con 10 capas de atencion dispersa (Sparse-Attention), mas mezcladores Hyper-Connection. Incluye 40 expertos compartidos con routers, una tabla PLE (Per-Layer Embeddings) de 128 fragmentos y 20B parametros, y un modulo de vision bajo el prefijo model.visual. Tambien dispone de tensores mtp (multi-token prediction) para decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La cuantizacion de IteraCompute es la innovacion tecnica principal: cada bloque de 32 pesos de los 20.480 cortes de expertos enrutados busca entre tres exponentes E8M0 candidatos (E_base - 1, E_base, E_base + 1) para minimizar el error de reconstruccion cuantizado, alcanzando un SQNR medio de 18,905 dB (minimo 17,76 dB, RMSE equivalente de aproximadamente 11,34%). Las capas de atencion, los routers, los expertos compartidos, los tensores de vision, embed_tokens, lm_head y mtp permanecen en BF16 nativo. El modelo se verifico contra el commit fijado 1f67197aef0a39b03312a079d5cb2d745dd76b53 con validacion estructural previa y sumas SHA256.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" eficiente en tokens (etiquetas think).
- Procesamiento multimodal image-text-to-text: entrada de imagenes y texto.
- Reduccion de tokens de razonamiento: segun la model card, un 29% menos de tokens de salida de media (rango del 19% al 47%), con un 47,4% menos en GPQA-Diamond.
- Capacidades multilingues en ingles, chino y otros idiomas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Decodificacion especulativa mediante tensores mtp (multi-token prediction).
- Compatibilidad de despliegue con vLLM, Marlin W4A16, NVIDIA Blackwell (RTX 5090, B200) y AMD ROCm (MI350X/MI355X).

## Casos de uso

- Razonamiento multimodal en una unica GPU consumer: con 23,63 GiB de pesos residentes en GPU, el modelo cabe en una RTX 5090 de 32 GB y puede procesar consultas que combinen imagen y texto, como analisis de capturas o documentos escaneados.
- Asistente de razonamiento con presupuesto de tokens ajustado: el mecanismo de thinking eficiente reduce los tokens de salida un 29% de media, lo que abarata el coste por consulta en entornos de alto volumen.
- Despliegue en hardware AMD ROCm: el formato MXFP4 y el soporte ROCm permiten ejecutar el modelo en MI350X/MI355X sin depender exclusivamente de NVIDIA.
- Servicio de inferencia con vLLM y offload de PLE: la tabla PLE de 19,07 GiB en FP8 puede residir en RAM host o SSD NVMe mediante la configuracion de engram disk_offload, liberando VRAM para el resto de pesos.
- Evaluacion de razonamiento cientifico: el modelo base muestra un 76,7% de precision media en benchmarks con un 47,4% menos de tokens en GPQA-Diamond, lo que lo hace adecuado para tareas de razonamiento cientifico con restricciones de longitud.
- Migracion desde BF16 en infraestructura existente: el checkpoint ocupa 42,70 GiB en disco frente a 105,84 GiB en BF16 (reduccion del 59,6%), lo que simplifica el almacenamiento y la distribucion de artefactos.
- Comparativa de estrategias de cuantizacion: junto con la variante NVFP4 (SQNR 20,476 dB), permite evaluar el compromiso entre fidelidad y compatibilidad de hardware en pipelines de investigacion.

## Benchmarks y rendimiento

| Metrica | ThinkingCap-Qwen4-35B-A3B (base BF16) | ThinkingCap-Qwen4-35B-A3B-MXFP4 |
|---|---|---|
| Precision media | 77,9% | 76,7% |
| Reduccion de tokens de salida | referencia | -29% de media (rango -19% a -47%) |
| GPQA-Diamond (reduccion de tokens) | referencia | -47,4% |
| SQNR medio de pesos lineales | referencia | 18,905 dB (minimo 17,76 dB) |
| RMSE equivalente | referencia | ~11,34% |

No se han publicado resultados de benchmarks detallados (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 23,63 GiB de pesos residentes en GPU con offload de la tabla PLE; 19,07 GiB adicionales de PLE en RAM host o SSD NVMe.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090, B200) en W4A4/W4A16 nativo; AMD ROCm (MI350X/MI355X); Hopper (H100) y Ampere (A100, RTX 3090, RTX 4090) mediante vLLM Marlin W4A16.
- Cabe en GPU consumer: si, en una RTX 5090 de 32 GB (tier de 1x32 GB segun la model card).
- Opciones de despliegue: vLLM (libreria principal), Marlin W4A16, ROCm; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bottlecapai/ThinkingCap-Qwen4-35B-A3B (BF16) | 35B (A3B) | no disponible | 77,9% precision media; referencia de tokens | Apache-2.0 | Hugging Face |
| IteraCompute/ThinkingCap-Qwen4-35B-A3B-MXFP4 | 35B (A3B) | no disponible | 76,7% precision media; -29% tokens; SQNR 18,905 dB | Apache-2.0 | Hugging Face |
| IteraCompute/ThinkingCap-Qwen4-35B-A3B-NVFP4 | 35B (A3B) | no disponible | SQNR 20,476 dB; 24,57 GiB en GPU | Apache-2.0 | Hugging Face |

La variante NVFP4 ofrece mayor fidelidad (SQNR 20,476 dB frente a 18,905 dB) pero esta orientada a RTX 5090, mientras que MXFP4 prioriza compatibilidad cruzada con Blackwell, Hopper, Ampere y ROCm.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: SQNR medio de 18,905 dB y RMSE equivalente de aproximadamente 11,34%, con un minimo de 17,76 dB.
- La precision media baja de 77,9% a 76,7% respecto al modelo base BF16.
- El recuento de parametros (35B totales, 3B activos) procede del nombre del modelo y no esta verificado.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto.
- La longitud de contexto no esta disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- El soporte de tool calling y agentes no esta documentado en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base bottlecapai/ThinkingCap-Qwen4-35B-A3B.
- El despliegue requiere vLLM y configuracion especifica de offload de PLE para aprovechar el tier de 32 GB; sin offload, la VRAM necesaria aumenta.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/ThinkingCap-Qwen4-35B-A3B-MXFP4
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Variante NVFP4: https://huggingface.co/IteraCompute/ThinkingCap-Qwen4-35B-A3B-NVFP4
- Coleccion de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
