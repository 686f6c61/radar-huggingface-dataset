# IteraCompute/Swift-Qwen4-35B-A3B-MXFP4

## Resumen

Swift-Qwen4-35B-A3B-MXFP4 es una cuantización de precisión mixta del modelo multimodal ukisai/Swift-Qwen4-35B-A3B, publicada por IteraCompute. Se trata de la primera compilación abierta con formato OCP MXFP4 aplicada a los expertos enrutados (FusedMoE) del modelo base, combinada con una tabla PLE (Parameter Lookup Embedding) de 20B parámetros comprimida a FP8-E4M3. El resultado reduce los pesos residentes en GPU a 23,63 GiB y el tamaño total en disco a 42,70 GiB, frente a los 105,84 GiB del checkpoint BF16 original.

El modelo base pertenece a la familia Qwen4 MoE con arquitectura híbrida: 30 capas Gated DeltaNet, 10 capas QSA de atención dispersa, 334 mezcladores Hyper-Connection, 40 expertos compartidos y 31 tensores MTP (multi-token prediction). La cuantización preserva en BF16 nativo todas las capas de atención, visión, MTP, embeddings y routers, aplicando MXFP4 únicamente a los expertos enrutados. Está pensado para despliegue en una sola GPU de 32 GB (RTX 5090) o en hardware Blackwell, Hopper y AMD ROCm mediante vLLM.

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de 35B parámetros totales con 3B activos en GPUs de consumo, manteniendo una fidelidad de cuantización de 18,905 dB de SQNR medio, y con soporte de decodificación especulativa mediante los tensores MTP preservados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 30 capas Gated DeltaNet + 10 capas QSA Sparse-Attention, MoE con 40 expertos compartidos y 334 mezcladores Hyper-Connection |
| Parámetros totales | 35B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | 3B (según el nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | OCP MXFP4 (group_size=32, escalas E8M0 con búsqueda MSE de 3 candidatos) en expertos FusedMoE; FP8-E4M3 en tabla PLE de 20B; BF16 nativo en atención, visión, MTP, embeddings y routers |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida que combina 30 capas Gated DeltaNet (mecanismo de atención lineal/SSM) con 10 capas QSA Sparse-Attention, más 334 mezcladores Hyper-Connection. Es un modelo MoE con 40 expertos compartidos y routers, e incluye 31 tensores MTP (multi-token prediction) para decodificación especulativa. El módulo de visión consta de 333 tensores `model.visual.*`.

La cuantización de IteraCompute aplica OCP MXFP4 a los 20.480 slices de expertos enrutados (60,00 GiB en BF16 → 15,94 GiB en MXFP4 con escalas E8M0). Cada bloque de 32 pesos busca el exponente E8M0 óptimo entre `{E_base - 1, E_base, E_base + 1}` para minimizar el error de reconstrucción, logrando un SQNR medio de 18,905 dB (mínimo 17,76 dB, RMSE equivalente ≈ 11,34%). La tabla PLE de 20B parámetros (128 shards) se comprime a FP8-E4M3 (19,07 GiB). No se dispone de información sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline image-text-to-text).
- Modo de pensamiento eficiente: el modelo base reduce los tokens de pensamiento medianos un 54,2% respecto a Qwen4-35B-A3B.
- Razonamiento multi-paso y soporte de agentes (mejoras de +7,0 pp en Terminal-Bench 2.1 y +7,1 pp en LiveCodeBench sobre el base).
- Generación de código y tareas de terminal.
- Capacidades multilingües (inglés, chino y multilingüe).
- Decodificación especulativa mediante tensores MTP preservados en BF16.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades de visión: sí, módulo visual preservado en BF16.

## Casos de uso

