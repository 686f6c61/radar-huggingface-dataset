# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-oMLX-oQ4h-ngram-mtp

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-oMLX-oQ4h-ngram-mtp es una cuantizacion de cuarta generacion (formato propietario `oqh-trellis` v2, tier `oQ4h`) de un modelo MoE de la familia Qwen4, derivada de un linaje de merges y LoRAs sobre `Qwen4-35B-A3B`. El autor, CreeJee, aplica en una sola pasada (single-pass FP32/FP64) el injerto de cuatro contribuciones: el razonamiento conciso de `ukisai/Swift-Qwen4-35B-A3B`, las correcciones anti-fuga CJK de `Baguvics` y `LPFchan v3.2`, la reduccion de rechazos direccional de `OS-Software` (linea Heretic) y la cuantizacion Trellis de `Jundot`. El resultado es un modelo multimodal `image-text-to-text` con capacidad de razonamiento, vision y modo MTP (multi-token prediction), orientado a inferencia local en Apple Silicon.

La relevancia de esta ficha esta en su diseno de memoria: el repositorio ocupa ~63,4 GB en disco, pero 41,0 GB corresponden a una tabla PLE N-gram en BF16 que, con `SSD N-gram Offload` activado, consume 0 GB de RAM residente. Los pesos residentes reales son ~22,4 GB, por lo que el modelo cabe en un Mac con 36 GB de memoria unificada. Es, por tanto, un ejemplo de cuantizacion agresiva combinada con offload a SSD para preservar precision en tokens raros, multilingue y codigo.

No obstante, el modelo tiene una dependencia critica: requiere `oMLX v0.8.6rc2+` con el motor MLX in-process y kernels Metal Trellis `oQh v2`. No es compatible con `mlx-lm` estandar ni con Splash, lo que limita su portabilidad fuera del ecosistema oMLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atencion/GDN, vision encoder y cabeza MTP; cuantizacion Trellis `oQh v2` |
| Parametros totales | 35B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `oQ4h` Trellis t6 (4-bit), `8-bit affine` en `lm_head` (gs=64), BF16 en tabla PLE N-gram |
| Idiomas soportados | no disponibles (incluye fixes multilingues y anti-fuga CJK) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 16 shards), formato `oqh-trellis` v2 |

## Arquitectura y entrenamiento

El modelo es un MoE de la familia Qwen4 con 35B parametros totales y 3B activos, segun la nomenclatura del repositorio. Incluye un encoder de vision (pipeline `image-text-to-text`), una cabeza MTP (multi-token prediction) para decodificacion especulativa y una tabla PLE (probablemente "Per-Layer Embedding" o similar) N-gram en BF16 que se descarga a SSD. La cuantizacion `oQ4h` usa kernels Metal Trellis `t6` para las proyecciones de atencion y GDN (130 modulos con >=128 filas en `t6`/8-bit, mas 60 `in_proj_a/b`), y `8-bit affine` para `lm_head`.

El entrenamiento no se documenta en la informacion disponible. Lo que si se detalla es el proceso de injerto: se parte de `Jundot/Qwen4-35B-A3B-oQ4h-ngram-mtp` (con imatrix de 1024 muestras y 99,96% de cobertura de expertos) y se aplican en una sola pasada FP32/FP64 los deltas de `ukisai/Swift-Qwen4-35B-A3B` (razonamiento conciso), `Baguvics` + `LPFchan v3.2` (fixes anti-fuga CJK), y `OS-Software` Heretic (reduccion de rechazos en 44 proyecciones writer de capas L18..39, sin tocar los 40 expertos enrutados). La fidelidad se reporta con cosenos minimos de 0,999844 en `t6` y 0,99879 en `lm_head`. Los expertos enrutados, la cabeza MTP, el encoder de vision y los 8 shards BF16 PLE son byte-identicos al modelo base.

## Capacidades

