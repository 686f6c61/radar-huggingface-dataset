# IteraCompute/Muse-Glimmer-1.5-30B-Uncensored-MXFP4

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-MXFP4 es una cuantización de precisión reducida del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicada por IteraCompute. Se trata de un modelo de lenguaje y visión de 29,6 mil millones de parámetros que combina un codificador visual ViT-G/14 de aproximadamente 1,8 mil millones de parámetros con un decodificador híbrido de 52 capas y un contexto declarado de más de 1 millón de tokens. El pipeline declarado es image-text-to-text, por lo que acepta entradas de texto e imagen y genera texto.

La contribución principal de esta variante es el formato de cuantización OCP MXFP4 (E2M1 con escala compartida E8M0 por bloques de 32 elementos, empaquetado en uint8) implementado mediante compressed-tensors. Según la model card, el artefacto pasa de 55,46 GiB en BF16 a 21,04 GiB (22,59 GB en 6 shards), una reducción del 62,1 %, lo que permite ejecutar el modelo en una única GPU de 24 GB (RTX 4090 o L4) o de 32 GB (RTX 5090 Blackwell). El modelo base declara licencia Apache 2.0 y soporte para inglés y chino.

Es relevante porque, según el autor, no existían builds previos en OCP MXFP4 para este modelo base, y porque mantiene en BF16 nativo el torre de visión completo, los conectores vision_adapter y vision_projection, los embeddings de 202.048 tokens, el lm_head y todas las normalizaciones, cuantizando únicamente 416 matrices lineales del decodificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM): codificador visual ViT-G/14 (~1,8B, 50 capas, width 1536) + decodificador híbrido de 52 capas con atención local SWA de 2048 y global, gate_proj en self_attn, final_logit_softcapping=20.0 |
| Parametros totales | 29,6B (según model card del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1M+ tokens declarados (ejemplo de despliegue con --max-model-len 131072) |
| Tipos de cuantizacion | OCP MXFP4 (E2M1 + bloque 32 con exponente compartido E8M0, uint8 empaquetado); W4A16 con compressed-tensors; capas de visión, conectores, embeddings, lm_head y normas en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (6 shards, 22,59 GB), compatible con compressed-tensors y vLLM |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MuseGlimmerForConditionalGeneration (tipo muse_glimmer). El decodificador tiene hidden_size de 6656, intermediate_size de 19968, 32 cabezas de consulta y 2 cabezas KV (GQA), y repite un patrón de capas [Local 2048 SWA, Local, Local, Global] a lo largo de sus 52 capas. El vocabulario es de 202.048 tokens y se aplica un softcapping de logits de 20.0, pensado para estabilizar la generación en contextos largos. La torre de visión es un ViT-G/14 de 50 capas con width 1536 y fc1 de 8960, conectada al decodificador mediante un vision_adapter (fc1/fc2 de 6144x4096) y una vision_projection (6656x4096).

La cuantización de IteraCompute aplica MXFP4 a 416 matrices lineales densas del decodificador (12,45 GiB empaquetados), todas con dimensiones múltiplos de 64 para evitar padding bajo group_size=32. El resto del modelo (8,59 GiB: visión, conectores, embeddings, lm_head, QK-norms y LayerNorms) permanece en BF16. El autor reporta un SQNR de reconstrucción medido de 18,855 dB (mínimo 17,18 dB, RMSE equivalente del 11,41 %) sobre 1.852 tensores de salida frente al checkpoint BF16. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto multimodal: acepta texto e imágenes y produce texto (pipeline image-text-to-text).
- Comprensión de imágenes mediante el codificador ViT-G/14 y los conectores vision_adapter y vision_projection.
- Contexto largo de más de 1 millón de tokens declarados, con atención híbrida SWA/global para gestionar secuencias extensas.
- Razonamiento y generación de código: capacidades típicas de un modelo de 29,6B, aunque no hay benchmarks publicados que las cuantifiquen.
- Multilingüe limitado a inglés y chino según la etiqueta de idiomas.
- Variante "Uncensored": el modelo base está publicado bajo esa denominación, lo que implica un ajuste orientado a reducir rechazos; no se detallan metodologías.
- No se declara soporte explícito de tool calling, function calling ni modo de razonamiento con etiquetas think en la información disponible.

## Casos de uso

- Análisis de documentos con imágenes y texto largo: el contexto de 1M+ tokens permite procesar informes extensos con figuras, tablas escaneadas o capturas, manteniendo la coherencia entre el texto y las imágenes a lo largo de toda la secuencia.
- Asistentes de accesibilidad visual: descripción de escenas, lectura de pantallas o interpretación de diagramas en tiempo real sobre una GPU de 24 GB, gracias al peso cuantizado de 21,04 GiB.
- Atención al cliente multimodal: gestión de conversaciones multi-turno donde el usuario adjunta capturas o fotos de productos, con el modelo respondiendo en inglés o chino.
- Extracción de información de formularios y facturas: el modelo puede recibir imágenes de documentos y devolver campos estructurados; la torre de visión en BF16 nativo preserva la fidelidad en la lectura de texto en imagen.
- Generación de código asistida por capturas: a partir de una imagen de una interfaz o de un error en pantalla, el modelo puede proponer código o explicar el fallo, integrándose en flujos de desarrollo.
- Prototipado en estaciones de trabajo con una sola GPU: investigadores que quieran evaluar un VLM de 29,6B con contexto largo sin acceso a H100 o A100 pueden desplegarlo en RTX 4090, L4 o RTX 5090 mediante vLLM.
- Servicio de inferencia en producción con vLLM: el formato compressed-tensors y el soporte de Marlin FP4 en vLLM permiten servir el modelo con --max-model-len 131072 y gpu-memory-utilization 0.92 en una única GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El model-index del autor declara una entrada para Muse-Glimmer-1.5-30B-Uncensored-MXFP4 con la lista de resultados vacía. El único dato cuantitativo de calidad es el SQNR de reconstrucción de pesos medido por el autor: 18,855 dB de media (mínimo 17,18 dB, RMSE equivalente del 11,41 %) sobre 1.852 tensores de salida frente al checkpoint BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto de pesos ocupa 21,04 GiB (22,59 GB); con overhead de activaciones y caché KV para contexto largo, el autor indica un mínimo de una GPU de 24 GB (RTX 4090 o L4) o de 32 GB (RTX 5090 Blackwell o AMD ROCm).
- GPU recomendadas: NVIDIA Blackwell (RTX 5090, B200) para aceleración nativa MXFP4/Marlin FP4; AMD MI300X o MI350 con ROCm; también funciona en RTX 4090 y L4 con 24 GB.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 5090 (32 GB). En BF16 el modelo base requeriría 2x 48 GB o 1x 80 GB (H100/A100).
- Opciones de despliegue: vLLM (>=0.8.5) con compressed-tensors y transformers (>=4.51.0); el ejemplo de la model card usa vllm serve con --dtype bfloat16, --max-model-len 131072 y --gpu-memory-utilization 0.92. No se menciona soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Muse-Glimmer-1.5-30B-Uncensored-MXFP4 | 29,6B (VLM) | 1M+ | OCP MXFP4 (compressed-tensors), 21,04 GiB | apache-2.0 | Hugging Face, vLLM, transformers |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (BF16) | 29,6B (VLM) | 1M+ | BF16 nativo, 55,46 GiB | apache-2.0 | Hugging Face, requiere 80 GB o 2x48 GB |
| IteraCompute/Muse-Glimmer-1.5-30B-Uncensored-NVFP4 | 29,6B (VLM) | 1M+ | NVFP4 (compressed-tensors) | apache-2.0 | Hugging Face, orientado a Blackwell |

No se dispone de datos de benchmarks que permitan comparar el rendimiento efectivo frente a estos u otros modelos de la misma categoría.

## Limitaciones y advertencias

- La cuantización MXFP4 introduce pérdida de precisión: el autor reporta un SQNR de reconstrucción de 18,855 dB y un RMSE equivalente del 11,41 %, lo que puede degradar tareas sensibles como matemáticas precisas o generación de código complejo.
- El modelo base está etiquetado como "Uncensored", lo que implica un ajuste para reducir rechazos; en producción conviene evaluar el riesgo de contenido inapropiado o de respuestas ante solicitudes sensibles.
- Idiomas soportados únicamente inglés y chino; no hay evidencia de rendimiento en castellano.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay benchmarks publicados que cuantifiquen la fiabilidad.
- El contexto declarado de 1M+ tokens no está respaldado por benchmarks de recuperación en contexto largo; el ejemplo de despliegue usa 131.072 tokens.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus ajustes pueden tener condiciones adicionales no detalladas en la información disponible.
- El soporte de hardware está orientado a NVIDIA Blackwell y AMD ROCm; en GPUs más antiguas el rendimiento de la cuantización MXFP4 puede no aprovecharse de forma nativa.
- No se declara soporte de tool calling ni de modo de razonamiento explícito, lo que limita su uso en pipelines de agentes sin capas adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Muse-Glimmer-1.5-30B-Uncensored-MXFP4
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Edición NVFP4: https://huggingface.co/IteraCompute/Muse-Glimmer-1.5-30B-Uncensored-NVFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Sitio de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Notebook de reproducción en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/35_colab_muse_glimmer_1_5_30b_uncensored_nvfp4_mxfp4.ipynb
