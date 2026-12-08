# Gabt123/Qwen4-35B-A3B-Heretic-NVFP4-NInfer-V3

## Resumen

Qwen4-35B-A3B-Heretic-NVFP4-NInfer-V3 es un artefacto de inferencia empaquetado por el usuario Gabt123 a partir de synthetic0x/Qwen4-35B-A3B-Heretic, una versión "abliterated" (con la dirección de rechazo eliminada mediante edición de pesos) del modelo Qwen4-35B-A3B. Se distribuye en el formato nativo `.ninfer` v3 del motor NInfer, específicamente optimizado para GPU Blackwell (sm_120a, clase RTX 5090 con 32 GB). El modelo es multimodal (image-text-to-text), con arquitectura MoE de 40 capas y 256 expertos por capa, top-8, y una ventana de contexto nativa de 1.048.576 tokens.

El artefacto cuantiza los expertos enrutados a NVFP4 (bloques con escala `batched_block_scale_k16_m128x4_v1`), mantiene las lineales GDN/QSA/HC/shared/final, el embedding y la cabeza principal en FP8 con escalado por fila, y almacena la tabla PLE en NF4 (10,9 GiB). Incluye además la torre de visión de Qwen4 (ViT de 27 bloques, anchura 1152, proyección a 2048 en BF16) y el drafter DFlash2 para decodificación especulativa.

Es relevante porque demuestra un pipeline completo de cuantización de precisión mixta (FP4+FP8+NF4) sobre un MoE multimodal de gran contexto, con decodificación especulativa integrada. No obstante, la propia model card advierte que esta versión V1 está superada por V2 para uso en modo thinking: la abliteración de V1 dejó intacta en gran medida la dirección de rechazo con thinking activado (50,0 % de rechazo juzgado por LLM en `en_off`, 37,5 % en `ru_off`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4MoeForCausalLM), 40 capas × 256 expertos, top-8; lineales GDN/QSA/HC; torre de visión ViT de 27 bloques |
| Parametros totales | 35B (denominación del modelo base); 3B activos por token (A3B) |
| Parametros activos | ~3B (top-8 de 256 expertos por capa) |
| Longitud de contexto | 1.048.576 tokens nativos (`max_position_embeddings`); con KV `fp8` el máximo arrancable es 786.432; con `k8v4` alcanza 1.048.576 |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 `e4m3fn` con escala por fila en BF16 (lineales GDN/QSA/HC/shared/final, embedding y cabeza), NF4 (tabla PLE, `row_paged_g16_4k_v1`), Q4 (cabeza de propuesta de vocabulario completo); visión en BF16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefacto nativo `.ninfer` v3 (dos ficheros: 32.000.000.000 bytes + 1.698.574.340 bytes); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas y 256 expertos por capa, activando top-8 por token, lo que resulta en aproximadamente 3B parámetros activos sobre 35B totales. Incorpora lineales de tipo GDN, QSA y HC, además de una tabla PLE (probablemente "per-layer embeddings" o similar) de 10,9 GiB almacenada en NF4. La torre de visión es un ViT de 27 bloques con anchura 1152 y proyección a 2048, en BF16. El artefacto incluye el drafter DFlash2 de RadixArk/Qwen4-35B-A3B-Dflash2 para decodificación especulativa (7 tokens de borrador por defecto).

El proceso de "abliteration" desciende de Heretic (proyecto de Philipp Emanuel Weidmann, p-e-w): tras archivar el repositorio original, synthetic0x implementó una versión dedicada `qwen4_moe` de la búsqueda multiobjetivo de Pareto, minimizando rechazos y divergencia KL simultáneamente. Este artefacto empaqueta la revisión V1 BF16 (`8eaf42bdb95da44be1b5bbb58d32ccb73fdd3385`, 17 shards safetensors verificados contra SHA256SUMS). No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Procesamiento multimodal image-text-to-text mediante la torre ViT integrada (requiere flag `--vision`).
- Modo thinking (las etiquetas think están presentes en el modelo base, aunque la abliteración de V1 no las neutraliza del todo).
- Decodificación especulativa mediante el drafter DFlash2 integrado, con cabeza de propuesta Q4 de vocabulario completo.
- Soporte de contexto extremadamente largo (hasta 1.048.576 tokens con KV `k8v4`).
- Comportamiento "uncensored" / refusal-removed: la abliteración busca minimizar rechazos, aunque con eficacia parcial en modo thinking según la propia model card.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Investigación sobre alineación y rechazo: el modelo permite estudiar cómo la abliteración afecta a la dirección de rechazo en distintos modos (thinking on/off) e idiomas, comparando las tasas reportadas (50,0 % en `en_off`, 37,5 % en `ru_off`).
- Análisis de documentos largos en inglés o chino: con hasta 1.048.576 tokens de contexto y KV `k8v4`, se pueden procesar libros completos, expedientes o bases de código extensas en una sola pasada.
- Procesamiento de gráficos e imágenes técnicas: la torre ViT de 27 bloques permite extraer información de diagramas, tablas e infografías combinadas con texto largo.
- Despliegue en estación de trabajo con GPU Blackwell: el artefacto está calibrado para 32 GB (clase RTX 5090, `sm_120a`), lo que permite inferencia local de un MoE de 35B con cuantización mixta.
- Evaluación de decodificación especulativa: el drafter DFlash2 con 7 tokens de borrador y cabeza de propuesta optimizada sirve para medir aceleraciones en producción sobre hardware consumer de gama alta.
- Reproducibilidad de cuantizaciones: los hashes SHA-256 publicados y la separación en dos ficheros permiten verificar pipelines de cuantización FP4/FP8/NF4 en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta tasas de rechazo juzgadas por LLM para la abliteración: 50,0 % en `en_off` y 37,5 % en `ru_off` con thinking activado (V1).

