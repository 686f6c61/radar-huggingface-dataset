# maxhuangmax/Qwen4-35B-A3B-ApexRL-FP8

## Resumen

Qwen4-35B-A3B-ApexRL-FP8 es la variante cuantizada en FP8 por bloques de un modelo MoE multimodal de la familia Qwen4, afinado mediante un pipeline de reinforcement learning denominado ApexRL (release `1228`) por el usuario `maxhuangmax`. El modelo parte de la arquitectura Qwen4 MoE con 35B de parámetros nominales y 3B activos por token, y añade un posentrenamiento orientado a razonamiento matemático de competición, ciencia de nivel doctorado, programación backend y restricciones estrictas bilingües (en/zh). La cuantización es un FP8 por bloques `[128,128]` conforme a la especificación oficial, que según el autor no introduce pérdida medible en el benchmark propio ApexRL-Eval-Bench.

El interés inmediato para desarrolladores es doble: por un lado, el modelo se distribuye como pesos safetensors compatibles con vLLM 0.36.0 y con un tamaño de repositorio de 60,2 GB (frente a 69,1 GB del BF16), lo que permite despliegues en GPU de 80-96 GB; por otro, el ecosistema incluye GGUF dinámico en siete niveles (desde `Q8_0` hasta `UD-IQ2_XXS`) y un `mmproj` multitmodal en BF16, lo que facilita su ejecución en GPUs consumer de 24 GB mediante llama.cpp.

