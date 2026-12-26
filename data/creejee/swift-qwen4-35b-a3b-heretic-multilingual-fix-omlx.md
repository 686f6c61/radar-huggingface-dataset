# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-oMLX

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-oMLX es una variante derivada del modelo base Qwen4-35B-A3B de tipo Mixture of Experts (MoE), publicada por el usuario CreeJee en Hugging Face. Consolida en un unico repositorio cinco niveles de cuantizacion `oQh v2` (Trellis) para el motor oMLX en Apple Silicon, resultado de aplicar un ajuste fino "Multilingual-Fix" orientado a corregir problemas de estabilidad en coreano y multilingue, junto con una modificacion "Heretic" que reduce direcciones de rechazo mediante cirugia de subespacio ortogonal.

El modelo conserva la arquitectura MoE de Qwen4 con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, y anade una tabla PLE (Probabilistic/Parameter Lookup Embedding) en BF16 de 41,0 GB que se carga desde SSD mediante offload de N-gramas, de modo que no consume RAM residente. El repositorio incluye soporte de decodificacion especulativa mediante MTP (Multi-Token Prediction) y vision, con pipeline `image-text-to-text`.

Su relevancia radica en ser un ejemplo extremo de ingenieria de despliegue local en macOS: cinco tiers cuantizados que cubren desde 24 GB hasta 48 GB de RAM unificada, con el repositorio unificado mediante Xet para deduplicar los shards compartidos de 41,0 GB. Requiere oMLX v0.8.9+ (minimo v0.8.6rc2) y no es compatible con `mlx-lm` estandar ni con Splash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE) con tabla PLE BF16 y MTP |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | A3B (~3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh v2 Trellis: oQ2h, oQ2.5h, oQ3h, oQ4h, oQ6h |
| Idiomas soportados | no disponible (etiqueta `multilingual-fix`; menciona coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), mas tabla PLE BF16 y shards N-gram |
| Tamano repositorio | 141,7 GB (total); por tier 55,53-71,59 GB |
| Motor de inferencia | oMLX v0.8.6rc2+ (v0.8.9+ recomendado), motor MLX in-process |
| Pipeline | image-text-to-text (vision) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y unos 3B activos por token. Sobre ese base se han aplicado dos afinados secuenciales: por un lado `Qwen4-35B-A3B-langleak-fix-LoRA` de Baguvics y `Qwen4-35B-A3B-Multilingual-Fix-LoRA` de LPFchan, dirigidos a mitigar fugas de idioma y mejorar la estabilidad multilingue (con enfasis en coreano); por otro, una transformacion "Heretic" que elimina direcciones de rechazo proyectando pesos en subespacios ortogonales, heredada del linaje Swift de ukisai y de los repositorios oQ*-ngram-mtp de Jundot.

La innovacion clave es la arquitectura de despliegue: la tabla PLE (Parameter Lookup Embedding) de 41,0 GB se mantiene en BF16 y se descarga a SSD via `qwen4_ple_ssd_offload: true`, de modo que no ocupa RAM. Los N-gramas se almacenan en shards compartidos que Xet deduplica entre los cinco tiers. Se activa decodificacion especulativa mediante `mtp_enabled: true` (Multi-Token Prediction). El repositorio fue publicado el 26 de diciembre de 2026 con 0 descargas y 0 likes en el momento de la consulta.

## Capacidades

- Generacion de texto y razonamiento conciso ("Swift"), heredado del base.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`, etiqueta `vision`).
- Soporte multilingue con correcciones especificas para coreano y problemas de `langleak`.
- Decodificacion especulativa mediante Multi-Token Prediction (MTP).
- Variante "abliterated/uncensored": reduce rechazos para uso de investigacion.
- Compatible con cuantizacion de bajo bit (oQ2h hasta oQ6h) con offload de tabla PLE a SSD.
- Soporte de tool calling / function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion de seguridad y alineacion: la variante "Heretic" permite estudiar comportamiento sin filtros de rechazo para analizar direcciones de seguridad y calibrar politicas de moderacion.
- Despliegue local en Mac con RAM unificada limitada: el tier `oQ2h-ngram-mtp` (~14,6 GB residentes) permite ejecutar un MoE de 35B en equipos de 24 GB o mas gracias al offload SSD de la tabla PLE.
- Procesamiento multimodal en local: el pipeline `image-text-to-text` y la etiqueta `vision` permiten describir imagenes, extraer texto o responder preguntas sobre capturas sin salir del equipo.
- Aplicaciones multilingues con coreano: el ajuste `Multilingual-Fix` corrige fugas de idioma, adecuado para asistentes en coreano/espanol en entornos donde no se puede usar API externa.
- Inferencia acelerada con MTP: en escenarios de generacion larga, la decodificacion especulativa reduce latencia en Mac con Apple Silicon.
- Evaluacion y benchmarking de cuantizaciones: los cinco tiers permiten comparar calidad-versus-memoria en un mismo modelo y evaluar el efecto del offload SSD en latencia.
- Prototipado de agentes sobre hardware de consumo: combinado con oMLX y tool calling (si el base lo soporta, no confirmado aqui) para tareas de razonamiento multi-paso en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Ram recomendada por tier (segun model card): oQ2h ~14,6 GB residentes (24 GB+); oQ2.5h ~15,1 GB (24 GB+); oQ3h ~18,2 GB (32 GB+); oQ4h ~22,4 GB (36 GB+); oQ6h ~30,6 GB (48 GB+).
- La tabla PLE BF16 (41,0 GB) requiere espacio en SSD pero 0 GB de RAM gracias a `qwen4_ple_ssd_offload: true`.
- Espacio en disco por tier: 55,53 GB (oQ2h), 56,05 GB (oQ2.5h), 59,25 GB (oQ3h), 63,50 GB (oQ4h), 71,59 GB (oQ6h).
- Enfoque exclusivamente Apple Silicon con motor oMLX v0.8.6rc2+ (v0.8.9+ recomendado), motor MLX in-process (`external_engine: None`).
- No compatible con `mlx-lm` estandar ni con el motor Splash (existen repositorios hermanos `-MLX-Splash-oQ*e-mtp` para Splash).
- GPU NVIDIA: no aplica en este repositorio; el autor ofrece variantes GGUF, Basalt (Blackwell) y Strata para otras plataformas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-oMLX (este) | 35B total / A3B | no disponible | Apache 2.0 | MLX, oMLX oQh v2 Trellis | Variante Heretic + Multilingual-Fix, 5 tiers, vision |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX | 35B total / A3B | no disponible | Apache 2.0 | MLX, oMLX | Mismo base sin la parte Heretic |
| Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF | 35B total / A3B | no disponible | Apache 2.0 | GGUF (llama.cpp/LM Studio/Ollama) | Misma variante para GPU NVIDIA/CPU |
| Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF | 35B total / A3B | no disponible | Apache 2.0 | GGUF (`rezraf v4`) | Variante "Cyber" con ajuste adicional |

## Limitaciones y advertencias

- Variante "uncensored/abliterated": la eliminacion de direcciones de rechazo supone un riesgo real de generar contenido inapropiado; no se recomienda su uso en produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion propio de los modelos MoE cuantizados a 2-3 bits: los tiers bajos (oQ2h, oQ2.5h) pueden degradar calidad de forma notable respecto a oQ6h; no se han publicado evaluaciones cuantitativas de esa degradacion.
- Requiere offload SSD de la tabla PLE de 41,0 GB; la latencia depende de la velocidad del SSD Mac y de que el motor gestione correctamente el streaming.
- Incompatibilidad con `mlx-lm` estandar y con Splash; el despliegue debe usar oMLX v0.8.6rc2+ (v0.8.9+ recomendado).
- Exige `trust_remote_code: true`; conviene revisar el codigo remoto antes de ejecutarlo en entornos de confianza.
- Cobertura de idiomas no documentada oficialmente: la etiqueta `multilingual-fix` y la mencion a coreano no acreditan calidad en castellano ni en otros idiomas sin evaluacion propia.
- Longitud de contexto no disponible: no se puede asumir una ventana concreta para cargas de produccion.
- Repositorio muy reciente (publicado el 26-12-2026) con 0 descargas y 0 likes: no existe validacion comunitaria publica.
- Licencia Apache 2.0 declarada, pero el modelo deriva de un linaje de derivados (Swift, LoRA de fix, quantizaciones oQ) cuyas condiciones particulares conviene verificar caso por caso.

## Enlaces

- Repositorio principal: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-oMLX
- Variante Multilingual-Fix oMLX: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX
- GGUF Multilingual-Fix GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- GGUF Multilingual-Fix Unsloth-UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- GGUF Heretic Multilingual-Fix: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- GGUF Heretic Cyber Multilingual-Fix: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Basalt Multilingual-Fix: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Basalt Heretic Multilingual-Fix: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt
- Basalt Heretic Cyber Multilingual-Fix: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Basalt
- Strata Multilingual-Fix: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Strata Heretic Multilingual-Fix: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata
- Strata Heretic Cyber Multilingual-Fix: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Strata
- MLX Splash oQ3e-mtp (Heretic Multilingual-Fix): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- MLX Splash oQ5e-mtp (Heretic Multilingual-Fix): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- MLX Splash oQ6e-mtp (Heretic Multilingual-Fix): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- MLX Splash oQ8e-mtp (Heretic Multilingual-Fix): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
