# cooler8/gpt-oss-120b-yejintuning3

## Resumen

`cooler8/gpt-oss-120b-yejintuning3` es un ajuste fino (fine-tune) del modelo `openai/gpt-oss-120b` de OpenAI, orientado a razonamiento en coreano. Lo desarrolla el usuario independiente cooler8 y se presenta como candidato para la categoría de modelos grandes (más de 30B parámetros) del leaderboard K-AI. El modelo base es un transformer con arquitectura Mixture-of-Experts (MoE) de aproximadamente 116.829 millones de parámetros totales y unos 5.100 millones activos por token, distribuidos en 36 capas y 128 expertos por capa (4.608 expertos en total). El checkpoint nativo emplea cuantización MXFP4 y ocupa unos 60,77 GiB en 15 shards.

La innovación del fine-tune es una destilación transparente de trazas de razonamiento en coreano generadas por modelos Qwen de frontera (Qwen3.5-397B-A17B, Qwen3.6-27B y Qwen3.8-27B, todos Apache-2.0), mezcladas con anclas nativas del propio gpt-oss-120b en formato Harmony. Frente a la versión anterior (`yejintuning2`), que congelaba los expertos MoE, esta versión actualiza todas las capas de atención, los routers y los 4.608 expertos MXFP4 mediante un repacking de escalas de bloque L2-óptimo que preserva el formato nativo y la compatibilidad con vLLM.

El modelo es relevante para quien necesite un LLM grande con razonamiento en coreano por encima del gpt-oss-120b original en varias pruebas (KMMLU-Pro, CLIcK, Ko-MuSR, IFEval-Ko), manteniendo licencia Apache-2.0 y el formato Harmony. No obstante, las mejoras son modestas en términos absolutos (del orden de +0,7 a +1,3 puntos en los agregados) y algunas pruebas empeoran respecto al base (Com2-Ko, KoBALT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), formato Harmony, 36 capas, 128 expertos por capa (4.608 expertos) |
| Parametros totales | 116.829.156.672 (~116,83B) |
| Parametros activos | ~5,1B por token |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso fija `max_model_len=16384`) |
| Tipos de cuantizacion | MXFP4 nativo (checkpoint de ~60,77 GiB en 15 shards); pesos de atencion y routers en BF16; soporte de 8-bit segun tags |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MXFP4 nativo + BF16 en atencion/routers) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `openai/gpt-oss-120b`, un transformer MoE con 36 capas, 128 expertos por capa y aproximadamente 5,1B parámetros activos sobre 116,83B totales. El fine-tune se realizó sobre el canal nativo Harmony (`analysis` hacia `final`) con 19.987 filas de entrenamiento: 5.444 de Qwen3.5-397B-A17B-FP8, 3.370 de Qwen3.6-27B-FP8, 3.787 de Qwen3.8-27B-FP8 y 7.386 anclas nativas de gpt-oss-120b en esfuerzo `medium` (aproximadamente el 37% del total). La configuración declara `max_seq=3072`, rango LoRA `r=24`, `alpha=64` y 1.664B parámetros entrenables, con selección del checkpoint en el paso 750 de 1.250 (0,60 épocas).

La receta de actualización toca todas las proyecciones de atención BF16 (`q/k/v/o_proj`, 144 en total), los 36 routers MoE (con tasa de aprendizaje 5 veces menor), las 4.608 biases de experto y los 4.608 expertos MXFP4. Para estos últimos se aplica un repacking de escalas de bloque L2-óptimo de una sola pasada, evaluando candidatos de exponente `s0 + {-1, 0, +1}` por bloque de 32 elementos sobre los pesos base, preservando el formato MXFP4 de 15 shards y la compatibilidad con vLLM. El esfuerzo de razonamiento por defecto queda fijado en `medium` en la plantilla de chat y en la configuración del tokenizer, con posibilidad de sobrescribir a `low` o `high`. El autor declara una auditoría de contaminación de 0/1.170.030 coincidencias de 13-gramas en 14 benchmarks coreanos e ingleses y 0 fugas de caracteres chinos en las trazas destiladas.

