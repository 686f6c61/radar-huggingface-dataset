# cooler8/gpt-oss-120b-yejintuning13

## Resumen
`cooler8/gpt-oss-120b-yejintuning13` es un fine-tune de destilación orientado a razonamiento en coreano sobre `openai/gpt-oss-120b`, un modelo de mezcla de expertos (MoE) de ~116,8B parámetros totales y ~5,1B activos, con 36 capas y 128 expertos MoE. Lo publica el usuario `cooler8` en Hugging Face bajo licencia Apache-2.0, con soporte declarado para coreano e inglés.

El modelo aplica una combinación de destilación multi-profesor (con profesores permisivos Apache-2.0/MIT), curación de trazas de razonamiento concisas y adaptación de los 4.608 expertos MoE nativos en formato MXFP4 manteniendo congelados los routers del modelo base. Está pensado para la pista K-AI Large Model (>30B) y se evalúa en benchmarks coreanos como KoBALT, KMMLU, Com2-Ko, Ko-MuSR e IFEval-Ko.

Su relevancia radica en que demuestra que es posible mejorar el rendimiento en coreano de un MoE grande sin reentrenar los routers, mediante ajustes quirúrgicos de sesgos de expertos y repackaging MXFP4 sin doble cuantización, lo que reduce el coste computacional de la adaptación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), 36 capas, 128 expertos MoE |
| Parametros totales | ~116,829B (según model card) |
| Parametros activos | ~5,1B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo (checkpoint ~60,77 GiB en 15 shards); pesos en 8-bit |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MXFP4) |

## Arquitectura y entrenamiento
El modelo parte de `openai/gpt-oss-120b`, un transformer MoE de 36 capas con 128 expertos por capa y checkpoint nativo en MXFP4 (~60,77 GiB distribuido en 15 shards). La adaptación mantiene congelados todos los routers MoE del modelo base (`lr_router = 0.0`), de modo que la distribución de enrutamiento original no se altera. Se adaptan las proyecciones de atención en BF16, los sesgos de expertos MoE y los 4.608 expertos MoE nativos mediante un único pase de repacking MXFP4 L2-óptimo directamente desde el checkpoint original, evitando error de doble cuantización.

El entrenamiento combina destilación multi-profesor con profesores permisivos (ActionPower-ELLI-v3, Qwen3.5-397B-A17B-FP8, GLM-4.5-Air-FP8 y anclas nativas de gpt-oss-120b en formato Harmony) y varias fases de RL con algoritmos como CISPO, GSPO, Dr.GRPO, RECAP, POPO, OPSD, OPSDC, EOPD, SDPO y DASD. Se aplica curación de longitud de pensamiento (COPD) y filtrado de fugas de chino en las respuestas verificadas. La fase final sustituye únicamente 72 vectores de sesgo BF16 de expertos MoE (<0,01% de los parámetros) manteniendo intactos atención y expertos, lo que según la model card eleva `KoBALT final_rate` de 0,9771 a 0,9843.

## Capacidades
- Generación de texto y razonamiento multi-paso en coreano e inglés.
- Razonamiento matemático y de dominio STEM (evaluado en KMMLU-Pro y Com2-Ko).
- Cumplimiento de instrucciones en coreano (IFEval-Ko) y razonamiento narrativo (Ko-MuSR).
- Conformidad con el formato Harmony nativo de gpt-oss.
- Modo de pensamiento conciso (COPD) para controlar la longitud de las trazas de razonamiento.
- Capacidad multilingüe limitada a coreano e inglés según la model card.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes: no disponible explícitamente en la información proporcionada.

## Casos de uso
- Atención al cliente en coreano: el modelo puede gestionar conversaciones multi-turno en coreano con cumplimiento de instrucciones (IFEval-Ko ~0,90), adecuado para asistentes de soporte en mercados coreanos.
- Evaluación y tutoría educativa en coreano: su rendimiento en KMMLU-Pro (0,6166) y Com2-Ko (0,7200) lo hace útil para responder preguntas de exámenes y explicar conceptos STEM.
- Generación de razonamiento conciso en producción: el modo COPD permite controlar la longitud de las trazas de pensamiento, reduciendo coste de tokens en pipelines de inferencia.
- Procesamiento de lenguaje administrativo y legal coreano: el profesor ActionPower-ELLI-v3 cubre lingüística KoBALT y licencias, lo que apoya tareas de redacción y análisis documental en coreano.
- Investigación en destilación y RL para MoE: el modelo documenta técnicas reproducibles (routers congelados, repacking MXFP4 sin doble cuantización) útiles como referencia para experimentos de adaptación eficiente.
- Clasificación y extracción de información bilingüe ko/en: su soporte declarado para ambos idiomas permite tareas de traducción asistida y resumen cruzado entre coreano e inglés.
- Benchmarking de modelos coreanos: sirve como referencia en la pista K-AI Large Model (>30B) para comparar técnicas de ajuste.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| kai7_strict | 0,6099 |
| kai7_mean4 | 0,6128 |
| Ko-MuSR | 0,7560 |
| KMMLU-Pro | 0,6166 |
| Com2-Ko | 0,7200 |
| IFEval-Ko | 0,9035 |
| KoBALT final_rate | 0,9843 (689/700) |

