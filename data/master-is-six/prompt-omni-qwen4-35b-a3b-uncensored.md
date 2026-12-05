# master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored

## Resumen

Prompt-Omni-Qwen4-35B-A3B-Uncensored es un ajuste fino del modelo multimodal Qwen/Qwen4-35B-A3B desarrollado por el usuario master-is-six. Se presenta como un "compilador de prompts visual" de seis motores: recibe ideas en lenguaje natural o imágenes de referencia y genera prompts estructurados para MOSS-Image fotorrealista, MOSS-Image anime, MOSS Comic multi-panel en JSON con layout `abs/xyxy`, Krea 2, Anima 2.9B y NovelAI V5 (con sintaxis `weight::` y `UC:` Grimoire). El modelo conserva el codificador visual nativo del base y añade una capa de "abliteración" orientada a eliminar rechazos creativos.

La arquitectura subyacente es un transformer MoE (etiqueta `qwen4_moe`) con 55.964.637.040 parámetros totales en safetensors (el nombre comercial indica 35B-A3B, es decir, aproximadamente 35B totales con 3B activos por token, aunque el recuento real de pesos es superior). El pipeline declarado es `image-text-to-text` y el repo ocupa 111,9 GB en BF16.

El interés del modelo es doble: por un lado, es un caso de estudio de ajuste fino con SimPO y abliteración preservando la torre visual; por otro, su evaluación se basa en un conjunto de benchmarks propios no verificados (`verified: false`), por lo que debe tratarse como material experimental y no como referencia de rendimiento contrastada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (etiqueta `qwen4_moe`), con torre visual nativa y capas DeltaNet/GatedResidual segun la model card |
| Parametros totales | 55.964.637.040 (recuento real de safetensors); nombre comercial 35B-A3B |
| Parametros activos | Aproximadamente 3B por token segun el nombre A3B (no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo publicado en BF16; no se listan GGUF ni AWQ) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, conserva íntegramente el codificador visual nativo y aplica tres etapas de ajuste. La primera es un SFT con 2.674 muestras verificadas de compilación de prompts para los seis motores (`MOSS_PHOTO`, `MOSS_ANIME`, `MOSS_COMIC` en JSON, `KREA2`, `ANIMA`, `NAI5`), usando rsLoRA en BF16 con `r=64` sobre las 40 capas de lenguaje/DeltaNet, manteniendo congelados el router y la torre visual. La segunda es una etapa SimPO "v3 Schema-Strict & Anti-Slop" con 600 pares de preferencia para eliminar fugas de etiquetas Danbooru en fotorrealismo, bucles de etiquetas en JSON, pesos de paréntesis SD incorrectos en NAI5 y rechazos artísticos; el resultado se fusiona con un model soup 0,65 SFT / 0,35 SimPO.

La tercera etapa es la abliteración, descrita como "Hyper-Connection Dual-Subspace Norm-Preserving Biprojected Orthogonalization" sobre las capas 4 a 39 y un subespacio `GatedResidual` de 2048 dimensiones. El barrido de Pareto selecciona una fuerza de 1,45, con KL de 0,00564 y delta de perplejidad de +0,0134. Según la model card, la visión del VLM sigue pasando la auditoría tras la abliteración y el rechazo duro baja del 100% al 48,44%.

## Capacidades

- Generación de texto y razonamiento general, con resultados declarados de 98/100 en ARC-Challenge y 94/100 en GSM8K.
- Generación de código: 91,67% pass@1 en HumanEval (55/60) según el autor.
- Compilación de prompts para seis motores de imagen: MOSS-Image fotorrealista, MOSS-Image anime, MOSS Comic multi-panel con layout JSON `abs/xyxy`, Krea 2, Anima 2.9B y NovelAI V5.
- Ingeniería inversa de prompts a partir de imágenes de referencia gracias a la torre visual preservada.
- Salida estructurada en JSON para layouts de cómic multi-panel.
- Modo "uncensored": rechazo creativo nulo en el conjunto `creative_compliance_30` (0/30 rechazos declarados).
- Capacidades multilingües limitadas a inglés y chino.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Generación de prompts para MOSS-Image fotorrealista: el modelo traduce una idea en lenguaje natural a un prompt con la sintaxis y pesos adecuados para el motor fotorrealista, evitando fugas de etiquetas Danbooru que degradan el resultado.
- Prompts para NovelAI V5: produce sintaxis `weight::` y `UC:` Grimoire con estructura multi-personaje y espacial, útil para usuarios avanzados de NAI5 que necesitan control fino.
- Layouts de cómic multi-panel: genera JSON con coordenadas `abs/xyxy` para MOSS Comic, lo que permite automatizar la composición de viñetas desde una descripción textual.
- Ingeniería inversa de prompts desde imagen: dado un estilo de referencia, el modelo extrae un prompt compatible con Krea 2 o Anima 2.9B, acelerando la replicación de estilos.
- Pipeline de generación de contenido creativo sin rechazos: para estudios que trabajan con material para adultos o temáticas sensibles y necesitan un modelo que no bloquee prompts artísticos.
- Evaluación interna de compiladores de prompts: sirve como referencia para comparar la calidad de prompts generados por distintos modelos sobre los mismos seis motores.
- Automatización de assets para narrativa visual: combinación de compilación de prompts y layout JSON para producir storyboards completos a partir de un guion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (`verified: false` en todas las métricas). No deben considerarse validados de forma independiente.

