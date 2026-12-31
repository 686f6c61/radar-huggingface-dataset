# IteraCompute/Agnes-3.1-Flash-NVFP4

## Resumen

Agnes-3.1-Flash-NVFP4 es una versión cuantizada del modelo multimodal Agnes-3.1-Flash, publicada por IteraCompute sobre el checkpoint base de Agnes-AI. Se trata de un modelo de lenguaje y visión (image-text-to-text) con arquitectura Sparse MoE de 42B parámetros totales y 4,4B activos, ventana de contexto de 1M tokens y un módulo de embeddings protegido (PLE) de 20B adicionales alojado en RAM del sistema. La cuantización aplica NVFP4 (W4A16, grupo 16) sobre las matrices del backbone y FP8-E4M3 sobre la tabla PLE, manteniendo en BF16 nativo los módulos críticos para la fidelidad (visión, MTP, routers MoE, expertos compartidos, embeddings, lm_head y normas).

El resultado reduce el artefacto original de 118,51 GiB a 45,63 GiB (-61,5%), con solo 26,55 GiB de pesos residentes en GPU y 19,07 GiB de PLE en RAM del host. Esto permite desplegar un modelo de 42B-A4.4B en una única GPU de 32 GB (RTX 5090) o 48 GB Blackwell, cuando la versión BF16 original requería 2x80 GB. Es relevante porque demuestra una cuantización NVFP4 con módulos protegidos y SQNR medido (20,496 dB de media), manteniendo las capacidades multimodales, de razonamiento y agentic del modelo original bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse MoE multimodal (VLM) con DeltaNet, hyper-connections e indexadores de atención dispersa; base Qwen4-MoE (`Qwen4MoeForConditionalGeneration`) |
| Parametros totales | 42B (MoE) + 20B PLE + 0,9B MTP |
| Parametros activos | 4,4B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | NVFP4 (W4A16, grupo 16) en matrices MoE/LLM + FP8-E4M3 en tabla PLE; BF16 nativo en módulos protegidos |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards), `compressed-tensors`, con plugin vLLM incluido |

## Arquitectura y entrenamiento

El modelo base Agnes-3.1-Flash emplea una arquitectura híbrida tipo Qwen4-MoE con atención dispersa mediante indexadores, hyper-connections y puertas de estado DeltaNet, combinando capas MoE con un modelo de visión acoplado (`model.visual.*`). El modelo añade un módulo de predicción multi-token (MTP) de 0,9B y una tabla PLE de 20B que se mantiene fuera de la GPU. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO; esos datos figuran como no disponibles. Por las etiquetas de la ficha original, el modelo está orientado a razonamiento, código, agentes y multimodalidad, aunque no se especifican los métodos de alineamiento.

La innovación técnica de esta versión es la cuantización NVFP4 con protección selectiva: se cuantizan 24.732 matrices MoE/LLM (`21,05 GiB` empaquetados) mientras se mantienen en BF16 los 24,57 GiB de módulos sensibles a la precisión (visión, MTP, routers, expertos compartidos, embeddings, lm_head y normas). La reconstrucción de pesos se verificó con un SQNR medio de 20,496 dB (mínimo 20,29 dB; RMSE equivalente 9,45%) sobre 2.163 tensores de salida frente al checkpoint BF16 fijado. La integridad se validó con SHA256SUMS, comprobaciones de divisibilidad por grupo 16 y ausencia de NaN/Inf.

## Capacidades

- Generación de texto y razonamiento multilingüe en inglés y chino.
- Procesamiento de imagen y texto (image-text-to-text) para tareas visuales y de razonamiento multimodal.
- Generación y asistencia en código (`coding` en etiquetas).
- Flujos agentic con uso de herramientas y razonamiento multi-paso (etiquetas `agentic`, aunque la model card no explicita tool calling).
- Contexto largo de hasta 1M tokens, útil para documentos extensos y repositorios de código.
- Predicción multi-token (MTP) para decodificación especulativa y mayor throughput.
- Etiquetas `reasoning` y soporte de modo de razonamiento (sin detalles del formato ni de las etiquetas think en la información disponible).

## Casos de uso

