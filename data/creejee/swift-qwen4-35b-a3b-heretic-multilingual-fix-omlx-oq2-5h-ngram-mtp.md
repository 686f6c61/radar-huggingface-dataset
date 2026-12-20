# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-oMLX-oQ2.5h-ngram-mtp

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-oMLX-oQ2.5h-ngram-mtp es una cuantizacion de 2 bits (tier `oQ2.5h`) del modelo Qwen4-35B-A3B en formato propietario `oqh-trellis` v2 para el motor oMLX, orientada exclusivamente a Apple Silicon. El autor, CreeJee, parte de `Jundot/Qwen4-35B-A3B-oQ2.5h-ngram-mtp` y le injerta en una sola pasada (FP32/FP64) cuatro ajustes: el razonamiento conciso de `ukisai/Swift-Qwen4-35B-A3B`, las correcciones anti-fuga CJK de `Baguvics` y `LPFchan v3.2`, y la reduccion direccional de rechazos de `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic`.

El modelo es un MoE multimodal (pipeline `image-text-to-text`) con cabeza de prediccion multi-token (MTP) y una tabla PLE de n-gramas en BF16 de 41,0 GB que se descarga a SSD y no consume RAM residente. El resultado es un modelo que ocupa unos 15,1 GB de pesos residentes en memoria unificada, lo que permite ejecutarlo en Macs de 24 GB o mas con precision BF16 completa en tokens raros, multilingues y de codigo.

Su relevancia radica en combinar una cuantizacion agresiva de 2 bits con preservacion de fidelidad verificada mediante coseno de similitud (minimo 0,999844 en las proyecciones parcheadas), ademas de ofrecer una variante sin censura para investigacion local y estudios de alineacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (transformer disperso) con MTP y tabla PLE de n-gramas; formato `oqh-trellis` v2 |
| Parametros totales | 35B-A3B (35 mil millones totales, 3 mil millones activos, segun nomenclatura del modelo base) |
| Parametros activos | ~3B (segun nomenclatura A3B del modelo base; no verificado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `oQ2.5h` (2,5 bits, Trellis `t6`), `lm_head` en 8-bit affine (gs=64); tabla PLE en BF16 |
| Idiomas soportados | no disponibles (etiquetas indican correccion multilingue y coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); 15 shards; 56,0 GB en disco |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4 MoE del modelo base `Jundot/Qwen4-35B-A3B-oQ2.5h-ngram-mtp`, que incluye expertos enrutados (`switch_mlp`), cabeza MTP, codificador de vision y una tabla PLE (probablemente "predicted logit embeddings" o similar) de n-gramas en BF16 que ocupa 41,0 GB en 8 shards. El autor no modifica los expertos enrutados: los 176 tensores parcheados se concentran en `lm_head`, atencion/GDN y 44 proyecciones escritoras de capas L18..39.

El injerto se realiza en una sola pasada en FP32/FP64 sobre los kernels Metal Trellis `t6` y `8-bit affine`, con verificacion de fidelidad: coseno minimo 0,99879 en `lm_head` (223.789 filas activas) y minimo 0,999844 en las proyecciones `t6` de atencion y Heretic. La reduccion de rechazos (abliteracion direccional) se aplica sobre 44 proyecciones escritoras L18..39 sin tocar los 40 expertos enrutados. El modelo base emplea una imatrix de cobertura de expertos del 99,96% con 1024 muestras.

## Capacidades

- Generacion de texto y razonamiento conciso (ajuste `Swift`).
- Capacidades multimodales de imagen a texto (`image-text-to-text`) mediante el codificador de vision heredado.
- Generacion de codigo y precision en tokens raros y multilingues gracias a la tabla PLE en BF16 con offload a SSD.
- Correccion de fuga CJK (anti-leak) y mejora multilingue (coreano y otros idiomas) segun las etiquetas.
- Modo sin censura (`uncensored`, `abliterated`, `heretic`) con reduccion direccional de rechazos.
- Prediccion multi-token (`mtp`) para acelerar la decodificacion (Lightning MTP).
- No se menciona soporte explicito de tool calling, function calling ni agentes en la informacion disponible.

## Casos de uso

- Investigacion local de alineacion: el modelo permite estudiar el efecto de la reduccion direccional de rechazos en 44 proyecciones L18..39 sin alterar los expertos enrutados, util para analisis de sesgos y seguridad.
- Escritura creativa sin restricciones en Mac: con ~15,1 GB residentes y offload SSD de la tabla PLE, se puede ejecutar en un Mac de 24 GB para generar narrativa sin filtros de rechazo.
- Procesamiento multimodal en local: el pipeline `image-text-to-text` permite describir imagenes y responder preguntas sobre ellas sin salir del dispositivo.
- Traduccion y generacion multilingue: las correcciones anti-fuga CJK y el ajuste multilingue reducen la mezcla de caracteres no deseados en salidas en coreano y otros idiomas.
- Generacion de codigo con tokens raros: la tabla PLE en BF16 preserva la precision en identificadores poco frecuentes y simbolos de programacion, util para autocompletado local.
- Razonamiento conciso en asistentes locales: el injerto `Swift` reduce la verbosidad, adecuado para respuestas directas en entornos de baja latencia.
- Despliegue en Apple Silicon con oMLX: requiere oMLX v0.8.6rc2+ (recomendado v0.8.7+), `trust_remote_code: true`, `qwen4_ple_ssd_offload: true` y `mtp_enabled: true`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de fidelidad del injerto (coseno de similitud) y verificacion de shards, no evaluaciones de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM/RAM residente estimada: ~15,1 GB de pesos en memoria unificada (tier `oQ2.5h`).
- Almacenamiento: ~56,1 GB en disco, de los cuales 41,0 GB corresponden a la tabla PLE BF16 descargada a SSD.
- Mac recomendado: 24 GB+ de memoria unificada (Apple Silicon).
- GPU: exclusivamente Apple Silicon con Metal; no compatible con CUDA ni con `Splash` ni `mlx-lm` estandar.
- Motor: oMLX v0.8.6rc2+ (v0.8.7+ recomendado) con motor MLX en proceso (`external_engine: None`).
- Opciones de despliegue: solo oMLX con `SSD N-gram Offload`, `Trust Remote Code` y `Lightning MTP` activados.
- Latencia y throughput: no disponibles (solo se menciona una verificacion en vivo sobre un prototipo hermano `oQ3h`, sin cifras de rendimiento).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`oQ2.5h`) | 35B-A3B | no disponible | 2,5 bits Trellis + PLE BF16 | apache-2.0 | HF, solo oMLX |
| `CreeJee/...-oQ2h-ngram-mtp` | 35B-A3B | no disponible | 2 bits Trellis | apache-2.0 | HF, solo oMLX |
| `CreeJee/...-oQ3h-ngram-mtp` | 35B-A3B | no disponible | 3 bits Trellis | apache-2.0 | HF, solo oMLX |
| `Jundot/Qwen4-35B-A3B-oQ2.5h-ngram-mtp` | 35B-A3B | no disponible | 2,5 bits Trellis | no disponible | HF, oMLX |

