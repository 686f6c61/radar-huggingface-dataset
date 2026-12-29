# IteraCompute/SenseNova-Decision-4B-NVFP4

## Resumen

SenseNova-Decision-4B-NVFP4 es una version cuantizada en NVFP4 (W4A16) del modelo multimodal SenseNova-Decision-4B de SenseNova, distribuida por IteraCompute. Se trata de un modelo de 4.000 millones de parametros, construido sobre un backbone Qwen3.5-4B, disenado para tareas de decision tipada, grounding espacial de imagenes y grounding temporal de video, con entrada image-text.

El problema que resuelve es el despliegue de un modelo multimodal de decision en GPUs de consumo: la cuantizacion comprime el checkpoint de 8,47 GiB en BF16 a 5,44 GiB (-35,8%), manteniendo en BF16 nativo las cabezas de grounding y confianza, la torre de vision, las gates DeltaNet, los embeddings, el lm_head y los RMSNorms.

Es relevante ahora porque permite ejecutar un modelo multimodal con salidas estructuradas y grounding sobre una sola GPU de 4 a 6 GB, con licencia Apache-2.0 y fidelidad de cuantizacion reportada de 20,451 dB de SQNR medio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5-4B con atencion DeltaNet y cabezas de grounding espacial y temporal |
| Parametros totales | 4B (no se han verificado recuentos de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 E2M1 W4A16 (group_size=16, escalas FP8-E4M3, weight_global_scale FP32); modulos criticos en BF16 nativo |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, libreria vllm) |

## Arquitectura y entrenamiento

El modelo base SenseNova-Decision-4B emplea un backbone Qwen3.5-4B con atencion DeltaNet y anade cabezas especificas para decisiones tipadas, grounding espacial de imagenes (bbox_head, bbox_confidence_head) y grounding temporal de video (temporal_head, temporal_confidence_head), junto con una torre de vision para entrada image-text.

Esta version cuantiza 96 matrices de proyeccion y MLP del backbone linguistico con NVFP4 E2M1, usando escalas FP8-E4M3 por bloque de 16 elementos y una escala global FP32 cofundida. Se preservan en BF16 nativo la torre de vision, la autoatencion, las gates DeltaNet (in_proj_a, in_proj_b, A_log, dt_bias, conv1d), las cabezas de grounding y confianza, embed_tokens, lm_head y todos los RMSNorms. El proceso se realizo mediante cuantizacion en streaming desde el commit e45a98aeb216903eb96e8f0b446b93a2e1d4a454, con validacion estructural mediante validate_artifact.py, checksums SHA256 y un archivo quantization-run.json. No se dispone de informacion sobre datos de entrenamiento, tokens o metodos de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Decisiones tipadas con salida estructurada y cabeza de confianza dedicada.
- Grounding espacial de imagenes: localizacion de objetos mediante bounding boxes con confianza calibrada.
- Grounding temporal de video: identificacion de intervalos temporales y spans con confianza calibrada.
- Comprension multimodal image-text con torre de vision en BF16 nativo.
- Conversacion multi-turno (pipeline conversational).
- Razonamiento y comprension textual en ingles y chino.
- Inferencia compatible con vLLM mediante compressed-tensors.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Inspeccion visual en produccion: el modelo localiza objetos en imagenes con coordenadas de bounding box y puntuacion de confianza, adecuado para control de calidad industrial sobre GPU de consumo.
- Analisis de video para vigilancia o monitorizacion: la cabeza temporal devuelve spans de tiempo con confianza, util para indexar eventos en grabaciones.
- Automatizacion de decisiones estructuradas: la cabeza de decision tipada permite clasificar y devolver salidas tipadas con niveles de confianza, integrable en pipelines que requieran decisiones auditables.
- Asistente multimodal en local: al caber en 4-6 GB de VRAM, permite desplegar un asistente image-text conversacional en estaciones de trabajo sin GPU de datacenter.
- Moderacion de contenido visual: el grounding espacial y la confianza calibrada permiten localizar regiones concretas de una imagen y decidir con umbral de confianza.
- Procesado de documentos escaneados con regiones: el grounding de bbox sirve para localizar campos o areas relevantes en imagenes de documentos.
- Investigacion en cuantizacion NVFP4: el checkpoint incluye telemetria (SQNR, RMSE, mapa de modulos protegidos) y artefactos de validacion utiles para estudios de compresion W4A16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento reportados son de fidelidad de cuantizacion y memoria:

| Metrica | Valor |
|---|---|
| Tamano del checkpoint BF16 | 8,47 GiB (9,09 GB) |
| Tamano del checkpoint NVFP4 | 5,44 GiB (5,84 GB) |
| Ahorro vs BF16 | -35,8% |
| SQNR medio en lineales | 20,451 dB |
| SQNR minimo | 20,43 dB |
| RMSE aproximado | 9,49% |
| Proyecciones cuantizadas | 96 (1,19 GiB) |
| Modulos BF16 preservados | 4,25 GiB |
| Shards / tensores | 2 / 940 |

## Requisitos de hardware

- VRAM estimada para inferencia: checkpoint de 5,44 GiB; con overhead de ejecucion cabe en GPUs de 4 a 6 GB de VRAM segun el autor.
- GPU recomendadas: NVIDIA Blackwell (RTX 50-series, PRO 6000, B200) por el formato NVFP4; el checkpoint MXFP4 hermano amplia compatibilidad a Hopper/Ampere con Marlin y AMD ROCm.
- Cabe en GPU de consumo: si, en el rango de 4-6 GB (segun el autor).
- Opciones de despliegue: vLLM (libreria declarada y compatible con compressed-tensors). No se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | GPU objetivo |
|---|---|---|---|---|---|
| IteraCompute/SenseNova-Decision-4B-NVFP4 | 4B | no disponible | NVFP4 W4A16 + BF16 parcial (5,44 GiB) | Apache-2.0 | 1x 4-6 GB |
| sensenova/SenseNova-Decision-4B (base) | 4B | no disponible | BF16 (8,47 GiB) | Apache-2.0 | 1x 12-16 GB |
| IteraCompute/SenseNova-Decision-4B-MXFP4 | 4B | no disponible | MXFP4 (~3,9 GiB) | Apache-2.0 | 1x 4-6 GB (Blackwell, Marlin, ROCm) |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; como modelo de grounding, la fiabilidad de coordenadas y spans debe validarse con las cabezas de confianza.
- Idiomas: solo ingles y chino; no hay soporte declarado de castellano.
- Cuantizacion: el formato NVFP4 esta orientado a NVIDIA Blackwell; en otras arquitecturas se requiere el build MXFP4 o compilacion especifica (por ejemplo, Marlin).
- Licencia: Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero se recomienda verificar los terminos del modelo base.
- El recuento de parametros no esta verificado y no debe inferirse de los pesos.
- No se dispone de datos de contexto maximo ni de benchmarks de tareas para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/SenseNova-Decision-4B-NVFP4
- Modelo base: https://huggingface.co/sensenova/SenseNova-Decision-4B
- Build MXFP4 hermano: https://huggingface.co/IteraCompute/SenseNova-Decision-4B-MXFP4
- Coleccion IteraCompute FP4: https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-171-models-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
