# abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO

## Resumen

Mistral-NanoChonk-95B-A7B-GSQ-RCO es una cuantización GGUF de precisión mixta del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral AI, publicada por el usuario abliter8-ai. El modelo base es un mixture-of-experts (MoE) de 95,2 mil millones de parámetros totales con unos 6,7 mil millones activos por token, que acepta texto e imágenes como entrada y declara una ventana de contexto de 1.048.576 tokens.

La relevancia de esta publicación radica en el método de cuantización empleado: GSQ-RCO (Gumbel-Softmax Quantization + Riemannian Constrained Optimization), que decide el ancho de bits de cada tensor de forma automática bajo una restricción de presupuesto. El resultado es un archivo GGUF de 48,11 GiB (51.661.810.784 bytes) utilizable con `llama.cpp` estándar sobre CUDA, Vulkan AMD y configuraciones con derrame parcial a RAM, lo que baja el umbral de hardware respecto al checkpoint original en BF16.

El repositorio incluye además una cabeza de predicción multi-token (MTP) propia, denominada `s125`, que genera borradores de hasta 5 tokens para decodificación especulativa sin necesidad de un modelo borrador externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE): 512 expertos enrutados por capa, 10 seleccionados por token más 1 experto compartido |
| Parametros totales | 95,2 B |
| Parametros activos | ~6,7 B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | GGUF de precisión mixta (GSQ-RCO); ancho de bits por tensor asignado por el método, no especificado por tipo nominal |
| Idiomas soportados | Modelo base multilingüe (~50 idiomas); calibración y drafter entrenados predominantemente en inglés y código |
| Licencia | mistral-5-ecosystem-open-weight-license (atribución: 2026 - Mistral) |
| Formato de pesos | GGUF (principal, 48,11 GiB) + safetensors para la cabeza MTP `s125` (147,04 MiB) |
| Pipeline | image-text-to-text (texto + imagen) |
| Libreria | llama.cpp |
| Tamano del repo | 55,2 GB (todos los archivos grandes: 51,41 GiB) |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview (revisión 001e8a39c5a0) |
| Descargas / likes | 11.514 descargas / 0 likes |

## Arquitectura y entrenamiento

El modelo base es un transformer de arquitectura Mixture-of-Experts con 512 expertos enrutados en cada capa de expertos, de los cuales se activan 10 por token más un experto compartido. Con 95,2 B de parámetros totales y ~6,7 B activos, el coste de cómputo por token es comparable al de un modelo denso de ese orden. El checkpoint original de Mistral incluye su propia cabeza MTP que redacta 3 tokens por adelantado; este repositorio añade una cabeza MTP propia (`s125`, entrenada con el script `mtp_train_v2.py`) que produce borradores de hasta 5 tokens, lo que permite decodificación especulativa con un único modelo cargado.

La cuantización se ha realizado con GSQ-RCO, combinación de Gumbel-Softmax Quantization (escalar de baja precisión, arXiv:2604.18556) y Riemannian Constrained Optimization para satisfacer restricciones exactas de presupuesto de compresión (arXiv:2605.00649), ambos del ISTA-DASLab. El reparto de bits es por tensor y produce un GGUF de precisión mixta compatible con `llama.cpp` upstream. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset, ni si hubo etapas de RLHF o DPO. Los datos de calibración de la cuantización y el drafter son predominantemente inglés y código; el texto no inglés no se ha evaluado.

## Capacidades

- Generación de texto y procesamiento multimodal: entrada de texto e imagen (pipeline `image-text-to-text`, con fichero `mmproj` de proyección visual).
- Razonamiento y generación de código, con calibración específica en inglés y código.
- Capacidad multilingüe heredada del modelo base (~50 idiomas), si bien sin benchmarking fuera del inglés.
- Ventana de contexto de 1.048.576 tokens, apta para documentos extensos y conversaciones de largo recorrido.
- Decodificación especulativa mediante cabeza MTP propia (`s125`, borradores de hasta 5 tokens) o cabeza MTP original de Mistral (3 tokens), y opcionalmente con el drafter externo DFlash2.
- Ejecución en `llama.cpp` sobre CUDA (incluida la variante GGML_CUDA_MMQ_PREC=q8 probada en GB10 Grace Blackwell), Vulkan AMD y configuraciones con derrame de capas MoE a CPU/RAM.
- Soporte de agentes y tool calling: **no disponible** en la información proporcionada.

## Casos de uso

