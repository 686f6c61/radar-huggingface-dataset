# cooler8/gpt-oss-120b-yejintuning5

## Resumen

`cooler8/gpt-oss-120b-yejintuning5` es un ajuste fino por destilación del modelo `openai/gpt-oss-120b` (licencia Apache-2.0), orientado al razonamiento en coreano y publicado para la pista K-AI Large Model (>30B). Lo desarrolla el usuario cooler8 y parte de la arquitectura original de OpenAI: un transformer de tipo mixture-of-experts (MoE) con aproximadamente 116.829 millones de parámetros totales y unos 5.100 millones activos por token, 36 capas y 128 expertos por capa, con pesos nativos en formato MXFP4.

El modelo aplica una receta de destilación multi-profesor (ActionPower-ELLI-v3, Qwen3.5-397B-A17B-FP8 y anclas nativas de gpt-oss-120b) seguida de una fase de RLVR con GSPO, Dr.GRPO y DAPO. Su innovación principal es la congelación total de los routers MoE (`lr_router = 0.0`) y el repacking L2-óptimo de los 4.608 expertos MXFP4 en una sola pasada sobre el checkpoint original, evitando la doble cuantización.

Es relevante para quienes trabajan en modelos coreanos de gran tamaño con licencia permisiva, ya que mantiene compatibilidad con vLLM y el formato Harmony nativo, y reporta mejoras medibles sobre el modelo base en su suite interna de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), 36 capas, 128 expertos por capa |
| Parametros totales | 116.829.156.672 (~116,8B) |
| Parametros activos | ~5,1B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo (expertos MoE); BF16 en proyecciones de atención y routers |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (15 shards, checkpoint nativo MXFP4 de ~60,77 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de `openai/gpt-oss-120b`: 36 capas con 128 expertos por capa, de los cuales se activa un subconjunto por token (~5,1B parámetros activos). Las proyecciones de atención (`q/k/v/o_proj`) y los routers MoE se mantienen en BF16, mientras que los 4.608 expertos MoE residentes se almacenan en MXFP4. El ajuste fino congela completamente los 36 routers (`lr_router = 0.0`) para preservar la distribución de enrutamiento nativa y evitar deriva en el seguimiento de instrucciones (`IFEval-Ko`) y el razonamiento narrativo (`Ko-MuSR`).

El entrenamiento se estructura en dos fases. La primera es un SFT de destilación pura con profesores permisivos (Apache-2.0/MIT): ActionPower-ELLI-v3 (11.777 filas verificadas), Qwen3.5-397B-A17B-FP8 (2.107 filas) y 7.095 anclas nativas de gpt-oss-120b en formato Harmony. La segunda es una fase RLVR on-policy con GSPO, Dr.GRPO y DAPO sobre 938 grupos mixtos filtrados dinámicamente, con anclas de referencia KL estratificadas (1.300 filas) y verificación programática. Ambas fases se fusionan en FP32 y se reempaquetan en una única pasada L2-óptima MXFP4 sobre el checkpoint original, sin doble cuantización. El esfuerzo de razonamiento por defecto queda fijado en `reasoning_effort = "medium"`. La auditoría de contaminación reporta 0/1.170.030 coincidencias de 13-gramas en 14 benchmarks y 0 fugas de caracteres chinos en las trazas de razonamiento destiladas.

## Capacidades

- Generación de texto y razonamiento multi-paso en coreano e inglés.
- Razonamiento con modo thinking (etiquetas think) y esfuerzo de razonamiento configurable (`reasoning_effort`, fijado por defecto en medium).
- Cumplimiento del formato Harmony nativo de gpt-oss (canales `analysis` y `final`).
- Conocimiento lingüístico y cultural coreano (KoBALT, CLIcK, cultura coreana).
- Razonamiento STEM y resolución de problemas de varios pasos.
- Seguimiento de instrucciones en coreano (`IFEval-Ko`).
- Respuestas a preguntas de opción múltiple y tareas de licenciatura/examen (KMMLU, KMMLU-Pro, licenciaturas).
- Generación conversacional multi-turno.
- No se documenta soporte explícito de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso

- Evaluación académica en coreano: el modelo está ajustado sobre KMMLU, KMMLU-Pro y tareas de licenciatura, por lo que sirve para generar y validar respuestas de examen con trazas de razonamiento auditables.
- Asistente conversacional en coreano: su ajuste con anclas nativas de `IFEval-Ko` y formato Harmony lo hace adecuado para diálogos multi-turno donde se requiere seguir instrucciones complejas en coreano.
- Razonamiento STEM documentado: la destilación desde Qwen3.5-397B cubre problemas de varios pasos, útil para generar explicaciones paso a paso en entornos educativos.
- Investigación en destilación MoE: la receta de routers congelados y repacking MXFP4 L2-óptimo sirve como referencia reproducible para experimentos de ajuste fino sobre modelos MoE cuantizados.
- Generación de contenido cultural coreano: el entrenamiento con CLIcK y datos culturales permite tareas de redacción y contextualización cultural en coreano.
- Despliegue en infraestructura compatible con vLLM: al preservar el formato MXFP4 nativo de 15 shards, puede servirse con las mismas herramientas que el modelo base sin reconversión.
- Benchmarking interno de modelos coreanos: la suite `eval8` (8.209 ítems) y las métricas `kai7_strict` permiten comparar variantes de ajuste sobre una base común.

## Benchmarks y rendimiento

Resultados de la evaluación interna `eval8` (8.209 ítems, canal final Harmony, `reasoning_effort="medium"`, `temperature=0.0`):

| Metrica | base0 (gpt-oss-120b) | yejintuning2 | yejintuning3 | yejintuning5 | Delta vs v3 | Delta vs base0 |
|---|---:|---:|---:|---:|---:|---:|
| K-AI 7-Axis Strict (`kai7_strict`) | 0.5857 | 0.5895 | 0.5946 | 0.6019 | +0.0073 | +0.0162 |
| K-AI 7-Axis Mean4 (`kai7_mean4`) | 0.5899 | 0.5936 | 0.5985 | 0.6047 | +0.0062 | +0.0148 |
| K-AI 5-Axis (`kai5`) | 0.5605 | 0.5607 | 0.5682 | 0.5749 | +0.0067 | +0.0144 |
| Mean4 (KP/CL/MU/CO) | 0.6856 | 0.6858 | 0.6953 | 0.7036 | +0.0083 | +0.0180 |
| KMMLU-Pro (2.822 ítems) | 0.6042 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la información disponible resultados de benchmarks estándar externos (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- El checkpoint nativo MXFP4 ocupa ~60,77 GiB en 15 shards; el repositorio completo pesa 65,3 GB.
- Para inferencia en MXFP4 se necesita al menos una GPU con ~64 GB de VRAM (A100 80GB, H100 80GB) o reparto multi-GPU.
- No cabe en GPUs de consumo individuales (RTX 4090 de 24 GB) sin cuantización adicional o descarga a CPU/RAM.
- Despliegue recomendado con vLLM, dado que el autor preserva explícitamente la compatibilidad con el formato MXFP4 nativo.
- No se documentan opciones para llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `cooler8/gpt-oss-120b-yejintuning5` | ~116,8B / ~5,1B | no disponible | Apache-2.0 | Ajuste coreano por destilación; `kai7_strict` 0.6019 |
| `openai/gpt-oss-120b` (base0) | ~116,8B / ~5,1B | no disponible | Apache-2.0 | Modelo base; `kai7_strict` 0.5857 |
| `Qwen/Qwen3.5-397B-A17B-FP8` | 397B / 17B | no disponible | Apache-2.0 | Profesor de destilación; mayor escala |
| `Anserwise/AWAXIS-KR-31B` | ~31B | no disponible | Apache-2.0 | Modelo coreano usado como fuente de trazas de referencia |
| `zai-org/GLM-4.5-Air-FP8` | no disponible | no disponible | MIT | Fuente de trazas de referencia en la destilación |

## Limitaciones y advertencias

- El modelo está especializado en coreano e inglés; el rendimiento en otros idiomas no está documentado y probablemente sea inferior.
- Puede heredar sesgos de los profesores de destilación (ActionPower-ELLI-v3, Qwen3.5-397B, GLM-4.5-Air) y del modelo base.
- Riesgo de alucinación inherente a modelos de lenguaje, no cuantificado en la model card.
- La longitud de contexto no se especifica; conviene verificar la del modelo base antes de desplegarlo en producción.
- Aunque la licencia es Apache-2.0, el uso comercial debe revisar las condiciones de los modelos profesores y de los datos de destilación.
- El esfuerzo de razonamiento está fijado por defecto en `medium`; cambiarlo puede alterar el comportamiento evaluado.
- Solo hay evaluación interna del autor (`eval8`); no hay validación independiente ni benchmarks externos publicados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cooler8/gpt-oss-120b-yejintuning5
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Profesor ActionPower-ELLI-v3: https://huggingface.co/ActionPower/ActionPower-ELLI-v3
- Profesor Qwen3.5-397B-A17B-FP8: https://huggingface.co/Qwen/Qwen3.5-397B-A17B-FP8
- Fuente de trazas AWAXIS-KR-31B: https://huggingface.co/Anserwise/AWAXIS-KR-31B
- Fuente de trazas GLM-4.5-Air-FP8: https://huggingface.co/zai-org/GLM-4.5-Air-FP8
