# Hugme06/Qwen4-35B-A3B-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-NVFP4-GGUF es una conversión a formato GGUF del modelo Qwen4-35B-A3B en cuantización NVFP4, publicado por el usuario Hugme06. El modelo base, RadixArk/Qwen4-35B-A3B-NVFP4, es a su vez una cuantización NVFP4 realizada con NVIDIA Model Optimizer sobre el Qwen4-35B-A3B original de Alibaba, un modelo MoE (Mixture of Experts) de arquitectura híbrida que combina Gated DeltaNet con Qwen Sparse Attention.

La relevancia de esta ficha radica en que ofrece una versión GGUF de un MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones de parámetros activos (A3B), cuantizado de forma agresiva (NVFP4 en los expertos enrutados, Q8_0 en el tronco denso) para que pueda ejecutarse en hardware con presupuesto de memoria muy ajustado, incluyendo iPhones con 12 GB de RAM mediante Metal. El repositorio ocupa 130 GB en total y contiene 6 archivos GGUF, todos necesarios para la inferencia.

La conversión preserva bit a bit los datos NVFP4 del modelo fuente en las 40 capas MoE y re-cuantiza el resto del tronco denso a Q8_0 para reducir el consumo de memoria manteniendo una pérdida cercana a cero. Requiere una build de llama.cpp con soporte NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: Gated DeltaNet (atención lineal) + Qwen Sparse Attention (QSA) + capas MoE enrutadas |
| Parametros totales | ~35.000 millones (nombre del modelo); 9.619.429.600 parámetros en metadatos del Hub para los pesos del repo GGUF |
| Parametros activos | ~3.000 millones (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4, grupo 16, escalas de bloque FP8-E4M3) en expertos enrutados; FP8-E4M3 en tabla PLE n-gram; Q8_0 en tronco denso (atención lineal, QSA + indexer, hyper-connections, experto compartido, routers, norms, embedding, lm_head, capa MTP) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (6 archivos, ~43,9 GB; repo total 130 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina Gated DeltaNet (una forma de atención lineal/state-space) con Qwen Sparse Attention (QSA) y capas MoE enrutadas en 40 capas. Incluye además mecanismos como hyper-connections, experto compartido, routers, una tabla PLE n-gram en la capa 1 y una capa MTP (multi-token prediction) para decodificación especulativa. La cuantización NVFP4 del modelo fuente se realizó con NVIDIA Model Optimizer.

La conversión GGUF de Hugme06 mantiene los expertos enrutados en NVFP4 bit-exacto (fused como `ffn_gate_exps`, `ffn_up_exps` y `ffn_down_exps` con tensores `.scale` e `.input_scale` F32 por experto) y re-cuantiza el tronco denso desde BF16 a Q8_0. El objetivo declarado es que el backbone denso quepa en el presupuesto Metal de 12 GB de los iPhone, dejando espacio para una caché de expertos MoE de 3 GiB y el contexto de borrador MTP embebido. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto conversacional (tag `conversational` en el Hub).
- Razonamiento y matemáticas: capacidades esperables en un MoE de la familia Qwen4, aunque no hay datos específicos en la información disponible.
- Generación de código: no confirmado explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no listados).
- Decodificación especulativa mediante capa MTP incluida en el GGUF.
- Endpoints compatibles (tag `endpoints_compatible`).

## Casos de uso

- Inferencia local en dispositivos Apple con 12 GB de RAM: el diseño del GGUF (tronco Q8_0 + caché de expertos de 3 GiB + MTP embebido) está pensado para ejecutarse en iPhone con Metal, permitiendo un MoE de 35B en hardware móvil.
- Servicio de chat conversacional con presupuesto de memoria reducido: al activar solo ~3B parámetros por token, el modelo ofrece throughput alto en GPUs consumer o nodos con poca VRAM, adecuado para atención al cliente automatizada multi-turno.
- Despliegue en servidores con llama.cpp y soporte NVFP4: integrable en pipelines de inferencia que ya usen llama.cpp con los kernels `mul_mm_id_tensor_nvfp4` (Metal) o `vec_dot_nvfp4_q8_0` (CPU).
- Prototipado e investigación de cuantización NVFP4: el repo sirve como referencia de conversión GGUF de un MoE con expertos en W4A4 y tronco Q8_0, útil para estudiar el impacto de la cuantización mixta.
- Evaluación de decodificación especulativa con MTP: la capa MTP incluida permite medir ganancias de latencia en entornos con llama.cpp.
- Despliegue en entornos con restricciones de licencia permisivas: al ser Apache-2.0, puede usarse comercialmente sin restricciones adicionales conocidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repo GGUF ocupa ~43,9 GB en disco (6 archivos, todos necesarios). El diseño apunta a un presupuesto de 12 GB en iPhone (tronco denso Q8_0 + 3 GiB de caché de expertos MoE + contexto MTP), por lo que en GPUs consumer de 24 GB o más debería caber con caché de expertos ampliada.
- GPU recomendadas: no disponibles explícitamente; el modelo está optimizado para Metal (Apple Silicon / iPhone) y CPU con kernels NVFP4. Para GPUs NVIDIA no hay datos en la información disponible.
- Cabe en consumer GPU: sí, según el diseño declarado para 12 GB en iPhone; en GPUs consumer de 16-24 GB es plausible con caché de expertos reducida, aunque no está confirmado.
- Opciones de despliegue: llama.cpp con soporte NVFP4 (obligatorio); endpoints compatibles según tags del Hub. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hugme06/Qwen4-35B-A3B-NVFP4-GGUF | ~35B totales / ~3B activos | no disponible | Apache-2.0 | GGUF (NVFP4 + Q8_0) | Conversión GGUF para llama.cpp con NVFP4 |
| RadixArk/Qwen4-35B-A3B-NVFP4 | ~35B totales / ~3B activos | no disponible | Apache-2.0 | NVFP4 (modelo fuente) | Modelo base cuantizado con NVIDIA Model Optimizer |
| Qwen4-35B-A3B (original Alibaba) | ~35B totales / ~3B activos | no disponible | no disponible | BF16 (presumible) | Modelo original de Alibaba; datos no confirmados en la información disponible |

No se dispone de datos de rendimiento para comparar cualitativamente con alternativas de la misma categoría.

## Limitaciones y advertencias

- Requiere una build de llama.cpp con soporte NVFP4; sin ella el modelo no puede cargarse correctamente.
- Los 6 archivos GGUF son obligatorios; no se puede usar un subconjunto.
- El tamaño total del repo (130 GB) es mucho mayor que el tamaño de los pesos (~43,9 GB), probablemente por revisiones o archivos adicionales; hay que verificar qué archivos descargar.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles, lo que impide garantizar cobertura multilingüe.
- Licencia Apache-2.0 permisiva para uso comercial, pero el modelo base y la cuantización son de terceros (RadixArk) y del Qwen4 original de Alibaba; conviene verificar las condiciones del modelo original.
- La cuantización NVFP4 en expertos (W4A4) puede degradar la precisión frente al BF16 original; no hay benchmarks que cuantifiquen la pérdida.
- No hay información sobre tool calling, agentes ni capacidades de visión/audio; no asumirlas en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hugme06/Qwen4-35B-A3B-NVFP4-GGUF
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
