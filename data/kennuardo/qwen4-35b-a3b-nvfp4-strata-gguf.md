# kennuardo/Qwen4-35B-A3B-NVFP4-Strata-GGUF

## Resumen

Qwen4-35B-A3B-NVFP4-Strata-GGUF es una conversión no oficial del checkpoint NVFP4 de Qwen4-35B-A3B (publicado originalmente por Qwen y redistribuido por RadixArk bajo formato NVIDIA ModelOpt) a un GGUF compatible con el motor de inferencia Strata. El modelo base es un transformer con mezcla de expertos (MoE) de 35.037.668.480 parámetros totales, del que solo se activa una fracción por token (la nomenclatura A3B indica aproximadamente 3.000 millones de parámetros activos). Lo publica el usuario kennuardo como "placeholder" para cubrir el hueco de builds NVFP4 de este modelo en Strata, que oficialmente solo distribuye sus propios formatos `.strata` y los GGUF de Unsloth.

La relevancia de esta ficha es doble: por un lado documenta un artefacto de cuantización de bajo nivel (expertos enrutados en NVFP4, resto en Q8_0, routers y proyecciones en BF16) que permite ejecutar un MoE de 35B en una GPU de consumo de 16 GB (RTX 5070 Ti) gracias a la caché de expertos y al uso de la tabla PLE en RAM; por otro, es un ejemplo de model card generada por un agente de IA (Claude Opus 5.5) y de los riesgos de trazabilidad que eso conlleva.

El repositorio ocupa 23,4 GB e incluye el GGUF principal de 21,5 GB, una capa MTP (multi-token prediction) de 0,96 GB en Q8_0, el tokenizador y un manifiesto de conversión. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura GGUF `qwen4exp`, 40 bloques, con GDN, shared experts, hyper-connection e indexer) |
| Parámetros totales | 35.037.668.480 |
| Parámetros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmación en la información) |
| Longitud de contexto | hasta 131.072 tokens en la configuración de ejemplo (`--max-context 131072`, `--kv-resident 32768`) |
| Tipos de cuantización | Expertos enrutados NVFP4 (grupos de 16); attention, GDN, shared experts, embedding y output en Q8_0; routers, hyper-connection e indexer en BF16; tabla PLE en IQ4_NL (archivo aparte); MTP en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen4-35B-A3B-NVFP4-Strata.gguf`, `mtp/Qwen4-35B-A3B-MTP-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos. La conversión preserva la estructura en 40 bloques con arquitectura GGUF denominada `qwen4exp`, que incluye componentes específicos: capas GDN (probablemente gated delta network u operador lineal similar), expertos compartidos, proyecciones de hyper-connection y un indexer. Los expertos enrutados se empaquetan en `block_nvfp4` de ggml como repack sin pérdida de los pesos FP4 de RadixArk (mismos códigos y escalas, con `weight_scale_2` como tensor `.scale` F32 independiente). El resto de pesos se recuantiza a Q8_0 desde BF16, y los routers y proyecciones se mantienen en BF16 porque el motor Strata los lee así.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica destacable de esta conversión es la capa MTP (multi-token prediction) empaquetada como draft layer en Q8_0, que actúa como decodificación especulativa: el cabezal MTP propone tokens y el modelo los verifica. Según la model card, en una RTX 5070 Ti el decode pasó de 212-216 a unos 221 tok/s con la nueva versión de pesos MTP (1207), con una tasa de aceptación de borradores del 71 % (antes 76 %). Sin MTP el decode es aproximadamente un 30 % más lento.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno, con modo thinking activable (`"thinking": "on"` en la configuración de ejemplo).
- Razonamiento multi-paso y agentes: la configuración de referencia usa `"effort": "high"`, orientada a tareas de razonamiento extendido.
- Capacidad de visión: la model card confirma que "vision works", aunque la torre de imagen (`mmproj`) no está incluida en el repositorio y debe generarse con un comando de conversión a partir del checkpoint de RadixArk.
- Decodificación especulativa mediante capa MTP, con verificación de cada token propuesto.
- Soporte de contexto largo: hasta 131.072 tokens configurados, con 32.768 tokens de KV residente en el ejemplo.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de código y matemáticas: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE de 35B en GPU de consumo: con una RTX 5070 Ti de 16 GB y la configuración de caché de expertos (`--expert-cache auto`) más la tabla PLE en RAM (`--ple-io ram`), se puede servir el modelo con contexto de 128K, adecuado para prototipado y uso personal en estación de trabajo.
- Asistente conversacional de contexto largo: la ventana de 131.072 tokens permite mantener conversaciones multi-turno con documentos extensos o historiales largos sin truncar, usando KV en int8 para reducir el consumo de VRAM.
- Procesamiento de documentos con imágenes: generando el `mmproj` desde el checkpoint de RadixArk, el modelo puede realizar tareas de visión (descripción de imágenes, extracción de información de capturas o escaneos) combinadas con razonamiento textual.
- Razonamiento en modo thinking para tareas analíticas: con `"thinking": "on"` y `"effort": "high"`, el modelo es adecuado para análisis de problemas complejos, planificación y descomposición de tareas donde se prioriza la calidad sobre la latencia.
- Servicio local compatible con endpoints: la etiqueta `endpoints_compatible` y el servidor de Strata (`terminal/serve/server.py` en el puerto 8090) permiten exponer el modelo como API compatible con clientes HTTP para integrarlo en herramientas internas.
- Experimentación con cuantización NVFP4: el repositorio sirve como referencia práctica para quien quiera estudiar el repack de expertos NVFP4 a `block_nvfp4` de ggml, el empaquetado de una capa MTP o la configuración de decodificación especulativa en Strata.
- Evaluación comparativa de motores de inferencia: útil para medir throughput y latencia de Strata frente a llama.cpp u otros motores con el mismo modelo base, dado que la model card reporta cifras concretas de decode (~221 tok/s en RTX 5070 Ti).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento reportados son de velocidad de inferencia en una RTX 5070 Ti de 16 GB:

