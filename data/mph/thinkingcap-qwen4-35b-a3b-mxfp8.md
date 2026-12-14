# mph/ThinkingCap-Qwen4-35B-A3B-MXFP8

## Resumen

ThinkingCap-Qwen4-35B-A3B-MXFP8 es una cuantización de precisión mixta del modelo ThinkingCap-Qwen4-35B-A3B, publicado por el usuario mph. Se trata de un derivado del modelo base Qwen4-35B-A3B de Qwen, afinado por bottlecapai para reducir el gasto de tokens en razonamiento (modo thinking más eficiente). Esta versión cuantizada emplea la herramienta NVIDIA TensorRT Model Optimizer (ModelOpt) v0.48.0 para aplicar cuantización MXFP8 sobre los expertos enrutados del modelo, manteniendo el resto de componentes en BF16.

El modelo conserva la arquitectura Qwen4MoeForConditionalGeneration: 40 capas (30 Gated DeltaNet y 10 de atención dispersa), 256 expertos enrutados con top-8 más un experto compartido, hiperconexiones de 4 vías, una capa PLE y una cabeza MTP de una capa. La longitud de contexto es de 1.048.576 tokens. Su pipeline es image-text-to-text, por lo que soporta entrada multimodal de imagen y texto.

La relevancia de esta ficha radica en que documenta una receta de cuantización reproducible (MXFP8 solo en gate_proj, up_proj y down_proj de expertos enrutados) con un checkpoint de aproximadamente 57 GiB en disco y unos 38 GiB de pesos residentes en GPU, lo que lo hace desplegable en una única GPU de 96 GiB como la RTX PRO 6000 Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (Gated DeltaNet + atención dispersa), con capa PLE y cabeza MTP |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | no disponible (MoE con 256 expertos enrutados top-8 más experto compartido; no se especifica el total activo) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP8 (E4M3 con escala E8M0 por bloque de 32) en expertos enrutados; FP8 (float8_e4m3fn) en tabla PLE N-gram; resto en BF16; KV cache NVFP4; caché del indexador QSA en FP8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base es un finetune de Qwen/Qwen4-35B-A3B entrenado para gastar menos tokens en razonamiento. Mantiene el layout Qwen4MoeForConditionalGeneration con 40 capas: 30 capas Gated DeltaNet (atención lineal) y 10 capas de atención dispersa. Incorpora 256 expertos enrutados con activación top-8 más un experto compartido, hiperconexiones de 4 vías, una capa PLE (con tabla N-gram de embeddings) y una cabeza MTP de una capa para decodificación especulativa. La ventana de contexto alcanza 1.048.576 tokens.

La cuantización se realizó con ModelOpt v0.48.0 en modo MIXED_PRECISION. MXFP8 almacena pesos como FP8 E4M3 con una escala compartida de potencia de dos (E8M0) por cada bloque de 32 elementos, sin calibración de activaciones; para cada bloque se elige el exponente de redondeo a vecino más cercano o un paso menor, el que reconstruya con menor error cuadrático. Solo se cuantizan gate_proj, up_proj y down_proj de los expertos enrutados. La tabla PLE N-gram se toma como FP8 del checkpoint bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8 (128 shards de 160.003.584 x 128, unos 19,1 GiB) y se inserta en lugar de la tabla BF16. Permanecen en BF16: torre de visión, embeddings de tokens y lm_head, hiperconexiones, Gated DeltaNet, atención dispersa (incluido el indexador QSA), experto compartido, conv1d/key_proj/value_proj de PLE, routers MoE y cabeza MTP. No se detallan datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto y razonamiento con modo thinking más eficiente en tokens (objetivo del finetune).
- Procesamiento multimodal image-text-to-text (torre de visión en BF16).
- Generación de código y matemáticas (capacidad heredada del modelo base Qwen4; no se aportan métricas específicas).
- Soporte de tool calling / function calling mediante el parser qwen4 en vLLM.
- Soporte de agentes y razonamiento multi-paso con parser de razonamiento qwen4.
- Decodificación especulativa con cabeza MTP (3 tokens especulativos) para acelerar inferencia.
- Capacidades multilingües: no disponible (los idiomas no se especifican).
- Contexto largo de hasta 1.048.576 tokens, con caché KV NVFP4 y caché del indexador QSA en FP8.

## Casos de uso

- Razonamiento de contexto largo: análisis de documentos extensos (informes, expedientes, bases de código) de hasta un millón de tokens en una sola pasada, aprovechando la ventana completa y la caché NVFP4 para mantener varias secuencias concurrentes.
- Asistente de código en producción: integración vía API compatible con OpenAI (vLLM) con tool calling y parser de razonamiento, adecuado para pipelines de CI/CD que requieran explicaciones paso a paso.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo y capacidad multimodal para adjuntar capturas o imágenes, con decodificación especulativa MTP para reducir latencia.
- Análisis de documentos con imágenes: extracción y razonamiento sobre contratos, facturas o informes escaneados gracias al pipeline image-text-to-text y la torre de visión.
- Agentes autónomos multi-paso: orquestación de herramientas y planificación con razonamiento eficiente en tokens, útil para reducir coste por tarea en despliegues de agentes.
- Despliegue en una sola GPU de 96 GiB: servir el modelo con vLLM en una RTX PRO 6000 Blackwell para prototipos y entornos de investigación que no dispongan de clúster multi-GPU.
- Evaluación de fidelidad de cuantización: uso del checkpoint como referencia para estudiar el impacto de MXFP8 frente a FP8 y BF16 en modelos MoE con PLE.

