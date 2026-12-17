# IteraCompute/GLM-4.7-Flash-MXFP4

## Resumen

GLM-4.7-Flash-MXFP4 es una cuantización en formato OCP MXFP4 del modelo base GLM-4.7-Flash (zai-org), publicada por IteraCompute. El modelo original es un MoE con arquitectura MLA (Multi-Head Latent Attention) y 64 expertos enrutados, diseñado específicamente para razonamiento y generación de código. La versión cuantizada reduce el tamaño de los pesos de 58,16 GiB en BF16 a 20,07 GiB (una reducción del 65,5%), lo que permite desplegarlo en una única GPU de 24 GB.

La cuantización emplea el formato OCP MXFP4 con bloques de 32 pesos y escalas E8M0, aplicando una búsqueda MSE de tres candidatos por bloque que alcanza un SQNR medio de 18,992 dB. Los módulos sensibles —todas las capas MLA, los routers MoE, los expertos compartidos, los embeddings y la cabeza de decodificación especulativa MTP— se mantienen íntegramente en BF16 nativo para preservar la fidelidad del enrutamiento de expertos y la dinámica del KV cache comprimido. El modelo está publicado bajo licencia MIT y es compatible con vLLM, Marlin (Ampere/Hopper) y ROCm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glm4MoeLiteForCausalLM: transformer MoE con MLA (Multi-Head Latent Attention), 47 capas (capa 0 densa + 46 capas MoE con 64 expertos enrutados), capa 47 MTP inline |
| Parametros totales | 30B (denominación 30B-A3B del modelo base) |
| Parametros activos | 3B (denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (W4A16, group_size=32, escalas E8M0 con búsqueda MSE de 3 candidatos), BF16 nativo en módulos sensibles |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | MIT |
| Formato de pesos | safetensors (5 shards, 18.538 tensores, 20,07 GiB totales: 13,78 GiB cuantizados + 6,29 GiB BF16 preservados) |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash emplea una arquitectura MoE con Multi-Head Latent Attention (MLA), que comprime el KV cache mediante proyecciones latentes de baja dimensión. Consta de 47 capas transformer: la capa 0 es densa y las 46 restantes son capas MoE con 64 expertos enrutados cada una, más expertos compartidos. Incluye una capa 47 de Multi-Token Prediction (MTP) inline que actúa como cabeza de decodificación especulativa, con `num_nextn_predict_layers=1`.

La cuantización de IteraCompute se aplica sobre 8.835 proyecciones lineales 2D mediante cuantización en streaming desde el commit fijado `7dd20894a642a0aa287e9827cb1a1f7f91386b67`. Cada micro-bloque de 32 pesos busca entre tres candidatos de escala E8M0 (`E_base - 1`, `E_base`, `E_base + 1`) minimizando el error cuadrático medio, con un RMSE aproximado del 11,23%. Se preservan en BF16 nativo todas las proyecciones de atención MLA (`q_a`, `q_b`, `kv_a_proj_with_mqa`, `kv_b`, `o_proj`), los 141 tensores de expertos compartidos, los 46 routers MoE (`mlp.gate`), los embeddings, la cabeza de salida y la totalidad de la capa MTP. No se dispone de información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso (etiquetas think para modo de razonamiento).
- Generación y asistencia de código, con orientación específica a tareas de programación.
- Razonamiento matemático y resolución de problemas estructurados.
- Soporte multilingüe, con especial énfasis en inglés y chino.
- Decodificación especulativa nativa mediante la cabeza MTP de la capa 47, que acelera la inferencia.
- Atención con KV cache comprimido gracias a MLA, lo que reduce el consumo de memoria en contextos largos.
- No se dispone de información sobre soporte de tool calling, function calling, capacidades de agente o visión.

## Casos de uso

- Asistente de programación en IDE: el modelo puede integrarse en extensiones de editor para autocompletado y generación de código gracias a su especialización en coding y su licencia MIT, que permite uso comercial sin restricciones.
- Razonamiento matemático asistido: adecuado para tutores o herramientas de resolución paso a paso que requieren cadenas de razonamiento explícitas mediante las etiquetas think.
- Despliegue en una sola GPU de 24 GB: al ocupar 20,07 GiB en MXFP4, permite servir el modelo en estaciones de trabajo con RTX 4090, RTX 5090 o GPUs AMD con ROCm, sin necesidad de clústeres multi-GPU.
- Atención al cliente multilingüe: soporta conversaciones en inglés y chino con contexto gestionado mediante MLA, reduciendo el coste de memoria del KV cache en sesiones largas.
- Generación de código en pipelines de CI/CD: la licencia MIT y el formato compatible con vLLM facilitan su integración en servicios internos de revisión o generación de código.
- Investigación en cuantización: el artefacto incluye `SHA256SUMS`, `quantization-run.json` y scripts de validación estructural, lo que lo convierte en una referencia reproducible para estudiar el impacto de MXFP4 en modelos MoE.
- Inferencia acelerada con decodificación especulativa: la cabeza MTP preservada en BF16 permite reducir la latencia en entornos de producción con vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento cuantitativo es la fidelidad de la cuantización: SQNR medio de 18,992 dB (mínimo 18,83 dB) en las proyecciones lineales, con un RMSE aproximado del 11,23%.

## Requisitos de hardware

- VRAM estimada para inferencia: 20,07 GiB de pesos en MXFP4; el total en GPU dependerá del KV cache y del overhead de vLLM, pero está diseñado para caber en 1× 24 GB.
- GPU recomendadas: Blackwell (compatibilidad nativa MXFP4), Ampere/Hopper mediante Marlin W4A16, y AMD con ROCm.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 5090 (32 GB). La versión NVFP4 hermana está orientada a RTX 5090/4090/L4.
- Opciones de despliegue: vLLM (librería declarada), con soporte de compressed-tensors y Marlin; ROCm para AMD.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash (BF16) | 30B-A3B | no disponible | BF16, 58,16 GiB | MIT | Hugging Face (zai-org) |
| GLM-4.7-Flash-MXFP4 (este) | 30B-A3B | no disponible | MXFP4, 20,07 GiB | MIT | Hugging Face (IteraCompute) |
| GLM-4.7-Flash-NVFP4 | 30B-A3B | no disponible | NVFP4, 20,88 GiB | MIT | Hugging Face (IteraCompute) |

La versión NVFP4 ofrece mayor fidelidad en Blackwell (SQNR 20,435 dB frente a 18,992 dB) gracias a `group_size=16` y escalas FP8-E4M3, mientras que MXFP4 prioriza la portabilidad entre NVIDIA y AMD ROCm.

## Limitaciones y advertencias

- La cuantización introduce pérdida de precisión en las proyecciones lineales (SQNR medio 18,992 dB); aunque los módulos críticos se preservan en BF16, el rendimiento en tareas sensibles a la precisión numérica puede degradarse respecto al modelo BF16.
- No se han publicado benchmarks que cuantifiquen el impacto de la cuantización en tareas de razonamiento o código.
- El modelo está orientado principalmente a inglés y chino; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se dispone de datos específicos sobre tasas de alucinación.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base es de zai-org y conviene verificar la licencia original del modelo base.
- La longitud de contexto no está especificada en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación en producción.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/GLM-4.7-Flash-MXFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Versión NVFP4 hermana: https://huggingface.co/IteraCompute/GLM-4.7-Flash-NVFP4
- Colección de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Sitio de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