- Asistente de documentación extensa con imagen intermixed: con 1.048.576 tokens de contexto, puede cargar repositorios completos o manuales técnicos con diagramas y responder preguntas cruzando texto e imagen.
- Generación y revisión de código en inglés: la calibración de GSQ-RCO se centró en inglés y código, por lo que tareas de completado, refactorización y explicación de código están dentro del régimen evaluado.
- Despliegue en estaciones de trabajo con dos GPU de 16 GB: el repositorio documenta ejecución real en RTX 5070 Ti + RTX 5060 Ti con derrame de MoE en `llama.cpp`, útil para equipos sin GPU de centro de datos.
- Inferencia con una sola GPU de 16 GB: hay un run documentado en RTX 5070 Ti con derrame CPU MoE, apto para prototipado o uso personal con latencia tolerada.
- Servicio en Grace Blackwell (NVIDIA GB10): probado en DGX OS 7 con GGML_CUDA_MMQ_PREC=q8, adecuado para nodos compactos con memoria unificada.
- Decodificación especulativa de bajo coste: la cabeza `s125` (147 MiB) permite acelerar la generación en entornos con presupuesto de VRAM ajustado, evitando cargar un modelo borrador completo.
- Procesos de análisis de imágenes con contexto largo: informes, capturas y memorias con texto e imágenes que requieren razonamiento sobre decenas o cientos de miles de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Las mediciones documentadas en la model card corresponden a 4 ejecuciones en 4 combinaciones de dispositivo y motor (GB10 Grace Blackwell con CUDA; RTX 5070 Ti + RTX 5060 Ti en Linux x86_64 con derrame MoE dual-GPU; RTX 5070 Ti 16 GB con derrame MoE a CPU), pero los valores concretos de throughput o latencia no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el archivo principal GGUF pesa 48,11 GiB; todos los archivos grandes suman 51,41 GiB. Con 95,2 B totales y ~6,7 B activos, un despliegue íntegro en VRAM requiere más de 48 GiB, es decir, un nodo con memoria unificada o múltiples GPU.
- Con derrame de capas MoE a RAM, cabe en combinaciones como RTX 5070 Ti (16 GB) + RTX 5060 Ti (16 GB), o una sola RTX 5070 Ti con derrame a CPU, según los runs registrados.
- Verificado también en NVIDIA GB10 Grace Blackwell Superchip con DGX OS 7 (Ubuntu 24.04.4 LTS aarch64) y `llama.cpp f35cbcac (GGML_CUDA_MMQ_PREC=q8)`.
- GPU de centro de datos tipo A100/H100: no están documentadas entre las pruebas, aunque el motor es CUDA de `llama.cpp`.
- Opciones de despliegue: `llama.cpp` (CUDA, Vulkan AMD, derrame MoE CPU), con ficheros GGUF; no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Decodificación especulativa: cabeza MTP `s125` (borradores de 5 tokens) incluida en el repo, cabeza MTP original de Mistral (3 tokens) o drafter externo DFlash2 (también disponible en versión EXL3 8 bpw).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-NanoChonk-95B-A7B-GSQ-RCO (este) | 95,2 B totales / ~6,7 B activos | 1.048.576 | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2 B / ~6,7 B activos | 1.048.576 | mistral-5-ecosystem-open-weight-license | Checkpoint original de Mistral |
| abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw | 95,2 B (herencia) | 1.048.576 (herencia) | mistral-5-ecosystem-open-weight-license | Copia 8 bpw del drafter DFlash2 |
| TensorFold/NemoChonk-Nano-95B-A7B-DFlash2 | n/a (drafter) | n/a | no disponible | Drafter opcional |

No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La calibración de la cuantización y el drafter `s125` son predominantemente inglés y código; la prosa en otros idiomas no se ha evaluado, por lo que el rendimiento multilingüe no está garantizado aunque el modelo base lo soporte.
- Los expertos enrutados nativos no se modificaron, pero la cuantización de precisión mixta introduce error acumulado no medido con benchmarks públicos.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni tasas de alucinación para esta variante cuantizada.
- El uso con contexto de 1.048.576 tokens no tiene mediciones de degradación (needle-in-haystack, etc.) en la información disponible.
- La licencia es `mistral-5-ecosystem-open-weight-license`; antes de uso comercial hay que revisar sus términos y el requisito de atribución ("2026 - Mistral").
- El alcance del recuento de parámetros no está verificado y no se infiere tamaño de pesos ni VRAM a partir de él; las cifras de tamaño son las declaradas en la model card.
- Las ejecuciones sobre 16 GB de VRAM dependen de derrame MoE a CPU/RAM, con la penalización de latencia asociada.
- El número de likes es 0 y no hay benchmarks independientes que validen el método GSQ-RCO en este modelo concreto.
- Hay dos papers de referencia recientes (arXiv:2604.18556 y arXiv:2605.00649) cuyos resultados no están traducidos a métricas concretas de esta publicación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Repositorio GitHub del autor: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO
- Script de entrenamiento MTP: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO/blob/aba210c67bb6e5c1f0df42966937c5d2257f412e/scripts/mtp_train_v2.py
- Drafter DFlash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Copia EXL3 8 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Archivos de la revisión: https://huggingface.co/abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO/tree/804d1321aa6a047864bb46f0d58093b96892c545
- Modelo GGUF principal: https://huggingface.co/abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO/blob/804d1321aa6a047864bb46f0d58093b96892c545/Mistral-NanoChonk-95B-A7B-GSQ-RCO-mix-d200.gguf
- Cabeza MTP s125: https://huggingface.co/abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO/blob/804d1321aa6a047864bb46f0d58093b96892c545/Mistral-NanoChonk-95B-A7B-GSQ-RCO-mtp-d5.safetensors
- card.json: https://huggingface.co/abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO/blob/main/card.json
- AGENTS.md: https://huggingface.co/abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO/blob/main/AGENTS.md
