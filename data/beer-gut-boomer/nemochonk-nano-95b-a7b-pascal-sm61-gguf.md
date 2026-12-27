# Beer-Gut-Boomer/NemoChonk-Nano-95B-A7B-Pascal-sm61-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Pascal-sm61-GGUF es una cuantización GGUF v3 del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario Beer-Gut-Boomer bajo la marca "Pascal Factory". El objetivo declarado es ofrecer una build específicamente optimizada para GPUs NVIDIA Pascal (`sm_61`, como P6000, P40 o GTX 1080 Ti) con soporte de instrucciones `dp4a`, evitando cuantizaciones `IQ*` con tablas de consulta, anchos de bit impares (`Q3_K`/`Q5_K`) y tensores `BF16`/`F16` en el tronco. El pipeline declarado es `image-text-to-text`, e incluye un proyector de visión separado en `Q8_0`.

El modelo base es un híbrido de capas de recurrencia lineal (Gated Delta Product) y atención dispersa (DeepSeek Sparse Attention), con 28 capas Latent-MoE sobre un tronco denso de 5.034B parámetros. La build publicada corresponde a la variante sin podar (512/512 expertos por capa, 95.2B parámetros, 100.2B incluyendo MTP y visión), con un tamaño objetivo de 54.91 GiB repartido en dos shards GGUF. Es relevante ahora porque propone una vía para ejecutar modelos MoE de gran tamaño en hardware Pascal antiguo mediante cuantización `Q4_K-FP64M`, imatrix en FP64 y streaming de capas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 29 capas Gated Delta Product (recurrencia lineal) + 7 (+1 NextN) capas DeepSeek Sparse Attention + 28 (+1) capas Latent-MoE sobre tronco denso |
| Parámetros totales | 95.2B (100.2B incluyendo MTP y visión) |
| Parámetros activos | 7B (A7B, según el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | `Q4_K-FP64M` (pesos del tronco), `Q8_0` (proyector de visión `mmproj`), imatrix FP64 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other` en HF); herramienta de cuantización bajo GNU AGPL-3.0-or-later |
| Formato de pesos | GGUF v3 (2 shards `≤44 GiB`), más `mmproj` GGUF y fichero `.imatrix` |

## Arquitectura y entrenamiento

El tronco del modelo base combina tres componentes: 29 capas Gated Delta Product (GDP) de recurrencia lineal con estado en `F32` (~21.8 MiB totales), 7 capas DeepSeek Sparse Attention con 16 cabezas de consulta y 1 KV (`topk=2048`, KV+Indexer en `Q8_0` a 8.50 KiB/token) más una capa NextN adicional, y 28 capas Latent-MoE (más una NextN) con proyección `3072 <-> 768` y experto compartido. El tronco denso incluye 3 MLPs `squared_relu` (`h=3072, ff=12288`), un mezclador Hyper-Connection de 3 flujos y embeddings de vocabulario 262.144. Los pesos base se declaran 100% sin modificar (sin abliteration).

El proceso de cuantización emplea una imatrix FP64 de 64 chunks (541.8 MiB) y cuantización por capas en streaming para evitar desbordamiento de memoria. Para las variantes podadas (REAP) se define una puntuación de saliencia dual por experto calculada en FP64 combinando normas de `W_down` con estadísticas `in_sum2` de la imatrix, y una puntuación espectral para la capa MTP `blk.40`. En esta build concreta (512/512) no se aplica poda. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento en un modelo híbrido MoE de 95.2B con 7B activos.
- Capacidad de visión a través del proyector `mmproj-Q8_0.gguf` (pipeline `image-text-to-text`).
- Decodificación especulativa mediante la capa NextN (MTP) incluida en el modelo.
- Atención dispersa con `topk=2048` para reducir coste de contexto largo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inferencia en hardware Pascal legacy: ejecutar un MoE de 95.2B en GPUs como P6000, P40 o GTX 1080 Ti gracias a la build `sm_61` con `dp4a` y cuantización `Q4_K-FP64M`, evitando kernels incompatibles con Pascal.
- Despliegue en configuraciones de doble GPU de 48 GB: los dos shards de 54.91 GiB están dimensionados para dual P6000/P40 o una GPU de 24 GB con `PF-Strata` (streaming desde RAM del host).
- Tareas de imagen-texto: el proyector de visión `Q8_0` permite procesar entradas visuales junto con texto en pipelines de descripción de imágenes o extracción de información de documentos.
- Experimentación con cuantización de precisión mixta: el uso de imatrix FP64 y `Q4_K-FP64M` sirve como referencia para estudiar el impacto de cuantización en modelos MoE híbridos.
- Evaluación de decodificación especulativa: la capa NextN (MTP) permite medir ganancias de throughput en hardware con poca memoria de banda ancha.
- Investigación en poda de expertos (REAP): la escalera de versiones publicada (95B, 73B, 50B, 39B) sirve para comparar calidad frente a número de expertos retenidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~54.91 GiB para el tronco `Q4_K-FP64M` (dos shards) más ~1.70 GiB del proyector de visión.
- GPU recomendadas según el autor: dual P6000 o dual P40 (48 GB) para carga completa en VRAM; una GPU de 24 GB con streaming desde RAM del host (`PF-Strata`).
- Compatibilidad consumer: no cabe en GPUs consumer modernas de 24 GB sin streaming; las variantes podadas (39B, ~21.5 GiB) están diseñadas para una P6000/P40 de 24 GB o dual GTX 1080 Ti (22 GB) 100% en VRAM.
- Opciones de despliegue: llama.cpp (formato GGUF v3), con soporte de `mmproj` para visión; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Pascal-sm61-GGUF (esta build) | 95.2B (7B activos) | no disponible | mistral-5-ecosystem-open-weight-license | GGUF v3, 2 shards, 0 descargas |
| NemoChonk-Nano-73B-A7B-REAP384-Pascal-sm61-GGUF | ~72.7B (384/512 expertos) | no disponible | misma licencia | en construcción, retenida tras test gate |
| NemoChonk-Nano-50B-A7B-REAP256-Pascal-sm61-GGUF | ~50.1B (256/512 expertos) | no disponible | misma licencia | en construcción |
| NemoChonk-Nano-39B-A7B-REAP192-Pascal-sm61-GGUF | ~38.9B (192/512 expertos) | no disponible | misma licencia | en construcción |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95.2B | no disponible | mistral-5-ecosystem-open-weight-license | modelo base en BF16 |

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y el autor indica que los pesos de 54.91 GiB estaban "subiendo" en el momento de la publicación; la integridad de los shards no está verificada (SHA-256 "pending").
- El recuento de parámetros no está verificado por Hugging Face; no debe inferirse VRAM a partir de él.
- Las variantes podadas (73B, 50B, 39B) están retenidas tras un test gate de precisión en hardware `sm_61` y no están disponibles públicamente.
- La licencia `mistral-5-ecosystem-open-weight-license` es condicional (AMBER Conditional Attribution) e incluye un `USAGE_POLICY.md`; es necesario revisar restricciones de uso comercial.
- La herramienta de cuantización se distribuye bajo GNU AGPL-3.0-or-later, lo que puede afectar a integraciones derivadas.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- No se especifican idiomas soportados ni longitud de contexto máxima.
- El hardware objetivo (Pascal `sm_61`) limita el soporte de kernels y operaciones disponibles en comparación con arquitecturas más recientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/NemoChonk-Nano-95B-A7B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante 73B: https://huggingface.co/Beer-Gut-Boomer/NemoChonk-Nano-73B-A7B-REAP384-Pascal-sm61-GGUF
- Variante 50B: https://huggingface.co/Beer-Gut-Boomer/NemoChonk-Nano-50B-A7B-REAP256-Pascal-sm61-GGUF
- Variante 39B: https://huggingface.co/Beer-Gut-Boomer/NemoChonk-Nano-39B-A7B-REAP192-Pascal-sm61-GGUF