## Capacidades

- Generación de texto y razonamiento multi-paso en coreano e inglés, con canal de análisis separado del canal final (formato Harmony).
- Razonamiento matemático y STEM de dificultad alta (evaluado en Hard-STEM-500).
- Comprensión lingüística coreana: sintaxis, morfología, calibración lingüística (KoBALT) y conocimiento cultural.
- Conocimiento específico de Corea: licencias profesionales, KMMLU, sentido común (Com2-Ko).
- Seguimiento de instrucciones estrictas en coreano (IFEval-Ko).
- Control del esfuerzo de razonamiento mediante `reasoning_effort` con valores `low`, `medium` y `high`.
- Soporte del formato Harmony nativo, lo que permite integración con el ecosistema de gpt-oss (vLLM y plantillas de chat compatibles).
- No se documentan en la información disponible capacidades de visión, audio ni tool calling específicas más allá de las heredadas del modelo base.

## Casos de uso

- Asistencia técnica en coreano: el modelo puede gestionar conversaciones multi-turno con trazas de razonamiento explícitas y un canal final limpio, útil para soporte a desarrolladores coreanohablantes que necesitan explicaciones paso a paso.
- Preparación de exámenes profesionales coreanos: su mejora en KMMLU-Pro (0,6109 frente a 0,6042 del base) lo hace adecuado para generar preguntas y explicaciones de temario de licencias y certificaciones.
- Análisis lingüístico y corrección de estilo en coreano: con CLIcK en 0,7363, puede emplearse en herramientas de revisión gramatical, análisis sintáctico y calibración de registros.
- Razonamiento STEM en contextos educativos coreanos: Hard-STEM-500 en 0,7460 permite generar soluciones detalladas de problemas de matemáticas y ciencias para plataformas de tutoría.
- Evaluación de modelos y reproducción de benchmarks: al publicar la receta completa y las métricas por eje, sirve como referencia para investigadores que comparan destilación de Qwen a gpt-oss en dominio coreano.
- Generación de contenido cultural y divulgativo en coreano: el entrenamiento incluye trazas de conocimiento cultural, lo que facilita la redacción de material divulgativo con contexto local.
- Despliegue en infraestructura existente de gpt-oss: al conservar el formato MXFP4 y Harmony, puede sustituir al modelo base en pipelines vLLM sin cambios de integración, manteniendo el control de esfuerzo de razonamiento.

## Benchmarks y rendimiento

Evaluación interna `eval8` (8.209 ítems, canal final Harmony, `reasoning_effort="medium"`, `temperature=0.0`, `max_tokens=8192`):

| Benchmark | yejintuning3 | yejintuning2 | gpt-oss-120b base | Delta vs base | Delta vs v2 |
|---|---|---|---|---|---|
| KMMLU-Pro (2.822) | 0,6109 | 0,5982 | 0,6042 | +0,0067 | +0,0127 |
| CLIcK (1.995) | 0,7363 | 0,7238 | 0,7323 | +0,0040 | +0,0125 |
| Ko-MuSR (750) | 0,7320 | 0,7093 | 0,6920 | +0,0400 | +0,0227 |
| Com2-Ko (500) | 0,7020 | 0,7120 | 0,7140 | -0,0120 | -0,0100 |
| KoBALT-700 (strict) | 0,4443 | 0,4729 | 0,4557 | -0,0114 | -0,0286 |
| IFEval-Ko-342 (prompt-strict) | 0,8889 | 0,8626 | 0,8596 | +0,0293 | +0,0263 |
| IFEval-Ko-342 (mean4) | 0,9157 | 0,8909 | 0,8894 | +0,0263 | +0,0248 |
| Hard-STEM-500 | 0,7460 | 0,7460 | 0,7220 | +0,0240 | 0,0000 |
| Multi-Marker-600 | 0,6900 | 0,6917 | 0,6967 | -0,0067 | -0,0017 |
| Mean4 (KP/CL/CO/MU) | 0,6953 | 0,6858 | 0,6856 | +0,0097 | +0,0095 |
| kai5 (Common-5) | 0,5682 | 0,5607 | 0,5605 | +0,0077 | +0,0075 |
| kai7_strict (7 ejes strict) | 0,5946 | 0,5895 | 0,5857 | +0,0089 | +0,0051 |
| kai7_mean4 (7 ejes mean4) | 0,5985 | 0,5936 | 0,5899 | +0,0086 | +0,0049 |

