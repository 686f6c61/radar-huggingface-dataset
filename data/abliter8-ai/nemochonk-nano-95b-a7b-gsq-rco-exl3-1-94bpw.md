# abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-1.94bpw

## Resumen

NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-1.94bpw es una cuantización EXL3 (formato ExLlamaV3) del modelo Mistral NemoChonk-Nano-95B-A7B-Preview, un modelo de mezcla de expertos (MoE) de 95,2 mil millones de parámetros que activa aproximadamente 6,7 mil millones por token y que acepta texto e imágenes como entrada. La publicación corre a cargo de abliter8-ai, un tercero que aplica una pasada de sensibilidad GSQ-RCO y un esquema de bits mixto para comprimir el modelo a una media de 1,94 bits por peso.

El objetivo es llevar un MoE híbrido de gran tamaño a tarjetas gráficas de consumo con 24 GB de VRAM (e incluso 16 GB según las etiquetas del repositorio) manteniendo intacto el núcleo denso: los expertos enrutados fríos (el 50% inferior, 7.168 de 14.336 pares) se comprimen a 1,5 bpw, mientras que el tronco denso (312 proyecciones: Mamba-2, atención dispersa, proyecciones latentes y expertos compartidos) permanece entre 4 y 6 bpw. La cabeza de salida `lm_head` se mantiene a 6,0 bpw y los embeddings en BF16.

Es relevante ahora porque el modelo base tiene una ventana de contexto de 1.048.576 tokens y ofrece una cabeza de predicción multi-token (MTP) propia (`s125`) que permite decodificación especulativa sin un modelo borrador externo. El repositorio ocupa 25,87 GiB y la model card lo marca explícitamente como `STAGED_UNEVALUATED`: las verificaciones estructurales han pasado, pero las pruebas de perplejidad, KLD, código y tool calling están pendientes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrido (transformer con capas Mamba-2 y atención dispersa; 512 expertos enrutados por capa más 1 compartido, 10 seleccionados por token) |
| Parámetros totales | 95,2 mil millones (según el modelo base; recuento no verificado en este repositorio) |
| Parámetros activos | ~6,7 mil millones por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | EXL3 `mul1` con esquema de bits mixto GSQ-RCO: media 1,94 bpw; expertos fríos a 1,5 bpw; tronco denso a 4–6 bpw; `lm_head` a 6,0 bpw; embeddings en BF16; overlay MTP `s125` en BF16 |
| Idiomas soportados | en, fr, de, zh (etiquetas de la model card); el tag del repositorio incluye además `ar`, no reflejado en el campo `language` |
| Licencia | `mistral-5-ecosystem-open-weight-license` (licencia `other`) |
| Formato de pesos | safetensors (EXL3, `exllamav3`, `custom_code`) |

## Arquitectura y entrenamiento

El modelo base es un MoE híbrido de Mistral con 95,2B de parámetros totales y ~6,7B activos por token. Cada capa de expertos contiene 512 expertos enrutados, de los que se seleccionan 10 por token, además de un experto compartido. La arquitectura combina bloques Mamba-2 con atención dispersa y proyecciones latentes, lo que según la model card corresponde a 312 proyecciones en el tronco denso. La entrada admite texto e imagen, y la ventana de contexto alcanza 1.048.576 tokens.

El checkpoint de Mistral incluye su propia cabeza de predicción multi-token (MTP) que redacta 3 tokens por adelantado, de modo que un motor compatible puede hacer decodificación especulativa sin un segundo modelo. abliter8-ai ha entrenado además una cabeza MTP propia, `s125`, que redacta hasta 5 tokens y se distribuye como overlay BF16 de 147,04 MiB (`mtp-s125-bf16-overlay.safetensors`), con el script de entrenamiento publicado en su repositorio de GitHub. Como drafter alternativo existe DFlash2, con una copia EXL3 de 8 bpw.

La cuantización parte del checkpoint BF16/MXFP4 `mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF`, derivado del original de Mistral, y aplica una clasificación de importancia combinando enrutamiento entre dominios y profundidad de capa. Esta baja el 50% inferior de pares de expertos enrutados de 2,0 bpw (32 palabras trellis por tile) a 1,5 bpw (24 palabras trellis por tile). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto y razonamiento en el rango de contexto ampliado (hasta 1.048.576 tokens).
- Entrada multimodal texto-imagen (`pipeline_tag: image-text-to-text`).
- Soporte de tool calling y function calling según las etiquetas del autor, aunque sin evaluación registrada en este repositorio.
- Uso en agentes y razonamiento multi-paso, con guía de configuración en `AGENTS.md`.
- Capacidades multilingües declaradas en inglés, francés, alemán y chino.
- Decodificación especulativa mediante cabezas MTP integradas (`s125`, 5 tokens) o DFlash2.
- Compatibilidad con GPUs NVIDIA (ExLlamaV3) y, según las etiquetas, con AMD ROCm (`amd-rocm`, `gufo`).

## Casos de uso

