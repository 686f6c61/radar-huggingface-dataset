# IteraCompute/Muse-Glimmer-1.5-30B-MXFP4

## Resumen

Muse-Glimmer-1.5-30B-MXFP4 es una cuantizacion en formato OCP MXFP4 (W4A16, bloques de 32 con exponente compartido E8M0) del modelo multimodal Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, publicada por IteraCompute. Se trata de un VLM de 29.6B parametros que combina un codificador visual ViT-G/14 de aproximadamente 1.8B con un decodificador hibrido de 52 capas disenado para contexto de 1M+ tokens.

Su relevancia radica en la reduccion del peso: pasa de 55.46 GiB en BF16 a 21.04 GiB (-62.1%), lo que permite ejecutarlo en una unica GPU de 24 GB (RTX 4090 o L4) o de 32 GB (RTX 5090). La cuantizacion preserva en BF16 el vision tower, los adaptadores y proyecciones visuales, los embeddings de 202K, el lm_head y todas las normas, aplicando FP4 solo a las 416 matrices lineales del decodificador.

La ficha corresponde a un artefacto publicado en diciembre de 2026, sin descargas ni likes registrados en el momento de la consulta, compatible con vLLM y Transformers y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido multimodal (MuseGlimmerForConditionalGeneration, `muse_glimmer`): ViT-G/14 + decodificador de 52 capas con atencion local SWA y global |
| Parametros totales | 29.6B (segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1M+ tokens (soporte declarado); ejemplo de despliegue con `--max-model-len 131072` |
| Tipos de cuantizacion | MXFP4 W4A16 con `compressed-tensors` (E2M1 + escala E8M0 por grupo de 32); capas criticas en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 shards, 22.59 GB) |

## Arquitectura y entrenamiento

El modelo empareja un codificador visual ViT-G/14 de aproximadamente 1.8B parametros (50 capas, ancho 1536, fc1 de 8960) con un decodificador de 52 capas (hidden_size 6656, intermediate_size 19968, 32 cabezas Q y 2 cabezas KV). El decodificador alterna capas locales con ventana deslizante de 2048 tokens y capas globales siguiendo el patron [Local, Local, Local, Global], incorpora `self_attn.gate_proj` y aplica `final_logit_softcapping=20.0`. El vocabulario es de 202,048 tokens.

El proceso de cuantizacion de IteraCompute mantiene en BF16 completo el vision tower, `vision_adapter.fc1`/`fc2` (6144→4096→4096), `vision_projection` (4096→6656), los embeddings, el lm_head y las QK/RMS norms, cuantizando unicamente las 416 matrices lineales del decodificador. La SQNR de reconstruccion medida es de 18.855 dB (minimo 17.18 dB, RMSE equivalente 11.41%). No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si se aplico RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Comprension de imagenes mediante el codificador ViT-G/14.
- Contexto largo de 1M+ tokens, adecuado para documentos extensos y multiples imagenes.
- Soporte multilingue limitado a ingles y chino.
- Capacidad conversacional multi-turno.
- Integracion con vLLM y Transformers.
- No se menciona soporte explicito de tool calling, function calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos con imagenes: el contexto de 1M+ tokens permite procesar informes, contratos o manuales tecnicos con figuras y tablas en una sola pasada sin fragmentacion.
- Atencion al cliente multimodal: gestion de conversaciones multi-turno donde el usuario adjunta capturas, recibos o fotografias, con la ventana larga manteniendo el historial completo de la sesion.
- Extraccion de informacion de formularios y facturas: el modelo puede transcribir y estructurar datos a partir de imagenes escaneadas, aprovechando el codificador visual en BF16 sin perdida de precision.
- Asistencia en escritorio local: el peso de 21.04 GiB permite desplegarlo en una RTX 4090 o RTX 5090 para aplicaciones de escritorio con privacidad de datos, como el IteraBot Desktop mencionado por el autor.
- Analisis de imagenes medicas o tecnicas en entornos con GPU unica: la reduccion de VRAM facilita el despliegue en estaciones de trabajo con una sola GPU de 24 GB.
- Generacion de descripciones y alt-text a escala: procesamiento por lotes de imagenes para accesibilidad o catalogos, con el modelo servido mediante vLLM en configuracion Marlin FP4.
- Investigacion en cuantizacion: el artefacto sirve como referencia para evaluar el impacto de MXFP4 en tareas multimodales frente al modelo base en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card aparece con `results: []`.

El unico dato numerico de calidad reportado es la SQNR de reconstruccion de pesos: 18.855 dB (minimo 17.18 dB, RMSE equivalente 11.41%), medida sobre 1,852 tensores de salida frente al modelo base `meta-models/Muse-Glimmer-1.5-30B@4bc2b405`.

## Requisitos de hardware

- VRAM en inferencia: 21.04 GiB de pesos (22.59 GB en disco, 6 shards). Con overhead de KV cache y activaciones, encaja en una GPU de 24 GB con `--gpu-memory-utilization 0.92` y `--max-model-len 131072`.
- GPU recomendadas: RTX 4090 (24 GB), L4 (24 GB), RTX 5090 (32 GB, con soporte nativo MXFP4 en Blackwell), B200, MI300X y MI350 (ROCm).
- El modelo base en BF16 requeria 2x 48 GB o 1x 80 GB (H100/A100); la cuantizacion reduce el minimo a una unica GPU de 24 GB.
- Opciones de despliegue: vLLM (>=0.8.5, con Marlin FP4), Transformers (>=4.51.0) con `compressed-tensors`, y `AutoModelForImageTextToText`/`AutoProcessor`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Muse-Glimmer-1.5-30B-MXFP4 | 29.6B | 1M+ | MXFP4 (compressed-tensors) | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | 29.6B | 1M+ | BF16 | Apache 2.0 | Hugging Face |
| IteraCompute/Muse-Glimmer-1.5-30B-NVFP4 | 29.6B | 1M+ | NVFP4 | Apache 2.0 | Hugging Face |

La comparativa con modelos de otras familias (por ejemplo, VLMs de tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion MXFP4 introduce perdida de precision en las matrices del decodificador; la SQNR de 18.855 dB implica un RMSE equivalente del 11.41%, con impacto potencial en tareas sensibles a precision numerica.
- Solo se declaran ingles y chino como idiomas soportados; el rendimiento en castellano no esta documentado.
- No hay benchmarks publicados que validen el rendimiento de la version cuantizada frente al modelo base en tareas reales; las metricas disponibles son unicamente de reconstruccion de pesos.
- El artefacto no registra descargas ni likes en el momento de la consulta, lo que limita la evidencia de uso en produccion.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B` por si impone condiciones adicionales.
- El soporte nativo de MXFP4 depende del hardware (Blackwell, ROCm); en GPUs Ampere o Ada se recurre a kernels de emulacion como Marlin FP4, con posible penalizacion de rendimiento.
- No se documenta soporte de tool calling ni de agentes multi-paso, por lo que su uso en pipelines agenticos requiere validacion previa.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Muse-Glimmer-1.5-30B-MXFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Edicion NVFP4: https://huggingface.co/IteraCompute/Muse-Glimmer-1.5-30B-NVFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Notebook de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/34_colab_muse_glimmer_1_5_30b_nvfp4_mxfp4.ipynb
