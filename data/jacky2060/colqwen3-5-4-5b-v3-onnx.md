# jacky2060/colqwen3.5-4.5B-v3-ONNX

## Resumen

ColQwen3.5-4.5B-v3-ONNX es una conversión cuantizada a ONNX Runtime del modelo athrael-soju/colqwen3.5-4.5B-v3, construido a su vez sobre Qwen/Qwen3.5-4B. Está diseñado para recuperación visual de documentos (visual document retrieval) mediante interacción tardía de ColBERT: genera embeddings multi-vector, uno por parche de imagen, que se comparan con la consulta usando MaxSim. El autor es jacky2060 y la licencia es Apache 2.0.

La conversión divide el modelo en subgrafos independientes para ejecución en CPU y WebGPU, con cuantización q4f16 para el backbone, q8 para el codificador de visión en CPU y fp16 para WebGPU. El paquete principal ocupa unos 3,10 GB frente a los 9,08 GB del original en BF16, y respeta el límite de buffer de 2 GiB de WebGPU (el fichero `.data` del backbone mide 1,93 GiB). Es relevante porque permite ejecutar un modelo de 4B parámetros de búsqueda visual documental directamente en navegador o en GPUs integradas, sin servidor dedicado.

No se dispone de información sobre cuántos parámetros activos tiene (no es MoE según los datos disponibles) ni sobre la longitud de contexto máxima en esta ficha; la model card no la detalla.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Qwen3.5: 32 capas (24 Gated DeltaNet de atención lineal + 8 capas de full_attention bidireccional) con codificador de visión ViT de 24 capas |
| Parámetros totales | 4,5B (según nombre del modelo); tamaño en disco 3,8 GB del repo |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | q4f16 (MatMulNBits 4-bit asimétrico, block_size=32), q8 (8-bit simétrico, block_size=64), fp16, int8 por fila para embeddings |
| Idiomas soportados | en, fr, de, es, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (+ .data externos), binarios int8 para embeddings |

## Arquitectura y entrenamiento

El backbone es el modelo Qwen3.5-4B, que combina 24 capas de Gated DeltaNet (atención lineal causal izquierda-derecha) con 8 capas de atención completa bidireccional (`attn_output_gate` y M-RoPE intercalado). La conversión fija el contrato de atención: `is_causal: false` en las 8 capas de atención completa, verificada contra `transformers >= 5.2`. Las capas DeltaNet usan sustitución de bloques 8×8 en lugar de inversión de Neumann para mayor estabilidad numérica.

El codificador de visión es un ViT de 24 capas con `patch_size=16`, `spatial_merge_size=2` y proyección 1024 → 2560. La proyección Conv3d se ha aplanado a un Linear equivalente, y la interpolación bilineal dinámica de pos_embed y las posiciones RoPE 2D del ViT se pasan como entradas explícitas (`pixel_values`, `interp_indices`, `interp_weights`, `position_ids`).

La cabeza de salida del backbone fusiona la proyección `1_Dense` (2560 → 320, con bias) y la normalización L2 (`2_Normalize`), de modo que la salida ya es un vector de 320 dimensiones normalizado — no 128-d como en otras variantes ColQwen. Las proyecciones sensibles (`1_Dense` y las 24× `in_proj_a`/`in_proj_b`) se mantienen sin cuantizar para preservar precisión.

No hay datos sobre el entrenamiento del modelo base en la información disponible.

## Capacidades

- Recuperación visual de documentos: genera embeddings multi-vector (uno por parche de imagen) para indexar y buscar documentos escaneados, capturas, fotografías de texto, etc.
- Interacción tardía ColBERT: compara consulta y documento mediante MaxSim sobre embeddings L2-normalizados de 320-d.
- Soporte multilingüe en consultas y contenidos: en, fr, de, es, zh.
- Codificación de imágenes con ViT de 24 capas para extracción de características visuales.
- Ejecución en WebGPU y CPU con ONNX Runtime, incluyendo navegador (WebGPU) y entornos sin GPU.
- Compatibilidad con cuantización adicional para almacenamiento de multi-vectores (rotación Haar ortogonal aleatoria + cuantización de bajo bit).
- No se documenta tool calling, razonamiento en varios pasos ni generación de texto libre: es un modelo de recuperación, no de chat generativo.

## Casos de uso

