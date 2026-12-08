# igorls/Qwen4-35B-A3B-ninfer

## Resumen

Qwen4-35B-A3B-ninfer es un conjunto de artefactos preconvertidos en formato `.ninfer` (v3) del modelo base Qwen/Qwen4-35B-A3B, un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Alibaba Qwen. La conversión la mantiene el usuario igorls y está específicamente optimizada para GPUs NVIDIA Blackwell con arquitectura `sm_120a`, en concreto la RTX PRO 6000 (96 GB) y la GeForce RTX 5090 (32 GB). No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución cuantizada y empaquetada del modelo original para su uso con el motor de inferencia NInfer.

El modelo base combina un LM MoE de 35B parámetros con un módulo PLE (Per-Layer Embeddings) de 20B, un módulo MTP (Multi-Token Prediction) de 2B y un codificador de visión de 27 capas. El contexto nativo es de 1M tokens mediante atención QSA (Qwen Sparse Attention), con una arquitectura de 40 capas (30 GDN + 10 QSA) y 256 expertos con top-8 enrutados. La relevancia actual radica en que ofrece un despliegue listo para producción en hardware Blackwell de consumo y profesional, con cuantización NVFP4 (W4A4) y FP8, y con decodificación especulativa MTP que multiplica el throughput.

El paquete incluye tres variantes (Turbo NVFP4, NVFP4 y FP8) con distintos compromisos de tamaño y precisión, todas con licencia Apache 2.0 y pesos en formato `.ninfer` propietario del motor NInfer, no en safetensors ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (30 capas GDN + 10 capas QSA), módulo PLE y MTP |
| Parametros totales | 35B (LM MoE) + 20B (PLE) + 2B (MTP) + visión de 27 capas |
| Parametros activos | top-8 de 256 expertos (MoE) |
| Longitud de contexto | 1M tokens nativo (QSA) |
| Tipos de cuantizacion | NVFP4 W4A4 (Turbo y NVFP4), FP8 block-128x128, NF4 para PLE paginado |
| Idiomas soportados | no disponible (la model card no detalla el conjunto de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (v3), con fichero principal + `.part-0001` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos y enrutamiento top-8, distribuida en 40 capas: 30 capas de atención GDN (Gated DeltaNet) y 10 capas de QSA (Qwen Sparse Attention), lo que permite un contexto nativo de 1M tokens. Incorpora además un módulo PLE (Per-Layer Embeddings) de 20B parámetros y un módulo MTP (Multi-Token Prediction) de 2B que actúa como cabezal de decodificación especulativa. El codificador de visión tiene 27 capas. El protocolo de chat es `encoding_qwen4`.

Los artefactos de esta ficha no incluyen información sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esa información correspondería a la model card del modelo base Qwen/Qwen4-35B-A3B, no disponible en la información proporcionada. La innovación técnica destacable de esta conversión es el empaquetado de los expertos enrutados en NVFP4 (W4A4) con mixers en FP8 de escala por fila, manteniendo HC, expertos compartidos, `lm_head` y embeddings en BF16, y el PLE en NF4 paginado. La variante Turbo incorpora los pesos MTP oficiales de Qwen del 7 de diciembre de 2026 (etiqueta `1207`), injertados de forma bit-exacta mediante `tools.convert.graft_mtp`, sin alterar los pesos principales.

## Capacidades

- Generación de texto, razonamiento y redacción en prosa, con modo de razonamiento (thinking) desactivable.
- Generación de código y tareas de edición/copyedit, con buen rendimiento medido en el conjunto de pruebas del autor.
- Generación de JSON estructurado y registros de datos.
- Capacidades de visión gracias al codificador de 27 capas incluido en los artefactos (flag `--vision`).
- Decodificación especulativa mediante MTP nativo (K configurable, hasta K=7) y draft opcional DFlash2.
- Soporte multilingüe: la model card menciona pruebas en inglés (EN), chino (ZH) y portugués (PT), aunque no se detalla la lista completa de idiomas.
- Reranking de documentos vía endpoint `/v1/rerank` (hasta 10 documentos medidos).
- Modo "System One" de respuesta rápida (latencia de 27 ms para 1 pregunta en frío).
- No se menciona soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Servicio de chat interactivo de baja latencia: con MTP K=5 adaptativo el modelo alcanza 592 tok/s en C=1 y 2.100 tok/s en C=8 sobre RTX PRO 6000, lo que permite atender múltiples conversaciones simultáneas con respuesta casi instantánea.
- Generación de código en producción: el desglose por carga muestra 521 tok/s en C=1 y 1.885 tok/s en C=8 para tareas de código, adecuado para asistentes de programación o generación de parches en pipelines.
- Procesamiento de documentos largos: con 1M tokens de contexto nativo y prefill de 125K tokens en 5,8-6,9 s, sirve para resumir o analizar contratos, informes o bases de código extensas.
- Extracción y estructuración de datos: la alta velocidad en JSON records (625 tok/s en C=1, 2.044 tok/s en C=8) lo hace apto para convertir texto no estructurado en registros JSON en pipelines ETL.
- Reranking en sistemas RAG: el endpoint `/v1/rerank` con 10 documentos en 108 ms en frío permite reordenar resultados de recuperación con baja latencia.
- Análisis de imágenes y documentos escaneados: el codificador de visión integrado permite tareas de comprensión visual (OCR, descripción, VQA) en el mismo artefacto.
- Copyedit y corrección de estilo a gran escala: 839 tok/s en C=1 y 3.261 tok/s en C=8 en la carga de copyedit, útil para herramientas editoriales.
- Despliegue en estación de trabajo con RTX 5090: la variante Turbo con Disk PLE reduce el uso residente a ~21 GB, cabiendo en 32 GB de VRAM para uso local.

## Benchmarks y rendimiento

Rendimiento medido por el autor en RTX PRO 6000, Windows 11, CUDA 13.3, con `pro6000_turbo_nvfp4`, KV en FP8, PLE residente, greedy `temp=0`, thinking off, suite de 4 cargas de 512 tokens:

| Modo (tok/s) | C=1 media | C=1 copy | C=8 media | C=8 copy |
|---|---:|---:|---:|---:|
| `.33` MTP-2 (base 4 dic) | 317 | 326 | 737 | 768 |
| `.34` MTP `1207` K=5 adaptativo | 592 | 839 | 2.100 | 3.261 |
| `.34` MTP `1207` K=7 + lookup-8 | 523 | 789 | 1.880 | 2.956 |
| `.34` DFlash2 K=7 + lookup-8 | 645 | 1.071 | 2.473 | 4.137 |

Desglose por carga con MTP `1207` K=5 adaptativo: C=1 521 code, 625 JSON records, 385 prose, 839 copyedit; C=8 1.885 code, 2.044 JSON records, 1.211 prose, 3.261 copyedit (270 tok/s por stream de media). Chat mixto de 10 prompts: 383 tok/s de mediana (rango 291-688). Prefill en frío: 21,2K-23,7K tok/s (4K-32K), 18,5K-19,6K tok/s (64K), prompt de 125K en 5,8-6,9 s con 3/3 de recuerdo exacto y reutilización de 125.423 tokens en caché en 69 ms. System One y rerank en frío: 27 ms (1Q), 78 ms (3Q), 108 ms (10 documentos).

Perplejidad emparejada en WikiText (65.304 tokens, 4096/2048):

| Variante | PPL | Mean NLL | Delta |
|---|---:|---:|---:|
| `pro6000_nvfp4` | 6,6488 | 1,8944 | baseline |
| `pro6000_turbo_nvfp4` | 6,6714 | 1,8978 | +0,34% |

Perplejidad multi-stream de 261K tokens (4 dic 2026):

| Variante | Code | EN Ref | ZH Ref | Overall PPL |
|---|---:|---:|---:|---:|
| `pro6000_fp8` | 1,6616 | 6,5337 | 5,7522 | 4,7150 |
| `pro6000_nvfp4` | 1,6698 | 6,6518 | 5,8217 | 4,7742 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM residente: Turbo NVFP4 31,76 GiB (o ~21,0 GiB con Disk PLE en RTX 5090); NVFP4 32,4 GiB; FP8 45,8 GiB.
- Tamaño en disco de los artefactos: Turbo NVFP4 31,8 GiB; NVFP4 33,2 GiB; FP8 47,0 GiB (repo total 119,9 GB).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB) para las tres variantes; NVIDIA GeForce RTX 5090 (32 GB) solo con Disk PLE para Turbo NVFP4 y NVFP4.
- No cabe en GPUs de consumo de gama inferior (RTX 4090, 24 GB) según los requisitos publicados.
- Motor de despliegue: NInfer (`ninfer-serve.exe`) con parámetros `--max-context`, `--context-capacity`, `--max-concurrency`, `--prefill-chunk`, `--kv-dtype fp8`, `--spec mtp`, entre otros. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: hasta 2.473 tok/s en C=8 con DFlash2 y 592 tok/s en C=1 con MTP K=5 adaptativo; prefill de 18,2K-23,7K tok/s según longitud.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ninfer (esta ficha) | 35B MoE + 20B PLE + 2B MTP | 1M | NVFP4, FP8, NF4 | Apache 2.0 | Hugging Face, motor NInfer |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE + 20B PLE + 2B MTP | 1M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento con alternativas.