- Atención al cliente con contexto muy largo: la ventana de 1.048.576 tokens permite cargar historiales de conversación o documentación de producto extensa sin trocear; al activar solo ~6,7B parámetros por token, el coste de inferencia es manejable en una GPU de consumo.
- Asistentes de código en local: con tool calling, el modelo puede integrarse en un bucle de edición de archivos o ejecución de tests desde el propio equipo del desarrollador, sin depender de APIs externas.
- Análisis de documentos con imágenes: al aceptar texto e imagen, sirve para extraer información de capturas, diagramas o páginas escaneadas combinadas con grandes bloques de texto.
- Agentes multi-paso con búsqueda o automatización: la guía `AGENTS.md` y el soporte de tool calling lo orientan a flujos donde el modelo orquesta herramientas encadenadas.
- Despliegue en hardware mixto (NVIDIA y AMD ROCm): las etiquetas `amd-rocm` y `gufo` permiten probar inferencia local en entornos de GPU no NVIDIA.
- Prototipado de investigación con MoE cuantizado a menos de 2 bpw: permite estudiar el impacto de la compresión agresiva en el cola de expertos fríos en una GPU de 24 GB.
- Generación asistida con decodificación especulativa: las cabezas MTP `s125` (5 tokens) o DFlash2 pueden acelerar la generación con modelos compatibles con ExLlamaV3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente el estado `STAGED_UNEVALUATED`: han pasado las comprobaciones estructurales, el presupuesto por tensor (`28.984 / 28.984` matrices), el codebook `mul1`, el overlay `s125` y la integridad `SHA256SUMS`, pero las pruebas de perplejidad, KLD de logits, código, tool calling y throughput frente a la variante `2.18bpw` están pendientes.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 25,87 GiB en total; las etiquetas del autor apuntan a objetivos de `24gb-vram` y `16gb-vram` con el esquema de bits mixto. El dato exacto de VRAM pico no está disponible.
- GPUs recomendadas: la librería es `exllamav3`, orientada a NVIDIA; las etiquetas incluyen soporte `amd-rocm`. No se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- GPU de consumo: cabe en tarjetas de 24 GB según las etiquetas; la etiqueta `16gb-vram` sugiere que también en 16 GB, aunque no hay medición registrada.
- Opciones de despliegue: ExLlamaV3 (librería declarada) y, como capa opcional, DFlash2 para decodificación especulativa. La model card no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. No hay ningún run registrado en el registro del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-1.94bpw | 95,2B totales / ~6,7B activos | 1.048.576 | EXL3 GSQ-RCO 1,94 bpw (media) | mistral-5-ecosystem-open-weight-license | HF, 53 descargas, sin evaluación registrada |
| abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw | 95,2B / ~6,7B | 1.048.576 | EXL3 2,18 bpw | misma licencia | HF; la propia card lo recomienda como versión "totalmente evaluada" |
| abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw | 95,2B / ~6,7B | 1.048.576 | EXL3 3,16 bpw | misma licencia | HF |
| mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF | 95,2B / ~6,7B | 1.048.576 | BF16/MXFP4 | derivada del modelo base de Mistral | HF (modelo base de esta cuantización) |
| TensorFold/NemoChonk-Nano-95B-A7B-DFlash2 | no disponible | no disponible | no disponible (drafter; existe copia EXL3 8 bpw) | no disponible | HF |

La diferencia entre las variantes de abliter8-ai es principalmente el presupuesto de bits y, con ello, el consumo de VRAM; la 1.94bpw es la más agresiva, comprimiendo el 50% frío de expertos a 1,5 bpw frente a 2,0 bpw en la 2.18bpw.

## Limitaciones y advertencias

- Modelo sin evaluación: la model card marca `STAGED_UNEVALUATED`; no hay pruebas de perplejidad, KLD, código, tool calling ni throughput contrastadas frente a la variante 2.18bpw.
- La compresión a 1,5 bpw en la mitad de expertos enrutados puede degradar la calidad en dominios que dependen de expertos poco activos durante la pasada de sensibilidad.
- No se dispone de datos de sesgos del modelo base.
- El riesgo de alucinación es el propio de un modelo de 95B MoE cuantizado agresivamente; no hay mediciones que lo acoten.
- La licencia `mistral-5-ecosystem-open-weight-license` es `other` y no es estándar; conviene revisar el `LICENSE.md` antes de cualquier uso comercial.
- El modelo base declara cuatro idiomas (en, fr, de, zh); el tag `ar` del repositorio no tiene reflejo en el campo `language` de la model card.
- El repositorio depende de `custom_code` y de ExLlamaV3; no se declaran soportes de otros motores (vLLM, llama.cpp, Ollama).
- No hay ningún run de este repositorio en el registro del autor; las cifras de la card provienen de una revisión anterior.
- El recuento de parámetros no está verificado en este repositorio; el tamaño de los pesos no debe inferirse de las etiquetas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-1.94bpw
- Modelo base de terceros: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante EXL3 2.18 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw
- Variante EXL3 3.16 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw
- Drafter DFlash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- DFlash2 en EXL3 8 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw
- Repositorio de scripts de cuantización y entrenamiento MTP: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO
- Script de entrenamiento MTP (`mtp_train_v2.py`): https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO/blob/aba210c67bb6e5c1f0df42966937c5d2257f412e/scripts/mtp_train_v2.py
- Cabecera del modelo (`params.json`): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/001e8a39c5a0/params.json
- Overlay MTP `s125`: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-1.94bpw/blob/10ea485e841ad1bcec523adf0d0b468811e77284/mtp-s125-bf16-overlay.safetensors
- Artículos referenciados (arXiv): 2406.11235, 2604.18556, 2605.00649
