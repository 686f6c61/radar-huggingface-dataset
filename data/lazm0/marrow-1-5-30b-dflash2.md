# Lazm0/Marrow-1.5-30B-DFlash2

## Resumen

Marrow-1.5-30B-DFlash2 es un modelo borrador (*draft model*) de decodificación especulativa de tipo DFlash-2, desarrollado por Lazm0, que acompaña al modelo objetivo `meepen/Marrow-1.5-30B`. No es un LLM autónomo: su función es proponer secuencias de tokens candidatas que el modelo verificador de 30B acepta o rechaza, acelerando la generación sin alterar la distribución de salida (decodificación especulativa 100% sin pérdida). El repositorio publica los pesos BF16 sin cuantizar, con ~2,8B de parámetros y 5,54 GB en disco, para que vLLM, SGLang, ExLlamaV3 y cuantizadores de la comunidad puedan servirlo sin cambios de código.

El modelo parte del checkpoint oficial `meta-models/Muse-Glimmer-1.5-30B-assistant` (clase `DFlash2DraftModel`) y se ajusta con datos generados *on-policy* por el propio Marrow-1.5-30B, ya que el post-entrenamiento en tres etapas de Marrow desplaza el estilo de razonamiento, la redacción y los patrones de *tool calling* respecto a la distribución base de Muse-Glimmer.

