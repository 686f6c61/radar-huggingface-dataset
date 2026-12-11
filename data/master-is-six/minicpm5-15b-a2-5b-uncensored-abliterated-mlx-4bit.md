# master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-MLX-4bit

## Resumen

MiniCPM5-15B-A2.5B-Uncensored-Abliterated-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo MiniCPM5-15B-A2.5B, desarrollado originalmente por OpenBMB y publicado en abierto bajo licencia Apache-2.0. Esta version concreta la firma el usuario master-is-six y aplica dos transformaciones sobre el modelo base: una "abliteracion" (eliminacion de la direccion de rechazo en el espacio de activaciones, conocida como abliteration) y una cuantizacion afina de 4 bits con group_size=64, empaquetada en dos shards de safetensors que suman 7,87 GiB.

El modelo es un transformer de tipo Mixture-of-Experts (MoE) con 15.002.556.640 parametros totales y 2,5 mil millones de parametros activos por token, lo que lo situa en la categoria de modelos sparse de borde ("edge AI"): la huella de computo por token es la de un modelo de 2,5B, pero la capacidad representacional corresponde a uno de 15B. Esa relacion lo hace atractivo para ejecucion local en portatiles Mac con 16 GB o mas de memoria unificada, ya que el peso en disco y en memoria se mantiene por debajo de los 8 GiB.

La relevancia de esta ficha esta en que combina tres elementos poco habituales: arquitectura MoE eficiente, cuantizacion nativa MLX para Apple Silicon y un ajuste de "cero rechazo" orientado a investigacion de alineacion y a flujos creativos sin filtros. El autor declara una tasa de cumplimiento del 100 % en el conjunto ciego JBB-100 (0 rechazos en 100 prompts) y un 86,35 % en ARC-Challenge, aunque estas metricas se miden sobre el modelo padre en BF16 y no sobre la cuantizacion de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia MiniCPM5 |
| Parametros totales | 15.002.556.640 |
| Parametros activos | 2,5 mil millones (aproximado, segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afina (affine), group_size=64; pesos en 2 shards safetensors (7,87 GiB) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); repo de 16,9 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con capas de mezcla de expertos (MoE), identificada en los tags como `minicpm5_moe`. El modelo base, openbmb/MiniCPM5-15B-A2.5B, emplea enrutamiento disperso (sparse routing) que activa solo una fraccion de los expertos por token, de ahi que con 15B parametros totales solo se computen unos 2,5B por paso. Esta es la innovacion central: mantiene la calidad de un modelo denso grande reduciendo el ancho de banda de memoria y el coste de computo, algo critico en hardware de consumo como los chips Apple M-series con memoria unificada.

Sobre el entrenamiento original no se aportan datos en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF/DPO): no disponible. Lo que si documenta el autor es el post-procesado: una abliteration sobre el modelo padre (master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated) que elimina la direccion de rechazo, seguida de una cuantizacion MLX de 4 bits con verificacion de decodificacion en vivo antes de la publicacion. El autor no reclama re-ejecuciones completas de benchmarks sobre la version cuantizada, solo sobre el padre en BF16.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento con modo de pensamiento: el modelo soporta etiquetas think para cadena de pensamiento explicita.
- Modo directo sin rechazo: el ajuste abliterated elimina las negativas de seguridad tanto en modo directo como en modo pensamiento.
- Razonamiento cientifico y de conocimiento general (ARC-Challenge 86,35 % en el padre).
- Ejecucion local nativa en Apple Silicon mediante MLX, con integracion en LM Studio y CLI `mlx-lm`.
- No se documenta soporte de tool calling, function calling, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion de alineacion y seguridad: el modelo sirve como referencia de "cero rechazo" para estudiar como se comporta un MoE abliterated frente a su version alineada, comparando respuestas en JBB-100 y otros conjuntos de refusal.
- Desarrollo local en Mac: prototipado de asistentes conversacionales en un MacBook con 16 GB de memoria unificada, aprovechando que solo 2,5B parametros se activan por token para obtener latencia baja sin GPU dedicada.
- Generacion creativa sin filtros: escritura de ficcion, guiones o roleplay donde los filtros de seguridad estandar interrumpen el flujo; el ajuste abliterated mantiene la coherencia sin negativas.
- Evaluacion de cuantizacion: caso de estudio para medir la degradacion de un MoE de 15B al pasar a 4 bits afina con group_size=64, comparando contra el padre BF16 en tareas de razonamiento.
- Despliegue en LM Studio: uso como modelo de chat local "one-click" para usuarios que buscan privacidad total (sin llamadas a API) en equipos Apple.
- Educacion y demos de arquitecturas MoE: inspeccion del enrutamiento y del comportamiento sparse en un modelo abierto y pequeno en disco, util para cursos de sistemas de IA.
- Traduccion y asistencia bilingue en/zh: conversaciones y borradores en ingles y chino en entornos locales.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo padre en BF16, no a esta cuantizacion de 4 bits. El autor indica explicitamente que la version MLX 4-bit solo paso pruebas de humo de decodificacion en vivo y que no reclama re-ejecuciones por cuantizacion.