- Generacion de texto y razonamiento conciso (herencia de Swift).
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`).
- Codigo y matematicas (el modelo base Qwen4 y el imatrix con cobertura de expertos lo soportan; no hay benchmarks publicados en la informacion disponible).
- Multilingue con correcciones anti-fuga CJK y fixes multilingues aplicados; el tag `korean` sugiere soporte reforzado de coreano.
- Modo MTP (multi-token prediction) para decodificacion especulativa acelerada.
- Reduccion direccional de rechazos (linea Heretic/abliterated) en 44 proyecciones writer de capas L18..39.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo cabe en un Mac con 36 GB de memoria unificada gracias al offload de la tabla PLE a SSD (0 GB de RAM residente), lo que permite ejecutar un MoE de 35B en hardware de consumo.
- Analisis de imagenes con descripcion textual: el pipeline `image-text-to-text` y el encoder de vision permiten tareas de captioning, VQA o extraccion de informacion de documentos escaneados.
- Escritura creativa sin filtros: la reduccion de rechazos Heretic lo hace adecuado para generacion de ficcion, dialogos o contenido que modelos alineados rechazan, en un contexto de investigacion local.
- Estudio de alineacion y seguridad: el modelo sirve como caso de estudio de ablacion direccional de rechazos y de sus efectos sobre la utilidad, al compararse con el base no modificado.
- Procesamiento multilingue con enfasis en coreano y CJK: los fixes anti-fuga reducen la contaminacion de caracteres CJK en respuestas en otros idiomas, util en pipelines de traduccion o atencion al cliente multilingue.
- Razonamiento conciso en produccion local: la herencia Swift reduce la verbosidad del razonamiento, lo que disminuye tokens generados y latencia en tareas de clasificacion o resumen.
- Decodificacion acelerada con MTP: en entornos oMLX, la cabeza MTP permite especulacion multi-token, util para reducir latencia en generacion larga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM residente estimada: ~22,4 GB de pesos residentes para el tier `oQ4h`; la tabla PLE BF16 de 41,0 GB se descarga a SSD con `qwen4_ple_ssd_offload: true` y consume 0 GB de RAM.
- Memoria recomendada: Mac con 36 GB+ de memoria unificada (segun la model card).
- Disco: ~63,4 GB totales (16 shards safetensors).
- GPU: disenado para Apple Silicon con Metal; no se documenta soporte en GPU NVIDIA/AMD.
- Cabe en consumer: si, en Mac con 36 GB+ de memoria unificada; no aplica a GPU consumer convencionales por la dependencia de kernels Metal Trellis.
- Opciones de despliegue: exclusivamente `oMLX v0.8.6rc2+` (recomendado v0.8.7+) con motor MLX in-process (`external_engine: None`), `trust_remote_code: true`, `SSD N-gram Offload` y `Lightning MTP` activados. No compatible con `mlx-lm` estandar ni con Splash; para Splash existen repositorios hermanos `-MLX-Splash-oQ*e-mtp`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`oQ4h-ngram-mtp`) | 35B totales / 3B activos | no disponible | oQ4h Trellis + 8-bit lm_head + BF16 PLE | apache-2.0 | Hugging Face, solo oMLX |
| `Jundot/Qwen4-35B-A3B-oQ4h-ngram-mtp` | 35B / 3B | no disponible | oQ4h Trellis | no disponible | Hugging Face |
| `ukisai/Swift-Qwen4-35B-A3B` | 35B / 3B | no disponible | no disponible | no disponible | Hugging Face |
| `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` | 35B / 3B | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita al linaje de merges del mismo modelo base; no se dispone de datos de benchmarks ni de contexto para comparar con alternativas de otras familias.

## Limitaciones y advertencias

- Dependencia exclusiva de `oMLX v0.8.6rc2+`: no funciona con `mlx-lm` estandar ni con Splash, lo que restringe su uso a un unico runtime.
- Requiere `trust_remote_code: true`, lo que implica ejecutar codigo del autor; revisar antes de desplegar en entornos sensibles.
- El modelo es uncensored/abliterated: la reduccion de rechazos puede aumentar la probabilidad de contenido inapropiado o de respuestas a solicitudes daninas; no recomendado para produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados en la informacion disponible.
- Longitud de contexto no documentada, lo que impide planificar tareas de contexto largo.
- Idiomas soportados no documentados formalmente; los fixes multilingues y el tag `korean` sugieren cobertura parcial, pero no hay lista verificada.
- Licencia apache-2.0 en el repositorio, pero el linaje incluye modelos base y LoRAs cuyas licencias no se detallan; verificar compatibilidad antes de uso comercial.
- El recuento de parametros (35B/3B) no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria ni evidencia de estabilidad en produccion.
- La tabla PLE BF16 de 41 GB exige disco SSD rapido; sin `SSD N-gram Offload` activado, el consumo de RAM se dispara y el modelo no cabe en 36 GB.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-oMLX-oQ4h-ngram-mtp
- Modelo base Jundot: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ4h-ngram-mtp
- Base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA anti-fuga CJK (Baguvics): https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix (LPFchan): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Base Heretic (OS-Software): https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Tiers hermanos: `Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-oMLX-oQ2h-ngram-mtp`, `-oQ2.5h-ngram-mtp`, `-oQ3h-ngram-mtp`, `-oQ6h-ngram-mtp` (mismo autor, CreeJee)
