# mph/Swift-Qwen4-35B-A3B-MXFP8

## Resumen

Swift-Qwen4-35B-A3B-MXFP8 es una cuantización de precisión mixta del modelo vision-lenguaje ukisai/Swift-Qwen4-35B-A3B, publicada por el usuario mph. Se ha generado con NVIDIA TensorRT Model Optimizer (ModelOpt) v0.48.0 aplicando un esquema MXFP8 dinámico y sin calibración sobre las proyecciones de atención dispersa y las proyecciones de los expertos enrutados, mientras el resto de componentes permanece en BF16. El resultado es un checkpoint de aproximadamente 57 GiB en disco que reduce los pesos residentes en GPU a unos 38 GiB.

El modelo base es un transformer híbrido de tipo MoE con torre de visión, 40 capas (30 Gated DeltaNet y 10 de atención dispersa), 256 expertos enrutados con top-8 más un experto compartido, hiper-conexiones de 4 vías, una capa PLE y una cabeza MTP de una capa. Soporta una longitud de contexto de 1.048.576 tokens y una tabla N-gram PLE en FP8 que se mantiene anclada en RAM del host (unos 19,1 GiB) y se recolecta por token.

La relevancia de esta ficha radica en que documenta una receta de cuantización MXFP8 lista para servir con vLLM en hardware Blackwell, incluyendo decodificación especulativa MTP con 3 tokens y caché KV en NVFP4, lo que permite desplegar un modelo multimodal de contexto ultralargo en una sola GPU de 96 GiB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con visión (Qwen4MoeForConditionalGeneration): 40 capas (30 Gated DeltaNet, 10 atención dispersa), 256 expertos enrutados top-8 + experto compartido, hiper-conexiones 4 vías, capa PLE, cabeza MTP de 1 capa |
| Parámetros totales | 56.823.261.809 (según safetensors) |
| Parámetros activos | no disponible (top-8 sobre 256 expertos enrutados; el autor no publica el recuento activo exacto) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | MXFP8 (FP8 E4M3 con escala E8M0 compartida por bloque de 32 elementos) en atención dispersa y expertos enrutados; tabla PLE en FP8 (float8_e4m3fn); resto en BF16; caché KV en NVFP4; caché del indexador QSA en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), config de cuantización `hf_quant_config.json` con `quant_method: modelopt` y modo `MIXED_PRECISION` |

## Arquitectura y entrenamiento

El modelo base combina capas Gated DeltaNet (atención lineal recurrente) con capas de atención dispersa, una configuración híbrida pensada para sostener contextos de un millón de tokens con coste de atención subcuadrático en la mayoría de capas. La capa MoE emplea 256 expertos enrutados con activación top-8 más un experto compartido siempre activo, y el modelo incorpora hiper-conexiones de 4 vías para mejorar el flujo de gradiente y la estabilidad. La capa PLE implementa una tabla N-gram de embeddings que actúa como memoria léxica adicional, y la cabeza MTP de una capa habilita decodificación especulativa.

La cuantización de esta ficha no reentrena el modelo: aplica MXFP8 dinámico y sin calibración a `q_proj`, `k_proj`, `v_proj`, `o_proj` de la atención dispersa, al proyector `index_qk_proj` del indexador QSA y a `gate_proj`, `up_proj` y `down_proj` de los expertos enrutados. Permanecen en BF16 la torre de visión, el embedding de tokens y el `lm_head`, las hiper-conexiones, todas las proyecciones de Gated DeltaNet, el experto compartido, las proyecciones `conv1d`, `key_proj` y `value_proj` de PLE, los routers MoE y la cabeza MTP. La tabla PLE se sustituye por la versión FP8 del checkpoint ukisai/Swift-Qwen4-35B-A3B-FP8. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de 1.048.576 tokens.
- Comprensión de imagen y texto (pipeline image-text-to-text) mediante torre de visión en BF16.
- Razonamiento explícito con modo thinking, con parser de razonamiento `qwen4` disponible en vLLM.
- Tool calling y function calling, con parser de tool-calls `qwen4` y soporte de `--enable-auto-tool-choice`.
- Decodificación especulativa mediante cabeza MTP con 3 tokens de borrador.
- Capacidades multilingües: no disponible (el autor no publica el listado de idiomas).
- Memoria léxica N-gram vía capa PLE para mejorar la recuperación de entidades y términos poco frecuentes.

