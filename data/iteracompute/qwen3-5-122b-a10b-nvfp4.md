# IteraCompute/Qwen3.5-122B-A10B-NVFP4

## Resumen

IteraCompute/Qwen3.5-122B-A10B-NVFP4 es una cuantizacion NVFP4 del modelo multimodal Qwen3.5-122B-A10B de Qwen, un MoE de 122.000 millones de parametros totales con 10.000 millones activos por token, 48 capas, 256 expertos enrutados y soporte nativo de vision y contexto largo. La build la publica IteraCompute bajo licencia Apache-2.0 y reduce el checkpoint BF16 original de 232,99 GiB a 77,74 GiB (-66,6 %), lo que permite servir el modelo en una sola GPU de 80 GB (H100/A100) o en una RTX PRO 6000 Blackwell de 96 GB, o en dos GPUs de 48 GB.

La cuantizacion es selectiva: solo se cuantizan a NVFP4 (E2M1, group_size=16, escalas FP8-E4M3 por bloque y weight_global_scale FP32 por experto) los 96 stacks 3D `FusedMoE` (24.576 slices de experto), mientras que las 48 capas de atencion hibrida (Gated DeltaNet y full attention), los expertos compartidos, los routers, el codificador visual completo (333 tensores), los tensores MTP de decodificacion especulativa (785), `embed_tokens` y `lm_head` se conservan en BF16 nativo. La fidelidad media medida es de 20,773 dB de SQNR (minimo 20,36 dB, RMSE aproximado del 9,15 %).

Es relevante porque demuestra que un modelo frontera multimodal de 122B en arquitectura MoE puede desplegarse en hardware de una sola GPU sin perder las partes sensibles de la arquitectura, algo que hasta hace poco requeria 4x80 GB en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen3_5MoeForConditionalGeneration) con atencion hibrida: 48 capas Gated DeltaNet (linear_attn) + full attention (self_attn) |
| Parametros totales | 122B (segun el nombre del modelo base; el recuento de parametros de la ficha de HF no esta verificado) |
| Parametros activos | 10B (A10B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 E2M1 con group_size=16, escalas FP8-E4M3 por bloque y weight_global_scale FP32 por experto (W4A16); capas sensibles en BF16 nativo |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, 19 shards, 2.141 tensores, 77,74 GiB) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de 122B con 10B activos, 48 capas, 256 expertos enrutados y atencion hibrida que combina capas Gated DeltaNet (atencion lineal, `linear_attn.*`) con capas de atencion completa (`self_attn.*`). Incluye un codificador visual (`model.visual.*`, 333 tensores) y tensores MTP (`mtp.*`, 785 tensores) para decodificacion especulativa. Esta build concreta es una cuantizacion, no un reentrenamiento: no se han publicado datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF/DPO en la informacion disponible.

La innovacion tecnica de esta ficha es la cuantizacion selectiva `--experts-only`: los 96 stacks 3D `FusedMoE` (48 capas x 256 expertos x gate_up_proj + down_proj = 24.576 slices) se cuantizan a NVFP4 (60,75 GiB) mientras que el resto de subsistemas sensibles se preservan en BF16 (16,99 GiB). El checkpoint se construye desde el commit fijado `dc4d348443bc740c68e2d77492492c11606384d5` mediante cuantizacion en streaming, con preflight estructural (`scripts/validate_artifact.py`), `SHA256SUMS` y `quantization-run.json`. Existe una build hermana MXFP4 (74,37 GiB, SQNR 19,150 dB) orientada a Blackwell, Marlin y AMD ROCm.

## Capacidades

