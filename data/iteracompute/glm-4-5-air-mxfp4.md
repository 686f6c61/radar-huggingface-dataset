# IteraCompute/GLM-4.5-Air-MXFP4

## Resumen

GLM-4.5-Air-MXFP4 es una cuantizacion en precision mixta OCP MXFP4 del modelo base zai-org/GLM-4.5-Air, un transformer de mezcla de expertos (MoE) con 106.000 millones de parametros totales y 12.000 millones activos, desarrollado originalmente por Z.ai (zai-org) y cuantizado por IteraCompute. El modelo resuelve el problema de servir un MoE de gran tamano en un unico acelerador de 80-96 GB: reduce el checkpoint de 205,77 GiB en BF16 a 69,27 GiB (-66,3 %), manteniendo en BF16 nativo todas las capas de atencion, los shared experts, los routers, la capa MTP 46 y los embeddings.

La cuantizacion emplea `compressed-tensors` con formato OCP MXFP4 (grupo de 32 pesos, escalas E8M0 seleccionadas por busqueda MSE entre tres candidatos), con un SQNR medio de 18,999 dB. El resultado cabe en una H100/A100 de 80 GB via Marlin, en una RTX PRO 6000 Blackwell de 96 GB o en AMD ROCm (MI350X/MI355X), lo que lo hace relevante para despliegues de razonamiento, agentes y generacion de codigo sin necesidad de multiples GPUs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Glm4MoeForCausalLM), 46 capas backbone + 1 capa MTP inline, 128 expertos |
| Parametros totales | 106.000 millones (106B) |
| Parametros activos | 12.000 millones (12B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (w4a16, group_size=32, escalas E8M0) en expertos enrutados y MLP de capa 0; BF16 nativo en atencion, shared experts, routers, MTP capa 46, embed_tokens y lm_head |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors (16 shards, 35.612 tensores) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 46 capas de backbone mas una capa MTP (multi-token prediction) inline en la capa 46, con 128 expertos enrutados y 45 shared experts. La cuantizacion de IteraCompute afecta a 17.283 matrices de expertos enrutados y MLP de la capa 0 (49,37 GiB), mientras que 19,89 GiB permanecen en BF16 nativo. Para cada bloque de 32 pesos se buscan tres exponentes E8M0 candidatos (E_base - 1, E_base, E_base + 1) minimizando el error cuadratico medio, lo que produce un SQNR medio de 18,999 dB (minimo 18,13 dB, RMSE aproximado del 11,22 %).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La cuantizacion se construyo desde el commit fijado `a24ceef6ce4f3536971efe9b778bdaa1bab18daa` con verificacion estructural (`validate_artifact.py`), sumas SHA256 y un fichero `quantization-run.json`. La capa MTP se preserva en BF16 para habilitar decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento (etiquetas think para modo de razonamiento).
- Generacion de codigo, con soporte para tareas agenticas y multi-step reasoning.
- Soporte de tool calling y function calling (segun los tags del modelo: agentic, coding).
- Capacidades multilingues: ingles, chino y otros idiomas.
- Decodificacion especulativa mediante la capa MTP 46 preservada en BF16.
- Compatibilidad con vLLM como libreria de inferencia principal.
- Ejecucion en NVIDIA (Marlin, Blackwell) y AMD ROCm.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno en ingles y chino con razonamiento explicito, y su tamano activo de 12B permite latencias bajas en una sola GPU.
- Generacion de codigo en produccion: soporta tool calling y razonamiento multi-paso, integrable en pipelines de CI/CD o asistentes de IDE mediante vLLM con API compatible OpenAI.
- Agentes autonomos: los tags agentic y reasoning indican entrenamiento para planificacion y uso de herramientas; la decodificacion especulativa con MTP acelera la generacion de secuencias largas.
- Investigacion en cuantizacion: el checkpoint sirve como referencia reproducible de MXFP4 con SQNR medido y sumas SHA256 para validar tecnicas de cuantizacion de MoE.
- Despliegue en una unica GPU de 80-96 GB: equipos con H100, A100 80 GB, RTX PRO 6000 o AMD MI350X/MI355X pueden servir el modelo sin tensor parallelism.
- Procesamiento de documentos y resumenes multilingues en ingles y chino, con razonamiento intermedio para tareas complejas.
- Evaluacion comparativa NVFP4 vs MXFP4: el modelo hermano NVFP4 permite medir el impacto de group_size=16 frente a group_size=32 en fidelidad y rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Solo se reportan metricas de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR medio (lineal) | 18,999 dB |
| SQNR minimo | 18,13 dB |
| RMSE aproximado | 11,22 % |
| Tamano del checkpoint | 69,27 GiB (74,37 GB) |
| Reduccion frente a BF16 | -66,3 % |
| Matrices cuantizadas | 17.283 |
| Tensores totales | 35.612 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 69,27 GiB de pesos mas KV cache; el modelo cabe en una GPU de 80 GB (H100/A100 con Marlin) o de 96 GB (RTX PRO 6000 Blackwell), con unos 3 GiB extra de margen de KV cache frente a la variante NVFP4.
- GPU recomendadas: H100 80 GB, A100 80 GB (Marlin), RTX PRO 6000 Blackwell 96 GB, AMD MI350X/MI355X (ROCm).
- No cabe en GPUs de consumo (RTX 4090 de 24 GB) sin cuantizacion adicional no disponible en este repositorio.
- Opciones de despliegue: vLLM (`vllm serve ./GLM-4.5-Air-MXFP4 --served-model-name glm-4.5-air-mxfp4 --tensor-parallel-size 1`), con soporte de Marlin en NVIDIA y ROCm en AMD.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zai-org/GLM-4.5-Air (BF16) | 106B totales / 12B activos | no disponible | BF16 safetensors (205,77 GiB) | MIT | Hugging Face |
| IteraCompute/GLM-4.5-Air-MXFP4 | 106B totales / 12B activos | no disponible | MXFP4 + BF16 (69,27 GiB) | MIT | Hugging Face |
| IteraCompute/GLM-4.5-Air-NVFP4 | 106B totales / 12B activos | no disponible | NVFP4 + BF16 (72,17 GiB) | MIT | Hugging Face |

La variante NVFP4 ofrece mayor fidelidad (SQNR 20,437 dB frente a 18,999 dB) pero solo en NVIDIA Blackwell; la MXFP4 prioriza compatibilidad cruzada (NVIDIA Marlin, Blackwell y AMD ROCm) y mayor margen de KV cache.

## Limitaciones y advertencias

- La cuantizacion introduce un error RMSE aproximado del 11,22 % en las matrices cuantizadas; el impacto en tareas de razonamiento y codigo no esta medido con benchmarks publicados.
- La longitud de contexto no esta especificada en la informacion disponible.
- Los idiomas declarados son ingles, chino y multilingue; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se reportan evaluaciones de seguridad o sesgos.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base es de zai-org y conviene revisar sus condiciones originales.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria del artefacto.
- El despliegue requiere vLLM con soporte de `compressed-tensors` y MXFP4; otras librerias (llama.cpp, Ollama) no estan confirmadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/GLM-4.5-Air-MXFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.5-Air
- Variante NVFP4: https://huggingface.co/IteraCompute/GLM-4.5-Air-NVFP4
- Coleccion de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
