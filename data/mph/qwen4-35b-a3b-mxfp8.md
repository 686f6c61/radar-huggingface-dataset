# mph/Qwen4-35B-A3B-MXFP8

## Resumen

Qwen4-35B-A3B-MXFP8 es una cuantización de precisión mixta del modelo vision-language Qwen4-35B-A3B, publicada por el usuario mph. Se ha generado con NVIDIA TensorRT Model Optimizer (ModelOpt) v0.48.0 y combina pesos MXFP8 (FP8 E4M3 con escala compartida E8M0 por bloque de 32 elementos) en los expertos enrutados con pesos BF16 en el resto de componentes. La tabla PLE de n-gramas se sustituye por la versión FP8 del checkpoint oficial Qwen4-35B-A3B-FP8.

El modelo base es un MoE vision-language de la familia Qwen4 con 40 capas (30 Gated DeltaNet y 10 de atención dispersa), 256 expertos enrutados con top-8 más un experto compartido, hyper-conexiones de 4 vías, una capa PLE y una cabeza MTP de una capa. La longitud de contexto es de 1.048.576 tokens, lo que lo sitúa en la gama de contexto largo extremo.

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada con fidelidad distribucional prácticamente idéntica al release FP8 oficial (KLD medio de 0,024730 frente a 0,024881) pero con un checkpoint de unos 57 GiB en disco y unos 38 GiB de pesos residentes en GPU, lo que facilita el despliegue en hardware de 96 GiB como la RTX PRO 6000 Blackwell.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con Gated DeltaNet y atención dispersa (Qwen4MoeForConditionalGeneration) |
| Parámetros totales | no disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño de pesos) |
| Parámetros activos | no disponible (top-8 de 256 expertos enrutados más experto compartido; cifra exacta no disponible) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | MXFP8 (FP8 E4M3 con escala E8M0 por bloque de 32) en expertos enrutados; FP8 (float8_e4m3fn) en tabla PLE; BF16 en el resto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE vision-language con 40 capas: 30 capas Gated DeltaNet (atención lineal con convolución y proyecciones in_proj/out_proj) y 10 capas de atención dispersa con un indexador QSA. Incluye 256 expertos enrutados con activación top-8, un experto compartido, hyper-conexiones de 4 vías, una capa PLE (probablemente "positional language embedding" o módulo de n-gramas) y una cabeza MTP (multi-token prediction) de una capa. El pipeline es image-text-to-text, por lo que incorpora una torre visual.

Esta ficha no describe el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO); esa información no está disponible en la documentación proporcionada. La cuantización sí está documentada: ModelOpt v0.48.0 aplica MXFP8 únicamente a las proyecciones gate_proj, up_proj y down_proj de los expertos enrutados, sin calibración de activaciones. Para cada bloque de 32 elementos se conserva el exponente redondeado al más cercano o un paso menor, el que reconstruya el bloque con menor error cuadrático. La tabla PLE de n-gramas se toma del checkpoint FP8 oficial y se mantiene en FP8 con 128 shards de 160.003.584 × 128 (unos 19,1 GiB) más un weight_scale escalar. Permanecen en BF16 la torre visual, embeddings de tokens y lm_head, hyper-conexiones, Gated DeltaNet, atención dispersa, experto compartido, routers MoE y la cabeza MTP.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre visual en BF16.
- Soporte de tool calling y function calling, con parser qwen4 en vLLM y flag --enable-auto-tool-choice.
- Razonamiento multi-paso y agentes, con parser de razonamiento qwen4.
- Decodificación especulativa mediante la cabeza MTP con 3 tokens especulativos.
- Capacidades multilingües: no se detallan idiomas concretos en la información disponible.
- Modo de razonamiento (reasoning parser) integrado en el servidor vLLM.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1.048.576 tokens, manteniendo el historial completo de la interacción sin truncar.
- Análisis de documentos extensos con imágenes: al ser image-text-to-text, puede procesar informes, contratos o papers con figuras y tablas en una sola pasada, aprovechando el contexto largo para razonar sobre el documento completo.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD mediante el servidor vLLM con parser qwen4 para invocar herramientas de build, test o despliegue.
- Agentes autónomos multi-paso: la combinación de reasoning parser, tool calling y decodificación especulativa MTP permite construir agentes que planifican, ejecutan herramientas y verifican resultados con baja latencia.
- Asistencia científica y técnica: los estratos de evaluación muestran buena fidelidad en dominios scientific y encyclopedic (KLD 0,016797 y 0,024304 respectivamente), adecuado para resumen y extracción de literatura técnica.
- Despliegue en hardware de 96 GiB: con unos 38 GiB de pesos residentes y la tabla PLE en RAM de host, cabe en una RTX PRO 6000 Blackwell sirviendo hasta unas 6 secuencias concurrentes de longitud completa con KV cache NVFP4.
- Servicio de solo texto: con --language-model-only se puede prescindir de la torre visual para reducir requisitos en cargas puramente textuales.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.); solo ofrece métricas de fidelidad distribucional frente al modelo BF16. Se reproducen a continuación.

