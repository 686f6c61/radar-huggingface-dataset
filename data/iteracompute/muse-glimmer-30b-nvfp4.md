# IteraCompute/Muse-Glimmer-30B-NVFP4

## Resumen

Muse-Glimmer-30B-NVFP4 es una cuantizacion en NVFP4 (W4A16) del modelo multimodal Muse-Glimmer-30B, desarrollado por Meta Models y cuantizado por IteraCompute. Se trata de un modelo de vision-lenguaje (VLM) de 30.000 millones de parametros con arquitectura de codificador de percepcion ViT de 50 capas y un decodificador hibrido de 52 capas con atencion de ventana deslizante (sliding window) y contexto largo de 128K+ tokens. El modelo original esta orientado a tareas agenticas multimodales y conversacionales, y esta disponible bajo licencia Apache 2.0.

La relevancia de esta variante radica en que reduce el peso de los archivos de 55,46 GiB (BF16) a 21,77 GiB (-60,7%), lo que permite ejecutar el modelo en una unica GPU de 24 GB (RTX 4090, RTX 3090, L4) o 32 GB (RTX 5090), cuando el modelo en precision nativa requiere 80 GB (H100/A100). La cuantizacion emplea compressed-tensors con formato NVFP4 de dos niveles (E2M1 con escala de grupo de 16, escala de bloque FP8 E4M3 y escala global FP32) y preserva en BF16 nativo la torre de vision, los adaptadores y proyecciones, los embeddings de vocabulario (202K) y el lm_head.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM con Perception Encoder ViT de 50 capas y decodificador hibrido de 52 capas (sliding window + global), atencion 32Q/2KV, head_dim 128 |
| Parametros totales | 30.000 millones (segun nombre del modelo y model card; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K+ tokens (configurado a 32768 en el ejemplo de vLLM) |
| Tipos de cuantizacion | NVFP4 W4A16 (compressed-tensors, two-level E2M1, grupo 16, FP8 E4M3 block scale, FP32 global scale); 416 matrices lineales cuantizadas; componentes criticos en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, 5 shards, 23,4 GB) |

## Arquitectura y entrenamiento

El modelo combina un codificador visual de 50 capas (hidden_size 1536, intermediate_size 8960) con un decodificador de lenguaje hibrido de 52 capas (hidden_size 6656, intermediate_size 19968, 32 cabezas Q y 2 cabezas KV, head_dim 128) que alterna atencion de ventana deslizante (sliding_window 2048) con atencion global. Incluye una puerta de salida de atencion (self_attn.gate_proj), logit softcapping final de 20,0 y un vocabulario de 202.048 tokens. La arquitectura es de tipo MuseGlimmerForConditionalGeneration.

La cuantizacion de IteraCompute comprime los 416 proyectores lineales del decodificador (q_proj, k_proj, v_proj, o_proj, gate_proj, mlp gate/up/down) a NVFP4, manteniendo en BF16 nativo la torre de vision completa, el vision_adapter (fc1/fc2), el vision_projection, los embeddings de 202K tokens, el lm_head y las RMSNorm. La fidelidad de reconstruccion de pesos medida es de 20,464 dB SQNR medio (RMSE equivalente 9,48%). No se dispone de informacion sobre los datos de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto multimodal: procesamiento de imagenes y texto (pipeline image-text-to-text).
- Razonamiento y conversacion multi-turno con contexto largo (128K+ tokens).
- Vision-lenguaje: comprension de imagenes mediante codificador ViT de 50 capas.
- Capacidades agenticas y de razonamiento multi-paso (el modelo original se describe como Agentic VLM).
- Soporte multilingue en ingles y chino.
- Capacidad de thinking mode (el modelo base se denomina Muse-Glimmer; no se detalla en la informacion disponible).
- Compatibilidad con vLLM y transformers para despliegue.

## Casos de uso

- Atencion al cliente multimodal automatizada: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas de pantalla, fotos de productos) gracias a su ventana de 128K+ tokens y a su torre de vision integrada.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, tickets o formularios escaneados combinando percepcion visual y generacion de texto en ingles o chino.
- Agentes de automatizacion con razonamiento multi-paso: el modelo base esta orientado a tareas agenticas, por lo que puede encadenar acciones basadas en observaciones visuales y textuales.
- Asistentes de accesibilidad: descripcion y respuesta a contenido visual en tiempo real en aplicaciones de escritorio o movil con GPUs de consumo (24-32 GB).
- Generacion de codigo asistida por captura de pantalla: el modelo puede interpretar interfaces de usuario o diagramas y generar codigo o explicaciones tecnicas.
- Despliegue en servidores de bajo coste: al caber en una GPU L4 (24 GB), es adecuado para entornos de inferencia con presupuesto limitado que necesiten un VLM de 30B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara un model-index con la lista de resultados vacia (`results: []`). Como metrica de fidelidad de cuantizacion, la model card reporta un SQNR de reconstruccion de pesos de 20,464 dB de media (minimo 20,43 dB, RMSE equivalente 9,48%) sobre 2.268 tensores de salida.

## Requisitos de hardware

- VRAM estimada para inferencia: 21,77 GiB de pesos (23,4 GB en 5 shards); con overhead de runtime y KV cache, aproximadamente 22-24 GB para contexto moderado (32K).
- GPU recomendadas: 1x RTX 4090 (24 GB), RTX 3090 (24 GB), L4 (24 GB) o RTX 5090 (32 GB) para inferencia single-GPU; H100/A100 (80 GB) para el modelo BF16 nativo.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y RTX 5090.
- Opciones de despliegue: vLLM (>=0.8.5) con compressed-tensors y Marlin FP4 kernels; transformers (>=4.51.0); no se menciona soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-NVFP4 (este) | 30B | 128K+ | NVFP4 W4A16 | Apache 2.0 | Hugging Face, 17 descargas |
| Muse-Glimmer-30B (BF16, base) | 30B | 128K+ | BF16 | Apache 2.0 | Hugging Face (meta-models) |
| Muse-Glimmer-30B-MXFP4 (IteraCompute) | 30B | 128K+ | MXFP4 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo con otros VLM de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada, aunque al estar entrenado solo en ingles y chino puede tener sesgos culturales y linguisticos en otros idiomas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de fidelidad factua.
- Limitaciones de contexto: aunque soporta 128K+ tokens, el ejemplo de despliegue en vLLM limita a 32768 tokens; en GPUs de 24 GB, el contexto maximo practico dependera del KV cache disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base y las condiciones de la cuantizacion.
- Caveats de produccion: la cuantizacion NVFP4 es de tipo W4A16 (pesos FP4, activaciones BF16), lo que puede degradar ligeramente la precision en tareas sensibles; el SQNR de 20,46 dB indica una reconstruccion razonable pero no lossless. No se ha verificado el soporte completo de todos los kernels en todas las GPUs Ampere/Ada/Hopper/Blackwell.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Muse-Glimmer-30B-NVFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Coleccion IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Sitio de IteraCompute: https://iteracompute.com/models/
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Edicion MXFP4: https://huggingface.co/IteraCompute/Muse-Glimmer-30B-MXFP4
- Colab de reproduccion: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/40_colab_muse_glimmer_30b_nvfp4_mxfp4.ipynb
