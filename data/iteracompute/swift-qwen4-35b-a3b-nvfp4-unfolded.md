# IteraCompute/Swift-Qwen4-35B-A3B-NVFP4-Unfolded

## Resumen

Swift-Qwen4-35B-A3B-NVFP4-Unfolded es una cuantización NVFP4 (W4A16) en formato `compressed-tensors` del modelo multimodal `ukisai/Swift-Qwen4-35B-A3B`, publicada por IteraCompute. El modelo base es un MoE de 35.000 millones de parámetros con 3.000 millones activos por token, orientado a razonamiento multimodal (image-text-to-text) y con soporte de etiquetas think para modos de razonamiento extendido. La cuantización reduce el peso de GPU de 67,67 GiB en BF16 a 24,58 GiB, manteniendo en BF16 nativo las 40 capas híbridas de atención/GDN, los expertos compartidos, routers, encoder de visión y cabezas MTP.

La particularidad técnica de esta edición "Unfolded" es que exporta los 40 layers × 256 expertos como tensores 2D por experto (`gate_proj`, `up_proj`, `down_proj`) en lugar de tensores 3D apilados. Esto encaja con el camino de carga `FusedMoE.make_expert_params_mapping` de vLLM en versiones recientes, evitando errores de reescritura de sufijos en `weight_global_scale`. Además, cada experto comparte escala global entre `gate_proj` y `up_proj`, verificado bit a bit sobre los 10.240 expertos.

El resultado es un checkpoint de 43,66 GiB totales (24,58 GiB en GPU más 19,07 GiB de embeddings PLE en FP8 E4M3 en RAM/unified memory), con un SQNR medio de 20,479 dB, pensado para desplegarse en una DGX Spark GB10 de 120 GB de memoria unificada, una RTX 5090 de 32 GB o dos GPU de 24 GB. La licencia es Apache-2.0 y el repo se publica bajo la librería vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con capas híbridas atención/GDN (40 capas, 256 expertos), hyper-connections y cabezas MTP |
| Parametros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (según nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (expertos MoE), FP8 E4M3 (PLE), BF16 nativo (capas híbridas, shared experts, routers, visión, MTP) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, per-expert unfolded 2D) |

## Arquitectura y entrenamiento

El modelo base combina arquitectura MoE con capas híbridas de atención y GDN (Gated Delta Network), hyper-connections y cabezas de predicción multi-token (MTP). Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La cuantización se realizó directamente desde el BF16 nativo del commit `b4be5d497ee6c2ac6312aa32f88fdfead364422e` de `ukisai/Swift-Qwen4-35B-A3B`, sin recuantización intermedia. Los expertos MoE se exportan como 30.720 matrices 2D individuales (40 capas × 256 expertos × 3 proyecciones) con escalas globales compartidas entre `gate_proj` y `up_proj` por experto, validadas bit a bit sobre los 10.240 expertos. Los embeddings PLE (per-layer n-gram embeddings) se mantienen en FP8 E4M3 oficial (19,07 GiB), mientras que el resto de componentes críticos permanecen en BF16. El SQNR medio de los expertos cuantizados es de 20,479 dB.

## Capacidades

- Generación de texto multimodal (image-text-to-text) con pipeline `image-text-to-text`.
- Razonamiento extendido mediante etiquetas think.
- Razonamiento matemático y de múltiples pasos (tag `reasoning`).
- Capacidades multilingües con foco en inglés, chino y otros idiomas.
- Compatible con despliegue en vLLM para inferencia de alto rendimiento.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal: el modelo puede procesar imágenes junto con texto en conversaciones multi-turno, útil para soporte técnico con capturas de pantalla o documentos escaneados. La ventana de contexto no está confirmada, por lo que debe validarse antes de producción.
- Análisis de documentos con imagen: extracción de información de facturas, formularios o gráficos combinando el encoder de visión (mantenido en BF16) con el razonamiento del LLM.
- Asistentes de razonamiento en local: despliegue en una DGX Spark GB10 o RTX 5090 para tareas de razonamiento con etiquetas think sin depender de API externa, aprovechando los 24,58 GiB de pesos en GPU.
- Generación de código asistida por imagen: a partir de diagramas de arquitectura o capturas de errores, el modelo puede razonar y proponer código; el soporte de tool calling debe verificarse en el modelo base.
- Procesamiento multilingüe en inglés y chino: aplicaciones de traducción, resumen o Q&A sobre contenido mixto en ambos idiomas.
- Investigación sobre cuantización NVFP4: este checkpoint sirve como referencia reproducible para evaluar el impacto de la cuantización W4A16 per-expert en calidad (SQNR 20,479 dB) frente al BF16 original.
- Despliegue en entornos con memoria unificada: al separar los pesos de GPU (24,58 GiB) de los embeddings PLE en RAM (19,07 GiB), encaja en plataformas como GB10 con 120 GB unificados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de calidad cuantitativa es el SQNR medio de los expertos cuantizados: 20,479 dB.

