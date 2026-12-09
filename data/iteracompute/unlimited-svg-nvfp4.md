# IteraCompute/Unlimited-SVG-NVFP4

## Resumen

Unlimited-SVG-NVFP4 es una cuantización de precisión mixta del modelo baidu/Unlimited-SVG, publicada por IteraCompute. El modelo base es un sistema multimodal de imagen a SVG construido sobre la arquitectura DeepSeek-VL2 / DeepSeek-OCR, con un encoder visual DeepEncoder (CLIP-L-14-224 + SAM-ViT-B) que procesa imágenes de hasta 2048×2048 y las proyecta en 1.024 tokens visuales, y un decoder de lenguaje de tipo MoE que genera documentos SVG estructurados de más de 10.000 tokens. El checkpoint completo tiene 3.336.106.240 parámetros totales, con aproximadamente 0,5B de parámetros activos por token.

La contribución de IteraCompute es una compresión de pesos del 52,7 % (de 6,21 GiB en BF16 a 2,94 GiB) mediante cuantización NVFP4 W4A16 con la librería compressed-tensors, pensada para desplegar el modelo en GPUs NVIDIA Blackwell de gama consumer (RTX 5070, 5080 y 5090) con 6-12 GB de VRAM. Se cuantizan únicamente las matrices FFN y de expertos enrutados (2.115 matrices, incluyendo la MLP densa de la capa 0 y 11 capas MoE con 64 expertos cada una y 3 proyecciones), manteniendo en BF16 nativo el encoder visual completo, la autoatención, los expertos compartidos, los routers, los embeddings y las normas.

El modelo es relevante porque demuestra que es posible ejecutar un generador multimodal de SVG de largo horizonte en hardware de consumo, con una fidelidad de cuantización medida de 20,441 dB de SQNR medio en los expertos MoE, y con licencia MIT tanto en el modelo base como en la cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (DeepSeek-VL2 / DeepSeek-OCR): encoder visual DeepEncoder (CLIP-L-14-224 + SAM-ViT-B + MlpProjector) + decoder de lenguaje MoE con 12 capas y 64 expertos enrutados por capa |
| Parámetros totales | 3.336.106.240 |
| Parámetros activos | ~0,5B por token (MoE) |
| Longitud de contexto | 32K (según la model card, con KV cache de 32K) |
| Tipos de cuantización | NVFP4 E2M1 W4A16 con group_size=16 y escalas FP8-E4M3 por bloque; tensores protegidos en BF16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), 1 shard, 3,2 GB de repo |

## Arquitectura y entrenamiento

El modelo base baidu/Unlimited-SVG sigue la familia DeepSeek-VL2 / DeepSeek-OCR. El pipeline multimodal consta de un DeepEncoder que combina CLIP-L-14-224 y SAM-ViT-B (este último con resolución espacial de 1024×1024 para codificar trazos y texto) y un proyector MLP que reduce la representación visual a 1.024 tokens. El decoder es un transformer MoE de 12 capas con 64 expertos enrutados por capa, expertos compartidos y routers, con aproximadamente 0,5B de parámetros activos por token sobre 3,34B totales. El procesador de imagen opera a 2048×2048 con BASE_SIZE=2048, IMAGE_SIZE=2048 y CROP_MODE=False.

