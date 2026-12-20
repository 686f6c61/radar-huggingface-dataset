# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-oMLX-oQ2h-ngram-mtp

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-oMLX-oQ2h-ngram-mtp es una cuantización de 2 bits en formato propietario `oqh-trellis` v2 (oMLX) de un modelo MoE de la familia Qwen4 con 35.000 millones de parámetros totales y 3.000 millones activos, según el nombre del repositorio. Lo publica el usuario CreeJee y deriva de una cadena de ajustes sobre `Jundot/Qwen4-35B-A3B-oQ2h-ngram-mtp`, a la que se injertan en una sola pasada el razonamiento conciso de `ukisai/Swift-Qwen4-35B-A3B`, correcciones anti-fuga de caracteres CJK de `Baguvics` y `LPFchan v3.2`, y una reducción direccional de rechazos ("Heretic") de `OS-Software`.

El modelo es multimodal (pipeline `image-text-to-text`, con codificador de visión) y está pensado para ejecutarse en Apple Silicon mediante el motor MLX en proceso de oMLX v0.8.6rc2 o superior. Su rasgo más distintivo es una tabla N-gram PLE en BF16 de 41,0 GB que, con la descarga a SSD activada, no consume RAM residente: los pesos residentes quedan en unos 14,6 GB, lo que permite ejecutar un MoE de 35B en un Mac de 24 GB de memoria unificada.

