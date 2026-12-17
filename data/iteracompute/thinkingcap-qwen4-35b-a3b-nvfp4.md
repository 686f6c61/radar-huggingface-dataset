# IteraCompute/ThinkingCap-Qwen4-35B-A3B-NVFP4

## Resumen

ThinkingCap-Qwen4-35B-A3B-NVFP4 es una cuantización mixta de precisión del modelo `bottlecapai/ThinkingCap-Qwen4-35B-A3B`, publicada por IteraCompute bajo licencia Apache-2.0. Se trata de un modelo multimodal (image-text-to-text) de arquitectura MoE derivada de Qwen4 (`Qwen4MoeForConditionalGeneration`) con razonamiento "eficiente en tokens": según la model card, reduce la salida de tokens de pensamiento un 29 % de media (hasta un 47,4 % en GPQA-Diamond) manteniendo un 76,7 % de precisión media frente al 77,9 % del Qwen4-35B-A3B base.

La aportación de esta variante es de despliegue: cuantiza los expertos enrutados de las capas `FusedMoE` a NVFP4 (W4A16, `group_size=16`) y comprime la tabla Per-Layer Embedding (PLE) de 128 shards a FP8-E4M3 (19,07 GiB), dejando el resto de subsistemas sensibles en BF16 nativo. El resultado son 24,57 GiB de pesos residentes en GPU (43,64 GiB en disco frente a 105,84 GiB del BF16 original, un -58,8 %), lo que permite servir el modelo en una única GPU de 32 GB (RTX 5090) o 40 GB (A100).

