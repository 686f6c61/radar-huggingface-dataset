# cooler8/gpt-oss-120b-yejintuning14

## Resumen

`cooler8/gpt-oss-120b-yejintuning14` es un fine-tune en coreano de `openai/gpt-oss-120b` (licencia Apache-2.0) desarrollado por el usuario `cooler8` para la categoría K-AI Large Model (>30B) del benchmark K-AI Leaderboard. El modelo base es un transformer MoE de aproximadamente 116,8B parámetros totales y 5,1B activos, con 36 capas y 128 expertos por capa, distribuido en un checkpoint nativo MXFP4 de unos 60,77 GiB en 15 shards.

El trabajo combina destilación multi-profesor con profesores permisivos (ActionPower-ELLI-v3 y Qwen3.5-397B-A17B-FP8, ambos Apache-2.0), curación de razonamiento conciso (COPD) y una adaptación completa de los 4.608 expertos MoE MXFP4 manteniendo congelados los routers (lr_router = 0.0). La etapa final añade supervisión privilegiada a nivel de logits Top-16 (TG-SDPO, IW-OPD y DASD) sobre rollouts no privilegiados del estudiante.

El modelo declara resultados en el benchmark coreano `eval8` (8.209 ítems) que superan al base: `kai7_strict = 0.6102` frente a `0.5857` del base0, con mejoras específicas en Ko-IFEval, KoBALT-700, Com2-Ko y Hard-STEM-500. Es relevante para desarrolladores que necesitan un modelo de razonamiento en coreano con licencia permisiva y despliegue sobre hardware con cuantización MXFP4/8-bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 36 capas, 128 expertos por capa |
| Parametros totales | ~116,829B |
| Parametros activos | ~5,1B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (checkpoint nativo), 8-bit; BF16 en proyecciones de atención durante el entrenamiento |
| Idiomas soportados | ko, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (15 shards, ~60,77 GiB) |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-120b`, un transformer MoE con 36 capas y 128 expertos por capa, del que hereda la arquitectura y los routers. El fine-tune congela todos los routers en la distribución de enrutamiento nativa de `openai/gpt-oss-120b` (`lr_router = 0.0`) y adapta las proyecciones de atención BF16, los sesgos de expertos MoE y los 4.608 expertos MXFP4 nativos en una única pasada de repacking MXFP4 L2-óptima desde el checkpoint original, evitando doble cuantización.

El entrenamiento se organiza en tres etapas. La etapa 1 (SFT puro de frontera, R3) destila desde `ActionPower/ActionPower-ELLI-v3` (11.777 filas verificadas, cubriendo KoBALT, licenciaturas, KMMLU, Com2-Ko y cultura coreana) y `Qwen/Qwen3.5-397B-A17B-FP8` (2.107 filas verificadas, para licenciaturas difíciles, KMMLU, Com2-Ko y razonamiento STEM multi-paso), complementados con 7.095 anclas nativas de `openai/gpt-oss-120b` en formato Harmony (`@medium`) para preservar el cumplimiento del formato Harmony y la instrucción en coreano. La etapa 2 aplica un transplante quirúrgico de sesgos de expertos MoE (72 tensores BF16) con routers congelados. La etapa 3 incorpora supervisión Top-16 a nivel de token (TG-SDPO, IW-OPD y DASD) sobre 2.600 rollouts no privilegiados (1.400 `opsd` ganadores y 1.200 `sdpo_fail` fallidos), con 880 trayectorias difíciles emparejadas y supervisión privilegiada de logits Top-16 desde el profesor ELLI-v3.

La curación incluye filtrado de fugas en chino/CJK y verificación de decontaminación (0 coincidencias de 13-gramas sobre 1.170.030 contra los 8 benchmarks de evaluación). Se mencionan las referencias arXiv:2605.13230 (TG-SDPO), arXiv:2601.20802 (SDPO) y arXiv:2606.22600 (IW-OPD).

## Capacidades

- Generación de texto y razonamiento en coreano e inglés, con etiquetas think para modo de razonamiento.
- Cumplimiento del formato Harmony nativo de `gpt-oss-120b`, preservado mediante anclas de entrenamiento.
- Razonamiento matemático y STEM multi-paso (evaluado en Hard-STEM-500 y HLE-Ko Proxy).
- Comprensión lingüística y cultural coreana (KoBALT-700, KMMLU-Pro, CLIcK).
- Instrucción en coreano (Ko-IFEval, con resultado declarado de 0,9269 en prompt_strict).
- Razonamiento multi-paso (Ko-MuSR, resultado declarado de 0,7333).
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada (heredado del formato Harmony del modelo base, pero no confirmado en la model card).
- Capacidades de agente: no disponibles de forma explícita en la información proporcionada.
- Capacidades de visión o audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Atención al cliente en coreano: el modelo puede gestionar conversaciones multi-turno en coreano con instrucciones complejas gracias a su cumplimiento del formato Harmony y su buen rendimiento en Ko-IFEval (0,9269 en prompt_strict), lo que reduce la tasa de instrucciones mal seguidas en producción.
- Razonamiento STEM y resolución de problemas matemáticos en coreano: adecuado para asistentes educativos o herramientas de resolución de problemas por su rendimiento en Hard-STEM-500 (0,7880) y HLE-Ko Proxy (0,0585), con etiquetas think para exponer el razonamiento.
- Evaluación y benchmarking de modelos coreanos: útil como referencia en pipelines de evaluación del K-AI Leaderboard o para comparar técnicas de destilación sobre `gpt-oss-120b`.
- Generación de contenido cultural y lingüístico coreano: su entrenamiento específico en KoBALT-700 (0,4786) y CLIcK (0,7429) lo hace apto para tareas de redacción y comprensión de matices culturales coreanos.
- Sistemas de razonamiento multi-paso en coreano: para pipelines que requieren cadenas de razonamiento verificables (Ko-MuSR 0,7333) en tareas de análisis o clasificación compleja.
- Despliegue en infraestructura con GPUs de memoria limitada: el checkpoint MXFP4 (~60,77 GiB) permite servir el modelo con cuantización de 4 bits nativa, reduciendo los requisitos de VRAM frente a una versión BF16 del mismo tamaño.
- Investigación en destilación y adaptación de MoE: el modelo documenta una receta reproducible (routers congelados, transplante de sesgos de expertos, supervisión Top-16) que sirve de base para experimentos de fine-tune sobre modelos MoE grandes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el benchmark `eval8` (8.209 ítems) frente al modelo base:

| Benchmark | yejintuning14 | yejintuning13 | base0 |
|---|---|---|---|
| kai7_strict | 0,6102 | 0,6099 | 0,5857 |
| kai7_mean4 | 0,6128 | no disponible | no disponible |
| SNU Ko-IFEval prompt_strict | 0,9269 | 0,9035 (aprox., +2,34%p) | no disponible |
| ifeval_mean4 | 0,9450 | no disponible | no disponible |
| KoBALT-700 strict | 0,4786 | 0,4686 (aprox., +1,00%p) | no disponible |
| Com2-Ko | 0,7220 | 0,7200 (aprox., +0,20%p) | no disponible |
| Hard-STEM-500 | 0,7880 | 0,7820 (aprox., +0,60%p) | no disponible |
| HLE-Ko Proxy | 0,0585 | 0,0570 (aprox., +0,15%p) | no disponible |
| Ko-MuSR | 0,7333 | no disponible | no disponible |
| CLIcK | 0,7429 | no disponible | no disponible |
| KMMLU-Pro | 0,6095 | no disponible | no disponible |
| target4_mean | 0,7362 | no disponible | no disponible |

Los valores de yejintuning13 marcados como "aprox." se derivan de las diferencias en puntos porcentuales indicadas en la model card. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint nativo MXFP4 ocupa ~60,77 GiB en 15 shards, por lo que se necesita al menos ~61-65 GiB de VRAM para cargarlo completo en memoria (sin contar overhead de activaciones y KV cache). Con cuantización adicional a 8-bit o menor, el requisito podría reducirse, pero no se proporcionan cifras concretas.
- GPU recomendadas: no disponible de forma explícita; por tamaño, GPUs con 80 GiB o más (A100 80GB, H100 80GB) serían las candidatas naturales para el checkpoint MXFP4 completo, aunque la model card no lo confirma.
- Cabe en consumer GPU: no disponible; el tamaño del checkpoint (~60,77 GiB) excede la VRAM de GPUs de consumo actuales (RTX 4090 con 24 GiB) sin cuantización adicional o descarga de capas a CPU/RAM.
- Opciones de despliegue: no disponible de forma explícita en la model card; el formato safetensors es compatible con frameworks estándar, pero no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cooler8/gpt-oss-120b-yejintuning14 | ~116,8B totales / ~5,1B activos | no disponible | Apache-2.0 | Hugging Face |
| openai/gpt-oss-120b (base) | ~116,8B totales / ~5,1B activos | no disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-397B-A17B-FP8 | 397B totales / 17B activos | no disponible | Apache-2.0 | Hugging Face |
| ActionPower/ActionPower-ELLI-v3 | no disponible | no disponible | Apache-2.0 | Hugging Face |

El modelo se compara principalmente con su base `openai/gpt-oss-120b`: comparte arquitectura y licencia, pero añade entrenamiento específico en coreano con mejoras declaradas de +2,45 puntos porcentuales en `kai7_strict` (0,6102 frente a 0,5857). Frente a Qwen3.5-397B-A17B-FP8, el modelo de cooler8 es sustancialmente más pequeño (116,8B frente a 397B totales) y está especializado en coreano, mientras que Qwen3.5 es un modelo generalista de mayor escala usado como profesor en la destilación.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un fine-tune especializado en coreano, el rendimiento en otros idiomas distintos de ko y en puede degradarse respecto al base.
- Riesgo de alucinación: no se proporcionan evaluaciones específicas de alucinación; el resultado en HLE-Ko Proxy (0,0585) indica margen de mejora en razonamiento de alta dificultad.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; los idiomas soportados son únicamente coreano e inglés.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo deriva de `openai/gpt-oss-120b`, por lo que conviene verificar las condiciones de la licencia del base y de los profesores (todos Apache-2.0/MIT según la model card).
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica que no ha sido validado por la comunidad; los benchmarks declarados son internos del autor (eval8, kai7_strict) y no estándar, por lo que no son directamente comparables con MMLU, HumanEval o GSM8K. El tamaño del checkpoint (~60,77 GiB) limita el despliegue a infraestructura de alta memoria.
- La model card incluye referencias a técnicas y benchmarks propietarios del autor (OrthGS, G20AS2, G30A3, COPD, R3, RECAP) cuya reproducibilidad externa no está verificada.

## Enlaces

- Hugging Face: https://huggingface.co/cooler8/gpt-oss-120b-yejintuning14
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Profesor ActionPower-ELLI-v3: https://huggingface.co/ActionPower/ActionPower-ELLI-v3
- Profesor Qwen3.5-397B-A17B-FP8: https://huggingface.co/Qwen/Qwen3.5-397B-A17B-FP8
- Paper TG-SDPO: arXiv:2605.13230
- Paper SDPO: arXiv:2601.20802
- Paper IW-OPD: arXiv:2606.22600
