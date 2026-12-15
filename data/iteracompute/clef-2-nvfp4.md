# IteraCompute/clef-2-NVFP4

## Resumen

IteraCompute/clef-2-NVFP4 es una cuantización mixta de precisión del modelo Cloudflare/clef-2, un modelo de decisión multimodal de tipo MoE (Qwen4MoeForConditionalGeneration, familia SystemOne) que evalúa texto, JSON, imágenes o vídeo frente a un esquema de pregunta tipado en una sola pasada, devolviendo probabilidades calibradas. Desarrollado por IteraCompute sobre el modelo base de Cloudflare bajo licencia Apache-2.0, el objetivo de esta variante es reducir el peso del backbone de 105,84 GiB (BF16) a 43,64 GiB en disco y a 24,57 GiB residentes en GPU, permitiendo su despliegue en una única GPU de 32 GB (RTX 5090) o 40 GB (A100).

La cuantización combina NVFP4 (W4A16, group_size=16 con escalas FP8-E4M3) en las 80 pilas FusedMoE enrutadas (40 capas × 256 expertos = 20.480 slices) y FP8-E4M3 para la tabla PLE de 20B parámetros, mientras mantiene intactas en BF16 nativo las capas sensibles: 30 capas Gated DeltaNet, 10 capas QSA de atención dispersa con indexador, 334 hyper-connections, expertos compartidos, routers, encoder de visión, embeddings, lm_head y la cabeza de decisión joint_head. La fidelidad de cuantización reportada es de 20,476 dB de SQNR medio (mínimo 20,41 dB).

Es relevante ahora porque habilita modelos de decisión multimodal de gran tamaño en hardware de consumo de gama alta (Blackwell / RTX 5090) sin sacrificar la calibración de la cabeza de decisión, algo crítico en aplicaciones de scoring estructurado y salida con esquema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida Qwen4MoeForConditionalGeneration (SystemOne): 30 capas Gated DeltaNet + 10 capas QSA sparse attention con indexador, 40 capas MoE con 256 expertos enrutados + 1 experto compartido por capa, encoder de visión, tabla PLE de 20B parámetros |
| Parametros totales | no disponible (el repo indica 20B en la tabla PLE y 80 pilas FusedMoE de 256 expertos; no se declara el total) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1, group_size=16, escalas FP8-E4M3, W4A16) en FusedMoE; FP8-E4M3 en tabla PLE; BF16 nativo en capas sensibles y joint_head |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), librería vllm |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 emplea una arquitectura híbrida MoE con dos mecanismos de atención alternados: 30 capas de Gated DeltaNet (atención lineal) y 10 capas de QSA (atención dispersa con indexador), más 334 hyper-connections. Cada una de las 40 capas MoE contiene 256 expertos enrutados y un experto compartido. El modelo incluye un encoder de visión (333 tensores `model.visual.*`), una tabla Per-Layer Embedding (PLE) de 20B parámetros repartida en 128 shards, y una cabeza de decisión `joint_head.safetensors` (208,25 MiB) que produce logits calibrados sobre opciones de un esquema tipado. También dispone de 31 tensores `mtp.*` (multi-token prediction).

Esta variante NVFP4 no reentrena el modelo: es una cuantización post-entrenamiento construida desde el commit `0fe0dd34811ce7402715d7f37ea48ae3147394df` del modelo base. Los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La innovación técnica de esta release es la preservación byte a byte en BF16 de todos los subsistemas sensibles (atención lineal, atención dispersa, indexador, hyper-connections, expertos compartidos, routers, encoder visual, embeddings, lm_head y joint_head) mientras se cuantiza agresivamente el backbone MoE y la tabla PLE, con verificación estructural mediante `scripts/validate_artifact.py`, `SHA256SUMS` y `quantization-run.json`.

## Capacidades

- Evaluación multimodal de decisión: puntúa texto, JSON, imágenes o vídeo contra un esquema de pregunta tipado en una sola pasada, con probabilidades calibradas por opción.
- Salida estructurada (structured output) mediante la cabeza joint_head en BF16 nativo.
- Procesamiento de imagen y vídeo (pipeline image-text-to-text).
- Razonamiento multi-paso y soporte de agentes (etiquetas think mencionadas en el ecosistema del modelo base; no confirmado explícitamente en esta ficha).
- Capacidades multilingües con foco en inglés y chino.
- Integración con vLLM mediante `compressed-tensors` y configuración `--engram-config '{"disk_offload":true}'` para descargar la tabla PLE a RAM/NVMe.
- Compatibilidad con decodificación especulativa mediante los tensores `mtp.*` (multi-token prediction) preservados en BF16.

