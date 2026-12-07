# codegyver/Qwen3.8-Flash-Next-NVFP4-FP8-PBWO-DGX-Spark

## Resumen

Qwen3.8-Flash-Next NVFP4 + FP8 PBWO es una derivada de precisión mixta del checkpoint `Inferact/Qwen3.8-Flash-Next-NVFP4`, publicada por el usuario codegyver. El modelo conserva los expertos enrutados del checkpoint original en formato NVFP4 y convierte a FP8 weight-only con cuantización por bloques (PBWO) las proyecciones densas de acceso frecuente: QSA y Gated DeltaNet. El objetivo declarado es servir el modelo en una única NVIDIA DGX Spark (GB10, arquitectura Blackwell), aunque también puede desplegarse en GPUs discretas con el runtime adecuado.

Se trata de un modelo multimodal de tipo image-text-to-text con 180.000 millones de parámetros totales (según los safetensors del repositorio) y un tamaño de repo de 180,8 GB. La model card menciona decodificación especulativa mediante MTP (multi-token prediction) y un cabezal borrador FP8 opcional, así como soporte de caché KV en FP8 y plantilla de chat multi-sistema.

La relevancia actual del checkpoint es de infraestructura más que de modelado: la actualización de diciembre de 2026 introduce vLLM 0.35.0rc2 con PLE respaldado por disco, CUDA graphs `FULL_AND_PIECEWISE` y MTP-3 con index sharing, alcanzando 50,26 tok/s agregados en un solo DGX Spark, un 6,8 % por encima de la configuración original con vLLM 0.34. Es una release candidate de runtime, no una nueva conversión ni un reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con expertos enrutados (MoE) y capas Gated DeltaNet; detalles completos no disponibles |
| Parametros totales | 179.999.981.459 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados) + FP8 weight-only por bloques (QSA y Gated DeltaNet); caché KV en FP8 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en los metadatos) |
| Formato de pesos | safetensors (transformers); sidecar MTP opcional en safetensors |

## Arquitectura y entrenamiento

El checkpoint es una conversión de precisión, no un modelo entrenado desde cero. La arquitectura subyacente combina expertos enrutados (MoE) con capas Gated DeltaNet y proyecciones QSA, según los nombres de módulos citados en la model card. La estrategia de cuantización es mixta: los expertos enrutados, que dominan el cómputo, permanecen en NVFP4 del checkpoint original, mientras que las proyecciones densas QSA y Gated DeltaNet se convierten a FP8 weight-only con escalas por bloque. El resultado es un checkpoint de aproximadamente 180 GB que cabe en el almacenamiento NVMe de un DGX Spark.

El autor no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información pertenece al modelo base `Inferact/Qwen3.8-Flash-Next-NVFP4` y no se reproduce en esta ficha. La innovación destacable es de despliegue: PLE respaldado por disco para evitar fijar la tabla de embeddings completa en memoria unificada, decodificación especulativa MTP-3 con index sharing, un cabezal borrador FP8 de vocabulario completo opcional (v2b) y CUDA graphs en modo `FULL_AND_PIECEWISE`. La configuración ya no requiere el arreglo original de PLE con 128 GiB respaldados por swap.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta `conversational` y la plantilla de chat multi-sistema incluida en la imagen de runtime.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), lo que habilita entrada multimodal.
- Decodificación especulativa mediante MTP, con cabezal borrador FP8 opcional para acelerar la generación.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada; la model card menciona una sesión de OpenCode completada sin incidencias reportadas, lo que sugiere uso en asistentes de código, pero sin cualificación formal.
- Capacidades multilingües: no disponible.
- Modo thinking, visión, audio u otras capacidades especiales: no disponible salvo la entrada de imagen implícita en el pipeline.

## Casos de uso

- Asistencia de código en local sobre DGX Spark: el modelo se sirve con vLLM y una plantilla de chat multi-sistema; los benchmarks del autor miden 51,7 tok/s en LongCode y 46,3 tok/s en Code, suficiente para sesiones interactivas de edición y generación en una máquina de sobremesa con GB10.
- Generación de JSON estructurado en pipelines internos: los 52,7 tok/s medidos en la tarea JSON indican viabilidad para extracción de datos y formateo de salidas en servicios de baja concurrencia (`--max-num-seqs 8`).
- Prototipado de aplicaciones multimodales: al aceptar image-text-to-text, permite construir demos de descripción de imágenes o preguntas sobre documentos escaneados sin salir del hardware local.
- Evaluación de cuantización NVFP4/FP8 en Blackwell: el checkpoint sirve como banco de pruebas reproducible para medir el impacto de FP8 weight-only en capas densas frente a NVFP4 puro, con una configuración de lanzamiento documentada.
- Despliegue de un asistente de código autoalojado: la mención de una sesión de OpenCode completada sugiere su uso como backend de asistentes tipo IDE, aunque sin cualificación de calidad de tarea.
- Reproducción de benchmarks de serving: las métricas de tok/s y las imágenes versionadas permiten comparar configuraciones de vLLM (0.34 frente a 0.35.0rc2) y validar regresiones en un solo nodo.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de throughput de serving en un DGX Spark, promediadas sobre tres pasadas con calentamiento previo. No hay resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible.

