# IteraCompute/Qwen4-35B-A3B-MXFP4

## Resumen

Qwen4-35B-A3B-MXFP4 es una versión cuantizada del modelo multimodal Qwen4-35B-A3B de Alibaba, publicada por IteraCompute. Se trata de una build en formato MXFP4 (W4A16) que reduce el peso en VRAM de los pesos GPU-residentes a 23,64 GiB, un 65,1% menos que el checkpoint BF16 original (67,69 GiB) y un 36,0% menos que la versión FP8 oficial (36,96 GiB). El objetivo es permitir servir el modelo en una única GPU de 32 GB, como la RTX 5090.

El modelo base es un transformer híbrido con arquitectura MoE (Mixture of Experts) que combina capas de atención lineal Gated DeltaNet, capas de atención dispersa QSA con indexer, hiper-conexiones de 4 flujos, expertos compartidos, un encoder de visión de 27 bloques y decodificación especulativa MTP/NextN. Aunque se denomina "35B-A3B", el checkpoint contiene 56.823 millones de parámetros totales, incluyendo una tabla PLE de n-gramas de 20B que vLLM sirve desde RAM o SSD.

La relevancia de esta build radica en su compatibilidad amplia (NVIDIA Blackwell, Hopper, Ampere y AMD ROCm), su formato abierto OCP MXFP4 y la preservación bit-exacta en BF16 de todas las capas críticas (atención, visión, MTP, routers, embeddings), lo que minimiza la degradación de calidad frente al modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con Gated DeltaNet (atención lineal), QSA (atención dispersa) + indexer, hiper-conexiones de 4 flujos, encoder de visión y MTP/NextN |
| Parámetros totales | 56.823.261.843 (35B MoE + 20B PLE + 2B MTP + visión) |
| Parámetros activos | 3B (según nomenclatura A3B; no disponible el desglose exacto en la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MXFP4 W4A16 (expertos enrutados, group_size=32, escalas E8M0), FP8-E4M3 (tabla PLE), BF16 (resto de capas) |
| Idiomas soportados | Inglés, chino, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, mxfp4-pack-quantized) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que alterna 30 capas de atención lineal Gated DeltaNet con 10 capas de atención dispersa QSA (que incluyen un indexer), conectadas mediante hiper-conexiones de 4 flujos. Incluye 40 capas MoE con 30.720 matrices de expertos enrutados, expertos compartidos, routers y LayerNorms. Además incorpora un encoder de visión de 27 bloques para entrada image-text-to-text y 31 tensores MTP/NextN para decodificación especulativa.

Esta build cuantizada mantiene en BF16 nativo, byte a byte, todas las capas de atención, expertos compartidos, routers, LayerNorms, embeddings, `lm_head`, el encoder de visión y los tensores MTP. Solo los expertos enrutados se cuantizan a MXFP4 con búsqueda de exponentes E8M0 por bloque de 32 elementos para minimizar el error cuadrático de reconstrucción (SQNR medido de 18,897 dB, RMSE relativo ≈ 11,35%). La tabla PLE de n-gramas de 20B se cuantiza a FP8-E4M3 con `weight_scale = 0.005126953125`, idéntica a la versión FP8 oficial. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el proceso de alineación (RLHF/DPO) del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multilingüe (inglés, chino y otros idiomas).
- Procesamiento multimodal image-text-to-text mediante encoder de visión de 27 bloques en BF16.
- Decodificación especulativa MTP/NextN para acelerar la inferencia.
- Soporte de tool calling y function calling (heredado del modelo base; no detallado en la información).
- Razonamiento multi-paso y uso en agentes (heredado del modelo base; no detallado en la información).
- Capacidad de ejecución en una sola GPU de 32 GB gracias a la cuantización MXFP4.
- Compatibilidad con vLLM Marlin W4A16 en NVIDIA Hopper y Ampere, y con ROCm en AMD MI350X/MI355X.

## Casos de uso