Su relevancia actual es práctica: la decodificación especulativa es una de las pocas técnicas que reduce latencia de inferencia sin degradar calidad, y este borrador específico eleva la longitud media de aceptación de 5,395 a 7,158 tokens (+32,7%) frente al borrador base de Meta sobre el modelo objetivo Marrow.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash-2 (`DFlash2DraftModel`), borrador de decodificación especulativa con proyecciones de fusión `fc` y convoluciones dinámicas; base Qwen3 según etiquetas del repositorio |
| Parametros totales | 2.772.159.744 (~2,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana del borrador; entrenado con `sliding_window=2048` y secuencias empaquetadas de 4096 tokens; el modelo objetivo soporta hasta 512K en la verificación end-to-end |
| Tipos de cuantizacion | BF16 nativo en el repo; build EXL3 mixto pre-cuantizado a 2.99 bpw (1,29 GB); compatible con GGUF, NVFP4 y FP8 según la model card |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (81 tensores, esquema idéntico al checkpoint de Meta; `transformers`) |

## Arquitectura y entrenamiento

El modelo es un borrador DFlash-2 de 2,8B parámetros con 81 tensores y esquema idéntico al checkpoint `meta-models/Muse-Glimmer-1.5-30B-assistant`, calentado desde ese checkpoint (`f8417c12`, coincidencia estricta 81/81). El verificador objetivo es `meepen/Marrow-1.5-30B` en BF16, con *taps* de estado oculto en las capas `[1, 13, 25, 37, 49]` y `lm_head` sin escalar. La arquitectura no es un transformer estándar de generación: incluye proyecciones de fusión `fc`, proyecciones `k_proj`/`v_proj` y diez pequeñas proyecciones de convolución dinámica (`attention_conv.kernel_projection` y `mlp_conv.kernel_projection`), que la model card señala como significativamente más sensibles a la cuantización que las matrices MLP.

El entrenamiento usó datos *on-policy* generados por el propio Marrow-1.5-30B en BF16 através de vLLM: 21.996 conversaciones (21.596 de entrenamiento, 400 de validación) con 10,65M de tokens de finalización generados y 32,66M tokens totales. La composición aproximada es ~35% conversacional y prosa (`HuggingFaceH4/ultrachat_200k`, `reasoning_effort: low`), ~25% código y refactorización de archivos completos (`bigcode/self-oss-instruct-sc2-exec-filter-50k` más ediciones sintéticas), ~25% *function calling* multi-herramienta ATEM (`glaiveai/glaive-function-calling-v2` más trazas sintéticas de 18 herramientas con prompts de sistema largos) y ~15% razonamiento más profundo (`teknium/OpenHermes-2.5`, `reasoning_effort: medium`). El objetivo es el de NVIDIA NeMo AutoModel `DFlash2` online: `DFlashDecayLoss` con `gamma=7.0` más `CandidateSelector` top-16 con peso 1.0, `block_size=16`, `num_anchors=256`, secuencias empaquetadas de 4096 tokens aisladas por documento, AdamW con `lr=3e-5` y decaimiento coseno hasta `3e-6`, calentamiento del 5% y `inv_freq` de RoPE en FP32. Se ejecutaron 717 pasos (~1,2 épocas) en una NVIDIA H200 de 141 GB.

## Capacidades

- Aceleración de decodificación especulativa sin pérdida: propone hasta 15 tokens por paso (`num_speculative_tokens: 15`) que el verificador acepta o rechaza con el mismo criterio que la decodificación estándar.
- Recuperación de aceptación en patrones específicos de Marrow: agentes con *tool calling*, edición de código y completados conversacionales, donde el borrador base de Meta degradaba más.
- Soporte de razonamiento con modos `reasoning_effort` (low, medium), heredado del entrenamiento con datos etiquetados por nivel de esfuerzo.
- Acompañamiento de *function calling* multi-herramienta en prompts de sistema largos (trazas sintéticas de hasta 18 herramientas, evaluado con prompts de 14,3K tokens).
- Compatibilidad de esquema con el parser `muse_glimmer` de vLLM para razonamiento y llamadas a herramientas.
- No es un modelo de propósito general: no genera respuestas ChatML/chat completas por sí mismo, no tiene soporte de visión ni audio, y no es multilingüe más allá del inglés.

## Casos de uso

- Inferencia de baja latencia en producción con vLLM: servir `meepen/Marrow-1.5-30B` con `--speculative-config '{"method":"dflash","model":"Lazm0/Marrow-1.5-30B-DFlash2","num_speculative_tokens":15}'` para reducir el tiempo por token en despliegues batch o interactivos sin tocar la calidad de salida.
- Agentes con muchas herramientas: al mantener aceptación alta en trazas ATEM de 18 herramientas, el borrador acelera pipelines de agentes que encadenan llamadas a funciones, donde la latencia de decodificación es el cuello de botella (verificado a 291,9 tok/s frente a 213–217 tok/s del borrador base).
- Edición de código en producción: útil en flujos de refactorización de archivos completos y autocompletado asistido sobre repositorios, donde la aceptación del borrador mejora en ediciones de código (197–200 → 212,1 tok/s medido en ráfagas de edición).
- Conversaciones de atención al cliente con prompts largos: sirve como acelerador de un modelo de 30B en chat multi-turno; la verificación con *needles* de 16K, 122K y 229K pasó 3/3 con el borrador cuantizado EXL3 integrado.
- Cuantización comunitaria y distribución: el repo publica los 81 tensores BF16 para que la comunidad genere derivados GGUF, NVFP4, FP8 o EXL3 sin reentrenar; la model card incluye indicaciones de precisión por matriz (mantener `attention_conv`/`mlp_conv` en FP16/BF16 y `fc`/atención a 4–6 bpw).
- Investigación sobre decodificación especulativa: evaluar el efecto de entrenar borradores con datos *on-policy* frente a borradores genéricos, con métricas de `accept_len`, precisión de token y recall de candidatos top-16 publicadas para reproducir.
- Despliegue en GPU de consumo con ExLlamaV3/TabbyAPI: la construcción EXL3 de 2,99 bpw (1,29 GB) se ejecuta en una RX 7900 XTX de 24 GB a 291,9 tok/s en el caso medido.

## Benchmarks y rendimiento

Validación con el borrador BF16 frente a Marrow BF16, 32 lotes empaquetados de 4K tokens:

| Paso | Loss total (base + selector) | `accept_len` secuencial (τ) | `accept_len` backbone top-1 | Precisión de token | Recall candidatos top-16 |
|---:|---:|---:|---:|---:|---:|
| 0 (base Meta sin ajustar) | 4,4688 (3,633 + 0,835) | 5,395 | 4,995 | 47,45% | 63,65% |
| 200 | 3,0925 (2,464 + 0,629) | 6,916 (+28,2%) | 6,387 | 58,41% | 73,56% |
| 400 | 3,0261 (2,410 + 0,617) | 7,152 (+32,6%) | 6,771 | 59,09% | 73,98% |
| 600 | 3,0180 (2,401 + 0,617) | 7,110 (+31,8%) | 6,677 | 59,29% | 74,21% |
| 717 (checkpoint publicado) | **3,0129** (2,397 + 0,616) | **7,158 (+32,7%)** | **6,727** | **59,36%** | **74,20%** |

Verificación de servicio end-to-end en RX 7900 XTX 24 GB con ExLlamaV3 v1.7.5/TabbyAPI y objetivo Q4 de 512K, A-B-A frente al borrador base:

| Escenario | Borrador base | Este borrador | Diferencia |
|---|---:|---:|---:|
| Decodificación 18 herramientas ATEM (14,3K tokens) | 213–217 tok/s | 291,9 tok/s | +35,6% (3/3 PASS) |
| Ráfaga de edición de código | 197–200 tok/s | 212,1 tok/s | +6,8% |
| *Needles* 16K / 122K / 229K | — | 141,8 / 88,9 / 90,1 tok/s | 3/3 PASS |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al tratarse de un modelo borrador y no de un LLM evaluado por tareas.

## Requisitos de hardware

- VRAM para el borrador: ~5,5–6 GB en BF16 (pesos de 5,54 GB más overhead de runtime); ~1,29 GB en la construcción EXL3 de 2,99 bpw. La VRAM del modelo objetivo de 30B se suma aparte.
- GPU recomendadas: la validación se hizo en una NVIDIA H200 de 141 GB con el objetivo BF16; para despliegue real, tarjetas con 24 GB o más para el par cuantizado (validado en RX 7900 XTX 24 GB).
- Cabe en GPU de consumo siempre que el modelo objetivo también quepa: con objetivo Q4 y borrador EXL3 (~1,3 GB), configuración viable en tarjetas de 24 GB; con objetivo BF16 completo de 30B no cabe en GPU de consumo.
- Opciones de despliegue: vLLM (con `--speculative-config` y parsers `muse_glimmer`), ExLlamaV3/TabbyAPI, SGLang; el repo menciona compatibilidad con GGUF, NVFP4 y FP8 para cuantización comunitaria.
- Latencia y throughput conocidos: 291,9 tok/s en decodificación de 18 herramientas con EXL3 a 2,99 bpw y objetivo Q4; 212,1 tok/s en edición de código; 141,8 tok/s (16K), 88,9 tok/s (122K) y 90,1 tok/s (229K) en el test de *needles*. No hay datos publicados de latencia en BF16 sobre H200.
- Nota de cuantización: mantener `attention_conv`/`mlp_conv` en FP16/BF16 y asignar 4–6 bpw a `fc` y atención aumenta la aceptación al mismo tamaño de archivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrenamiento | `accept_len` (τ) en Marrow | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Marrow-1.5-30B-DFlash2 (este) | 2,8B | `sliding_window=2048`, secuencias 4096; 21.996 conversaciones on-policy | 7,158 | Apache-2.0 | Hugging Face (Lazm0) |
| `meta-models/Muse-Glimmer-1.5-30B-assistant` (DFlash2DraftModel) | no disponible | Sin ajuste a la distribución Marrow | 5,395 | no disponible | Hugging Face (meta-models) |
| `Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw` | no disponible | Versión EXL3 a 3,0 bpw del asistente base de Meta; usada como A-B-A en la verificación | línea base (213–217 tok/s en 18-tool) | no disponible | Hugging Face (Honkware) |

No hay información disponible sobre otros borradores DFlash-2 específicos para Marrow ni sobre borradores DFlash de otras familias con métricas comparables.

## Limitaciones y advertencias

- No es un modelo autónomo: sin un verificador compatible (en el repo, `meepen/Marrow-1.5-30B` con *taps* en capas `[1, 13, 25, 37, 49]` y `lm_head` sin escalar) no produce respuestas útiles; el borrador está acoplado al objetivo.
- Cuantización sensible: `fc`, `k_proj`/`v_proj` y las diez convoluciones dinámicas degradan la aceptación si se cuantizan agresivamente; la construcción EXL3 aplica precisión mixta específica por matriz.
- Solo inglés: etiqueta `en` en el repositorio; no hay evidencia de calidad multilingüe.
- Sesgos y alucinaciones: la model card no documenta análisis de sesgos; el modelo no genera contenido propio, pero su aceptación se entrenó con datasets de terceros (UltraChat, OpenHermes, Glaive, BigCode) cuyos sesgos pueden influir en qué tokens propone ante distribución de rechazo estocástica.
- Licencia Apache-2.0 sobre los pesos del borrador, pero conviene verificar la licencia de los modelos base en los que se apoya el verificador (`Marrow-1.5-30B` y `Muse-Glimmer-1.5-30B`), no disponibles en la información proporcionada.
- Fecha de publicación muy reciente (24 de diciembre de 2026), con 0 descargas y 0 "likes": no hay validación independiente de la comunidad fuera de las métricas del autor.
- Los números de rendimiento proceden de una única configuración hardware (RX 7900 XTX 24 GB, ExLlamaV3 v1.7.5) y una receta de cuantización concreta; el rendimiento en otras GPUs o con otros formatos no está medido.
- La ventana de entrenamiento del borrador es de 2048 tokens (`sliding_window`), aunque la verificación de *needles* a 229K pasó con el objetivo; no hay datos sobre aceptación del borrador en contextos extremos sin cuantizar en BF16.
- Riesgo de sobreajuste a los patrones de Marrow: la aceptación alta en agentes y código es específica de este objetivo y no se transfiere a otros modelos de 30B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lazm0/Marrow-1.5-30B-DFlash2
- Modelo objetivo: https://huggingface.co/meepen/Marrow-1.5-30B
- Checkpoint base de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Construcción EXL3 con borrador pre-cuantizado: https://huggingface.co/Lazm0/Marrow-1.5-30B-EXL3-4.0bpw-H6-V16/tree/main/draft-dflash2-exl3-3.0bpw
- Repositorio EXL3 del artículo A-B-A: https://huggingface.co/Lazm0/Marrow-1.5-30B-EXL3-4.0bpw-H6-V16
- Borrador base usado en la comparación: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Datasets citados en el entrenamiento: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k, https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k, https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2, https://huggingface.co/datasets/teknium/OpenHermes-2.5