La cuantización de IteraCompute aplica NVFP4 E2M1 con group_size=16 y escalas FP8-E4M3 por bloque a las 2.115 matrices FFN y de expertos enrutados (MLP densa de la capa 0 más 11 capas MoE × 64 expertos × 3 proyecciones), con una weight_global_scale compartida y alineada con vLLM para cada par (gate_proj, up_proj). Se mantienen en BF16 nativo, byte a byte, el DeepEncoder completo (vision_model, sam_model, projector), los 12 bloques de autoatención, los 11 expertos compartidos, los routers MoE, embed_tokens, lm_head y las normas; en total 1,65 GiB de tensores protegidos frente a 1,28 GiB de tensores cuantizados. La build se generó desde el commit fijado b639846504cd82058351bd2db65da17c4a848b6c del modelo base, con SHA256SUMS y quantization-run.json publicados. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de documentos SVG estructurados de más de 10.000 tokens a partir de imágenes de entrada (image-to-SVG).
- Comprensión de imágenes de alta resolución (hasta 2048×2048) con codificación de trazos finos, tipografía pequeña y coordenadas exactas.
- Razonamiento visual y reconstrucción vectorial de diagramas, ilustraciones y documentos.
- Generación de texto multimodal (pipeline image-text-to-text).
- Soporte bilingüe inglés y chino.
- Capacidad de mantener coherencia de largo horizonte en secuencias SVG de 10K-30K tokens gracias al contexto de 32K.
- No se ha documentado soporte de tool calling, function calling ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Vectorización automática de logotipos e ilustraciones: el modelo recibe una imagen raster y genera el SVG correspondiente, adecuado para pipelines de diseño gráfico que necesitan activos vectoriales editables.
- Digitalización de diagramas técnicos y esquemáticos: con el DeepEncoder a 2048×2048 puede capturar trazos finos y texto pequeño, útil para convertir planos o esquemas en SVG estructurados.
- Reconstrucción de gráficos y tablas de documentos escaneados: la combinación de SAM-ViT-B y CLIP-L permite separar elementos textuales y geométricos y emitir coordenadas precisas.
- Generación de iconografía para interfaces: el modelo produce SVG de tamaño moderado que se integran directamente en sistemas de diseño y repositorios de componentes.
- Procesamiento por lotes en infraestructura de bajo coste: con 2,94 GiB de pesos cabe en GPUs consumer Blackwell de 6-8 GB, lo que permite desplegar el servicio en estaciones de trabajo sin GPUs de centro de datos.
- Investigación en cuantización de modelos multimodales: el checkpoint sirve como referencia reproducible (SHA256SUMS, quantization-run.json y scripts abiertos) para estudiar el impacto de NVFP4 en la fidelidad de expertos MoE.
- Automatización de conversión de material gráfico heredado: digitalización de archivos de imagen antiguos a formato vectorial para archivos y bibliotecas.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| SQNR medio en expertos MoE | 20,441 dB |
| RMSE aproximado en expertos MoE | ~9,51 % |
| Matrices cuantizadas | 2.115 (FFN + expertos enrutados) |
| Reducción de memoria de pesos | 52,7 % (6,21 GiB → 2,94 GiB) |
| Tensores en BF16 protegidos | 1,65 GiB |
| Tensores NVFP4 + escalas | 1,28 GiB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,94 GiB de pesos en NVFP4; con KV cache de 32K se recomienda un tier de 6-8 GB en GPUs Blackwell.
- GPUs recomendadas: NVIDIA Blackwell consumer (RTX 5070, RTX 5080, RTX 5090) y profesionales (RTX PRO 6000, B200). El formato NVFP4 requiere soporte Blackwell.
- Cabe en GPU consumer: sí, en RTX 5070, 5080 y 5090. Para GPUs Ampere, Ada o Hopper se ofrece la variante MXFP4 del mismo autor (IteraCompute/Unlimited-SVG-MXFP4), que cubre RTX 3090, 4080, 4090, A100, H100 con Marlin W4A16 y AMD ROCm.
- Opciones de despliegue: vLLM con soporte NVFP4A16 y compressed-tensors; el procesador debe configurarse con BASE_SIZE=2048, IMAGE_SIZE=2048 y CROP_MODE=False.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Unlimited-SVG-NVFP4 | 3,34B totales (~0,5B activos) | 32K | NVFP4 W4A16 | MIT | Hugging Face |
| baidu/Unlimited-SVG (BF16) | 3,34B totales (~0,5B activos) | 32K | BF16 | MIT | Hugging Face |
| IteraCompute/Unlimited-SVG-MXFP4 | 3,34B totales (~0,5B activos) | 32K | MXFP4 W4A16 | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de image-to-SVG en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se ha validado el rendimiento en castellano ni en otras lenguas.
- Riesgo de alucinación en la reconstrucción vectorial: el modelo puede generar trazos o coordenadas inexistentes en la imagen de entrada, especialmente en ilustraciones complejas.
- La cuantización NVFP4 introduce un error medido de ~9,51 % RMSE en los expertos MoE; aunque los tensores críticos (encoder visual, atención, routers) se mantienen en BF16, puede haber degradación en tareas muy sensibles a la precisión numérica.
- Dependencia de hardware Blackwell: el formato NVFP4 no es compatible con GPUs Ampere, Ada u Hopper; para esos entornos debe usarse la variante MXFP4.
- El modelo está especializado en image-to-SVG; no es un modelo de propósito general y su rendimiento en otras tareas multimodales no está documentado.
- No se han publicado evaluaciones de sesgo ni de seguridad en la información disponible.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del modelo base baidu/Unlimited-SVG y de los componentes CLIP y SAM incluidos.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que la validación por parte de la comunidad es aún inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Unlimited-SVG-NVFP4
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Variante MXFP4: https://huggingface.co/IteraCompute/Unlimited-SVG-MXFP4
- Toolkit de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Sitio del autor: https://iteracompute.com/
