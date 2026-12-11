# Gabt123/Qwen4-35B-A3B-Heretic-NVFP4-Ninfer-V3

## Resumen

Qwen4-35B-A3B-Heretic-NVFP4-Ninfer-V3 es un artefacto de inferencia empaquetado por Gabt123 a partir del checkpoint abliterado `synthetic0x/Qwen4-35B-A3B-Heretic`, que a su vez deriva de Qwen4-35B-A3B. No es un modelo entrenado desde cero, sino una distribución optimizada para el motor NInfer v3 que empaqueta los pesos en formato nativo `.ninfer` junto con la torre de visión y un drafter especulativo DFlash2. El objetivo es ofrecer un despliegue de altas prestaciones en GPUs Blackwell (sm_120a, clase 32 GB) con cuantización mixta NVFP4/FP8 y contexto nativo de hasta 1.048.576 tokens.

Arquitectónicamente es un transformer MoE multimodal: 40 capas con 256 expertos enrutados y top-8, más lineales GDN/QSA/HC/shared/final. La abliteración (eliminación de la dirección de rechazo) proviene de la implementación `qwen4_moe` de la búsqueda multiobjetivo Pareto de Heretic, que minimiza rechazos y divergencia KL de forma conjunta. El artefacto está pensado para uso sin censura, con licencia Apache 2.0.

Es relevante ahora por dos motivos: demuestra un perfil de despliegue realista de un MoE de 35B en una única GPU consumer de gama alta (RTX 5090) con contexto de un millón de tokens y decodificación especulativa, y porque la model card advierte explícitamente de que esta V1 está superada por una V2 que corrige la abliteración en modo thinking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4MoeForCausalLM), 40 capas, 256 expertos enrutados, top-8 |
| Parametros totales | 35B (denominacion A3B: ~3B activos por token) |
| Parametros activos | ~3B (top-8 sobre 256 expertos) |
| Longitud de contexto | 1.048.576 tokens nativo (`max_position_embeddings`); segun KV: 786.432 con `fp8`, 1.048.576 con `k8v4` |
| Tipos de cuantizacion | NVFP4 en expertos enrutados (`batched_block_scale_k16_m128x4_v1`), FP8 row-scaled (`fp8_e4m3fn_row_bf16`) en lineales GDN/QSA/HC/shared/final, embedding y cabeza; NF4 en tabla PLE (`row_paged_g16_4k_v1`, 10,9 GiB); Q4 en cabeza de propuesta; ViT en BF16; drafter en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor v3, dividido en dos ficheros: `qwen4_35b_a3b_heretic_a16.ninfer` de 32.000.000.000 bytes y `.part-0001` de 1.698.574.340 bytes) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 40 capas y 256 expertos enrutados con activación top-8, lo que resulta en aproximadamente 3B parámetros activos por token sobre 35B totales. Incluye lineales GDN, QSA y HC junto con lineales compartidas y finales, además de una torre de visión de 27 bloques ViT con anchura 1152 proyectada a 2048 en BF16. El artefacto incorpora además una tabla PLE (probablemente positional/lookup embedding) en NF4 de 10,9 GiB y una cabeza de propuesta Q4 de vocabulario completo.

El proceso de abliteración deriva de Heretic: tras archivarse el repositorio original, synthetic0x implementó una versión específica para `qwen4_moe` de la búsqueda multiobjetivo Pareto, minimizando simultáneamente la tasa de rechazos y la divergencia KL respecto al modelo original. El checkpoint empaquetado corresponde a la revisión V1 (`8eaf42bdb95da44be1b5bbb58d32ccb73fdd3385`, 17 shards safetensors verificados contra SHA256SUMS). La V2 posterior es un LoRA DenseOnly de 1,30 MiB que corrige la dirección de rechazo en modo thinking y no está fusionado en estos pesos. No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base.

La innovación técnica principal del artefacto es el perfil de despliegue: cuantización mixta NVFP4/FP8/NF4, decodificación especulativa con el drafter DFlash2 (`--draft-tokens 7`, cabeza de propuesta optimizada) y dos políticas de activación en los expertos (`A16Only` en `main` y `A16Only`, `AllowA4` con 120 divisores de activación offline en la rama `AllowA4`).

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Procesamiento multimodal image-text-to-text mediante la torre ViT integrada (activada con `--vision`).
- Modo thinking (la model card menciona etiquetas think), aunque la abliteración V1 no cubre bien la dirección de rechazo en ese modo.
- Decodificación especulativa con drafter DFlash2 para acelerar la generación.
- Contexto largo de hasta 1.048.576 tokens con KV `k8v4`.
- Comportamiento sin censura (abliterated, refusal-removed), orientado a eliminar rechazos.
- No se documenta soporte explícito de tool calling ni de flujos de agentes multi-paso en la información disponible.

## Casos de uso