## Benchmarks y rendimiento

Se presentan métricas de divergencia KL respecto al modelo BF16 de referencia (bottlecapai/ThinkingCap-Qwen4-35B-A3B), sobre 136 contextos de 2.048 tokens (278.392 posiciones evaluadas), con intervalos de confianza bootstrap al 95% sobre 48 clústeres.

| Candidato | KLD media | IC 95% | Mediana | Top-1 |
|---|---:|---|---:|---:|
| Este checkpoint | 0,026109 | [0,020753; 0,032601] | 0,006452 | 93,95% |
| mph/ThinkingCap-Qwen4-35B-A3B-MXFP8-BF16 | 0,025297 | [0,020235; 0,031350] | 0,006253 | 93,99% |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8 | 0,026264 | [0,020827; 0,032864] | 0,006449 | 93,98% |

Por estrato (KLD media):

| Estrato | Este checkpoint | FP8 |
|---|---:|---:|
| Literario | 0,049382 | 0,050080 |
| Código | 0,009343 | no disponible (dato truncado en la información) |

La diferencia puntual frente a FP8 es de 0,000155 a favor de este checkpoint, pero los intervalos se solapan casi por completo, por lo que se trata de una diferencia pequeña de fidelidad distribucional, no de un resultado separado. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Checkpoint en disco: aproximadamente 57 GiB.
- Pesos residentes en GPU: aproximadamente 38 GiB; la tabla PLE FP8 (unos 19,1 GiB) permanece anclada en RAM de host y se recolecta por token.
- VRAM recomendada: GPU de 96 GiB para contexto completo; con 0,95 de utilización de memoria cabe el contexto de 1.048.576 tokens y espacio para unas 6 secuencias concurrentes de longitud completa.
- GPU verificada: NVIDIA RTX PRO 6000 Blackwell (SM 12.0, 96 GiB). Los kernels MXFP8 MoE de SM100 requieren compute capability 10.x y no se seleccionan en SM 12.0; los expertos enrutados usan MarlinExperts (W8A16).
- Cabe en GPU de consumo: no disponible (no se documenta funcionamiento en GPUs tipo RTX 4090 de 24 GiB; el tamaño de pesos residentes lo hace improbable).
- Despliegue: vLLM con imagen vllm/vllm-openai:qwen4, frontend Rust, caché KV NVFP4, caché del indexador QSA en FP8 y decodificación especulativa MTP con 3 tokens.
- Latencia y throughput: no disponibles (no se aportan cifras).

## Comparativa con modelos similares

| Modelo | Cuantización | Contexto | KLD media vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (MXFP8) | MXFP8 en expertos + FP8 PLE | 1.048.576 | 0,026109 | apache-2.0 | Hugging Face |
| mph/ThinkingCap-Qwen4-35B-A3B-MXFP8-BF16 | MXFP8 con PLE BF16 | 1.048.576 | 0,025297 | apache-2.0 | Hugging Face |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8 | FP8 | 1.048.576 | 0,026264 | apache-2.0 | Hugging Face |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B (BF16) | BF16 | 1.048.576 | referencia | apache-2.0 | Hugging Face |

No se dispone de comparación con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Los kernels MXFP8 MoE de SM100 no se seleccionan en SM 12.0; en esa GPU se usa MarlinExperts W8A16, lo que puede afectar al rendimiento esperado.
- La evaluación de fidelidad es de divergencia KL sobre posiciones teacher-forced; no cubre trazas multi-turno muestreadas ni el efecto de la caché KV NVFP4 del servidor.
- La tabla PLE FP8 se recolecta en CPU, lo que añade dependencia de RAM de host (unos 19,1 GiB) y puede influir en latencia.
- Sesgos conocidos: no disponibles (no se documentan).
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de modelos generativos.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe.
- Licencia apache-2.0: permite uso comercial, pero deben respetarse las condiciones del modelo base y de los checkpoints derivados.
- El recuento de parámetros del repo no está verificado; no debe inferirse el tamaño del modelo a partir del tamaño de pesos ni estimarse VRAM a partir de él.
- Requiere --trust-remote-code y la imagen específica qwen4 de vLLM; no se garantiza compatibilidad con otras herramientas de serving.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mph/ThinkingCap-Qwen4-35B-A3B-MXFP8
- Modelo base BF16: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo base FP8: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA TensorRT Model Optimizer: https://github.com/NVIDIA/TensorRT-Model-Optimizer
- Checkpoint MXFP8 con PLE BF16: https://huggingface.co/mph/ThinkingCap-Qwen4-35B-A3B-MXFP8-BF16
