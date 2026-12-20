# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-oMLX-oQ6h-ngram-mtp

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix en su variante oMLX `oQ6h-ngram-mtp` es un checkpoint cuantizado de un modelo Mixture-of-Experts de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos por token (segun la nomenclatura 35B-A3B). Lo publica el usuario CreeJee como un injerto de una sola pasada sobre `Jundot/Qwen4-35B-A3B-oQ6h-ngram-mtp`, combinando LoRA de razonamiento conciso de `ukisai/Swift-Qwen4-35B-A3B`, correcciones anti-fuga CJK de `Baguvics` y `LPFchan`, y reduccion direccional de rechazos de `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic`.

Su relevancia practica reside en el formato: emplea `oqh-trellis` v2 (Trellis Metal) con un `lm_head` en 8-bit affine y una tabla PLE N-gram en BF16 de 41,0 GB que, con la descarga a SSD habilitada, no consume RAM residente. El resultado es un modelo multimodal (image-text-to-text) de ~30,6 GB de pesos residentes que cabe en Macs con 48 GB de memoria unificada, algo imposible en cuantizaciones convencionales de un MoE de este tamano. Incluye vision, cabecera MTP (decodificacion especulativa) y un modo "Heretic" sin censura orientado a investigacion de alineacion y escritura creativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (`qwen4_moe`) con atencion/GDN, vision encoder y cabecera MTP |
| Parametros totales | 35B (segun nomenclatura 35B-A3B; recuento no verificado) |
| Parametros activos | 3B (segun nomenclatura 35B-A3B; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6h (Trellis t6 + 8-bit affine en lm_head); track completo oQ2h, oQ2.5h, oQ3h, oQ4h, oQ6h |
| Idiomas soportados | no disponible (etiquetas mencionan coreano y correcciones multilingues) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, `oqh-trellis` v2), 18 shards, repo de 71,6 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer Mixture-of-Experts de la familia Qwen4 con atencion/GDN y un encoder de vision para entradas image-text-to-text. El checkpoint no se entrena desde cero: se construye por injerto de una sola pasada en precision FP32/FP64 de cuatro LoRA sobre los pesos nativos `t6` Trellis de `Jundot/Qwen4-35B-A3B-oQ6h-ngram-mtp` (imatrix de 1024 muestras con 99,96 % de cobertura de expertos). Los expertos enrutados (`switch_mlp`), la cabecera MTP, el encoder de vision y los 8 shards de la tabla PLE N-gram en BF16 (41,0 GB) se mantienen byte-identicos al modelo base.

Las modificaciones se aplican sobre 148 claves: el `lm_head` (8-bit affine, grupo 64) recibe `Swift BF16 + LPFchan v3.2 (r=37, scale=0,80)` con coseno de delta en filas activas de 0,99879; las proyecciones de atencion/GDN (`130` modulos t6/8-bit y `60` `in_proj_a/b`) reciben `Swift BF16 + Baguvics (r=16, scale=1,0)` con coseno minimo 0,999844; y 44 proyecciones writer en capas L18..39 reciben la reduccion direccional de rechazos Heretic (0 de 40 expertos enrutados modificados). La innovacion clave es el formato `oqh-trellis` v2 con kernels Metal Trellis, decodificacion especulativa MTP y descarga de la tabla N-gram a SSD, que reduce la RAM residente a ~30,6 GB.

## Capacidades

- Generacion de texto y razonamiento conciso (influencia del LoRA Swift).
- Procesamiento de imagenes: pipeline image-text-to-text con encoder de vision.
- Capacidades multilingues con correcciones anti-fuga CJK y etiqueta explicita de coreano.
- Decodificacion especulativa mediante cabecera MTP (`mtp_enabled: true`).
- Recuperacion de tokens raros y vocabulario extendido mediante tabla PLE N-gram en BF16.
- Modo sin censura ("Heretic"/abliterated) con reduccion direccional de rechazos para investigacion de alineacion.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible (las etiquetas no lo confirman).

## Casos de uso

