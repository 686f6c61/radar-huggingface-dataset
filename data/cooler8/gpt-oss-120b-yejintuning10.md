# cooler8/gpt-oss-120b-yejintuning10

## Resumen

`cooler8/gpt-oss-120b-yejintuning10` es un ajuste fino por destilación del modelo `openai/gpt-oss-120b` de OpenAI, publicado por el usuario cooler8 en Hugging Face. El objetivo declarado es mejorar el razonamiento y el cumplimiento de instrucciones en coreano, manteniendo intacta la distribución de enrutamiento del modelo original: los 36 routers MoE se congelan durante el entrenamiento y solo se adaptan las proyecciones de atención y los sesgos de los expertos.

El modelo se presenta para la pista de modelos grandes (más de 30B parámetros) del K-AI Leaderboard, una iniciativa de evaluación de modelos en coreano. La receta combina destilación multimaestro desde modelos con licencia permisiva (ActionPower-ELLI-v3, Qwen3.5-397B-A17B-FP8 y el propio gpt-oss-120b), varias rondas de RLVR con algoritmos como CISPO, GSPO y GRPO, y una pasada final de consolidación de pesos en formato MXFP4.

La relevancia del modelo es doble: por un lado, demuestra una técnica de adaptación de MoE con routers congelados que evita el colapso del enrutamiento; por otro, documenta de forma muy detallada la receta de destilación y las métricas de evaluación sobre benchmarks coreanos como KoBALT, KMMLU-Pro, CLIcK o MuSR-Ko. La información disponible es mayoritariamente autodeclarada por el autor y no se ha verificado de forma independiente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con formato Harmony (gpt-oss) |
| Parametros totales | ~116,829 millones (según model card) |
| Parametros activos | ~5,1 mil millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo (checkpoint ~60,77 GiB en 15 shards); repo de 65,3 GB |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MXFP4) |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-120b`, un transformer de tipo mixture-of-experts con 36 capas y 128 expertos por capa, que activa aproximadamente 5,1B parámetros por token. El ajuste fino mantiene los 36 routers del MoE congelados (`lr_router = 0.0`) para preservar la distribución de enrutamiento original, y adapta únicamente las proyecciones de atención en BF16, los sesgos de los expertos y los 4.608 expertos MXFP4 nativos. La consolidación final se hace en una única pasada de repacking MXFP4 L2-óptima sobre el checkpoint original de OpenAI, lo que según el autor evita el error de doble cuantización.

El entrenamiento se estructura en dos etapas. La primera es un SFT de destilación multimaestro con tres fuentes: ActionPower-ELLI-v3 (11.777 filas verificadas), Qwen3.5-397B-A17B-FP8 (2.107 filas) y anclas Harmony del propio gpt-oss-120b en modo `@medium` (7.095 filas, 33,8% del total). La segunda etapa aplica RLVR con seis adaptadores de routers congelados, ortogonalizados por Gram-Schmidt y fusionados con pesos residuales distintos: CISPO, CISPO-4K, G6-ReMix-RLVR, G8A-RECAP+POPO-CISPO-4K, G12C-Fork8020-ZeroSum-2614Concise y G24A-Pure-OPSDC-1400Long-EOPD. Esta última incorpora destilación on-policy para comprimir la longitud del razonamiento (de 2.038 a 1.870 tokens en KoBALT-700). El autor declara filtrado de fugas en chino y verificación de contaminación de 13-gramas (0 de 1.170.030 coincidencias frente a los ocho benchmarks de evaluación).

## Capacidades

- Generación de texto y razonamiento multi-paso en coreano e inglés.
- Razonamiento matemático y STEM de nivel avanzado (según métricas de Hard-STEM-500 y KMMLU-Pro).
- Cumplimiento del formato Harmony nativo de gpt-oss, con etiquetas think para el modo de razonamiento.
- Modo de razonamiento con niveles ajustables (`Reasoning: low`, `medium`), con compresión de la longitud del razonamiento vía OPSDC.
- Destilación orientada a benchmarks coreanos de conocimiento lingüístico y cultural (KoBALT, KMMLU, CLIcK, Com2-Ko).
- Soporte de tool calling heredado de la arquitectura gpt-oss (no detallado en la model card).
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base (no verificadas de forma independiente).
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Atención al cliente en coreano: el modelo está ajustado específicamente sobre corpus coreanos verificados (KoBALT, KMMLU, Com2-Ko) y mantiene el formato Harmony, lo que facilita conversaciones multi-turno con instrucciones estructuradas.
- Generación de código y asistencia técnica bilingüe ko/en: hereda las capacidades de código de gpt-oss-120b y añade cumplimiento de instrucciones en coreano, útil para equipos de desarrollo con documentación en ambos idiomas.
- Evaluación y benchmarking de modelos coreanos: sirve como referencia para la pista de más de 30B del K-AI Leaderboard y para reproducir las métricas declaradas por el autor.
- Razonamiento STEM en contextos educativos coreanos: los datos de destilación incluyen problemas de licenciatura y STEM multi-paso, adecuado para tutores automatizados en materias científicas.
- Procesamiento de documentación técnica y legal en coreano: el ajuste cubre conocimiento de licenciatura y cultura coreana, útil para resumen y extracción de información en dominios regulados.
- Investigación en adaptación de MoE: la receta de routers congelados y repacking MXFP4 es reproducible y sirve como base para experimentos de ajuste fino eficiente en modelos grandes.
- Despliegue en pipelines de razonamiento con formato Harmony: integrable en sistemas que esperan las etiquetas think y los canales de mensaje de gpt-oss.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del autor y no se han verificado de forma independiente.

| Benchmark | Resultado declarado | Nota |
|---|---|---|
| kai7_strict (media) | 0,6065 | +0,20 pp vs yejintuning9 (0,6045) |
| kai7_mean4 | 0,6099 | no disponible detalle |
| KMMLU-Pro | 0,6099 | +0,71 pp vs versión anterior |
| CLIcK | 0,7383 | +0,45 pp |
| MuSR-Ko | 0,7440 | +0,67 pp |
| KoBALT-700 (final_rate) | 0,9857 (690/700) | tasa de finalización |
| KoBALT (score) | 0,4800 | +0,71 pp vs v9 |
| Hard-STEM-500 | 0,7960 | +2,40 pp |
| HLE-Ko (proxy) | 0,0605 | +0,60 pp |
| Cumplimiento Harmony | 99,69–100,0% | en suites no-KoBALT |

No se han publicado resultados de benchmarks estándar internacionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint MXFP4 ocupa unos 60,77 GiB, por lo que se necesita al menos una GPU de 80 GB (A100 80GB, H100 80GB) para cargarlo en memoria sin cuantización adicional.
- GPU recomendadas: A100 80GB, H100 80GB, H200; no cabe en GPUs de consumo (RTX 4090 de 24 GB) sin cuantización adicional a 4 bits o inferior.
- Opciones de despliegue: el formato MXFP4 es compatible con vLLM y con el ecosistema de gpt-oss; llama.cpp y Ollama requerirían conversión a GGUF, no documentada en la información disponible.
- Latencia y throughput: no disponibles. Al activar solo ~5,1B parámetros por token, el coste computacional por token es bajo en relación con el tamaño total, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| cooler8/gpt-oss-120b-yejintuning10 | ~116,8B totales / ~5,1B activos | no disponible | Apache-2.0 | Ajuste coreano por destilación |
| openai/gpt-oss-120b | ~116,8B totales / ~5,1B activos | no disponible | Apache-2.0 | Modelo base, sin ajuste coreano |
| Qwen3.5-397B-A17B-FP8 | ~397B totales / ~17B activos | no disponible | Apache-2.0 | Maestro de destilación, mayor tamaño |
| ActionPower-ELLI-v3 | no disponible | no disponible | Apache-2.0 | Maestro de destilación coreano |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Todos los resultados de benchmarks son autodeclarados por el autor y no han sido verificados de forma independiente.
- El ajuste está orientado a coreano e inglés; el rendimiento en otros idiomas no está documentado.
- La longitud de contexto no se especifica en la información disponible.
- El modelo puede heredar sesgos del modelo base y de los maestros de destilación, especialmente en dominios culturales y de conocimiento coreano.
- Riesgo de alucinación inherente a los modelos de razonamiento; las métricas de HLE-Ko proxy (0,0605) sugieren un rendimiento bajo en preguntas de alta dificultad.
- La licencia Apache-2.0 permite uso comercial, pero el autor no documenta garantías ni soporte.
- El despliegue requiere hardware de gama alta (80 GB de VRAM) por el tamaño del checkpoint MXFP4.
- La model card contiene afirmaciones técnicas muy específicas (repacking L2-óptimo, ortogonalización Gram-Schmidt, cero doble cuantización) que no se han podido contrastar con documentación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/cooler8/gpt-oss-120b-yejintuning10
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Maestro de destilación ActionPower-ELLI-v3: https://huggingface.co/ActionPower/ActionPower-ELLI-v3
- Maestro de destilación Qwen3.5-397B-A17B-FP8: https://huggingface.co/Qwen/Qwen3.5-397B-A17B-FP8
- Maestro de destilación AWAXIS-KR-31B: https://huggingface.co/Anserwise/AWAXIS-KR-31B
- Maestro de destilación GLM-4.5-Air-FP8: https://huggingface.co/zai-org/GLM-4.5-Air-FP8
- Paper CISPO (arXiv:2506.13585): https://arxiv.org/abs/2506.13585
- Paper GSPO (arXiv:2507.18071): https://arxiv.org/abs/2507.18071
- Paper Forking-Token RLVR (arXiv:2506.01939): https://arxiv.org/abs/2506.01939