Tasa de finalización del canal final: KoBALT 0,981; IFEval 1,000; 4-bench 0,998; Hard-STEM 1,000; Multi-Marker 0,998.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint nativo MXFP4 ocupa unos 60,77 GiB, por lo que se necesitan al menos 64 GB de VRAM para cargarlo completo; con margen para KV cache y activaciones conviene contar con 80 GB o más.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para despliegue en una sola GPU; configuraciones multi-GPU para mayor throughput.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) en su formato nativo; requeriría cuantizaciones adicionales no documentadas o descarga parcial de expertos, no soportada de forma estándar por el checkpoint.
- Opciones de despliegue: vLLM es la vía documentada por el autor (ejemplo con `max_model_len=16384`, `gpu_memory_utilization=0.90`). No se documentan en la información disponible soportes explícitos de llama.cpp, Ollama o TGI para este checkpoint MXFP4.
- Latencia y throughput: no disponibles en la información proporcionada. Al tener ~5,1B parámetros activos, el coste por token es menor que el de un modelo denso de 116B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento coreano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cooler8/gpt-oss-120b-yejintuning3 | 116,83B totales / ~5,1B activos | No disponible | kai7_mean4 0,5985; KMMLU-Pro 0,6109 | Apache-2.0 | Hugging Face |
| openai/gpt-oss-120b (base) | 116,83B totales / ~5,1B activos | No disponible | kai7_mean4 0,5899; KMMLU-Pro 0,6042 | Apache-2.0 | Hugging Face |
| cooler8/gpt-oss-120b-yejintuning2 (versión previa) | 116,83B totales / ~5,1B activos | No disponible | kai7_mean4 0,5936; KMMLU-Pro 0,5982 | Apache-2.0 | Hugging Face |
| Qwen3.5-397B-A17B-FP8 (profesor de destilación) | 397B totales / 17B activos | No disponible | No disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Las mejoras frente al modelo base son pequeñas en los agregados (entre +0,5 y +1,3 puntos en kai7 y Mean4) y algunas pruebas empeoran de forma clara: Com2-Ko baja 1,2 puntos y KoBALT-700 estricto baja 1,14 puntos respecto al base y 2,86 respecto a la versión anterior.
- El modelo está especializado en coreano e inglés; no se documenta soporte de otros idiomas y el entrenamiento se filtró explícitamente para evitar trazas en chino, lo que puede degradar el rendimiento en ese idioma.
- La destilación desde modelos Qwen puede introducir sesgos y estilos de razonamiento propios de los profesores; el autor declara filtros de pureza, pero no se aportan evaluaciones independientes.
- Riesgo de alucinación inherente a un modelo de 116B con razonamiento generado: las trazas del canal `analysis` no deben tratarse como evidencia verificada.
- El checkpoint es MXFP4 nativo de ~60,77 GiB, lo que limita el despliegue a GPUs de 80 GB o configuraciones multi-GPU; no hay soporte documentado para GPUs de consumo.
- El fine-tune se seleccionó a 0,60 épocas sobre 19.987 filas; el volumen de datos es reducido y puede provocar sobreajuste a los estilos de los benchmarks evaluados.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones de los modelos profesores (también Apache-2.0 según el autor) y del modelo base antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cooler8/gpt-oss-120b-yejintuning3
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Profesor principal: https://huggingface.co/Qwen/Qwen3.5-397B-A17B-FP8
- Profesor secundario: https://huggingface.co/Qwen/Qwen3.6-27B-FP8
- Profesor terciario: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Versión previa: https://huggingface.co/cooler8/gpt-oss-120b-yejintuning2
