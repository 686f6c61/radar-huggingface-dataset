# IteraCompute/Muse-Glimmer-1.5-30B-MXFP4

## Resumen

Muse-Glimmer-1.5-30B-MXFP4 es una cuantización en formato OCP MXFP4 del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B` (Muse-Glimmer 1.5-30B), de aproximadamente 29.600 millones de parámetros, desarrollada por IteraCompute sobre el modelo base de Meta Superintelligence Labs. Es un modelo visión-lenguaje (VLM) conversacional orientado a tareas de razonamiento multimodal con ventanas de contexto declaradas de más de un millón de tokens.

La relevancia de esta release concreta es de despliegue: aplica el estándar Open Compute MXFP4 (E2M1 con escalado compartido E8M0 por bloques de 32, empaquetado en uint8) mediante `compressed-tensors` a las 416 matrices lineales densas del decodificador, reduciendo el peso medido de 55,46 GiB en BF16 a 21,04 GiB (un -62,1 %). Esto permite servir el modelo en una única GPU de 24 GB (RTX 4090, L4) o de 32 GB (RTX 5090 o AMD ROCm MI300X/MI350), donde el BF16 original requería 2x48 GB o una H100/A100 de 80 GB.

La cuantización protege en BF16 el codificador visual ViT-G/14 (unos 1,8B), los adaptadores de visión (`vision_adapter`, `vision_projection`), los embeddings de 202.048 entradas, `lm_head` y todas las LayerNorms y QK-norms, lo que mantiene la fidelidad de la rama de imagen y la estabilidad del `final_logit_softcapping=20.0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder híbrido con atención local (SWA) y global alternada (patrón `[Local 2048 SWA, Local, Local, Global]` en 52 capas) más encoder visual ViT-G/14; clase `MuseGlimmerForConditionalGeneration` (`muse_glimmer`) |
| Parametros totales | ~29,6B (modelo base Muse-Glimmer-1.5-30B; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | Declarada de más de 1M de tokens; el ejemplo de servicio recomienda `max-model-len 131072` (128K) |
| Tipos de cuantizacion | OCP MXFP4 (E2M1, grupo 32 con exponente compartido E8M0, empaquetado uint8) en 416 matrices lineales del decodificador; BF16 nativo en visión, conectores, embeddings, `lm_head` y norms |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`compressed-tensors`), 6 shards, ~22,6 GB / 21,04 GiB |

Dimensiones técnicas del decodificador: `hidden_size=6656`, `intermediate_size=19968`, 32 cabezas de query y 2 de KV (GQA), `self_attn.gate_proj`, vocabulario de 202.048 tokens, `final_logit_softcapping=20.0`. Encoder visual: ~1,8B parámetros, 50 capas, `width=1536`, `fc1=8960`, `vision_adapter` 6144->4096->4096, `vision_projection` 4096->6656.

## Arquitectura y entrenamiento

El modelo es un transformer multimodal denso que combina un encoder de percepción ViT-G/14 de 50 capas y unos 1,8B de parámetros con un decodificador de 52 capas. La atención no es uniforme: las capas repiten el patrón `[Local 2048 SWA, Local, Local, Global]`, es decir, tres capas con ventana deslizante de 2048 tokens por cada capa de atención global, lo que amortiza el coste cuadrático de la atención global y hace viable el contexto declarado de más de 1M de tokens. La atención usa 32 cabezas de query y 2 de KV, con una proyección extra de gate en la atención (`self_attn.gate_proj`), y el cierre del cálculo de logits aplica softcapping a 20.0.

Se dispone de información muy limitada sobre el entrenamiento original: la model card de esta cuantización no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La intervención de IteraCompute sobre `meta-models/Muse-Glimmer-1.5-30B` (revisión `4bc2b405`) es exclusivamente de cuantización: las 416 matrices lineales cuantificables (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `self_attn.gate_proj`, `mlp.gate_proj/up_proj/down_proj`) cumplen `dim % 64 == 0`, lo que evita artefactos de padding bajo el escalado E8M0 de grupo 32. La reconstrucción de los pesos se auditó verificando SHA256SUMS y ausencia de NaN/Inf, y la model card reporta una SQNR de reconstrucción medida de 18,855 dB (mínimo 17,18 dB, RMSE equivalente del 11,41 %).

## Capacidades

- Generación de texto y razonamiento multimodal a partir de instrucciones que combinan imagen y texto (`image-text-to-text`).
- Comprensión de imagen mediante el encoder ViT-G/14 y los adaptadores 6144->4096->4096 y 4096->6656.
- Contexto extenso declarado de más de 1M de tokens para razonamiento sobre documentos e imágenes múltiples (el despliegue recomendado en `vLLM` limita a 128K por defecto en el ejemplo).
- Conversación multi-turno con soporte de plantilla conversacional.
- Bilingüe inglés y chino.
- Como el adaptador de servicio declara `endpoints_compatible`, el artefacto es servible mediante API estándar de `vLLM`.
- Tool calling / function calling y modo de razonamiento (thinking): no documentados en la información disponible para este modelo.

## Casos de uso