## Limitaciones y advertencias

- El formato `.ninfer` es propietario del motor NInfer; no es compatible con vLLM, llama.cpp, Ollama, TGI ni con safetensors/GGUF estándar. Requiere `ninfer-serve.exe` o NInfer Workstation.
- Los artefactos están optimizados exclusivamente para GPUs NVIDIA Blackwell `sm_120a`; no funcionarán en arquitecturas anteriores (Ampere, Hopper, Ada).
- La variante FP8 (47,0 GiB) no cabe en RTX 5090 y requiere la RTX PRO 6000 de 96 GB.
- La cuantización NVFP4 introduce una degradación de perplejidad de +0,34% frente a NVFP4 estándar y de aproximadamente +1,3% frente a FP8 en la prueba multi-stream.
- No se detalla el conjunto de idiomas soportados; el rendimiento multilingüe fuera de EN, ZH y PT no está verificado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de sesgo o seguridad en la información disponible.
- El modo de razonamiento (thinking) está desactivado en las mediciones de rendimiento; su activación altera la latencia y el throughput.
- La licencia Apache 2.0 permite uso comercial, pero el motor NInfer y su formato pueden tener condiciones propias no detalladas en la model card.
- Los pesos MTP de la variante Turbo corresponden a la revisión `1207`; otras variantes usan la revisión del 4 de diciembre, con diferencias de rendimiento de hasta +41% en K=5.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/igorls/Qwen4-35B-A3B-ninfer
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor NInfer: https://github.com/igorls/ninfer
- Release de NInfer Workstation v2026.12.07-qwen4.34: https://github.com/igorls/ninfer/releases/tag/v2026.12.07-qwen4.34