| Métrica | Valor reportado |
|---|---|
| Decode con MTP anterior | 212-216 tok/s |
| Decode con MTP actualizado (1207) | ~221 tok/s |
| Mejora con nuevo MTP | +2,5 % a +4,5 % |
| Tasa de aceptación de borradores (nuevo MTP) | ~71 % |
| Tasa de aceptación de borradores (MTP anterior) | ~76 % |
| Penalización sin MTP | ~30 % más lento en decode |

No se reporta divergencia medida respecto al modelo BF16 original.

## Requisitos de hardware

- VRAM estimada: el GGUF principal pesa 21,5 GB, pero el diseño con caché de expertos y PLE en RAM permite ejecutarlo en 16 GB de VRAM (RTX 5070 Ti) según la model card. Se reservan 512 MiB (`--vram-reserve-mib 512`) y el prefill NVFP4 en modo `w4a8` consume unos 6,5 GB en tarjetas RTX 50 (el modo `w4a4` por defecto consume más y puede agotar 16 GB).
- GPU recomendadas: RTX 5070 Ti (16 GB, caso validado); otras GPUs RTX 50 series (arquitectura CUDA 120); GPUs con más VRAM permitirían mayor caché de expertos y KV en GPU. Para otras arquitecturas hay que recompilar con `-DCMAKE_CUDA_ARCHITECTURES` adecuado.
- Cabe en GPU de consumo: sí, al menos en RTX 5070 Ti de 16 GB con la configuración descrita.
- Opciones de despliegue: motor Strata 0.2.27/0.2.28 compilado desde fuente con `STRATA_ENABLE_CUDA=ON`, `STRATA_NATIVE_EXPERTS=ON` y `STRATA_GEOMETRY=q4_lite`; servidor `terminal/serve/server.py`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI para este GGUF concreto (el formato NVFP4 de expertos y la geometría `q4_lite` son específicos de Strata).
- Latencia y throughput: ~221 tok/s de decode en RTX 5070 Ti con MTP activo; sin MTP, aproximadamente un 30 % menos. No se reporta throughput de prefill.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Strata-GGUF (este) | 35,04B (MoE) | hasta 131.072 | GGUF NVFP4/Q8_0/BF16 para Strata | Apache 2.0 | Hugging Face, build no oficial |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35,04B (MoE) | no disponible | Checkpoint ModelOpt NVFP4 (BF16 el resto) | no disponible en la información | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35,04B (MoE) | no disponible | safetensors (BF16) | no disponible en la información | Hugging Face |
| Builds oficiales de Strata (Compact / Balanced / Ultra) y GGUF de Unsloth | 35,04B (MoE) | no disponible | `.strata` y GGUF | no disponible en la información | Distribuidos por Strata / Unsloth |

No se dispone de datos de benchmarks que permitan comparar calidad entre estas variantes.

## Limitaciones y advertencias

- Build no oficial y sin afiliación con Strata, Qwen, RadixArk ni NVIDIA; el propio autor lo describe como "placeholder" hasta que exista un build NVFP4 con mediciones de calidad reales.
- No se ha medido la divergencia respecto al modelo BF16 original; la calidad de la recuantización Q8_0 del resto de pesos no está validada con benchmarks.
- La model card fue redactada por un agente de IA (Claude Opus 5.5) sin supervisión profesional declarada, lo que añade riesgo de errores en la documentación.
- La tabla PLE no está incluida en el repositorio: hay que descargar `Qwen4-35B-A3B-PLE-Q4.gguf` (11,5 GB, IQ4_NL) desde otro repositorio, lo que eleva el espacio total en disco muy por encima de los 23,4 GB del repo.
- La torre de visión (`mmproj`) no está incluida y debe generarse manualmente desde el checkpoint de RadixArk.
- El despliegue exige compilar Strata desde fuente y ejecutar varios scripts de preparación (empaquetado de expertos, perfil de expertos, runtime MTP); no es un proceso plug-and-play.
- Configuración frágil: la clave `"drafting": "off"` desactiva silenciosamente el MTP, y `STRATA_PREFILL_NVFP4` debe mantenerse en `w4a8` en GPUs de 16 GB para no agotar la VRAM.
- Sin datos publicados sobre sesgos, tasas de alucinación, cobertura idiomática ni rendimiento en código o matemáticas.
- Aunque la licencia declarada es Apache 2.0, al ser una conversión de terceros conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de uso comercial en producción.
- Solo se ha validado en una RTX 5070 Ti; el comportamiento en otras GPUs o configuraciones no está documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kennuardo/Qwen4-35B-A3B-NVFP4-Strata-GGUF
- Modelo base NVFP4 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla PLE (strata-engine): https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Motor Strata (GitHub): https://github.com/Niko1221/Strata