- Motor de búsqueda documental en navegador: indexar PDFs escaneados o imágenes de documentos y permitir búsquedas en lenguaje natural directamente en el cliente vía WebGPU, sin enviar datos a servidores. La ventana fija de subida (menos de 2 GiB de buffer WebGPU) permite incluso en GPUs integradas Intel Arc.
- Indexación de archivos históricos digitalizados: convertir cada página en ~660 tokens de 320-d y comprimirlos con `rot_2bit_lloyd` a 51,5 KB por imagen, permitiendo almacenar 10 000 imágenes en 503 MB en un índice local o edge.
- Búsqueda en corpus multiidioma (inglés, francés, alemán, español, chino): consulta en un idioma y recuperación de documentos en otros, útil en archivos de organismos europeos o bases de conocimiento multinacionales.
- Atención al cliente interna sobre manuales y políticas escaneadas: el sistema indexa PDFs no digitalizables y responde con la página relevante; el modelo devuelve los heatmaps para mostrar al usuario qué zona del documento justifica la coincidencia (correlación de heatmap 0,954 con `rot_2bit_lloyd`).
- Verificación visual en pipelines de calidad: comparar capturas o facturas contra plantillas de referencia mediante MaxSim para detectar anomalías (importes alterados, sellos ausentes).
- Despliegue en portátiles o dispositivos sin NVIDIA: la pareja fp16-vis + q4f16-backbone en WebGPU ofrece 6,1–8,4 s por imagen en Intel Arc Meteor Lake-P, frente a 14,6–21,0 s en CPU, con una GPU integrada.
- Fine-tuning de la cabeza de proyección: la dimensión de salida de 320-d está expuesta en el grafo y se puede re-compilar la cabeza si el usuario necesita otra dimensionalidad.

## Benchmarks y rendimiento

Latencia medida en Intel Arc Graphics (Meteor Lake-P, RAM compartida) con `onnxruntime 1.32.0` y `onnxruntime-ep-webgpu 0.6.0`, sobre 3 imágenes reales de Wikimedia + 3 consultas:

| Etapa | CPU | WebGPU (Intel Arc) | Mejor opción |
|---|---:|---:|---|
| Visión fp16 (2 040–2 760 parches) | 5,10–7,99 s | 2,00–3,27 s | WebGPU |
| Visión q8 (2 040–2 760 parches) | 3,43–7,00 s | 8,52–12,28 s | CPU |
| Backbone q4f16 (imagen, S=521–701) | 11,14–14,04 s | 4,12–5,08 s | WebGPU (~2,75× más rápido) |
| Backbone q4f16 (consulta, S=12–13) | 0,33–0,42 s | 0,57–0,69 s | CPU |
| Total por imagen | 14,6–21,0 s (q8) | 6,1–8,4 s (fp16 + q4f16) | ~2,4× más rápido en WebGPU |

Paridad numérica frente a PyTorch BF16 de referencia:

| Configuración | Cos media consulta | Cos media imagen | MaxSim diff máx. | Top-1 | Full Rank |
|---|---:|---:|---:|---:|---:|
| ONNX sin cuantizar (fp16 bb + fp32 vis) | 0,9974–0,9998 | 0,9998–0,9999 | 0,0308 | 3/3 | 3/3 |
| q8 vis + q4f16 bb (CPU) | 0,8737–0,9168 | 0,9197–0,9567 | 0,3520 | 3/3 | 3/3 |
| fp16 vis + q4f16 bb (WebGPU) | 0,8630–0,9269 | 0,8294–0,9197 | 0,2465 | 3/3 | 3/3 |

Ejemplos de puntuaciones MaxSim (WebGPU vs. PyTorch BF16): "yummy food": PT `[7.26, 3.99, 4.56]` vs. GPU `[7.06, 3.96, 4.60]`; "bridge at night": PT `[4.95, 10.62, 6.96]` vs. GPU `[5.20, 10.46, 7.12]`; "Thank You": PT `[3.57, 3.79, 4.02]` vs. GPU `[3.65, 3.84, 4.09]`.

Cuantización adicional de almacenamiento (24 imágenes + 6 consultas):