Los tiers `oQ2h`, `oQ3h`, `oQ4h` y `oQ6h` del mismo autor difieren en bits por peso y RAM residente (14,6 GB a 30,6 GB) manteniendo la misma tabla PLE de 41,0 GB. No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Formato propietario `oqh-trellis` v2: solo funciona en oMLX; no es compatible con `mlx-lm` estandar ni con `Splash` (para esos casos existen repositorios hermanos `-MLX-Splash-oQ*e-mtp`).
- Requiere configuracion obligatoria: `qwen4_ple_ssd_offload: true`, `trust_remote_code: true` y `mtp_enabled: true`; sin ellas el modelo no carga correctamente.
- Modelo sin censura (`uncensored`, `abliterated`): la reduccion direccional de rechazos puede producir salidas inapropiadas; el autor lo destina a investigacion local, escritura creativa y estudios de alineacion.
- Riesgo de alucinacion: no se han publicado evaluaciones de benchmarks que cuantifiquen la tasa de alucinacion.
- Longitud de contexto no disponible; no se puede garantizar el rendimiento en ventanas largas.
- Idiomas soportados no disponibles; las etiquetas sugieren coreano y correccion multilingue, pero sin lista oficial.
- Licencia apache-2.0 declarada, pero el modelo base y los ajustes derivados pueden tener condiciones adicionales no detalladas.
- El tamano del repo (56,0 GB) exige espacio en disco significativo; la tabla PLE de 41,0 GB debe residir en SSD para no consumir RAM.
- No se menciona soporte de tool calling ni de agentes; no asumir estas capacidades en produccion.
- Descargas y likes: 0 en el momento de la consulta; modelo muy reciente (creado el 2026-12-20) sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-oMLX-oQ2.5h-ngram-mtp
- Modelo base Jundot: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ2.5h-ngram-mtp
- Ajuste Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Version Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Tier oQ2h: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-oMLX-oQ2h-ngram-mtp
- Tier oQ3h: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-oMLX-oQ3h-ngram-mtp
- Tier oQ4h: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-oMLX-oQ4h-ngram-mtp
- Tier oQ6h: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-oMLX-oQ6h-ngram-mtp