Es relevante ahora porque combina tres tendencias activas: cuantización extrema (2 bits) con kernels Metal Trellis, decodificación especulativa mediante cabeza MTP y desacoplamiento de memoria de una tabla de embeddings de precisión completa. Su disponibilidad es muy limitada: requiere un runtime concreto y no es compatible con llama.cpp, Ollama ni mlx-lm estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer de la familia Qwen4 (`qwen4_moe`), con atención/GDN, codificador de visión y cabeza MTP; cuantización `oqh-trellis` v2 |
| Parametros totales | 35B (según el nombre del repositorio; recuento no verificado) |
| Parametros activos | 3B (según el nombre del repositorio; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `oQ2h` (2 bits, Trellis `t6`), más `lm_head` en 8-bit affine (`gs=64`); la familia incluye variantes `oQ2.5h`, `oQ3h`, `oQ4h` y `oQ6h` |
| Idiomas soportados | no disponibles en la metadata; la model card menciona correcciones multilingües y de fuga CJK, y la etiqueta `korean` |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (15 shards, ~55,5 GB en disco), formato `oqh-trellis` v2 para MLX; incluye tabla N-gram PLE en BF16 de 41,0 GB |

## Arquitectura y entrenamiento

El modelo es un MoE de la familia Qwen4 con atención y capas GDN, un codificador de visión y una cabeza MTP (multi-token prediction) para decodificación especulativa. La cuantización `oQ2h` aplica kernels Trellis `t6` sobre las proyecciones del tronco (atención, GDN y escritores de capas 18 a 39), mientras que `lm_head` se mantiene en 8-bit affine con grupo de 64. Los expertos enrutados (`switch_mlp`), la cabeza MTP, el codificador de visión y los ocho shards de la tabla PLE N-gram son byte a byte idénticos a los del modelo base `Jundot/Qwen4-35B-A3B-oQ2h-ngram-mtp`.

El injerto se realizó en una sola pasada en FP32/FP64 sobre 176 claves parcheadas: `lm_head` recibe `Swift BF16 + LPFchan v3.2` (r=37, escala 0,80) con coseno delta de 0,99879 sobre 223.789 filas activas; las proyecciones estándar de atención y GDN reciben `Swift BF16 + Baguvics` (r=16, escala 1,0) con coseno mínimo de 0,999844; y 44 proyecciones escritoras de las capas 18 a 39 reciben el ajuste Heretic de reducción direccional de rechazos (0 de 40 expertos enrutados modificados). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en las etapas originales.

## Capacidades

- Generación de texto y razonamiento conciso (herencia del ajuste Swift).
- Comprensión de imágenes mediante el codificador de visión incluido (pipeline `image-text-to-text`).
- Generación de código, según la model card, que menciona preservar "precisión de codificación" en la tabla PLE BF16.
- Capacidad multilingüe con correcciones específicas anti-fuga de caracteres CJK y etiqueta `korean`.
- Decodificación especulativa mediante cabeza MTP (`mtp_enabled`), que acelera la generación.
- Comportamiento "uncensored"/"abliterated": reducción direccional de rechazos en 44 proyecciones de escritura.
- No se documenta soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Investigación local en Apple Silicon: ejecutar un MoE de 35B en un Mac de 24 GB de memoria unificada gracias a que la tabla PLE de 41 GB se descarga a SSD y los pesos residentes son de ~14,6 GB.
- Estudios de alineación y seguridad: el ajuste Heretic permite comparar respuestas con y sin reducción direccional de rechazos sobre el mismo tronco, con coseno de 0,999844 frente al modelo base.
- Escritura creativa sin filtros: el modelo está etiquetado como `uncensored` y `abliterated`, orientado a generación literaria local sin restricciones de rechazo.
- Procesamiento de documentos con imágenes: al ser `image-text-to-text`, puede describir o extraer información de capturas y figuras en un flujo local.
- Evaluación de cuantización extrema: sirve para medir la degradación de un MoE de 35B a 2 bits con kernels Trellis frente a las variantes oQ3h, oQ4h y oQ6h del mismo track.
- Prototipado multilingüe con foco en coreano y chino: las correcciones anti-fuga CJK de Baguvics y LPFchan v3.2 están integradas en el tronco.
- Generación asistida por especulación: la cabeza MTP permite acelerar la decodificación en entornos MLX con latencia interactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de fidelidad del injerto (cosenos de 0,99879 a 0,999921) y verificaciones de integridad SHA-256 de los shards, no evaluaciones de calidad tipo MMLU o HumanEval.

## Requisitos de hardware

- RAM residente de pesos: ~14,6 GB con descarga de la tabla PLE a SSD activada (`qwen4_ple_ssd_offload: true`).
- Disco: ~55,5 GB totales, de los cuales 41,0 GB son la tabla N-gram PLE en BF16.
- Mac recomendado: 24 GB o más de memoria unificada; las variantes oQ3h, oQ4h y oQ6h suben a 32, 36 y 48 GB respectivamente.
- GPU: solo Apple Silicon con Metal; no hay soporte documentado para CUDA, A100, H100 ni RTX.
- Runtime obligatorio: oMLX v0.8.6rc2 o superior (v0.8.7 recomendado) con motor MLX en proceso (`external_engine: None`), `trust_remote_code: true` y `mtp_enabled: true`.
- Incompatible con Splash y con mlx-lm estándar; para Splash existen repositorios hermanos `-MLX-Splash-oQ*e-mtp`.
- No compatible con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card menciona una verificación en vivo sobre un prototipo hermano oQ3h con temperatura 0,7, top_p 0,9, top_k 20, repetition_penalty 1,05 y presence_penalty 0,5, pero sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (oQ2h) | 35B MoE / 3B activos | no disponible | oMLX `oqh-trellis` v2, 2 bits | apache-2.0 | Solo oMLX en Apple Silicon |
| Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix oQ3h | 35B MoE / 3B activos | no disponible | oMLX, ~3 bits | apache-2.0 | Solo oMLX; 32 GB+ de RAM |
| Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix oQ4h | 35B MoE / 3B activos | no disponible | oMLX, ~4 bits | apache-2.0 | Solo oMLX; 36 GB+ de RAM |
| Jundot/Qwen4-35B-A3B-oQ2h-ngram-mtp | 35B MoE / 3B activos | no disponible | oMLX, 2 bits | no disponible | Modelo base del injerto |
| ukisai/Swift-Qwen4-35B-A3B | 35B MoE / 3B activos | no disponible | no disponible | no disponible | Base del ajuste de razonamiento |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Requiere oMLX v0.8.6rc2 o superior con motor en proceso; no funciona en llama.cpp, Ollama, TGI ni mlx-lm estándar.
- Sin `qwen4_ple_ssd_offload: true`, `trust_remote_code: true` y `mtp_enabled: true` el modelo no arranca correctamente.
- La cuantización a 2 bits implica pérdida de precisión frente a oQ4h u oQ6h; la model card no publica evaluaciones de calidad que la cuantifiquen.
- El ajuste Heretic elimina direccionalmente rechazos en 44 proyecciones de escritura; el modelo puede producir contenido que otros modelos rechazarían, con el riesgo asociado en producción.
- Riesgo de alucinación no evaluado; no hay benchmarks publicados.
- La tabla PLE en BF16 depende de lectura desde SSD: el rendimiento puede degradarse si el almacenamiento es lento o si la descarga a SSD no está activa.
- La metadata de idiomas no está disponible; el soporte multilingüe se infiere de las correcciones CJK y de la etiqueta `korean`, no de una evaluación publicada.
- El recuento de parámetros (35B totales, 3B activos) proviene del nombre del repositorio y no está verificado.
- Licencia apache-2.0 declarada, pero el modelo deriva de una cadena de ajustes cuyas licencias individuales no se detallan en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Repositorio principal: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-oMLX-oQ2h-ngram-mtp
- Modelo base de la cuantización: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ2h-ngram-mtp
- Ajuste de razonamiento conciso: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA anti-fuga CJK (Baguvics): https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Ajuste Heretic sin censura: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Variante oQ2.5h: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-oMLX-oQ2.5h-ngram-mtp
- Variante oQ3h: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-oMLX-oQ3h-ngram-mtp
- Variante oQ4h: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-oMLX-oQ4h-ngram-mtp
- Variante oQ6h: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-oMLX-oQ6h-ngram-mtp