- Análisis de documentos extensos: con hasta 1.048.576 tokens de contexto y KV `k8v4`, se puede procesar un corpus completo (libros, expedientes, bases de código) en una sola pasada sin troceado.
- Procesamiento de gráficos e imágenes técnicas: la torre ViT de 27 bloques permite extraer datos de diagramas, tablas e infografías con `--vision`, útil en pipelines de digitalización documental.
- Asistentes conversacionales de dominio restringido: el contexto largo mantiene historiales multi-turno muy extensos, y la abliteración reduce rechazos en dominios sensibles (seguridad, ficción adulta, análisis de contenido).
- Investigación sobre alineación y abliteración: sirve como referencia reproducible (hashes SHA-256 publicados) para estudiar el efecto de la eliminación de la dirección de rechazo sobre las tasas de negativa y la divergencia KL.
- Generación asistida en inglés y chino: adecuado para tareas bilingües de redacción, resumen y traducción entre ambos idiomas.
- Despliegue en estación de trabajo con RTX 5090: el perfil de 20,2 GiB de pesos en GPU y 9,9 GiB de estado KV a 4k permite servir el modelo en una única GPU consumer de 32 GB con el motor NInfer.
- Evaluación de decodificación especulativa: el drafter DFlash2 integrado permite medir ganancias de throughput en comparación con decodificación autoregresiva estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta tasas de rechazo evaluadas por LLM juez para la V1: 50,0 % en `en_off` y 37,5 % en `ru_off` en modo thinking, lo que motivó la publicación de la V2.

## Requisitos de hardware

- GPU de clase 32 GB; el artefacto se produjo y probó con el target `rtx5090` (`sm_120a`), es decir, arquitectura Blackwell.
- Pesos en GPU: 20,2 GiB; estado KV en FP8 a 4k de contexto: 9,9 GiB.
- Capacidad KV medida: ~892 K tokens con `--kv-dtype fp8` (10,43 GiB en dispositivo + 9,19 GB en host) y ~1,09 M tokens con `k8v4` (8,95 GiB en dispositivo).
- RAM de host: 10,9 GiB para la tabla PLE, o ninguna con `--ple-placement disk`.
- Motor: NInfer (`https://github.com/Neroued/ninfer`) en el commit `7475be95` o posterior, compilado para el target `rtx5090`.
- Con `fp8` no arranca a 1.048.576 tokens: el planificador agota el presupuesto de dispositivo para el arena KV y recurre a expertos en CPU, perfil que este build rechaza (`routed_swiglu CPU: unsupported profile`).
- No se documentan opciones de despliegue en vLLM, llama.cpp, Ollama ni TGI; el formato `.ninfer` es específico de NInfer.
- No se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-NVFP4-Ninfer-V3 (este) | 35B totales, ~3B activos | 1.048.576 | Apache 2.0 | `.ninfer` / NInfer | Abliterado, multimodal, drafter DFlash2 |
| Qwen4-35B-A3B-Heretic-V2-NVFP4-NInfer-V3 | 35B totales, ~3B activos | 1.048.576 | Apache 2.0 | `.ninfer` / NInfer | Misma base con LoRA V2 fusionado; corrige rechazos en thinking; rama `AllowA4` = W4A4 |
| synthetic0x/Qwen4-35B-A3B-Heretic (BF16) | 35B totales, ~3B activos | no disponible | no disponible | safetensors | Checkpoint fuente sin cuantizar, 17 shards |
| Qwen4-35B-A3B (base original) | 35B totales, ~3B activos | no disponible | no disponible | no disponible | Modelo sin abliterar del que deriva la cadena |

## Limitaciones y advertencias

- Esta V1 está superada por la V2 para uso en modo thinking: la abliteración V1 deja prácticamente intacta la dirección de rechazo con thinking activado (50,0 % en `en_off`, 37,5 % en `ru_off`). Para nuevos despliegues se recomienda la V2.
- La abliteración puede degradar capacidades generales y aumentar la probabilidad de respuestas dañinas o inapropiadas; no hay evaluación de calidad publicada más allá de las tasas de rechazo.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas.
- Idiomas limitados a inglés y chino; no se garantiza un rendimiento correcto en castellano.
- Con `k8v4` los valores KV se truncan a 4 bits; la propia model card advierte de posible degradación en contexto largo y recomienda volver a `fp8` con 786.432 tokens si se observa.
- El artefacto solo funciona con NInfer compilado para el target `rtx5090`; no es portable a otros motores ni a GPUs no Blackwell.
- El modo `--ple-placement disk` evita los 10,9 GiB de RAM pero introduce dependencia de almacenamiento.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de evaluación de seguridad hace necesario validar el modelo antes de llevarlo a producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gabt123/Qwen4-35B-A3B-Heretic-NVFP4-Ninfer-V3
- Versión V2 recomendada: https://huggingface.co/Gabt123/Qwen4-35B-A3B-Heretic-V2-NVFP4-NInfer-V3
- Modelo base abliterado: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor NInfer: https://github.com/Neroued/ninfer
- Heretic (proyecto original de abliteración): https://github.com/p-e-w/heretic