- Generacion de texto y razonamiento (etiquetas think del modelo base, segun los tags `reasoning`).
- Generacion de codigo (tag `coding`).
- Capacidades multimodales: pipeline `image-text-to-text`, con codificador visual preservado en BF16.
- Conversacion multi-turno (tag `conversational`).
- Multilingue: ingles, chino y otros idiomas (tag `multilingual`).
- Decodificacion especulativa mediante los tensores MTP preservados en BF16.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno en ingles y chino con el codificador visual intacto, lo que permite adjuntar capturas o imagenes en el flujo de soporte; la ventana de contexto exacta no esta publicada, por lo que habria que validarla en despliegue.
- Generacion de codigo en produccion: el tag `coding` y la arquitectura MoE de 10B activos permiten integrarlo en pipelines de revision y generacion de codigo con coste de inferencia contenido por token.
- Analisis de documentos e imagenes: al ser `image-text-to-text` con vision en BF16, es adecuado para extraccion de informacion de capturas, diagramas o formularios escaneados.
- Despliegue en una sola GPU: la reduccion a 77,74 GiB permite servir el modelo en 1x H100 80 GB o 1x RTX PRO 6000 96 GB, util para equipos que no disponen de nodos multi-GPU.
- Razonamiento con decodificacion especulativa: los tensores MTP preservados permiten acelerar la generacion en vLLM sin reentrenar cabezas de draft.
- Asistentes multilingues en y zh: el soporte de ambos idiomas cubre mercados hispanohablantes solo parcialmente (no se lista es), por lo que su uso en castellano requeriria evaluacion previa.
- Investigacion sobre cuantizacion: el artefacto incluye SQNR, SHA256SUMS y `quantization-run.json`, lo que lo hace util como referencia reproducible de cuantizacion selectiva de MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento publicados son de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Mean Linear SQNR | 20,773 dB |
| Min SQNR | 20,36 dB |
| RMSE aproximado | 9,15 % |
| Tamano safetensors | 77,74 GiB (83,47 GB) |
| Reduccion vs BF16 | -66,6 % (BF16: 232,99 GiB) |

## Requisitos de hardware

- VRAM estimada para inferencia: 77,74 GiB de pesos en safetensors; el checkpoint esta disenado para caber en 1x 80 GB o 1x 96 GB, dejando margen para KV cache y activaciones segun contexto.
- GPU recomendadas: 1x RTX PRO 6000 Blackwell 96 GB, 1x H100 80 GB, 1x A100 80 GB, o 2x 48 GB.
- Cabe en consumer GPU: no en GPUs consumer de 24-48 GB individuales; si en configuracion 2x 48 GB.
- Opciones de despliegue: vLLM (libreria declarada, `compressed-tensors`, `FusedMoE`); la build hermana MXFP4 anade soporte para Marlin y AMD ROCm.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Hardware minimo |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-122B-A10B (BF16) | 122B totales, 10B activos | no disponible | BF16, 232,99 GiB | Apache-2.0 | 4x 80 GB H100/A100 o 2x 141 GB H200 |
| IteraCompute/Qwen3.5-122B-A10B-NVFP4 | 122B totales, 10B activos | no disponible | NVFP4 + BF16 selectivo, 77,74 GiB | Apache-2.0 | 1x 96 GB RTX PRO 6000, 1x 80 GB H100, 2x 48 GB |
| IteraCompute/Qwen3.5-122B-A10B-MXFP4 | 122B totales, 10B activos | no disponible | MXFP4 + BF16 selectivo, 74,37 GiB | Apache-2.0 | 1x 80-96 GB (Blackwell, Marlin, AMD ROCm) |

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce un error de cuantizacion medido (RMSE aproximado del 9,15 %, SQNR minimo de 20,36 dB); conviene validar tareas sensibles a precision frente al BF16 original.
- El recuento de parametros de la ficha de HF no esta verificado; el tamano de 122B-A10B proviene del nombre del modelo base.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) para esta build cuantizada.
- Idiomas listados: en, zh y multilingual; no se confirma soporte de castellano, por lo que su uso en es requeriria evaluacion.
- Longitud de contexto no disponible en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-122B-A10B.
- Dependencia de hardware Blackwell/NVIDIA para NVFP4: en GPUs no Blackwell el rendimiento o la compatibilidad pueden degradarse; para ROCm o Marlin existe la build MXFP4.
- Riesgo de alucinacion inherente a modelos de lenguaje de gran escala; no se han publicado evaluaciones especificas para esta cuantizacion.
- El modelo tiene solo 3 descargas y 0 likes en el momento de la consulta: es una publicacion reciente (creada el 2026-12-17) sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Qwen3.5-122B-A10B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Build hermana MXFP4: https://huggingface.co/IteraCompute/Qwen3.5-122B-A10B-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