## Casos de uso

- Análisis de documentos extensos con imágenes: el modelo puede procesar contratos, informes o expedientes de cientos de miles de tokens junto con sus figuras y tablas escaneadas, gracias a la ventana de 1.048.576 tokens y a la torre de visión.
- Asistentes de código en producción: la integración con vLLM y el parser `qwen4` permiten exponer el modelo como endpoint compatible con OpenAI para autocompletado, revisión de parches y generación de tests dentro de pipelines de CI/CD.
- Atención al cliente multimodal: gestión de conversaciones multi-turno con contexto largo y adjuntos de imagen (capturas, tickets, fotos de producto) manteniendo coherencia a lo largo de sesiones extensas.
- Agentes autónomos con tool calling: el soporte de function calling y el modo thinking permiten construir agentes que planifican varios pasos, invocan APIs y verifican resultados intermedios.
- Búsqueda y recuperación aumentada sobre corpus masivos: con contexto de un millón de tokens se pueden inyectar directamente grandes conjuntos de documentos sin fragmentación agresiva, reduciendo la pérdida de contexto entre chunks.
- Despliegue en una sola GPU Blackwell: con unos 38 GiB de pesos residentes y caché KV NVFP4, encaja en una RTX PRO 6000 (96 GiB) sirviendo hasta seis secuencias de longitud completa simultáneas, lo que facilita entornos de investigación con hardware limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Checkpoint en disco: aproximadamente 57 GiB.
- Pesos residentes en GPU: aproximadamente 38 GiB; la tabla PLE FP8 (unos 19,1 GiB) permanece anclada en RAM del host y se recolecta por token.
- GPU verificada: NVIDIA RTX PRO 6000 Blackwell (SM 12.0, 96 GiB). En esta GPU los expertos enrutados usan `MarlinExperts` (W8A16) porque los kernels MXFP8 MoE de SM100 requieren compute capability 10.x.
- Cabe en GPU de consumo: no disponible; el modelo requiere al menos 96 GiB de VRAM para el contexto completo según la configuración verificada.
- Con `--gpu-memory-utilization 0.95` y caché KV NVFP4 cabe el contexto completo de 1.048.576 tokens con espacio para unas 6 secuencias concurrentes de longitud completa.
- Despliegue: imagen `vllm/vllm-openai:qwen4` con frontend Rust (`VLLM_USE_RUST_FRONTEND=1`), `--enable-prefix-caching`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8` y configuración especulativa MTP con 3 tokens. Para servir solo texto, añadir `--language-model-only`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mph/Swift-Qwen4-35B-A3B-MXFP8 | 56.823.261.809 | 1.048.576 | MXFP8 + FP8 PLE, resto BF16 | Apache 2.0 | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B | no disponible | 1.048.576 (según model card del derivado) | BF16 | no disponible | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B-FP8 | no disponible | 1.048.576 (según model card del derivado) | FP8 | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización MXFP8 es dinámica y sin calibración; no se documenta una evaluación de degradación de calidad frente al modelo base en BF16.
- La tabla PLE FP8 se mantiene en RAM del host, lo que añade latencia de recolección por token y requiere suficiente memoria del sistema (unos 19,1 GiB adicionales).
- En GPUs SM 12.0 los expertos enrutados caen a `MarlinExperts` W8A16 en lugar de los kernels MXFP8 MoE nativos, lo que puede reducir el rendimiento frente a SM100.
- El checkpoint no almacena escalas KV; la receta depende de las escalas QAT de Qwen4, por lo que la caché NVFP4 asume esa calibración.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; aplicable el riesgo habitual de los modelos generativos, no cuantificado por el autor.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base ukisai/Swift-Qwen4-35B-A3B antes de desplegar en producción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mph/Swift-Qwen4-35B-A3B-MXFP8
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base FP8: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-FP8
- NVIDIA TensorRT Model Optimizer: https://github.com/NVIDIA/TensorRT-Model-Optimizer
- vLLM: https://github.com/vllm-project/vllm