| Metrica | Valor |
|---|---|
| LongCode | 51,7 tok/s |
| JSON | 52,7 tok/s |
| Code | 46,3 tok/s |
| Throughput agregado extremo a extremo | 50,26 tok/s |
| Mejora frente a vLLM 0.34 original | +6,8 % |
| Mejora frente a v0.34 con MTP index sharing | +3,8 % |

## Requisitos de hardware

- Almacenamiento: aproximadamente 180 GB de NVMe para el checkpoint principal, unos 606 MiB para el sidecar MTP opcional, más espacio para capas de imagen Docker y cachés.
- VRAM/unified memory: el diseño usa PLE respaldado por disco para no fijar la tabla de embeddings completa en memoria unificada; no se especifica el consumo exacto de memoria en la información disponible.
- GPU objetivo: una NVIDIA DGX Spark (GB10, Blackwell). También se contempla su despliegue en GPUs discretas NVIDIA con el runtime apropiado, sin lista de modelos confirmados.
- GPU de consumo: no disponible; no se documenta compatibilidad con RTX 4090 u otras tarjetas consumer.
- Despliegue: vLLM mediante imágenes Docker versionadas (`aspotton/qwen38-flash-next-vllm:v0.35.0rc2-r3-spark` para ARM64, `aspotton/vllm-qwen38-patched:v0.34.0-qwen38-spark` como rollback). No se mencionan llama.cpp, Ollama ni TGI.
- Variables de entorno relevantes: `VLLM_MTP_DRAFT_FP8_HEAD`, `VLLM_PLE_MMAP=0`, `VLLM_USE_DEEP_GEMM=0`, `VLLM_ALLOW_LONG_MAX_MODEL_LEN=1`, `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:False`.
- Ajuste de serving: `--max-num-seqs 8` en la configuración probada; latencia por petición no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| codegyver/Qwen3.8-Flash-Next-NVFP4-FP8-PBWO-DGX-Spark | 180 B | no disponible | NVFP4 + FP8 PBWO | qwen-community-1.0 | Hugging Face, 86 descargas |
| Inferact/Qwen3.8-Flash-Next-NVFP4 | no disponible | no disponible | NVFP4 | no disponible | Hugging Face (modelo base) |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una release candidate de runtime: el propio autor indica que no constituye una cualificación exhaustiva de producción ni de calidad de tarea.
- Los benchmarks miden solo throughput en un DGX Spark; no hay evaluación de calidad, razonamiento ni precisión tras la cuantización.
- La cuantización mixta NVFP4/FP8 puede degradar la fidelidad numérica frente al modelo en precisión original; no se publica ninguna comparación de perplejidad o exactitud.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados y comportamiento multilingüe: no disponibles.
- Longitud de contexto efectiva: no disponible, lo que impide planificar cargas con contexto largo.
- Licencia `qwen-community-1.0` con implicaciones para uso comercial que deben revisarse en el archivo LICENSE del repositorio; no se detallan aquí.
- Dependencia fuerte de una imagen Docker y una versión concreta de vLLM; los alias rodantes no deben promocionarse a partir de estas mediciones.
- El sidecar MTP v2b es opcional y su omisión cambia la configuración de lanzamiento; mezclar configuraciones invalida la reproducibilidad de las cifras.
- Uso previsto en un solo GB10; el despliegue en GPUs discretas se menciona pero no está cualificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/codegyver/Qwen3.8-Flash-Next-NVFP4-FP8-PBWO-DGX-Spark
- Modelo base: https://huggingface.co/Inferact/Qwen3.8-Flash-Next-NVFP4
- Sidecar MTP FP8 v2b: https://huggingface.co/codegyver/Qwen3.8-Flash-Next-NVFP4-FP8-PBWO-DGX-Spark/blob/main/mtp/fp8-pbwo-v2b/draft_lm_head_fp8_pbwo.safetensors
- Repositorio de runtime en Docker Hub: https://hub.docker.com/r/aspotton/qwen38-flash-next-vllm