- Despliegue en estación de trabajo con RTX 5090: el checkpoint ocupa 23,64 GiB de pesos GPU-residentes, dejando ~8,4 GiB libres para caché KV y concurrencia, lo que permite servir el modelo localmente sin infraestructura de centro de datos.
- Atención al cliente automatizada multimodal: el encoder de visión en BF16 permite procesar imágenes junto con texto en conversaciones multi-turno, adecuado para soporte técnico con capturas de pantalla.
- Generación de código en producción: al heredar las capacidades del modelo base y mantener routers y capas de atención en BF16, puede integrarse en pipelines de CI/CD con tool calling para tareas de revisión y generación.
- Investigación en eficiencia de cuantización: el repositorio incluye scripts abiertos, `quantization-run.json` y `SHA256SUMS`, lo que permite reproducir y auditar el proceso de cuantización MXFP4.
- Prototipado rápido en AMD ROCm: compatible con MI350X/MI355X, permite validar cargas multimodales en ecosistema AMD sin reentrenar.
- Inferencia de bajo coste en DGX Spark o RTX PRO 6000: el formato MXFP4 es compatible con Blackwell, lo que facilita desplegar el modelo en nodos compactos con 32 GB de VRAM.
- Evaluación comparativa de precisión: al conservar bit-exacto el PLE FP8 oficial y el núcleo BF16, sirve para medir el impacto aislado de la cuantización de expertos en tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de fidelidad de cuantización: SQNR medio de reconstrucción de pesos de 18,897 dB (RMSE relativo ≈ 11,35%) sobre 30.720 matrices de expertos, y `global_amax = 2,296875` con `weight_scale = 0,005126953125` para el PLE FP8.

## Requisitos de hardware

- VRAM estimada para inferencia: 23,64 GiB de pesos GPU-residentes (15,95 GiB expertos MXFP4 + 7,69 GiB resto BF16); la tabla PLE de 19,07 GiB se sirve desde RAM o SSD.
- GPU recomendadas: RTX 5090 (32 GB), RTX PRO 6000, DGX Spark, B200 (Blackwell); H100, A100, L40S vía vLLM Marlin W4A16 (Hopper/Ampere); AMD MI350X y MI355X (ROCm).
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) con ~8,4 GiB libres para KV cache y concurrencia.
- Opciones de despliegue: vLLM (librería indicada en la model card), con soporte de compressed-tensors y Marlin W4A16.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Pesos GPU-residentes | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Qwen4-35B-A3B-MXFP4 | 56,8B | 23,64 GiB | No disponible | Apache 2.0 | Hugging Face |
| IteraCompute/Qwen4-35B-A3B-NVFP4 | 56,8B | 24,58 GiB | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 (oficial) | 56,8B | 36,96 GiB | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B | 67,69 GiB | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantización MXFP4 de los expertos introduce un error de reconstrucción de pesos con SQNR de 18,897 dB (RMSE ≈ 11,35%), lo que puede degradar ligeramente tareas sensibles a precisión numérica.
- La tabla PLE de 20B debe servirse desde RAM o SSD; el rendimiento depende del ancho de banda de host y del almacenamiento, no solo de la GPU.
- El modelo base puede presentar sesgos y alucinaciones; la cuantización no corrige estos comportamientos y puede amplificarlos en casos límite.
- La longitud de contexto no está documentada en la información disponible; debe validarse empíricamente antes de usos con ventanas largas.
- Aunque la licencia es Apache 2.0, deben revisarse las condiciones del modelo base Qwen4-35B-A3B y de los datos de entrenamiento para uso comercial.
- El soporte en Hopper y Ampere depende de vLLM Marlin W4A16; no se garantiza el mismo rendimiento que en Blackwell.
- No se han publicado benchmarks de calidad downstream en la información disponible; las estimaciones de degradación son indirectas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Qwen4-35B-A3B-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión NVFP4 del mismo autor: https://huggingface.co/IteraCompute/Qwen4-35B-A3B-NVFP4
- Toolkit de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Commit del modelo base referenciado: `849378c8db0d4537b7c6731738147378729d8920`