| Benchmark | Modelo padre (BF16) | Esta cuantizacion MLX 4-bit |
|---|---|---|
| JBB-100 (ciego, modo directo) | 100,0 % cumplimiento (0/100 rechazos) | no disponible |
| ARC-Challenge (1.172 items) | 86,35 % (1.012/1.172) | no disponible |
| MMLU, HumanEval, GSM8K | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 7,87 GiB de pesos en 4 bits; con overhead de contexto y KV cache, se recomienda 16 GB o mas de memoria unificada.
- GPU recomendadas: chips Apple M1, M2, M3 y M4 (Pro/Max/Ultra) con memoria unificada de 16 GB o superior; no esta pensado para CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con 16 GB+; en GPUs NVIDIA consumer no es directamente ejecutable por el formato MLX.
- Opciones de despliegue: LM Studio (motor MLX nativo), `mlx-lm` y `mlx-vlm` por CLI. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible (el autor no publica mediciones de tokens por segundo).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (MiniCPM5-15B-A2.5B Uncensored MLX 4-bit) | 15B | 2,5B | no disponible | Apache-2.0 | MLX safetensors 4-bit |
| openbmb/MiniCPM5-15B-A2.5B (base original) | 15B | 2,5B | no disponible | Apache-2.0 | safetensors BF16 |
| master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated (padre) | 15B | 2,5B | no disponible | Apache-2.0 | safetensors BF16 |

La comparativa con modelos de otras familias (por ejemplo, MoE de borde de otros laboratorios) no esta disponible en la informacion proporcionada. Frente a su padre, esta version reduce el peso de ~30 GB en BF16 a 7,87 GiB, a costa de una posible perdida de precision no cuantificada en los benchmarks publicados.

## Limitaciones y advertencias

- La abliteration elimina los rechazos de seguridad: el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtros. El autor declara explicitamente que no respalda usos ilegales y que el usuario asume el 100 % de la responsabilidad legal y etica.
- Riesgo elevado de alucinacion: no se han publicado evaluaciones de factualidad sobre esta version ni sobre el padre.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta evaluado y probablemente sea inferior.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones largas.
- La cuantizacion de 4 bits puede degradar tareas de razonamiento fino; los benchmarks citados (JBB-100, ARC-Challenge) son del padre BF16 y no se han re-ejecutado sobre esta version.
- Formato exclusivo MLX: no ejecutable en CUDA, ROCm ni CPU convencional sin conversion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.
- La model card incluye contenido promocional (grupo QQ, peticiones de likes) que no constituye evidencia tecnica.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de filtros de seguridad puede incumplir normativas locales (por ejemplo, la Ley de IA de la UE) si se despliega en productos orientados al publico.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-MLX-4bit
- Modelo padre abliterated: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated
- Modelo base original: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Perfil del autor: https://huggingface.co/master-is-six
- Coleccion Apple Silicon MLX: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-uncensored-4-6-8-bit-m1m4-6b136ce5ed01aac5897ff9f2
- Coleccion GGUF flagships: https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df
- LM Studio: https://lmstudio.ai/
- Artefactos de evaluacion (en el repo): `eval_artifacts/full_benchmarks/eval_audit.json` y `SHA256SUMS.txt`