- Asistente de código en producción: el modelo puede integrarse en pipelines de CI/CD para revisión de código y generación de parches, aprovechando su rendimiento en LiveCodeBench (+7,1 pp sobre el base) y su reducción del 54,2% en tokens de pensamiento, lo que abarata la inferencia.
- Agentes autónomos de terminal: su mejora de +7,0 pp en Terminal-Bench 2.1 lo hace adecuado para tareas de automatización de shell y operaciones multi-paso.
- Análisis de documentos con imágenes: el pipeline image-text-to-text permite procesar capturas, diagramas y documentos escaneados junto con texto, con el módulo visual en BF16 nativo.
- Despliegue en estación de trabajo con RTX 5090: con 23,63 GiB de pesos residentes en GPU y la tabla PLE en RAM o SSD, cabe en una única GPU de 32 GB, lo que permite uso local de un MoE de 35B.
- Atención al cliente multilingüe: soporta inglés, chino y multilingüe, con razonamiento eficiente que reduce el coste por consulta.
- Servicio de inferencia en clúster AMD ROCm: compatible con MI350X/MI355X, adecuado para entornos que no usan NVIDIA.
- Prototipado de investigación en cuantización: el checkpoint incluye validación estructural (`scripts/validate_artifact.py`) y `SHA256SUMS`, útil para reproducir experimentos de cuantización MXFP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos del checkpoint cuantizado en la información disponible. La model card reporta métricas del modelo base y de fidelidad de cuantización:

| Métrica | Valor |
|---|---|
| SQNR medio (lineal) | 18,905 dB |
| SQNR mínimo | 17,76 dB |
| RMSE equivalente | ≈ 11,34% |
| Reducción de tokens de pensamiento (base vs Qwen4-35B-A3B) | -54,2% |
| Terminal-Bench 2.1 (base vs Qwen4-35B-A3B) | +7,0 pp |
| LiveCodeBench (base vs Qwen4-35B-A3B) | +7,1 pp |
| Tamaño total en disco | 42,70 GiB (-59,6% vs 105,84 GiB BF16) |
| Pesos residentes en GPU | 23,63 GiB |

## Requisitos de hardware

- VRAM estimada: 23,63 GiB de pesos residentes en GPU con offload de PLE (`--engram-config '{"disk_offload":true}'`); la tabla PLE de 19,07 GiB reside en RAM o SSD.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090, B200) en W4A4/W4A16 nativo; AMD ROCm (MI350X/MI355X); Hopper (H100) y Ampere (A100, RTX 3090, RTX 4090) mediante vLLM Marlin W4A16.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) de forma nativa; en RTX 4090/3090 mediante Marlin W4A16 (requiere verificar el margen de VRAM).
- Opciones de despliegue: vLLM (librería declarada), con soporte de compressed-tensors y Marlin.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Disco total | Pesos en GPU | SQNR medio | Licencia | Tier de GPU |
|---|---|---|---|---|---|
| ukisai/Swift-Qwen4-35B-A3B (BF16) | 105,84 GiB | ~67,69 GiB | Referencia | Apache-2.0 | 1× 96 GB o 2× 48/80 GB |
| IteraCompute/Swift-Qwen4-35B-A3B-MXFP4 | 42,70 GiB | 23,63 GiB | 18,905 dB | Apache-2.0 | 1× 32 GB (RTX 5090, Marlin, ROCm) |
| IteraCompute/Swift-Qwen4-35B-A3B-NVFP4 | 43,64 GiB | 24,57 GiB | 20,476 dB | Apache-2.0 | 1× 32 GB RTX 5090 (mayor SQNR) |

La variante NVFP4 ofrece mayor fidelidad (20,476 dB frente a 18,905 dB) a costa de 0,94 GiB adicionales de disco y 0,94 GiB adicionales de pesos en GPU. La variante MXFP4 prioriza compatibilidad cruzada entre NVIDIA y AMD ROCm.

## Limitaciones y advertencias

- El recuento de parámetros (35B totales, 3B activos) procede del nombre del modelo y no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La cuantización MXFP4 introduce un error de reconstrucción de ≈ 11,34% RMSE; puede degradar tareas sensibles a precisión numérica.
- La tabla PLE requiere offload a RAM o SSD, lo que añade latencia de acceso y requiere al menos 19,07 GiB de memoria host o almacenamiento rápido.
- No se han publicado benchmarks del checkpoint cuantizado; los datos de rendimiento corresponden al modelo base.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Longitud de contexto: no disponible; puede limitar conversaciones multi-turno largas.
- Licencia Apache-2.0: permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base.
- Compatibilidad verificada solo desde el commit fijado `b4be5d497ee6c2ac6312aa32f88fdfead364422e`; versiones distintas de vLLM pueden requerir ajustes.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Swift-Qwen4-35B-A3B-MXFP4
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante NVFP4: https://huggingface.co/IteraCompute/Swift-Qwen4-35B-A3B-NVFP4
- Colección de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