- Análisis de repositorios y generación de código en masa: con 1M de contexto el modelo puede procesar grandes volúmenes de código en una sola ventana, útil para auditoría, refactorización y explicación de bases de código sobre GPU única.
- Asistencia de desarrollo con razonamiento agentico: al etiquetarse como `agentic` y `coding`, puede integrarse en pipelines de CI/CD o en agentes que planifican pasos y ejecutan tareas de edición con razonamiento multi-paso, siempre que se valide el soporte real de tool calling en el runtime.
- Procesamiento documental multimodal: para extraer información de imágenes, diagramas o capturas integradas con texto en documentos extensos, aprovechando la ventana de 1M y el modelo de visión protegido en BF16.
- Atención al cliente multi-turno con historial largo: la ventana de 1M permite mantener conversaciones con documentación de producto y contexto de cliente sin truncar, en inglés o chino.
- Despliegue local en estaciones de trabajo con RTX 5090: al reducirse a 26,55 GiB de pesos en GPU más 19,07 GiB de PLE en RAM, es viable ejecutar un MoE de 42B en hardware consumer de gama alta para desarrollo e investigación.
- Evaluación de cuantización y reproducibilidad: sirve como referencia para medir el impacto de NVFP4 en tareas downstream, ya que incluye SQNR medido, checksums y plugin de vLLM para reproducción exacta.
- Búsqueda y síntesis sobre corpus extensos en inglés/chino: el contexto de 1M tokens y el soporte bilingüe permiten resumir y consultar corpus técnicos o legales sin segmentación.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks downstream (MMLU, HumanEval, GSM8K ni similares). El único dato medido es la fidelidad de reconstrucción de pesos:

| Metrica | Resultado |
|---|---|
| SQNR medio de reconstrucción | 20,496 dB |
| SQNR mínimo | 20,29 dB |
| RMSE equivalente | 9,45% |
| Tensores evaluados | 2.163 |
| Reducción de huella | -61,5% (118,51 GiB → 45,63 GiB) |

No se han publicado resultados de benchmarks downstream en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 26,55 GiB de pesos en GPU + 19,07 GiB de PLE en RAM del host (total artefacto 45,63 GiB).
- GPU mínima recomendada: 1x RTX 5090 de 32 GB o GPU Blackwell de 48 GB con offload de PLE en host-RAM.
- El BF16 original requería 2x80 GB; esta versión lo reduce a una sola GPU con soporte para NVFP4.
- Para AMD ROCm o GPUs no Blackwell, la ficha remite a la edición hermana OCP MXFP4.
- Despliegue con vLLM >= 0.36 nightly y `--trust-remote-code` usando el plugin incluido (`vllm_plugin/`).
- No se proporcionan cifras de latencia ni throughput; la integración de MTP sugiere beneficios de decodificación especulativa, pero no cuantificados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agnes-3.1-Flash-NVFP4 | 42B (4,4B activos) + 20B PLE + 0,9B MTP | 1M | NVFP4 W4A16 + FP8-E4M3 PLE (45,63 GiB) | Apache 2.0 | Hugging Face (privado al momento del conteo, 0 descargas) |
| Agnes-3.1-Flash (BF16 original) | 42B (4,4B activos) + 20B PLE + 0,9B MTP | 1M | Ninguna (118,51 GiB) | Apache 2.0 | Hugging Face |
| Agnes-3.1-Flash-MXFP4 (edición hermana) | 42B (4,4B activos) | 1M | MXFP4 (formato alternativo) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes más allá del SQNR y la reducción de huella.

## Limitaciones y advertencias

- El SQNR reportado mide solo fidelidad de reconstrucción de pesos, no calidad de tarea; la propia ficha recomienda validar calidad downstream en el runtime objetivo antes de producción.
- La cuantización a 4 bits puede degradar tareas sensibles a precisión (razonamiento fino, código complejo) pese a la protección selectiva de módulos.
- La model card no detalla sesgos conocidos ni tasa de alucinación.
- Idiomas soportados limitados a inglés y chino; resto de idiomas no garantizado.
- Requiere vLLM nightly y `trust_remote_code` con plugin incluido, lo que implica dependencia de una versión específica no estable.
- Requisito de offload de PLE en host RAM (19,07 GiB) añade consumo de memoria del sistema y transferencia entre host y GPU.
- El repositorio figura con 0 descargas y 0 likes al momento de la consulta; disponibilidad y comunidad aún limitadas.
- Licencia Apache 2.0 permite uso comercial, pero la versión cuantizada mantiene la procedencia del checkpoint fijado (`1dee682a`), por lo que cambios upstream no están reflejados.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Agnes-3.1-Flash-NVFP4
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Edición MXFP4 hermana: https://huggingface.co/IteraCompute/Agnes-3.1-Flash-MXFP4
- Perfil de IteraCompute en Hugging Face: https://huggingface.co/IteraCompute
- IteraCompute (sitio principal): https://iteracompute.com/
- IteraCompute modelos: https://iteracompute.com/models/
- IteraCompute harness: https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9mt45w3lqc6n
- Repositorio compressed-tensors (vLLM): https://github.com/vllm-project/compressed-tensors
