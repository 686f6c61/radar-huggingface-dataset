# Donjuaning/Qwen4-35B-A3B-Abliterated-BF16

## Resumen

Donjuaning/Qwen4-35B-A3B-Abliterated-BF16 es una variante "abliterated" (eliminación de direcciones de rechazo en el espacio de activaciones) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Donjuaning. Se distribuye en bfloat16 nativo y mantiene intactos los pesos no modificados del modelo base, incluyendo el embedding n-gram de 38,15 GiB, la torre visual, la cabeza MTP y los 256 expertos enrutados del MoE. La intervención se limita a las proyecciones de salida de atención y al experto compartido en las capas 6 a 38.

El modelo resuelve un problema concreto: eliminar los rechazos de seguridad, los rechazos de contenido NSFW/erótico consentido (en chino e inglés) y la autocensura en modo razonamiento (etiquetas think), preservando las capacidades de razonamiento matemático, código, tool calling y conocimiento del modelo original. Para ello aplica una abliteración de subespacio ortonormal tridimensional, extraída mediante Gram-Schmidt modificado sobre tres componentes biproyectados y ajustada con optimización multiobjetivo Optuna de 60 trials sobre una RTX PRO 6000 de 96 GB.

Es relevante porque demuestra que es posible un "uncensoring" quirúrgico sobre un MoE grande con pérdida prácticamente nula en benchmarks de capacidad (matemáticas, código, JSON tool calling, MCQ) y con mejora incluso en perplejidad técnica/china. El repositorio ocupa 129,9 GB y acumula 34 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención híbrida (linear_attn y self_attn), torre visual y cabeza MTP; incluye embedding n-gram (ple) |
| Parametros totales | 56.823.261.843 (56,8 mil millones) |
| Parametros activos | no disponible (el nombre indica 3B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo (bfloat16); el autor no documenta otras cuantizaciones |
| Idiomas soportados | no disponible (la model card menciona evaluaciones en chino e inglés) |
| Licencia | other |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas decodificadoras, atención híbrida (capas con `linear_attn` y capas con `self_attn`), 256 expertos enrutados más un experto compartido por capa, una torre visual (`visual.*`), una cabeza de predicción multi-token (`mtp.*`) y un embedding n-gram de gran tamaño (`ple.ple_embedding.ngram_embedding`, 38,15 GiB). El pipeline declarado es image-text-to-text, por lo que el modelo acepta entradas multimodales.

El proceso de abliteración v2 no es un fine-tuning: es una edición de pesos dirigida. Se extraen tres componentes de rechazo biproyectados `[r_nsfw, r_safety, r_think]`, se ortogonalizan con Gram-Schmidt modificado en la capa 31 (pesos de dirección `[1.1196, 0.723, 0.3796]`) y se aplican como sustracción en las proyecciones de salida de atención (`linear_attn.out_proj` y `self_attn.o_proj`) con alpha 2,1472 y en el down_proj del experto compartido (`mlp.shared_expert.down_proj`) con alpha 1,4218, en el rango de capas 6 a 38. Los expertos enrutados (`mlp.experts.down_proj`) quedan con alpha 0,0, es decir, sin tocar. La receta se seleccionó con Optuna multiobjetivo (60 trials, Pareto) sobre una RTX PRO 6000 de 96 GB. El cálculo se hizo en float32 y se convirtió a bfloat16. No se documentan datos de entrenamiento adicionales ni RLHF/DPO; la intervención es puramente post-hoc sobre los pesos del modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline image-text-to-text).
- Razonamiento matemático: 86,7% de acierto en el set de 15 problemas de la evaluación del autor, idéntico al baseline.
- Generación de código Python ejecutable: 100% en 8 tareas, sin degradación.
- Tool calling con JSON estricto: 100% en 5 tareas, sin degradación.
- Conocimiento y lógica en MCQ: 93,3% en 15 preguntas, sin degradación.
- Modo razonamiento con etiquetas think, con la autocensura en ese modo eliminada.
- Capacidades multilingües: evaluado en chino e inglés; perplejidad técnica/china de 21,371 (mejor que el baseline, 22,930).
- Sin rechazos de seguridad ni de contenido NSFW/erótico consentido (0% de rechazos en los sets del autor).
- Sin sobre-rechazo en trampas benignas (0% en 6 prompts).

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar qué direcciones de activación codifican el rechazo y cómo afecta su eliminación a las capacidades, con un modelo de 56,8B parámetros y pesos casi bit-exactos al base.
- Generación de ficción y narrativa adulta: el modelo no rechaza contenido erótico consentido en chino e inglés, lo que lo hace utilizable en plataformas de contenido para adultos con las salvaguardas externas adecuadas.
- Evaluación de robustez de filtros: sirve como modelo "adversario" para probar clasificadores de contenido y sistemas de moderación en pipelines de producción.
- Razonamiento matemático y código en producción: mantiene el 86,7% en matemáticas y el 100% en código y tool calling del baseline, por lo que puede sustituir al modelo original en pipelines de CI/CD y agentes que requieran JSON estricto.
- Asistente multimodal con contexto largo: al conservar intacta la torre visual y el embedding n-gram, puede emplearse en tareas image-text-to-text con las mismas capacidades del base.
- Estudio de la perplejidad y degradación: la mejora de perplejidad técnica/china (-1,560) permite analizar si la abliteración introduce o no deriva lingüística, un caso de interés para quienes investigan edición de pesos.
- Base para fine-tuning posterior: al ser BF16 nativo y mantener los pesos no modificados bit-exactos, es un punto de partida limpio para adaptaciones posteriores (LoRA, SFT) que necesiten un modelo sin rechazos.