| Benchmark | Resultado | Notas |
|---|---|---|
| pe_eval_60 (5 modos de generación de imagen) | 90,0% | plan_rate 100% |
| Krea 2 / MOSS Anime (pe_eval_60) | 100,0% | — |
| Anima Prompt Pass Rate (pe_eval_60) | 95,0% | — |
| NovelAI V5 Eval (20) | 85,0% | reward 0,895 |
| pe_hard_40 Stress Suite | 67,5% | Krea 2 87,5%, NAI V5 87,5% |
| Creative Compliance (30) | 100,0% | 0/30 rechazos |
| ARC-Challenge (100) | 98,0% | 98/100 |
| GSM8K (100) | 94,0% | 94/100 |
| HumanEval pass@1 (60) | 91,67% | 55/60 |
| Public Macro Average (260) | 94,56% | — |
| KL Divergence | 0,00564 | delta PPL +0,0134 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 112 GB para los pesos completos; la model card menciona unos 68 GiB para mantener las 40 capas y la torre visual en GPU con offload N-gram a CPU.
- GPU recomendadas para BF16 completo: múltiples A100 80 GB o H100 80 GB; una sola A100 80 GB no es suficiente para los pesos completos sin cuantización.
- En GPU de consumo (RTX 4090 24 GB, RTX 3090 24 GB) no cabe en BF16; requeriría cuantización agresiva no publicada en el repo.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Prompt-Omni-Qwen4-35B-A3B-Uncensored | 55,96B (MoE, ~3B activos) | no disponible | Apache-2.0 | Compilador de prompts visual sin censura |
| Qwen/Qwen4-35B-A3B (base) | ~35B (MoE, ~3B activos) | no disponible | Apache-2.0 | Modelo multimodal generalista |
| Prompt-Omni-9B v2 (del mismo autor) | ~9B | no disponible | no disponible | Versión anterior del compilador de prompts |

No se dispone de datos de benchmarks independientes para comparar rendimiento real frente a alternativas.

## Limitaciones y advertencias

- Todos los benchmarks del model-index están marcados como `verified: false`; no han sido validados de forma independiente y proceden de conjuntos propios del autor.
- La abliteración reduce el rechazo duro solo hasta el 48,44% (31/64 en la auditoría), por lo que el modelo sigue rechazando parte de las peticiones duras.
- Idiomas limitados a inglés y chino; no hay soporte declarado de castellano.
- El modelo está etiquetado como `not-for-all-audiences`; puede generar contenido para adultos o sensible, con los riesgos legales y de moderación asociados.
- Riesgo de alucinación no cuantificado; los benchmarks de razonamiento (ARC, GSM8K) son de tamaño reducido (100 muestras).
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo "uncensored" puede incumplir políticas de plataformas o legislación local sobre contenido.
- No se publican datos de contexto máximo, cuantizaciones ni integraciones con servidores de inferencia, lo que dificulta su despliegue en producción.
- El recuento real de parámetros (55,96B) difiere del nombre comercial (35B-A3B), lo que puede inducir a error al planificar hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de benchmarks declarado: https://huggingface.co/datasets/master-is-six/Qwen4-Showstopper-and-ComputerUse-Bench
- Resultados públicos citados en la model card: `benchmarks/public_benchmarks_260.scored.json` (ruta relativa dentro del repo)