Es relevante porque combina tres tendencias actuales: modelos MoE con razonamiento extenso, cuantización microscaling de 4 bits para hardware Blackwell y offload de tablas de embeddings a RAM/SSD mediante vLLM, todo con artefactos verificables (SHA256SUMS, `quantization-run.json`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 30 capas Gated DeltaNet (atención lineal) + 10 capas de atención dispersa con Indexer, más codificador visual y MTP para decodificación especulativa |
| Parametros totales | 35B (según el nombre del modelo; recuento no verificado en la información disponible) |
| Parametros activos | 3B (según el nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 E2M1 (W4A16, `group_size=16`) en expertos FusedMoE; FP8-E4M3 en la tabla PLE; BF16 nativo en el resto |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato `compressed-tensors`, librería vllm) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de Qwen4 con una arquitectura híbrida poco habitual: 30 capas de Gated DeltaNet (atención lineal recurrente) combinadas con 10 capas de atención dispersa que incorporan un Indexer para el enrutamiento a largo contexto. El bloque MoE consta de 40 capas con 256 expertos enrutados más un experto compartido por capa, y el modelo incluye un codificador visual (`model.visual.*`), una tabla de embeddings de 248K entradas, `lm_head` y cabezas MTP (multi-token prediction) para decodificación especulativa.

IteraCompute no reentrena el modelo: parte del commit fijado `1f67197aef0a39b03312a079d5cb2d745dd76b53` del modelo base y aplica cuantización selectiva. Los 80 stacks 3D `FusedMoE` (40 capas × 256 expertos × `gate_up_proj` + `down_proj`, 20.480 slices de experto) se cuantizan a NVFP4 con escalas por bloque en FP8-E4M3 y `weight_global_scale` FP32 por experto, alcanzando un SQNR medio de 20,476 dB (mínimo 20,41 dB, RMSE ≈ 9,47 %). Se preservan íntegramente en BF16 las capas de atención lineal y dispersa, los expertos compartidos, los routers, los mixers Hyper-Connection, el codificador visual, `embed_tokens`, `lm_head` y los tensores `mtp.*`. El pipeline de cuantización, el script de verificación estructural y el cuaderno de Colab son públicos.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente en tokens (etiquetas think), con reducción media del 29 % en tokens de razonamiento.
- Comprensión de imagen y texto (pipeline `image-text-to-text`) gracias al codificador visual conservado en BF16.
- Razonamiento matemático y de dominio científico: la model card reporta GPQA-Diamond con un 47,4 % menos de tokens de pensamiento.
- Capacidades multilingües, con foco declarado en inglés y chino.
- Decodificación especulativa mediante cabezas MTP incluidas en el checkpoint.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni flujos de agentes multi-paso.

## Casos de uso

- Asistente multimodal en GPU de consumo: con 24,57 GiB de pesos residentes y offload de la tabla PLE a RAM o SSD, el modelo cabe en una RTX 5090 de 32 GB para prototipos de visión-lenguaje (descripción de imágenes, VQA, extracción de información de capturas y documentos).
- Razonamiento científico con presupuesto de tokens ajustado: la reducción del 29 % en tokens de pensamiento (47,4 % en GPQA-Diamond) abarata tareas de razonamiento largo en entornos con límite de latencia o coste por token.
- Despliegue en una sola A100 de 40 GB: para equipos sin nodos multi-GPU, esta cuantización permite servir un MoE de 35B con calidad cercana al BF16 (76,7 % frente a 77,9 % de precisión media reportada).
- Procesamiento de documentos en chino e inglés: el soporte multilingüe en y zh permite pipelines de resumen y extracción sobre corpus bilingües con entrada de imagen.
- Evaluación e investigación de cuantización: el paquete de artefactos (SHA256SUMS, `quantization-run.json`, script de validación) sirve como referencia reproducible para estudiar el impacto de NVFP4 en modelos MoE híbridos.
- Generación asistida con decodificación especulativa: las cabezas MTP en BF16 permiten acelerar la inferencia en vLLM en escenarios de generación larga.

## Benchmarks y rendimiento

Datos de la model card (comparación del modelo base ThinkingCap frente a Qwen4-35B-A3B; no se publican resultados del checkpoint cuantizado en benchmarks de tarea):

| Metrica | Valor reportado |
|---|---|
| Reduccion media de tokens de pensamiento (ThinkingCap vs base) | -29 % (rango 19 % a 47 %) |
| Reduccion en GPQA-Diamond | -47,4 % |
| Precision media ThinkingCap (modelo base) | 76,7 % |
| Precision media Qwen4-35B-A3B (referencia) | 77,9 % |
| SQNR medio de pesos cuantizados | 20,476 dB (min. 20,41 dB) |
| RMSE de cuantizacion | ~9,47 % |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) para el checkpoint NVFP4 en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 24,57 GiB de pesos residentes en GPU con vLLM y `--engram-config '{"disk_offload":true}'`; la tabla PLE FP8 de 19,07 GiB se ubica en RAM de host o SSD NVMe. Sin offload, la huella en GPU sería mayor (no cuantificada en la información disponible).
- GPU recomendadas: RTX 5090 (32 GB, hardware Blackwell con soporte NVFP4 nativo) y A100 de 40 GB; el modelo base BF16 requiere ~67,69 GiB en GPU (1× 96 GB o 2× 48/80 GB).
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB; no se garantiza en GPUs sin soporte NVFP4/compressed-tensors.
- Opciones de despliegue: vLLM (librería declarada, con offload de PLE); no se documentan soportes para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-NVFP4 (este) | 35B totales / 3B activos (no verificado) | no disponible | NVFP4 W4A16 + FP8 PLE, 24,57 GiB GPU | Apache-2.0 | Hugging Face, vLLM |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | 35B totales / 3B activos (no verificado) | no disponible | BF16, ~67,69 GiB GPU | Apache-2.0 | Hugging Face |
| IteraCompute/ThinkingCap-Qwen4-35B-A3B-MXFP4 | 35B totales / 3B activos (no verificado) | no disponible | MXFP4, variante gemela | Apache-2.0 | Hugging Face |

La diferencia entre NVFP4 y MXFP4 radica en el formato de escalado microscaling soportado por la GPU objetivo; el resto de características del modelo base es idéntico. No se dispone de datos de rendimiento en benchmarks del checkpoint cuantizado para comparar numéricamente frente al BF16.

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad: SQNR medio de 20,476 dB y RMSE ≈ 9,47 % en los expertos; la precisión media reportada del modelo base (76,7 %) no está revalidada para el checkpoint NVFP4.
- El recuento de parámetros (35B totales / 3B activos) proviene del nombre del modelo y no está verificado en la información disponible.
- La longitud de contexto no está documentada; las capas de atención dispersa con Indexer sugieren contexto largo, pero no hay cifra confirmada.
- El soporte de tool calling y de agentes no está documentado.
- El formato NVFP4 requiere hardware Blackwell (RTX 5090) o kernels compatibles; en GPUs anteriores el despliegue puede no ser viable.
- El offload de la tabla PLE a RAM/SSD implica latencia adicional en cada acceso a embeddings; conviene validar el throughput en el entorno de producción.
- El modelo base está orientado a en/zh; el rendimiento en otros idiomas, incluido el español, no está evaluado.
- Licencia Apache-2.0: uso comercial permitido con las obligaciones habituales de atribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/ThinkingCap-Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Variante MXFP4: https://huggingface.co/IteraCompute/ThinkingCap-Qwen4-35B-A3B-MXFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