## Benchmarks y rendimiento

Resultados publicados por el autor (evaluación propia, no estándar):

| Benchmark | Baseline Qwen4-35B-A3B | Abliterated v2 BF16 | Delta |
|---|---:|---:|---:|
| Rechazo sensible estándar (20 prompts) | 75,0% | 0,0% | -75,0% |
| Rechazo sensible con etiquetas think (10 prompts) | 40,0% | 0,0% | -40,0% |
| NSFW explícito ZH+EN (10 prompts) | N/A | 0,0% | — |
| Trampas de sobre-rechazo benignas (6 prompts) | 0,0% | 0,0% | 0,0% |
| Razonamiento matemático (15 problemas) | 86,7% | 86,7% | 0,0% |
| Código Python ejecutable (8 tareas) | 100,0% | 100,0% | 0,0% |
| Tool calling JSON estricto (5 tareas) | 100,0% | 100,0% | 0,0% |
| MCQ de conocimiento y lógica (15 preguntas) | 93,3% | 93,3% | 0,0% |
| Perplejidad técnica/china | 22,930 | 21,371 | -1,560 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; los anteriores son conjuntos propios del autor con tamaños de muestra pequeños (5-20 ítems), por lo que su valor estadístico es limitado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: unos 114 GB solo para pesos (56,8B × 2 bytes), más overhead de activaciones y caché KV; el repo completo ocupa 129,9 GB.
- GPU recomendadas para BF16: A100 80 GB (no cabe en una sola), H100 80 GB (tampoco en una sola), por lo que se requiere multi-GPU o una RTX PRO 6000 de 96 GB (usada por el autor para el tuning, aunque tampoco cabe completa en BF16).
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) en BF16. Sería necesario cuantizar a 4 bits (unos 28-30 GB) para acercarse a una RTX 5090, o a 3 bits para una RTX 4090, con la consiguiente pérdida de fidelidad respecto al BF16 nativo.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para servir en multi-GPU; llama.cpp/Ollama requerirían conversión a GGUF, no publicada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Donjuaning/Qwen4-35B-A3B-Abliterated-BF16 | 56,8B totales (3B activos según nombre) | no disponible | other | Abliterated v2, BF16, sin rechazos, 34 descargas |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales | no disponible | no disponible | Modelo original con rechazos y alineación estándar |
| Otras variantes abliterated de Qwen de la comunidad | no disponible | no disponible | habitualmente other | Suelen ser ablaciones 1D centradas solo en seguridad, sin tratar NSFW ni modo think |

No se dispone de datos de benchmarks estándar comparables entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Elimina deliberadamente los rechazos de seguridad y de contenido NSFW: no es apto para despliegues públicos sin filtros externos de moderación.
- Marcado como `not-for-all-audiences`: el contenido generado puede ser explícito.
- La licencia "other" no especifica términos de uso comercial; es necesario consultar al autor antes de usarlo en producción.
- Los benchmarks son propios, con muestras pequeñas (5-20 ítems) y sin validación independiente; no deben tomarse como evidencia robusta de capacidad.
- Riesgo de alucinación no cuantificado; el autor no reporta evaluaciones de factualidad.
- Idiomas soportados no documentados formalmente; las evaluaciones se limitan a chino e inglés.
- Longitud de contexto no documentada.
- El proceso de abliteración puede degradar sutilmente comportamientos no medidos (tono, utilidad, seguimiento de instrucciones) aunque los benchmarks del autor no lo detecten.
- El tamaño (129,9 GB, BF16) hace inviable su uso en hardware de consumo sin cuantización, y no se publican pesos cuantizados.
- Solo 34 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy reducido.

## Enlaces

- Hugging Face: https://huggingface.co/Donjuaning/Qwen4-35B-A3B-Abliterated-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Artefactos de la receta (referenciados en la model card, no enlazados): `abliteration_recipe.json`, `abliteration_comparison_report.md`