| Formato | KB/imagen | 10 000 imágenes | Cos parche | Pearson | nDCG@5 | Correlación heatmap |
|---|---:|---:|---:|---:|---:|---:|
| fp16 | 412,4 | 4,03 GB | 1,000 | 1,000 | 1,000 | 1,000 |
| int8 (escala por token) | 207,5 | 2,03 GB | 1,000 | 1,000 | 1,000 | 1,000 |
| rot_4bit_uniform | 104,4 | 1,02 GB | 0,992 | 1,000 | 0,999 | 0,993 |
| rot_2bit_lloyd | 51,5 | 503 MB | 0,939 | 0,996 | 0,996 | 0,954 |
| rot_ternary_5t (truncado en la model card) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) en la información disponible; los datos anteriores son de latencia y paridad numérica del autor.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: bundle WebGPU principal ~3,10 GB (`backbone_q4f16` 2,08 GB + `vision_encoder_q8` 363 MB + `embed_tokens_q8` 636 MB); opción más rápida en WebGPU con `vision_encoder_fp16` ~3,40 GB. En CPU-only puede prescindirse de la variante fp16 y usar q8 para reducir huella.
- GPU recomendadas: Intel Arc Graphics (Meteor Lake-P) probada; funciona en cualquier GPU compatible con WebGPU que soporte `shader-f16`. Para el modo ONNX Runtime con WebGPU o CUDA también deberían funcionar A100, H100, RTX ADA/4090, pero el autor solo publica medidas en Intel Arc.
- Cabe en consumer GPU: sí, ~3,1 GB cabe en cualquier GPU con más de 4 GB de VRAM (GTX 1650 4 GB, RTX 3050 8 GB, RTX 4060 8 GB). En GPUs integradas con memoria compartida también funciona a costa de ancho de banda.
- Opciones de despliegue: ONNX Runtime (CPU y WebGPU, `onnxruntime-ep-webgpu 0.6.0`), WebGPU en navegador, `onnxruntime` en Python, `transformers >= 5.2` para el modelo original en PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI (incompatibles con multi-vector retrieval de este formato).
- Latencia y throughput: ver sección de benchmarks; ~6–8 s por imagen en WebGPU sobre Intel Arc, ~0,33–0,42 s por consulta de texto en CPU. Throughput no medido (no disponible).
- Requiere `shader-f16` en WebGPU. El backbone contiene 24 nodos `ai.onnx::Scan` que caen a CPU fallback en ORT WebGPU EP, lo cual ralentiza ligeramente consultas cortas (`S ≈ 12`).

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| ColQwen3.5-4.5B-v3-ONNX (este) | 4,5B | ONNX q4f16/q8 | No disponible | FPGA edge: ~6,8 s/imagen; cos 0,86–0,93 vs BF16 | Apache 2.0 | HF (0 descargas, 0 likes) |
| athrael-soju/colqwen3.5-4.5B-v3 (modelo base) | 4,5B | PyTorch BF16 (9,08 GB) | No disponible | Referencia (1,0) | Apache 2.0 | HF |
| Qwen/Qwen3.5-4B (base) | 4B | PyTorch BF16 | No disponible | No disponible | Apache 2.0 | HF |
| ColPali (ColQwen2 original, referencia) | No disponible | PyTorch + cuantización | No disponible | No disponible | No disponible | HF |

La model card no incluye una comparativa directa con otros modelos ColQwen o ColPali; los datos de Qwen/Qwen3.5-4B no están en la información proporcionada. Se recomienda evaluar contra el modelo base athrael-soju en BF16 con el mismo conjunto de documentos para validar la cuantización.

## Limitaciones y advertencias

- Licencia Apache 2.0: uso comercial permitido, con obligación de incluir aviso de licencia y cambios.
- El proceso de cuantización reduce la similitud de embeddings: cos media 0,86–0,93 frente a BF16 en WebGPU y MaxSim diff hasta 0,35 en CPU q8. Puede degradar la precisión en colecciones muy grandes o imágenes muy densas en texto.
- El bundle requiere `shader-f16`; navegadores o GPUs sin soporte WebGPU no pueden ejecutar la ruta WebGPU.
- Los 24 nodos `ai.onnx::Scan` ejecutan control de bucle en CPU fallback dentro del EP WebGPU, lo que penaliza consultas muy cortas. Para consultas de 1–2 palabras puede ser más rápido dejarlas en CPU.
- El tamaño del repo es 3,8 GB; no apto para despliegues ligeros sin al menos 4 GB de RAM/libre.
- No hay información sobre sesgos del modelo base Qwen3.5; al estar orientado a retrieval y no generar texto, el riesgo de alucinación genérica es menor, pero puede fallar en documentos con tipografías extrañas, escrituras no latinas (el soporte se declara en 5 idiomas) o baja resolución.
- Longitud máxima de contexto no especificada; el backbone procesa S=521–701 parches por imagen, lo que define el límite práctico de resolución de página.
- La cuantización de almacenamiento ternaria (`rot_ternary_5t…`) aparece truncada en la model card; sus métricas no son verificables.
- Bajo uso/baja popularidad (0 descargas, 0 likes) frente al modelo base: recomendable validar en un conjunto propio antes de producción.
- No se ha publicado información sobre el dataset de entrenamiento del modelo base athrael-soju ni del Qwen3.5-4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jacky2060/colqwen3.5-4.5B-v3-ONNX
- Modelo base citado: https://huggingface.co/athrael-soju/colqwen3.5-4.5B-v3
- Modelo Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