## Requisitos de hardware

- VRAM estimada para inferencia: 24,58 GiB de pesos en GPU más 19,07 GiB de embeddings PLE en RAM o memoria unificada (43,66 GiB totales en safetensors).
- GPU recomendadas: NVIDIA DGX Spark GB10 (120 GB memoria unificada) con contenedor `myllmbox/qwen4-35b-a3b-vllm:v1.2` (base `f247de72b`); RTX 5090 de 32 GB; configuraciones de 2× 24 GB.
- Cabe en GPU consumer: sí, en RTX 5090 (32 GB) siempre que los PLE se ubiquen en RAM del sistema; en GPUs de 24 GB requiere reparto entre dos tarjetas.
- Opciones de despliegue: vLLM (librería declarada), con soporte de compressed-tensors NVFP4; también mencionado Humming y Marlin Blackwell.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| `ukisai/Swift-Qwen4-35B-A3B` (BF16) | 35B / 3B activos | no disponible | BF16, 105,84 GiB totales | Apache-2.0 | Referencia de calidad; requiere 2× 80 GB H100/A100 |
| `IteraCompute/Swift-Qwen4-35B-A3B-NVFP4` | 35B / 3B activos | no disponible | NVFP4 stacked 3D FusedMoE | Apache-2.0 | Variante apilada; loader distinto |
| `IteraCompute/Swift-Qwen4-35B-A3B-MXFP4` | 35B / 3B activos | no disponible | MXFP4 | Apache-2.0 | Variante MXFP4 |
| `IteraCompute/Swift-Qwen4-35B-A3B-NVFP4-Unfolded` (este) | 35B / 3B activos | no disponible | NVFP4 W4A16 per-expert + FP8 PLE | Apache-2.0 | 24,58 GiB GPU, SQNR 20,479 dB |

## Limitaciones y advertencias

- El recuento de parámetros (35B totales / 3B activos) proviene del nombre del modelo y está marcado como no verificado; no debe usarse para inferir tamaño de pesos ni VRAM.
- El SQNR de 20,479 dB indica pérdida de precisión en los expertos MoE; el impacto en benchmarks reales no está medido.
- Los embeddings PLE (19,07 GiB) se mantienen en FP8 y deben residir en RAM o memoria unificada, lo que condiciona el hardware de despliegue.
- La compatibilidad está orientada a versiones concretas de vLLM (`f247de72b`) y al contenedor `myllmbox/qwen4-35b-a3b-vllm:v1.2`; otras versiones pueden requerir ajustes en el loader.
- La longitud de contexto no está documentada en la información disponible.
- Los idiomas soportados son inglés, chino y multilingüe genérico; el rendimiento en castellano no está verificado.
- Riesgo de alucinación y sesgos propios del modelo base: no documentados en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `ukisai/Swift-Qwen4-35B-A3B`.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto recién publicado sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/Swift-Qwen4-35B-A3B-NVFP4-Unfolded
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante NVFP4 apilada: https://huggingface.co/IteraCompute/Swift-Qwen4-35B-A3B-NVFP4
- Variante MXFP4: https://huggingface.co/IteraCompute/Swift-Qwen4-35B-A3B-MXFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