Divergencia KL (BF16 referencia ‖ candidato), vocabulario completo, 136 contextos de 2.048 tokens (278.392 posiciones):

| Candidato | KLD media | IC bootstrap 95% | Mediana | Top-1 |
|---|---:|---|---:|---:|
| Este checkpoint | 0,024730 | [0,019740, 0,030774] | 0,006190 | 94,04% |
| mph/Qwen4-35B-A3B-MXFP8-BF16 | 0,023881 | [0,019053, 0,029627] | 0,006020 | 94,11% |
| Qwen/Qwen4-35B-A3B-FP8 | 0,024881 | [0,019916, 0,030824] | 0,006181 | 94,05% |

KLD media por estrato:

| Estrato | Este checkpoint | FP8 oficial |
|---|---:|---:|
| Literary | 0,046529 | 0,046562 |
| Code | 0,008472 | 0,008703 |
| Encyclopedic | 0,024304 | 0,024182 |
| Multilingual | 0,026744 | 0,027286 |
| Scientific | 0,016797 | 0,016867 |

Top-1 agreement con el padre BF16 por estrato:

| Estrato | Este checkpoint | FP8 oficial |
|---|---:|---:|
| Literary | 90,58% | 90,56% |
| Code | 97,32% | 97,36% |
| Encyclopedic | 93,76% | 93,72% |
| Multilingual | 93,51% | 93,34% |
| Scientific | 95,15% | 95,38% |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- Checkpoint en disco: aproximadamente 57 GiB.
- Pesos residentes en GPU: aproximadamente 38 GiB; la tabla PLE FP8 (unos 19,1 GiB) permanece fijada en RAM de host y se recolecta por token.
- GPU verificada: NVIDIA RTX PRO 6000 Blackwell (SM 12.0, 96 GiB) con la imagen vllm/vllm-openai:qwen4.
- Los kernels MXFP8 MoE para SM100 requieren compute capability 10.x y no se seleccionan en SM 12.0; en esa GPU los expertos enrutados usan MarlinExperts (W8A16).
- Cabe en GPU de consumo de gama alta con 48 GiB o más si se ajusta la longitud de contexto y la utilización de memoria; no se documentan pruebas en RTX 4090 (24 GiB), donde los pesos residentes no cabrían completos.
- Despliegue recomendado: vLLM con imagen qwen4, frontend Rust, KV cache NVFP4, indexer QSA en FP8 y decodificación especulativa MTP con 3 tokens.
- Con gpu-memory-utilization 0,95 el contexto completo de 1.048.576 tokens cabe con espacio para unas 6 secuencias concurrentes de longitud completa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Cuantización | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mph/Qwen4-35B-A3B-MXFP8 | MXFP8 + FP8 PLE + BF16 resto | 1.048.576 | Apache 2.0 | Hugging Face | KLD media 0,024730 |
| Qwen/Qwen4-35B-A3B-FP8 | FP8 | 1.048.576 | Apache 2.0 | Hugging Face | KLD media 0,024881 |
| mph/Qwen4-35B-A3B-MXFP8-BF16 | MXFP8 + BF16 PLE | 1.048.576 | Apache 2.0 | Hugging Face | KLD media 0,023881 |
| Qwen/Qwen4-35B-A3B | BF16 | 1.048.576 | Apache 2.0 | Hugging Face | Referencia BF16 |

## Limitaciones y advertencias

- La evaluación publicada mide fidelidad distribucional (KLD) frente a BF16, no precisión en tareas; no hay benchmarks de MMLU, HumanEval u otros que permitan comparar rendimiento real.
- Las diferencias de KLD frente al FP8 oficial son pequeñas y los intervalos de confianza se solapan casi por completo; no debe interpretarse como una mejora separada y significativa.
- La tabla PLE FP8 debe recolectarse desde RAM de host por token, lo que añade latencia y requiere memoria de host suficiente (unos 19,1 GiB).
- En SM 12.0 no se usan los kernels MXFP8 MoE nativos; se recurre a MarlinExperts W8A16, lo que puede alterar el rendimiento respecto a SM100.
- La ventana de 1.048.576 tokens exige reservar memoria para la KV cache NVFP4; con utilización 0,95 solo caben unas 6 secuencias concurrentes de longitud completa.
- No se detallan idiomas soportados ni sesgos conocidos; la información sobre composición del dataset de entrenamiento no está disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de las dependencias (ModelOpt, vLLM) en producción.
- El checkpoint depende de --trust-remote-code y de la imagen vllm/vllm-openai:qwen4; otras versiones de vLLM pueden no cargar el formato modelopt_mixed.
- La evaluación excluye trazas multi-turno muestreadas y la KV cache NVFP4 del servidor, por lo que el comportamiento en producción puede diferir del KLD reportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mph/Qwen4-35B-A3B-MXFP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Variante MXFP8 con PLE en BF16: https://huggingface.co/mph/Qwen4-35B-A3B-MXFP8-BF16
- NVIDIA TensorRT Model Optimizer: https://github.com/NVIDIA/TensorRT-Model-Optimizer
