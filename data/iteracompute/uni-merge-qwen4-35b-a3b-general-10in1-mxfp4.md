# IteraCompute/Uni-Merge-Qwen4-35B-A3B-General-10in1-MXFP4

## Resumen

Uni-Merge-Qwen4-35B-A3B-General-10in1-MXFP4 es una versión cuantizada del modelo de mezcla (merge) Uni-Merge-Qwen4-35B-A3B-General-10in1 publicado por inclusionAI y distribuida por IteraCompute. Se trata de un modelo de arquitectura MoE multimodal (pipeline image-text-to-text) derivado de la familia Qwen4-35B-A3B, resultado de fusionar diez variantes de propósito general del modelo base.

El problema que resuelve es el coste de memoria: los pesos en BF16 ocupan 105,84 GiB, lo que exige al menos dos GPU de 80 GB. La cuantización OCP MXFP4 (E2M1 con escalas E8M0 y grupo de 32) combinada con una tabla PLE en FP8-E4M3 reduce el artefacto a 40,95 GiB (-61,3 %), con 21,88 GiB de pesos en GPU y 19,07 GiB de PLE descargable, permitiendo inferencia en una única GPU de 32 GB como la RTX 5090.

La relevancia actual radica en que mantiene en BF16 nativo los módulos sensibles a la cuantización (visión, MTP, routers MoE, puertas de expertos compartidos, puertas de estado DeltaNet, embeddings, lm_head y normas), mientras cuantiza 20.610 matrices del bloque LLM y MoE, con una fidelidad de reconstrucción de pesos medida de 18,902 dB de SQNR medio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen4 (`qwen4_moe`) con DeltaNet y MTP; multimodal image-text-to-text |
| Parametros totales | 35B (según nomenclatura del modelo; recuento no verificado) |
| Parametros activos | A3B (indicado en el nombre; dato no verificado en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | OCP MXFP4 (E2M1 + E8M0, grupo 32) para matrices LLM/MoE; FP8-E4M3 para tabla PLE; BF16 nativo para módulos protegidos; formato `compressed-tensors` |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (10 shards, 40,95 GiB), integrable en transformers y vLLM |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de la familia Qwen4-35B-A3B, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token según la nomenclatura A3B. Incluye componentes específicos citados en la model card: MTP (multi-token prediction), puertas de estado DeltaNet (atención lineal/estado), routers MoE, expertos compartidos con puertas y un codificador visual (333 tensores en `model.visual.*`). El modelo base es el resultado de una fusión de diez variantes de propósito general (merge 10-en-1) de Qwen4-35B-A3B.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras etapas de alineación. La contribución técnica de este repositorio es la cuantización: un esquema protegido que deja en BF16 los 24,39 GiB correspondientes a visión, MTP, routers, puertas, embeddings, lm_head y normas, y cuantiza a MXFP4 las 20.610 matrices del bloque LLM y MoE (16,57 GiB empaquetados). La tabla PLE se almacena en FP8-E4M3 con escala global escalar (19,07 GiB), lo que permite descargarla de la GPU. Se verificó la divisibilidad por grupo 32, las formas de las escalas E8M0, ausencia de NaN/Inf y un SHA256SUMS bit a bit.

## Capacidades

- Generación de texto y razonamiento conversacional en inglés y chino.
- Comprensión de imagen y texto (pipeline image-text-to-text) mediante el codificador visual protegido en BF16.
- Predicción multi-token (MTP, 31 tensores protegidos) para acelerar la decodificación especulativa.
- Modelo base de fusión de diez variantes generales, orientado a tareas de propósito general.
- Soporte de despliegue en vLLM a través de `compressed-tensors`.
- No se documenta en la información disponible soporte explícito de tool calling, agentes, audio ni modo thinking con etiquetas think.

## Casos de uso

- Asistentes conversacionales bilingües inglés-chino: el modelo cubre ambos idiomas y su naturaleza MoE con ~3B activos reduce el coste por token en despliegues de alto volumen.
- Descripción y extracción de información de imágenes: el codificador visual en BF16 permite tareas de image-text-to-text sin pérdida de precisión en la rama visual.
- Inferencia en una única GPU consumidora (RTX 5090 de 32 GB u GPU de 48 GB): con 21,88 GiB de pesos en GPU y la tabla PLE descargada a CPU o disco, encaja en hardware no profesional.
- Sustitución de despliegues BF16 de dos GPU de 80 GB: reduce el footprint total de 105,84 GiB a 40,95 GiB (-61,3 %) sin cambiar de API.
- Servicios de generación con decodificación especulativa: los tensores MTP protegidos en BF16 sostienen el entrenamiento e inferencia del módulo multi-token prediction.
- Evaluación de calidad de cuantización en pipelines de ML: el SQNR de reconstrucción de 18,902 dB permite comparar frente a variantes BF16 y NVFP4 antes de fijar un modelo en producción.
- Despliegue en entornos ROCm y NVIDIA Ampere/Hopper/Blackwell: el formato MXFP4 con `compressed-tensors` es compatible con vLLM en esas plataformas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card declara una rejilla de resultados vacía (`results: []`). El único dato cuantitativo reportado es la fidelidad de reconstrucción de pesos: SQNR medio de 18,902 dB (mínimo 16,80 dB, RMSE equivalente 11,35 %) sobre 1.677 tensores comparados con la revisión BF16 fijada (`9b5786bb`).

## Requisitos de hardware

- VRAM: aproximadamente 21,88 GiB para pesos cuantizados en GPU más 19,07 GiB de tabla PLE en FP8 descargable; el artefacto completo en disco mide 40,95 GiB.
- GPU recomendadas: una RTX 5090 de 32 GB o cualquier GPU de 48 GB; compatible con Blackwell (W4A4/Marlin), Ampere, Hopper y AMD ROCm.
- El modelo original BF16 exige dos GPU de 80 GB; esta versión puede ejecutarse en una sola GPU consumidora.
- Opciones de despliegue: vLLM (soporte `compressed-tensors` y MXFP4), transformers; el autor no menciona llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; deberán medirse en el runtime de destino.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Footprint |
|---|---|---|---|---|---|
| Uni-Merge-Qwen4-35B-A3B-General-10in1-MXFP4 (este) | 35B totales / ~3B activos | No disponible | MXFP4 + FP8 PLE | Apache 2.0 | 40,95 GiB (21,88 GiB GPU) |
| Uni-Merge-Qwen4-35B-A3B-General-10in1 (BF16) | 35B totales / ~3B activos | No disponible | BF16 | Apache 2.0 | 105,84 GiB |
| Uni-Merge-Qwen4-35B-A3B-General-10in1-NVFP4 | 35B totales / ~3B activos | No disponible | NVFP4 | Apache 2.0 | No disponible |

No hay datos comparativos de rendimiento (benchmarks) entre estas variantes en la información disponible.

## Limitaciones y advertencias

- El SQNR de reconstrucción mide fidelidad de pesos, no rendimiento en tareas; los benchmarks de código, agentes y multimodal deben validarse en el runtime vLLM/SGLang de destino.
- Solo se declaran inglés y chino; no hay garantía de calidad en otros idiomas.
- La longitud de contexto no está documentada en la información disponible.
- Riesgo de alucinación habitual en modelos generativos; no se documentan mitigaciones específicas.
- La cuantización reduce calidad frente a BF16; el SQNR mínimo registrado es de 16,80 dB en algunos tensores.
- Licencia Apache 2.0 heredada del modelo upstream; no hay restricciones comerciales adicionales declaradas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el modelo y la cuantización son muy recientes (creado el 2026-12-30), por lo que no hay evidencia comunitaria de estabilidad en producción.
- La cuantización FP8 de la tabla PLE usa una escala global escalar; cambios en el runtime pueden afectar la fidelidad de la reconstrucción.
- El nombre incluye "35B-A3B" y "MXFP4" como metadatos del autor; el recuento de parámetros no está verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/Uni-Merge-Qwen4-35B-A3B-General-10in1-MXFP4
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
- Variante NVFP4: https://huggingface.co/IteraCompute/Uni-Merge-Qwen4-35B-A3B-General-10in1-NVFP4
- Compressed-tensors (vLLM): https://github.com/vllm-project/compressed-tensors
- Plataforma IteraCompute: https://iteracompute.com/ y catálogo https://iteracompute.com/models/
- Enrutado API: https://iteracompute.com/auto/
- Precios: https://iteracompute.com/pricing/
- IteraBot Desktop: https://iteracompute.com/harness/ y Microsoft Store https://apps.microsoft.com/detail/9MT45W3LQC6N