## Casos de uso

- Moderación y clasificación de contenido multimodal: el modelo puede evaluar publicaciones con texto e imagen contra un esquema de políticas tipado y devolver probabilidades calibradas por categoría, gracias a la joint_head en BF16 que preserva la calibración de los logits.
- Enrutamiento de tickets de soporte: clasificar incidencias con adjuntos (capturas, JSON de logs) frente a un esquema de prioridad y categoría en una sola pasada, desplegable en una RTX 5090.
- Verificación de formularios y documentos: comprobar si una imagen o JSON cumple un esquema de requisitos tipado, usando la salida estructurada nativa del modelo.
- Scoring de anuncios o catálogo: evaluar imágenes de producto junto con metadatos JSON contra criterios de calidad o cumplimiento, con probabilidades por criterio.
- Agentes de decisión en pipelines: integrar el modelo como evaluador de decisiones intermedias en un agente multi-paso, aprovechando el soporte de tool calling y salida estructurada del ecosistema Qwen4Moe.
- Análisis de vídeo para control de calidad: inspeccionar clips cortos frente a preguntas tipadas (presencia de objetos, cumplimiento de protocolo) en entornos con presupuesto de una sola GPU de 32 GB.
- Evaluación de riesgo en banca o seguros: puntuar expedientes con documentación escaneada y datos JSON contra un esquema de riesgo, con la ventaja de que la cabeza de decisión mantiene precisión BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica de rendimiento reportada es la fidelidad de cuantización: 20,476 dB de SQNR medio (mínimo 20,41 dB, RMSE ≈ 9,47 %) en los pesos cuantizados, y una reducción del 58,8 % en tamaño de backbone en disco (43,64 GiB frente a 105,84 GiB del BF16).

## Requisitos de hardware

- VRAM estimada para inferencia: 24,57 GiB de backbone residente en GPU + 0,20 GiB de joint_head en BF16; la tabla PLE de 19,07 GiB en FP8 puede quedar en RAM del host o en NVMe mediante `--engram-config '{"disk_offload":true}'`.
- GPU recomendadas: 1× RTX 5090 (32 GB, Blackwell, requisito para NVFP4 nativo), 1× A100 40 GB; el modelo base BF16 requería ~67,69 GiB en GPU (1× 96 GB o 2× 48/80 GB).
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB (y presumiblemente en GPUs Blackwell de 32 GB o más); no cabe en GPUs de 24 GB con el backbone completo residente.
- Opciones de despliegue: vLLM con `compressed-tensors` (librería declarada), configuración de offload de PLE a disco/RAM; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Backbone en disco | GPU residente | PLE | SQNR medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Cloudflare/clef-2 (BF16) | 105,84 GiB | ~67,69 GiB + 0,20 GiB head | 38,15 GiB BF16 | Referencia | Apache-2.0 | Hugging Face |
| IteraCompute/clef-2-NVFP4 | 43,64 GiB (-58,8 %) | 24,57 GiB + 0,20 GiB head | 19,07 GiB FP8-E4M3 | 20,476 dB | Apache-2.0 | Hugging Face |
| IteraCompute/clef-2-MXFP4 | no disponible | no disponible | no disponible | no disponible | Apache-2.0 (heredada) | Hugging Face (gemelo MXFP4) |

La comparativa con modelos de otros autores de la misma categoría (modelos de decisión multimodal MoE) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 requiere hardware Blackwell para ejecución nativa; en GPUs anteriores el soporte de NVFP4 en vLLM puede no estar disponible o degradar el rendimiento.
- La tabla PLE en FP8 (19,07 GiB) necesita offload a RAM o NVMe si no se dispone de VRAM adicional; el rendimiento real dependerá del ancho de banda de memoria del host o del SSD.
- La fidelidad de cuantización (SQNR ≈ 20,48 dB) implica una pérdida no nula frente al BF16; aunque la joint_head se preserva intacta, el backbone MoE puede sufrir degradación en tareas sensibles a precisión numérica.
- Los sesgos del modelo base (idiomas en/zh, sesgos de datos de entrenamiento) no están documentados en la información proporcionada.
- Riesgo de alucinación en la generación de texto libre: no hay datos de evaluación publicados en esta release.
- El contexto máximo y los idiomas distintos de inglés y chino no están cuantificados; el tag "multilingual" no especifica cobertura.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Cloudflare/clef-2 y del pipeline de cuantización.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente del artefacto.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/IteraCompute/clef-2-NVFP4
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Gemelo MXFP4: https://huggingface.co/IteraCompute/clef-2-MXFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Pipeline de cuantización (GitHub): https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