## Requisitos de hardware

- VRAM: 20,2 GiB de pesos en GPU y 9,9 GiB de estado KV/contexto en FP8 a 4k tokens; los pesos ocupan 20,5 GiB de los 32 GB disponibles.
- GPU: clase 32 GB; el artefacto se produjo y probó con el target `rtx5090` (`sm_120a`, Blackwell). No se documenta soporte para A100, H100 ni otras arquitecturas en esta información.
- RAM de host: 10,9 GiB para la tabla PLE, o ninguna usando `--ple-placement disk`.
- Contexto máximo arrancable: 786.432 tokens con `--kv-dtype fp8`; 1.048.576 con `--kv-dtype k8v4` (valores KV truncados a 4 bits).
- Motor: NInfer (`https://github.com/Neroued/ninfer`) en el commit `7475be95` o posterior, compilado para el target correspondiente.
- Despliegue: exclusivamente mediante `ninfer` / `ninfer-serve`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-NVFP4-NInfer-V3 (este) | 35B totales / ~3B activos | 1.048.576 nativos | Apache 2.0 | `.ninfer` v3 | V1 superada por V2; solo GPU Blackwell 32 GB |
| Qwen4-35B-A3B-Heretic-V2-NVFP4-NInfer-V3 | 35B totales / ~3B activos | 1.048.576 (perfil 1M) | Apache 2.0 | `.ninfer` v3 | Versión recomendada por el autor; corrige la abliteración en thinking |
| synthetic0x/Qwen4-35B-A3B-Heretic (base) | 35B totales / ~3B activos | No disponible en la información | No disponible | safetensors BF16 (17 shards) | Pesos fuente sin cuantizar |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con alternativas.

## Limitaciones y advertencias

- Versión superada: la model card indica explícitamente que V2 es la versión recomendada para uso en modo thinking; V1 se mantiene solo por reproducibilidad.
- Abliteración incompleta en thinking: la dirección de rechazo con thinking activado permanece en gran medida intacta (50,0 % de rechazo en `en_off`, 37,5 % en `ru_off`).
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de modelos abliterated, donde la edición de pesos puede degradar la calibración.
- Idiomas: solo inglés y chino declarados; el resto de idiomas no está soportado oficialmente.
- Contexto largo condicionado: con KV `fp8` no arranca a 1.048.576 tokens (el planificador cae a expertos en CPU, perfil no soportado); con `k8v4` puede haber degradación por truncado de valores KV a 4 bits.
- Hardware restringido: solo target `rtx5090` (`sm_120a`); no hay soporte documentado para A100, H100 ni GPUs consumer de gama inferior.
- Formato propietario: el artefacto `.ninfer` requiere el motor NInfer; no es portable a vLLM, llama.cpp u otros runtimes.
- Contenido sin filtro: al ser uncensored/refusal-removed, no es adecuado para aplicaciones de cara al público sin capas de moderación adicionales.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento del modelo abliterated puede incumplir políticas de plataformas o requisitos regulatorios.

## Enlaces

- Hugging Face: https://huggingface.co/Gabt123/Qwen4-35B-A3B-Heretic-NVFP4-NInfer-V3
- Versión V2 recomendada: https://huggingface.co/Gabt123/Qwen4-35B-A3B-Heretic-V2-NVFP4-NInfer-V3
- Modelo base: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor NInfer: https://github.com/Neroued/ninfer
- Proyecto Heretic: https://github.com/p-e-w/heretic