Los datos de rendimiento publicados por el autor son notables en matemáticas y ciencia (AIME 2025 con `cons@4` del 96,7 % en BF16, GPQA-Diamond del 84,3 %), pero el propio autor documenta una regresión en LiveCodeBench v6 respecto al modelo base, atribuida a un acortamiento agresivo de las cadenas de razonamiento durante la SFT. Esta es una ficha de un modelo recién publicado (27-28 de diciembre de 2026) con 354 descargas, por lo que la validación independiente es todavía escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE) con atención y capa recurrente Gated DeltaNet (`ssm`), segun los metadatos de cuantizacion del autor |
| Parametros totales | 56.823.261.843 en los pesos del repositorio segun metadatos del Hub; el modelo se denomina comercialmente "35B-A3B" |
| Parametros activos | 3B (sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 por bloques `[128,128]` (este repo); BF16 en el repo base; GGUF dinamico 2.0 con niveles `Q8_0` a `UD-IQ2_XXS` en el repo GGUF |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (60,2 GB de repositorio); GGUF en repositorio hermano |

## Arquitectura y entrenamiento

ApexRL-FP8 es una cuantización post-entrenamiento del modelo `Qwen4-35B-A3B-ApexRL`, un MoE de 35B nominales y 3B activos por token que, segun la model card, conserva el bloque Attention, la capa Gated DeltaNet (`ssm`), los expertos compartidos, los embeddings y la cabeza de salida en precisión Q8_0 en las builds GGUF. La cuantización FP8 se aplica por bloques `[128,128]` y el autor afirma que es "bit-exact" respecto a la especificación oficial, verificada en vLLM 0.36.0 con un 0 % de pérdida en ApexRL-Eval-Bench frente al modelo de referencia.

El posentrenamiento descrito consta de tres fases: Stage-1 SFT sobre el dataset propio ApexRL, un merge tipo Pareto y una fase de RLVR (reinforcement learning con recompensas verificables por ejecución) sobre un arnés de 42 tareas ejecutables. La model card indica que la SFT acortoí las cadenas de razonamiento entre un 17 % y un 43 %, un efecto que mejoró el código backend Python (90 % frente a 80 % del base) y las restricciones bilingües (50 % frente a 33,3 %) pero perjudicó LiveCodeBench v6. El autor declara que toda la pipeline (framework, arnés de evaluación y dataset de self-play) es Apache-2.0. No hay datos disponibles sobre el número de tokens de entrenamiento ni sobre la composición del dataset multimodal.

## Capacidades

- Generación de texto y razonamiento matemático de competición (el autor reporta resultados en AIME 2025 y GPQA-Diamond).
- Programación: generación de código Python y tareas de backend con tests unitarios ejecutables.
- Multimodal de imagen a texto: el `pipeline_tag` del Hub es `image-text-to-text` y el repo GGUF incluye un `mmproj` en BF16.
- Soporte bilingüe en/zh, con optimización explícita de restricciones estrictas en ambos idiomas (+16,7 % según la model card).
- Modo de razonamiento configurable: la evaluación se realizó con `reasoning_effort="xhigh"` y perfiles `none / low / high` en ApexRL-Eval-Bench. El modo de razonamiento usa etiquetas think, segun las referencias de la model card.
- Integración con servidores compatibles con jinja (`llama-server --jinja`) y despliegue en vLLM.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Resolución de problemas matemáticos avanzados en pipelines de investigación: el modelo puede usarse para generar soluciones paso a paso de problemas estilo olimpiada (AIME, GPQA), con modo de razonamiento de esfuerzo alto configurable.
- Evaluación y generación de código backend Python: su rendimiento en tareas con tests unitarios ejecutables lo hace adecuado para pipelines de síntesis y verificación de código en CI, con comprobación automática de los tests generados.
- Asistencia técnica bilingüe inglés-chino: la optimización de restricciones estrictas y la ventana de contexto amplia nominal del modelo permiten conversaciones multi-turno con requisitos de formato o idioma.
- Razonamiento sobre imágenes en entornos de escritorio: al ser un modelo multimodal image-text-to-text, puede alimentar aplicaciones locales de análisis de diagramas, capturas o gráficos en un único PC con GPU de 24 GB usando las cuantizaciones GGUF de 35-46 GB.
- Investigación en RL con recompensas verificables: el arnés ApexRL-Eval-Bench y el dataset ApexRL-Open-SelfPlay-1228 permiten reproducir y extender el pipeline de RLVR sobre 42 tareas ejecutables.
- Aprendizaje del flujo de cuantización FP8 por bloques: el repositorio de ApexRL-Eval-Bench publica scripts de FP8 y GGUF que sirven como referencia técnica para cuantizar MoE multimodales conservando capas críticas en Q8_0.
- Experimentos de retención de calidad en 2-4 bits: los niveles `UD-Q2_K_XL` y `UD-IQ2_XXS` permiten estudiar la degradación de precisiones extremas manteniendo atención y expertos compartidos a Q8_0.

## Benchmarks y rendimiento

Resultados **autodeclarados por el autor** en una NVIDIA RTX PRO 6000 Blackwell (96 GB), con `reasoning_effort="xhigh"` para AIME 2025, GPQA-Diamond y LiveCodeBench v6. No están validados de forma independiente.

| Build / Precision | Runtime | Tamano en disco | Velocidad | AIME 2025 | GPQA-Diamond | ApexRL-Eval-Bench (42Q) | LiveCodeBench v6 | Media 4 suites |
|---|---|---|---|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B Official Base (FP8) | vLLM 0.36.0 | 60,16 GB | 158,0 tok/s | 88,33 % (`avg@4`, `cons@4` 93,3 %) | 85,86 % (170/198) | 74,15 % | 62,50 % (50/80) | 77,71 % |
| ApexRL-1228 BF16 | vLLM 0.36.0 | 69,10 GB | 159,0 tok/s | 88,33 % (`avg@4`, `cons@4` 96,7 %) | 84,34 % (167/198) | 80,83 % | 48,75 % (39/80) | 75,56 % |
| **ApexRL-1228 Official FP8 (este modelo)** | vLLM 0.36.0 | 60,16 GB | 158,3 tok/s | 85,00 % (`avg@2`, `cons@2` 86,7 %) | 82,00 % (82/100) | 80,83 % | 48,33 % (29/60) | 74,04 % |
| ApexRL-1228 `UD-Q4_K_XL` | llama.cpp | 46,21 GB | 185,8 tok/s | 76,67 % (`avg@2`, `cons@2` 86,7 %) | 81,67 % (49/60) | 74,15 % | 57,50 % (23/40) | 72,50 % |
| ApexRL-1228 `UD-Q3_K_XL` | llama.cpp | 41,80 GB | 184,2 tok/s | 85,00 % (`avg@2`, `cons@2` 83,3 %) | 86,67 % (52/60) | 74,15 % | 52,50 % (21/40) | 74,58 % |
| ApexRL-1228 `UD-Q2_K_XL` | llama.cpp | 38,17 GB | 183,8 tok/s | 83,33 % (`avg@2`, `cons@2` 86,7 %) | 83,33 % (50/60) | 78,75 % | 52,50 % (21/40) | 74,48 % |
| ApexRL-1228 `UD-IQ2_XXS` | llama.cpp | 35,42 GB | 181,6 tok/s | 83,33 % (`avg@2`, `cons@2` 86,7 %) | 81,67 % (49/60) | 78,33 % | 55,00 % (22/40) | 74,58 % |

Notas de transparencia publicadas por el autor: Base/BF16 evaluaron 80 problemas de LiveCodeBench v6, FP8 evaluó 60 y las builds GGUF evaluaron los 40 problemas más recientes de `test6.jsonl` con `llama-server --jinja`, por lo que esas filas no son directamente comparables entre sí. El autor reconoce que la curva de LiveCodeBench v6 entre builds está distorsionada por el número distinto de problemas evaluados y por disparidades de `avg`/`cons` en los distintos números de muestras.

## Requisitos de hardware

- VRAM para la versión FP8: el repositorio ocupa 60,16 GB, por lo que se necesita una GPU de 80 GB (A100 80GB, H100 80GB, H200) o superior (RTX PRO 6000 Blackwell de 96 GB) con overhead de KV cache añadido.
- VRAM para BF16: 69,10 GB, lo que exige GPU de 80 GB o múltiples GPUs más pequeñas con tensor parallelism.
- GPU consumer: el repositorio FP8 no cabe en GPUs de 24 GB. El autor indica que las builds GGUF de 35,42-38,17 GB (`UD-IQ2_XXS`, `UD-Q2_K_XL`) "caben cómodamente en GPUs de 24 GB" según su model card, aunque el tamaño en disco supera la VRAM nominal y dependerá del offload y de la longitud de contexto.
- Opciones de despliegue: vLLM 0.36.0 (verificado por el autor), llama.cpp / `llama-server --jinja` para GGUF y el `mmproj` BF16 para la parte multimodal. No se menciona soporte de TGI ni Ollama.
- Velocidad declarada: 158,3 tok/s en vLLM sobre RTX PRO 6000 Blackwell para FP8; 159,0 tok/s para BF16; 181,6-185,8 tok/s para builds GGUF en la misma GPU. No hay datos de latencia ni throughput de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ApexRL-FP8 (este) | 56,8B en pesos / 3B activos | no disponible | AIME 2025 85,00 % (`avg@2`); GPQA-D 82,00 %; Eval-Bench 80,83 % | Apache-2.0 | HF, vLLM |
| Qwen4-35B-A3B Official Base (FP8) | 35B nom. / 3B activos | no disponible | AIME 2025 88,33 %; GPQA-D 85,86 %; LiveCodeBench 62,50 % | Apache-2.0 (familia Qwen4) | HF, vLLM |
| ApexRL-1228 BF16 | 56,8B / 3B activos | no disponible | AIME 2025 88,33 %; GPQA-D 84,34 %; LiveCodeBench 48,75 % | Apache-2.0 | HF, vLLM |
| DeepSeek-V4.1-Flash-1214 | 748B (citado por el autor) | no disponible | no disponible | no disponible | no disponible |
| MiniMax-M4 | 2,74T / 66B activos (citado por el autor) | no disponible | no disponible | no disponible | no disponible |

La comparación con los modelos frontera que menciona el autor (DeepSeek-V4.1-Flash-1214 y MiniMax-M4) es solo por tamaño y requisitos de hardware, no por benchmarks verificables. No hay datos públicos en la información disponible para comparar ApexRL con alternativas MoE de tamaño similar.

## Limitaciones y advertencias

- Regresión en programación de competición: el autor documenta que LiveCodeBench v6 cae de 62,50 % (base) a 48,75 % (BF16) y 48,33 % (FP8), atribuido al acortamiento de cadenas de razonamiento en la SFT. No es adecuado para tareas de ICPC o algoritmia compleja sin ajuste adicional.
- Benchmarks no independientes: todos los resultados provienen de la model card del autor, medidos en una sola GPU y, en LiveCodeBench, con subconjuntos de tamaño distinto (80, 60 y 40 problemas) y esquemas `avg`/`cons` diferentes. No son directamente comparables entre builds.
- Repositorio con muy baja tracción (354 descargas, 0 likes) y fecha de publicación reciente (27-28 de diciembre de 2026): no hay validación externa ni auditoría de seguridad.
- Idiomas acotados a en y zh según los metadatos; el castellano no está declarado como soportado.
- Contexto no documentado: no se indica la longitud máxima de contexto, lo que impide planificar aplicaciones de ventana larga sin probar directamente.
- Multimodalidad poco especificada: el `pipeline_tag` es image-text-to-text, pero la model card no detalla la arquitectura del proyector ni datos de entrenamiento visual; el único componente visual documentado es el `mmproj` BF16 del repo GGUF.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero al tratarse de un modelo derivado no deberían asumirse las garantías de la familia Qwen4 original.
- Riesgo de alucinación no evaluado: no se han publicado mediciones de factualidad ni de tasas de alucinación.
- Recomendación de despliegue: la versión FP8 exige hardware de 80 GB o superior; para GPUs de 24-48 GB las builds GGUF `UD-*` requieren el stack llama.cpp y una validación propia de calidad, ya que las diferencias entre niveles cuantizados no son monótonas en los datos publicados.

## Enlaces

- Modelo en Hugging Face (FP8): https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-FP8
- Repositorio base BF16: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL
- Repositorio GGUF (7 niveles): https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-GGUF
- Framework y arnés de evaluación ApexRL-Eval-Bench: https://huggingface.co/datasets/maxhuangmax/ApexRL-Eval-Bench
- Dataset de self-play ApexRL-Open-SelfPlay-1228: https://huggingface.co/datasets/maxhuangmax/ApexRL-Open-SelfPlay-1228
- Perfil del autor: https://huggingface.co/maxhuangmax
- No se proporcionan enlaces a papers, blogs, demos ni repositorios GitHub en la información disponible.
