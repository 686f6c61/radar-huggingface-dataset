# abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw

## Resumen

NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw es una cuantización de un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado originalmente por Mistral, cuya versión base es `mistralai/NemoChonk-Nano-95B-A7B-Preview` (a su vez convertida a Hugging Face por `mrfakename`). El modelo cuenta con 95,2 mil millones de parámetros totales de los que aproximadamente 6,7 mil millones se activan por token, admite texto e imagen como entrada y ofrece una ventana de contexto de 1.048.576 tokens.

Esta variante concreta ha sido producida por `abliter8-ai` mediante una campaña de cuantización sensible denominada GSQ-RCO (Gumbel-Softmax Quantization con Riemannian Constrained Optimisation) y el cuantizador nativo de ExLlamaV3 (Hadamard + trellis `mul1` + LDLQ). El resultado es un checkpoint EXL3 de 3,02 bits por peso en promedio (3,4262 bpw ponderado por lecturas activas), diseñado para presupuestos de VRAM ajustados en torno a 40 GiB y para maximizar la velocidad en llamadas a herramientas.

Su relevancia actual reside en que demuestra que una asignación no uniforme de bits —más precisión en expertos calientes y proyecciones sensibles, menos en expertos fríos— permite almacenar un MoE de casi 100 B en un entorno de 40 GiB de VRAM, con una huella 1 GiB inferior a la cuantización uniforme de referencia `turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3 (sc_3.12bpw)`. El repositorio incluye además una cabeza MTP propia (s125) para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con expertos enrutados, expertos compartidos, cabeza MTP propia y soporte multimodal (texto + imagen) |
| Parametros totales | 95,2 mil millones (según la model card del autor) |
| Parametros activos | ~6,7 mil millones por token; 512 expertos enrutados con 10 seleccionados por token + 1 experto compartido |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | EXL3 (ExLlamaV3) con asignación no uniforme GSQ-RCO: 3,5–4,0 bpw en expertos calientes/sensibles a profundidad, 2,0–2,5 bpw en expertos fríos, 5–7 bpw en proyecciones densas/compartidas, 8,0 bpw en `lm_head`. Media efectiva: 3,02 bpw (3,4262 bpw ponderado por lecturas activas) |
| Idiomas soportados | Inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso y chino |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`, archivo `LICENSE.md`) |
| Formato de pesos | safetensors (EXL3 / ExLlamaV3, requiere `custom_code`), 41,0 GB en el repositorio (38,18 GiB, 13 archivos grandes) |

## Arquitectura y entrenamiento

La arquitectura base es un transformer MoE con 512 expertos enrutados por capa, de los que se seleccionan 10 por token más un experto compartido. El modelo admite entradas multimodales (texto + imagen) y una ventana de contexto de 1.048.576 tokens. La versión original de Mistral incluye una cabeza MTP (multi-token prediction) propia capaz de redactar 3 tokens por adelantado. Esta cuantización añade una cabeza MTP propia llamada `s125`, que puede redactar hasta 5 tokens por adelantado (`mtp-s125-bf16-overlay.safetensors`, 147,04 MiB), y que fue entrenada con el script `mtp_train_v2.py` publicado por el autor. Está disponible además un drafter separado opcional, DFlash2.

El proceso de cuantización combina dos técnicas: por un lado, una campaña de sensibilidad GSQ-RCO (Gumbel-Softmax Quantization con Riemannian Constrained Optimisation con precios KL-por-peso) que determina qué capas y proyecciones requieren más bits; y por otro, el cuantizador nativo de ExLlamaV3 (Hadamard + trellis `mul1` + LDLQ). Se aplicó un perfil de enrutamiento MoE multi-dominio de 94,8 millones de selecciones para identificar expertos calientes y fríos. El resultado concentra el 67,20 % de las lecturas activas de expertos en el rango 3,5–4,0 bpw, con una media ponderada de 3,4262 bpw, almacenando los expertos a 2,9200 bpw. No se dispone de información sobre el número de tokens de entrenamiento original del modelo base ni sobre el uso de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento en conversaciones multi-turno con ventana de contexto muy extendida (1.048.576 tokens).
- Entrada multimodal: comprende texto e imagen (pipeline `image-text-to-text`).
- Soporte multilingüe en diez idiomas: inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso y chino.
- Llamada a herramientas (tool calling / function calling) con énfasis en velocidad (el autor destaca 260,8 tok/s para máximo rendimiento en tool-calls).
- Decodificación especulativa mediante cabeza MTP propia (`s125`, hasta 5 tokens) y drafter opcional DFlash2.
- Razonamiento multi-paso y escenarios agénticos (el autor evalúa la cuantización sobre trazas agénticas/agentic tool traces).
- Ejecución en GPUs NVIDIA mediante ExLlamaV3; la model card menciona también ROCm de AMD en las etiquetas, aunque las pruebas documentadas son sobre NVIDIA.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con una ventana de más de un millón de tokens, lo que permite mantener el historial completo del cliente sin recortes.
- Agentes de automatización con tool calling: la cuantización está optimizada para velocidad en llamadas a herramientas (260,8 tok/s en el benchmark del autor), adecuada para pipelines de agentes que encadenan múltiples invocaciones.
- Generación de código en producción integrada en CI/CD: el modelo soporta tool calling y se evaluó en Python coding (8/10 en la variante 3.16 bpw), apto para tareas de generación y revisión de código.
- Análisis documental multimodal: al aceptar texto e imagen, sirve para extraer información de documentos con tablas, diagramas o capturas de pantalla.
- Búsqueda y resumen sobre corpus extensos: la ventana de 1M tokens permite resumir o consultar libros completos o bases documentales sin fragmentación.
- Despliegue en estaciones de trabajo con VRAM limitada (40 GiB): el objetivo explícito de esta cuantización es ofrecer un MoE de 95B en GPUs como NVIDIA RTX PRO 6000 Blackwell o NVIDIA GB10 Grace Blackwell Superchip.
- Traducción y atención multilingüe en 10 idiomas: útil para servicios con clientes en español, francés, alemán, chino, japonés, etc.

## Benchmarks y rendimiento

Los datos proporcionados por el autor (model card) no incluyen tablas de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Se han publicado únicamente resultados de cuantización y velocidad:

| Metrica | Valor | Contexto |
|---|---|---|
| Wool/Perplexity WikiText-2 (PPL) | 6.7038 | Reportado para la variante hermana 3.16 bpw |
| Python coding | 8/10 | Reportado para la variante hermana 3.16 bpw |
| Velocidad en tool-calls | 260,8 tok/s | Cabeza 8-bit, repo 3.02 bpw |
| VRAM residente | 40,00 GiB | Frente a 41,00 GiB de `sc_3.12bpw` |
| Mejora KLD mediana en trazas agénticas | -8,3 % | Frente a `sc_3.12bpw` |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 40 GiB residentes en VRAM según el autor (40,00 GiB, frente a 41,00 GiB de la cuantización uniforme de referencia). El repositorio pesa 38,18 GiB en disco (41,0 GB).
- GPU recomendadas por el autor: NVIDIA GB10 Grace Blackwell Superchip (DGX OS 7, Ubuntu 24.04.4 LTS aarch64) y NVIDIA RTX PRO 6000 Blackwell Workstation Edition (Linux x86_64). Son los dos entornos en los que se han registrado pruebas.
- No cabe en GPUs de consumo de 16–32 GiB; el autor recomienda para esas GPUs (RTX 3090, RTX 4090, RTX 5070 Ti, RTX 5060 Ti 16 GB) la variante `abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw`. Para 48+ GiB de VRAM recomienda la variante 3.16 bpw.
- Opciones de despliegue: ExLlamaV3 (requerido, por el formato EXL3 y el `custom_code`), con soporte de decodificación especulativa mediante la cabeza MTP s125 incluida en el repo o mediante el drafter DFlash2 opcional. No se mencionan vLLM, llama.cpp, Ollama ni TGI (el formato EXL3 no es compatible con ellos).
- Latencia y throughput: 260,8 tok/s en tool-calls (cabeza 8-bit) según el autor. No se proporcionan más cifras de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Availability / entorno |
|---|---|---|---|---|---|
| abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw | 95,2B totales, ~6,7B activos | 1.048.576 | EXL3 (exllamav3) | Mistral 5 Ecosystem Open-Weight License | NVIDIA, ~40 GiB VRAM |
| abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw | 95,2B totales, ~6,7B activos | 1.048.576 | EXL3 | Mistral 5 Ecosystem Open-Weight License | 48+ GiB VRAM, mejor KLD y PPL |
| abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw | 95,2B totales, ~6,7B activos | 1.048.576 | EXL3 | Mistral 5 Ecosystem Open-Weight License | GPUs de consumo 16–32 GiB |
| turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3 (sc_3.12bpw) | 95,2B totales, ~6,7B activos | 1.048.576 | EXL3 | Licencia del modelo base | ~41 GiB VRAM, referencia uniforme |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales, ~6,7B activos | 1.048.576 | BF16 (original) | Mistral 5 Ecosystem Open-Weight License | Checkpoint original de Mistral |

## Limitaciones y advertencias

- Es una cuantización de 3,02 bpw: aunque la asignación no uniforme GSQ-RCO concentra bits en las partes sensibles, existe pérdida de precisión respecto al modelo BF16 original. La propia model card indica que los 3.16 bpw ofrecen mejor KLD y PPL que esta variante 3.02 bpw.
- El rendimiento en alguna tarea específica (como Python coding 8/10 en 3.16 bpw) no está medido directamente en esta variante; se cita de la hermana 3.16 bpw.
- Requiere ExLlamaV3 y `custom_code`: no es desplegable en motores genéricos como vLLM, llama.cpp, Ollama o TGI. Esto reduce la portabilidad.
- Limitaciones de idioma: aunque se listan diez idiomas, la model card se centra en inglés y no ofrece evaluaciones por idioma; el rendimiento en idiomas minoritarios como coreano o ruso no está verificado.
- Licencia: Mistral 5 Ecosystem Open-Weight License (`license: other`). Hay que revisar `LICENSE.md` para restricciones de uso comercial y atribución antes de producción.
- No se han publicado cifras de sesgo ni de tasa de alucinación en la información disponible.
- El modelo está pensado para GPU NVIDIA; la etiqueta `amd-rocm` aparece en el repo pero no hay pruebas documentadas sobre ROCm.
- Los parámetros (95,2B totales, ~6,7B activos) proceden de la model card del autor y figuran sin verificar en los metadatos de Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw
- Archivos de la revisión: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw/tree/b82ff8ad033d00f6c99b9aa0bae6561b083b4ce3
- Modelo base convertido de Hugging Face: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante hermana 3.16 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw
- Variante hermana 2.18 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw
- Cuantización de referencia (sc_3.12bpw): https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3
- Drafter DFlash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Copia EXL3 8bpw de DFlash2: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw
- Repositorio de código / scripts de cuantización y entrenamiento MTP: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO
- Guía para agentes (AGENTS.md): https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw/blob/main/AGENTS.md
- Papers referenciados en metadatos: arXiv 2406.11235, arXiv 2604.18556, arXiv 2605.00649 (no se dispone de detalle más allá de los identificadores)