- Atención al cliente automatizada sobre conversaciones multi-turno: el modelo puede sostener hilos largos con histórico de contexto amplio y, si el ticket incluye capturas de pantalla o documentos escaneados, procesar la imagen además del texto.
- Análisis documental con OCR implícito y razonamiento largo: facturas, informes, contratos o tablas renderizadas como imagen; la combinación de encoder visual en BF16 con un contexto declarado de más de 1M de tokens permite procesar lotes de páginas en una sola pasada.
- Revisión visual de código y diagramas: interpretar diagramas de arquitectura, capturas de errores de compilación o esquemas y generar explicaciones o parches textuales, con la ventaja de que el decodificador cuantizado cabe en una RTX 4090 o L4 de 24 GB.
- Asistente de escritorio o local: el formato MXFP4 reduce el peso a 21,04 GiB, lo que permite servirlo en un portátil o estación con RTX 5090 de 32 GB o incluso con una GPU profesional de 24 GB, sin dependencia de API externa.
- Procesamiento masivo de datos multimodales (catalogación de productos, moderación de imágenes con descripción textual, anotación de datasets): el soporte de `vLLM` con Marlin FP4 y la compatibilidad ROCm permiten desplegarlo en clústeres con MI300X/MI350 o Blackwell y obtener mayor throughput por GPU que con BF16.
- Soporte en aplicaciones bilingües inglés/chino: la combinación de ambos idiomas cubre e-commerce transfronterizo o atención al cliente para mercados asiáticos, con la salvedad de que no hay soporte documentado de español.
- Investigación sobre cuantización FP4: el modelo sirve como referencia reproducible (hay notebook de Colab) para evaluar calidad de MXFP4 con grupo 32 frente a NVFP4 y BF16 en tareas de visión-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El `model-index` de la model card declara una entrada vacía (`results: []`).

El único dato cuantitativo de calidad publicado es la fidelidad de reconstrucción de los pesos: SQNR MSE de 18,855 dB (mínimo 17,18 dB, RMSE equivalente del 11,41 %) medido sobre 1.852 tensores de salida frente al modelo base BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 21,04 GiB de pesos (forzando BF16 como dtype de activación); con caché KV y overhead de `vLLM` en torno al 8 % (`--gpu-memory-utilization 0.92`) se ajusta a una GPU de 24 GB siempre que el contexto no sea excesivamente largo.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090, B200) por el soporte nativo MXFP4/E8M0, NVIDIA Ampere/Ada con kernels Marlin FP4 en `vLLM` (RTX 4090, L4), AMD ROCm MI300X / MI350.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 5090 (32 GB). En BF16 no coubaba en una sola de 24 GB (requería 2x48 GB o una H100/A100 de 80 GB).
- Opciones de despliegue: `vLLM >= 0.8.5` con `compressed-tensors` y `transformers >= 4.51.0` (recomendado para FP4); inferencia con `Transformers` en Python.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Almacenamiento: repo de 22,6 GB en 6 shards.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MXFP4 (este) | ~29,6B | Más de 1M declarado (128K en ejemplo de servicio) | OCP MXFP4, 21,04 GiB | Apache 2.0 | Multimodal, disponible en Hugging Face |
| Muse-Glimmer-1.5-30B (BF16, `meta-models`) | ~29,6B | Más de 1M declarado | BF16, 55,46 GiB | Apache 2.0 | Modelo base; requiere 2x48 GB o 80 GB |
| Muse-Glimmer-1.5-30B-NVFP4 (`IteraCompute`) | ~29,6B | Más de 1M declarado | NVFP4 | Apache 2.0 | Variante FP4 para stack NVIDIA; no se dispone de sus cifras de peso en la información proporcionada |
| Otros VLM de ~30B (p. ej. familias Qwen-VL, Llama vision) | No disponible | No disponible | No disponible | No disponible | No se han proporcionado datos de modelos comparables alternativos |

No hay datos de rendimiento comparativo publicados en la información disponible para esta ficha.

## Limitaciones y advertencias

- Idiomas soportados únicamente inglés y chino; no hay soporte documentado de español, por lo que el rendimiento en castellano no está garantizado.
- Riesgo de alucinación estándar en modelos de lenguaje y especialmente en descripción de imágenes y documentos; no se han publicado evaluaciones de veracidad ni de groundedness.
- La cuantización a 4 bits introduce un error de reconstrucción de pesos medido en 11,41 % RMSE; tareas sensibles a precisión (razonamiento numérico, lectura de texto pequeño en imágenes) pueden degradarse respecto al modelo BF16.
- La SQNR de 18,855 dB corresponde a fidelidad de pesos, no a calidad de salida; no hay benchmarks de tarea que confirmen la degradación real.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las restricciones del modelo base `meta-models/Muse-Glimmer-1.5-30B` y cualquier aviso adicional del autor original.
- Es imprescindible usar `vLLM >= 0.8.5` y `compressed-tensors`; versiones antiguas de `transformers` o runtimes sin kernels FP4 (llama.cpp/GGUF, Ollama, TGI) no están documentados como compatibles con este artefacto.
- El contexto declarado es de más de 1M de tokens, pero el ejemplo de servicio de la model card usa 131.072 tokens; escalar a contexto completo exige comprobar el consumo de caché KV, que no se cuantifica en la información disponible.
- El modelo base no documenta el dataset de entrenamiento ni los procesos de alineación (RLHF/DPO), lo que dificulta evaluar sesgos y riesgos de contenido.
- Metadatos de la release: 38 descargas y 0 "likes"; el recuento de parámetros del repositorio está marcado como no verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Muse-Glimmer-1.5-30B-MXFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante NVFP4: https://huggingface.co/IteraCompute/Muse-Glimmer-1.5-30B-NVFP4
- Colección NVFP4 y MXFP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Sitio de IteraCompute (modelos): https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Librería `compressed-tensors`: https://github.com/vllm-project/compressed-tensors
- Notebook de reproducción en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/34_colab_muse_glimmer_1_5_30b_nvfp4_mxfp4.ipynb