Según la model card, `kai7_strict = 0,6099` supone +0,14%p frente a `yejintuning12` (0,6085) y +2,42%p frente al modelo base (`base0 = 0,5857`). No se han publicado resultados comparativos con otros modelos externos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el checkpoint MXFP4 ocupa ~60,77 GiB en 15 shards; se requiere al menos ~61 GiB de VRAM para cargar los pesos completos en MXFP4, más overhead de activaciones y KV cache.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para carga completa en MXFP4; configuraciones multi-GPU para modelos de menor memoria.
- Cabe en GPU consumer: no en GPUs consumer de 24 GB (RTX 4090) sin cuantización adicional agresiva no documentada.
- Opciones de despliegue: no disponible explícitamente en la información proporcionada (el formato safetensors MXFP4 es compatible con stacks que soporten gpt-oss).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cooler8/gpt-oss-120b-yejintuning13 | ~116,8B totales / ~5,1B activos | no disponible | Apache-2.0 | Hugging Face |
| openai/gpt-oss-120b (base) | ~116,8B totales / ~5,1B activos | no disponible | Apache-2.0 | Hugging Face |
| Qwen3.5-397B-A17B-FP8 (profesor) | 397B totales / 17B activos | no disponible | Apache-2.0 | Hugging Face |
| GLM-4.5-Air-FP8 (profesor) | no disponible | no disponible | MIT | Hugging Face |

El modelo se compara principalmente con su base `openai/gpt-oss-120b`, sobre el que mejora en benchmarks coreanos (kai7_strict 0,6099 frente a 0,5857). Los profesores Qwen3.5-397B-A17B-FP8 y GLM-4.5-Air-FP8 son modelos de mayor o distinto tamaño usados para destilación, no alternativas directas de despliegue.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a modelos de lenguaje; no se documentan evaluaciones específicas de factualidad.
- Limitaciones de contexto: la longitud de contexto no está documentada en la información disponible.
- Limitaciones de idioma: solo coreano e inglés declarados; el rendimiento en otros idiomas no está evaluado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo deriva de `openai/gpt-oss-120b` y de profesores con licencias Apache-2.0/MIT; conviene verificar cumplimiento de todas las licencias upstream.
- Caveat para producción: el modelo tiene 0 descargas y 0 likes en Hugging Face, lo que indica ausencia de validación comunitaria; los benchmarks reportados son autoinformados por el autor.
- El alcance del recuento de parámetros no está verificado según la información de Hugging Face; los tamaños de pesos y VRAM no deben inferirse de él.
- El modelo está orientado a la pista K-AI Large Model y su evaluación se centra en benchmarks coreanos; su rendimiento general fuera de ese dominio no está documentado.

## Enlaces
- Hugging Face: https://huggingface.co/cooler8/gpt-oss-120b-yejintuning13
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Profesor ActionPower-ELLI-v3: https://huggingface.co/ActionPower/ActionPower-ELLI-v3
- Profesor Qwen3.5-397B-A17B-FP8: https://huggingface.co/Qwen/Qwen3.5-397B-A17B-FP8
- Profesor GLM-4.5-Air-FP8: https://huggingface.co/zai-org/GLM-4.5-Air-FP8
- Referencia AWAXIS-KR-31B: https://huggingface.co/Anserwise/AWAXIS-KR-31B
- Paper CISPO (arXiv:2506.13585): https://arxiv.org/abs/2506.13585
- Paper GSPO (arXiv:2507.18071): https://arxiv.org/abs/2507.18071
- Paper Beyond the 80/20 Rule (arXiv:2506.01939): https://arxiv.org/abs/2506.01939