- Escritura creativa y generacion de ficcion sin rechazos: el modo Heretic permite continuar narrativas con contenido sensible bajo responsabilidad del usuario, util en investigacion de alineacion y estudios de sesgos.
- Investigacion de alineacion y refusal: el checkpoint permite comparar la tasa de rechazos frente a la version base con la misma arquitectura y cuantizacion, aislando el efecto de las 44 proyecciones writer modificadas.
- Procesamiento multimodal en local: con el encoder de vision y el pipeline image-text-to-text se pueden describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas en una Mac de 48 GB sin GPU dedicada.
- Traduccion y generacion multilingue con foco en coreano: los LoRA multilingues y la tabla PLE en BF16 preservan precision en tokens raros, adecuado para contenidos tecnicos o de baja frecuencia.
- Despliegue en portatiles Apple Silicon: con 30,6 GB residentes y descarga de la tabla N-gram a SSD, cabe en Macs de 48 GB, permitiendo asistentes locales sin conexion.
- Generacion de codigo con vocabulario tecnico: la tabla N-gram BF16 mantiene la precision en identificadores y tokens de codigo poco frecuentes que las cuantizaciones agresivas degradan.
- Experimentacion con decodificacion especulativa: la cabecera MTP integrada permite medir aceleraciones de inferencia en el motor oMLX frente a decodificacion autoregresiva estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM residente estimada: ~30,6 GB para los pesos cuantizados oQ6h; la tabla PLE N-gram de 41,0 GB se descarga a SSD y no ocupa RAM si se activa `SSD N-gram Offload`.
- Disco: ~71,6 GB totales (18 shards safetensors).
- Mac recomendada: 48 GB o mas de memoria unificada para la variante oQ6h; el track completo cubre desde 24 GB (oQ2h, ~14,6 GB residentes) hasta 48 GB (oQ6h).
- GPU: requiere Apple Silicon con soporte Metal; no se indica compatibilidad con CUDA.
- Motor obligatorio: `oMLX v0.8.6rc2+` (recomendado `v0.8.7+`) con motor MLX en proceso (`external_engine: None`). No es compatible con Splash ni con `mlx-lm` estandar.
- Configuracion obligatoria: `qwen4_ple_ssd_offload: true`, `trust_remote_code: true`, `mtp_enabled: true`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix oQ6h (este) | 35B totales / 3B activos | no disponible | oQ6h Trellis + PLE BF16 en SSD | apache-2.0 | Hugging Face, solo oMLX |
| Jundot/Qwen4-35B-A3B-oQ6h-ngram-mtp | 35B / 3B | no disponible | oQ6h Trellis + PLE BF16 | no disponible | Hugging Face, oMLX |
| Swift-Qwen4-35B-A3B (ukisai) | 35B / 3B | no disponible | no disponible | no disponible | Hugging Face |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El formato `oqh-trellis` v2 solo funciona en oMLX v0.8.6rc2 o superior; no es ejecutable en llama.cpp, vLLM, TGI, Ollama ni `mlx-lm` estandar, lo que restringe el despliegue a Apple Silicon.
- La reduccion de rechazos Heretic implica que el modelo puede generar contenido sensible o inapropiado; no se recomienda su uso en produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la degradacion frente al modelo base.
- El injerto de LoRA sobre pesos cuantizados puede introducir deriva acumulada; el autor reporta cosenos de 0,99879 a 0,999921, pero no hay evaluacion end-to-end de calidad.
- El recuento de parametros no esta verificado y el tamano de 35B-A3B se infiere de la nomenclatura, no de metadatos confirmados.
- La longitud de contexto y los idiomas soportados no estan documentados; las etiquetas mencionan coreano y correcciones CJK, pero no hay lista oficial.
- Requiere `trust_remote_code: true`, lo que implica ejecutar codigo remoto del repositorio.
- La licencia apache-2.0 aplica al checkpoint, pero las obligaciones de los modelos base y LoRA intermedios no estan detalladas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-oMLX-oQ6h-ngram-mtp
- Modelo base Jundot: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ6h-ngram-mtp
- LoRA Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA anti-fuga CJK: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variante Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Track completo oMLX: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-oMLX-oQ2h-ngram-mtp (y variantes oQ2.5h, oQ3h, oQ4h)
