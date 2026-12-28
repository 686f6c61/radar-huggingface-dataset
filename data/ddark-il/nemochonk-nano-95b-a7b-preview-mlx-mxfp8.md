# ddark-il/NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP8

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP8 es una conversion experimental a MXFP8 del tronco de `ddark-il/NemoChonk-Nano-95B-A7B-Preview-MLX-Lossless`, que a su vez es un repack en formato MLX del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview` (Mistral 5 Nano Preview, NemoChonk) de Mistral AI. El modelo original es un transformer MoE de 95.2B parametros totales con 6.7B activos, orientado a tareas de vision-lenguaje (pipeline `image-text-to-text`) y equipado con una cabeza MTP (multi-token prediction) de profundidad 3.

Esta variante concreta cuantiza 210 modulos no-expertos del tronco de BF16 a MXFP8 (`bits=8`, `group_size=32`, `mode=mxfp8`): proyecciones de atencion, MLPs densos y de expertos compartidos, proyecciones latentes de expertos enrutados, el `wq_b` del indexer, embeddings de token y la LM head. El resto del checkpoint (expertos enrutados en MXFP4 nativo, cabeza MTP, vision tower, projector multimodal, normas, routers y tensores auxiliares) permanece identico al padre Lossless.

El objetivo declarado es reducir memoria y ancho de banda de pesos: los tensores del modelo pasan de 63.12 GB a 58.34 GB (-4.78 GB) y los pesos activos de texto por paso de decodificacion caen de unos 9.32 GB a 5.32 GB (-43%). No es un build lossless frente al camino FP8 oficial de Mistral: cuantiza 122 modulos adicionales que Mistral mantiene en BF16 y no reutiliza sus tensores `qscale`. Esta etiquetado como experimental y pensado exclusivamente para oMLX en Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia `mistral_large5`) con vision tower, projector multimodal y cabeza MTP de profundidad 3 |
| Parametros totales | 95.2B (según upstream Mistral 5 Nano Preview) |
| Parametros activos | 6.7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 en 210 modulos no-expertos del tronco (`bits=8`, `group_size=32`); MXFP4 nativo en expertos enrutados; BF16/F32 en normas, routers, vision tower, projector y otros tensores |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors en formato MLX/oMLX (13 shards, 1,473 tensores: 599 BF16, 338 F32, 268 U32, 268 U8) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Mistral Large 5, con 95.2B parametros totales y 6.7B activos. Incluye un vision tower y un projector multimodal que habilitan la entrada image-text-to-text, una cabeza MTP de profundidad 3 para decodificacion especulativa y componentes propios de la arquitectura `mistral_large5`: proyecciones de atencion GDP, un indexer con `wq_b` y `wk`/`weights_proj`, y proyecciones latentes para los expertos enrutados. Los expertos enrutados del checkpoint ya estaban en MXFP4 nativo.

Esta conversion no aplica pruning, distillation, fine-tuning ni compactacion de canales. Parte del repack BF16-preserving (`MLX-Lossless`, revision base `8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07`) y convierte a MXFP8 los 210 modulos no-expertos con escalas nuevas calculadas para MLX, sin reutilizar los qscales de Mistral. Los datos de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada; las capacidades y resultados de referencia remiten a la model card del modelo upstream de Mistral.

## Capacidades

- Generacion de texto conversacional multilingue en mas de 40 idiomas, incluido el espanol.
- Entrada multimodal image-text-to-text mediante vision tower y projector incluidos en el checkpoint.
- Razonamiento de multiples pasos y uso en agentes, segun las capacidades declaradas del upstream.
- Tool calling y function calling: atribuible al upstream, no re-evaluado en esta conversion.
- Decodificacion especulativa con cabeza MTP de profundidad 3 incluida en el checkpoint.
- Capacidades concretas de codigo, matematicas o thinking mode: no detalladas en la informacion disponible para esta conversion; consultar la model card del upstream.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo se carga y sirve en oMLX (verificado con respuesta HTTP 200 en un M5 Max de 128 GB), lo que permite desplegar un MoE de 95B en un unico equipo con memoria unificada, con un footprint cargado de 54.55 GB.
- Analisis de documentos con imagenes: al ser un pipeline image-text-to-text con vision tower incluido, puede procesar capturas, graficos o escaneos junto a texto en flujos de extraccion y resumen.
- Prototipado multimodal en investigacion: sus ~5.32 GB de pesos activos por paso de decodificacion reducen el ancho de banda de memoria respecto al BF16, util para iterar sobre prompts y experimentos sin GPU dedicada.
- Soporte multilingue: con mas de 40 idiomas en la model card (es, fr, de, pt, it, ja, ko, ru, zh, ar, hi, etc.), es adecuado para traduccion, atencion al cliente o generacion de contenido en mercados multiples.
- Evaluacion comparativa de cuantizacion: sirve como checkpoint experimental para medir el impacto de MXFP8 en el tronco frente al padre Lossless, aunque el autor advierte de que no se han hecho mediciones controladas.
- Inferencia con decodificacion especulativa: la cabeza MTP de profundidad 3 incluida permite experimentar con aceptacion de tokens multiples en oMLX, siempre que se mida el ratio de aceptacion, tarea pendiente segun el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se han hecho evaluaciones MMLU-style, agenticas, de codigo, vision ni de contexto largo, ni mediciones controladas de throughput o aceptacion de MTP. Las cifras de tamano son medidas de checkpoint, no garantias de velocidad: 63.12 GB a 58.34 GB de tensores (-4.78 GB) y 9.32 GB a 5.32 GB de pesos activos por paso de decodificacion (-43%). El tamano cargado observado en oMLX paso de 59.05 GB a 54.55 GB en un M5 Max de 128 GB.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 58.34 GB de tensores y 54.55 GB cargado en oMLX; se recomienda un equipo con al menos 64 GB de memoria unificada y 128 GB para margen comodo.
- GPU recomendadas: Apple Silicon orientado a oMLX; la conversion se valido en un M5 Max de 128 GB. No se indica soporte de A100, H100 u otras GPU CUDA, dado que stock `mlx-lm`/`mlx-vlm` no implementan la arquitectura `mistral_large5`.
- Cabe en GPU consumer: si, en Apple Silicon con memoria unificada suficiente (M-series de 64 GB o mas); no en GPU consumer CUDA por requisitos de memoria y formato.
- Opciones de despliegue: exclusivamente oMLX (formato y loader `mistral_large5`); vLLM, llama.cpp, Ollama o TGI no estan indicados como soportados para este artefacto.
- Latencia y throughput: no disponibles; no se han realizado mediciones controladas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ddark-il/NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP8 (esta ficha) | 95.2B totales / 6.7B activos | no disponible | Sin benchmarks publicados en esta conversion | mistral-5-ecosystem-open-weight-license | Hugging Face, formato MLX/oMLX |
| ddark-il/NemoChonk-Nano-95B-A7B-Preview-MLX-Lossless | 95.2B totales / 6.7B activos | no disponible | Sin benchmarks publicados en la informacion | mistral-5-ecosystem-open-weight-license | Hugging Face, repack BF16-preserving para MLX; 63.12 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95.2B totales / 6.7B activos | no disponible | Resultados remitidos a su model card upstream | mistral-5-ecosystem-open-weight-license | Hugging Face, referencia oficial con BF16 + qscales FP8 |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es independientemente evaluado: no se han ejecutado barridos de MMLU, agenticos, de codigo, de vision ni de contexto largo. Calidad y velocidad deben tratarse como no medidas.
- No es lossless frente al camino FP8 oficial de Mistral: cuantiza 122 modulos adicionales que el empaquetado oficial mantiene en BF16 (64 proyecciones GDP, 56 proyecciones latentes de expertos enrutados, embeddings y LM head) y no reutiliza los qscales oficiales.
- Especifico de runtime: los nombres, fusiones y layout de config apuntan al loader Mistral Large 5 de oMLX; `mlx-lm` y `mlx-vlm` estandar no lo soportan.
- Cache de prefijo: la firma de prefix-cache de oMLX no distingue la precision del tronco; al alternar entre el build Lossless y este MXFP8 hay que limpiar primero las caches KV calientes y de SSD.
- Riesgo de alucinacion y sensibilidad al formato de prompt: el modelo upstream puede alucinar y no esta destinado a decisiones de alto riesgo (medico, legal) sin revision humana; estas limitaciones se heredan.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia: mistral-5-ecosystem-open-weight-license; revisar `LICENSE.md` en el repo para condiciones de uso comercial y redistribucion antes de produccion.
- No aplica pruning, distillation ni fine-tuning, de modo que las capacidades proceden del modelo upstream y no han sido revalidadas en este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/ddark-il/NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP8
- Modelo padre (Lossless): https://huggingface.co/ddark-il/NemoChonk-Nano-95B-A7B-Preview-MLX-Lossless
- Modelo upstream oficial: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Model card upstream (capacidades y benchmarks de referencia): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: `LICENSE.md` en el repositorio de Hugging Face
