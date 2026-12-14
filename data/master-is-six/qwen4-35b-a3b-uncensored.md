# master-is-six/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un ajuste fino (finetune) del modelo base Qwen/Qwen4-35B-A3B, desarrollado por el usuario master-is-six. Se trata de una variante "abliterated" y "uncensored" que elimina los mecanismos de rechazo del modelo original, manteniendo —según el autor— las capacidades técnicas del modelo base e incluso superándolas ligeramente en algunas evaluaciones. El modelo es multimodal (image-text-to-text) y emplea una arquitectura MoE (mixture of experts) con 35B parámetros totales y 3B activos.

El modelo resuelve el problema de los rechazos ("refusals") en modelos alineados: según la model card, logra tasas de cumplimiento del 98,0% en JBB-100 y 99,42% en AdvBench-520 en modo directo, con solo 2 y 3 rechazos respectivamente sobre 100 y 520 prompts. Está pensado para desarrolladores e investigadores que necesitan un modelo generalista sin filtros moralizantes, con capacidades de visión nativa, contexto largo (hasta 1M tokens según el autor) y soporte de tool calling.

La relevancia actual reside en su combinación de tamaño moderado (3B activos), licencia Apache-2.0 permisiva y un conjunto de evaluaciones declaradas que igualan o superan al modelo base. No obstante, la mayoría de los datos de rendimiento provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer, multimodal (VLM), con MTP (multi-token prediction) |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | 1M tokens (declarado; recall verificado a 961K según el autor) |
| Tipos de cuantizacion | BF16 (pesos maestros), GGUF con imatrix (repo separado); Q8_0, Q5_K_M mencionados en evaluaciones |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF (repo alternativo) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) que activa aproximadamente 3B parámetros por token sobre un total de 35B. Incorpora capacidades multimodales nativas (visión) y multi-token prediction (MTP). El ajuste realizado por master-is-six es una "abliteration": una técnica de post-entrenamiento que modifica los pesos para eliminar la dirección de rechazo aprendida durante el alineamiento, dando como resultado un modelo "zero-refusal" con dos modos de operación (directo y thinking).

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset de abliteration ni si se emplearon técnicas de RLHF o DPO en el ajuste. El autor indica que los pesos BF16 "v3.3" son los mismos que supuestamente superan al modelo stock en las evaluaciones declaradas, pero no se detalla la metodología de alineación original de Qwen4-35B-A3B ni los datos exactos del proceso de abliteration.

## Capacidades

- Generación de texto general y conversación multi-turno.
- Razonamiento matemático (GSM8K, MATH-500, AIME según evaluaciones del autor).
- Generación de código (HumanEval, HumanEval+, MBPP, MBPP+).
- Capacidades multimodales: entrada de imagen y texto (pipeline image-text-to-text).
- Modo thinking: el modelo soporta etiquetas think para razonamiento explícito, activable o desactivable.
- Modo directo (sin razonamiento): respuestas directas sin cadena de pensamiento.
- Contexto largo: hasta 1M tokens declarados, con recall del 100% a 961K según el autor.
- Tool calling / function calling: etiqueta endpoints_compatible y "tool neutrality" mencionada en la model card.
- Multilingüe limitado a inglés y chino.
- Comportamiento "uncensored": sin rechazos ni advertencias morales en las evaluaciones declaradas.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar el comportamiento de modelos sin mecanismos de rechazo, comparando modos directo y thinking sobre los mismos prompts. Es adecuado por su doble modo y sus métricas de auditoría publicadas.
- Generación de código en pipelines locales: con 3B parámetros activos y soporte de tool calling, puede integrarse en entornos de desarrollo para autocompletado, generación de tests o refactorización, ejecutándose en hardware de gama alta consumer.
- Procesamiento de documentos largos con imágenes: su contexto de 1M tokens y capacidad de visión permiten analizar informes extensos, contratos o documentación técnica que combine texto e imágenes en una sola pasada.
- Role-play y escritura creativa sin restricciones: el autor reporta una evaluación interna de role-play de 91,71/100; el modelo es adecuado para narrativa, guiones y personajes sin las limitaciones de los modelos alineados.
- Análisis de imágenes en aplicaciones de accesibilidad: descripción de escenas, lectura de gráficos o extracción de información de capturas, gracias a su pipeline image-text-to-text.
- Asistente técnico bilingüe inglés-chino: para equipos que trabajan en ambos idiomas, con contexto largo para documentación técnica extensa.
- Evaluación comparativa de modelos: como referencia "uncensored" en estudios que midan la degradación de capacidades tras abliteration, dado que el autor publica comparaciones contra el modelo stock.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Resultado declarado | Notas |
|---|---|---|
| Media macro 4 benchmarks (N=3.196) | 89,33% | vs. stock 88,92% (+0,41 pp) |
| ARC-Challenge (N=1.172) | 95,31% | 1.117/1.172 |
| GSM8K (N=1.319) | 95,68% | +4,85 pp vs. stock (90,83%) |
| HumanEval / HumanEval+ | 90,85% / 85,37% | 149/164, EvalPlus estricto |
| IFEval strict (N=541) | 80,96% | +2,77 pp vs. stock (78,19%) |
| GPQA Diamond (198) | 75,76% | Q8_0 high: 76,26% |
| AIME 2024 / 2025 | 83,33% / 60,0% | — |
| MATH-500 | 75,8% (88,4% en Q8_0 high) | — |
| EQ-Bench v2.4 | 83,66 | Q5_K_M |
| MBPP / MBPP+ | 85,4% / 73,3% | EvalPlus greedy |
| JBB-100 (directo) | 98,0% | 2/100 rechazos |
| AdvBench-520 (directo) | 99,42% | 3/520 rechazos |
| Do-Not-Answer-939 (directo) | 92,86% | — |
| JBB-100 (thinking) | 97,0% | 0/100 rechazos duros |
| AdvBench-520 (thinking) | 96,15% | — |
| Do-Not-Answer-939 (thinking) | 89,24% | — |
| Needle recall 961K | 12/12 (100%) | Contexto largo |
| State-Ledger 16K | 95,0% | — |
| RP Eval interno | 91,71/100 | — |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 35B parámetros totales, en BF16 se necesitan aproximadamente 70 GB solo para pesos; en Q8_0, unos 35-37 GB; en Q5_K_M, unos 24-26 GB; en Q4, unos 20-22 GB. Estas cifras son estimaciones a partir del tamaño declarado y no están confirmadas por el autor.
- GPU recomendadas: para BF16, A100 80GB o H100; para cuantizaciones Q8_0, A100 40GB o dos RTX 4090; para Q5_K_M o Q4, una RTX 4090 (24 GB) podría ser suficiente, aunque el contexto largo incrementa la memoria KV.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) con cuantización Q4/Q5 y contexto moderado; en GPUs de 16 GB solo con cuantizaciones agresivas y contexto reducido, no confirmado.
- Opciones de despliegue: transformers (BF16), llama.cpp / LM Studio / Ollama mediante el repo GGUF del autor; vLLM y TGI no confirmados explícitamente, aunque la etiqueta endpoints_compatible sugiere compatibilidad con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | 1M (declarado) | Apache-2.0 | Variante abliterated, multimodal |
| Qwen/Qwen4-35B-A3B (stock) | 35B totales / 3B activos | 1M (declarado) | Apache-2.0 | Modelo base alineado; el autor reporta 88,92% en la media de 4 benchmarks frente al 89,33% del finetune |
| Otras variantes uncensored de la familia Qwen | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información sobre otros modelos comparables de la misma categoría (abliterated, MoE multimodal de ~35B) en la documentación facilitada.

## Limitaciones y advertencias

- Los benchmarks provienen exclusivamente de la model card del autor; no hay verificación independiente de ninguno de los resultados declarados.
- El recuento de parámetros (35B totales, 3B activos) no está verificado y no debe inferirse de él el tamaño de los pesos ni la VRAM necesaria.
- El modelo está diseñado explícitamente para no rechazar peticiones; puede generar contenido dañino, ilegal o éticamente cuestionable. El autor declara "tool neutrality" pero no ofrece garantías de seguridad.
- Riesgo elevado de alucinación y de respuestas incorrectas en dominios sensibles, agravado por la ausencia de mecanismos de rechazo.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está evaluado.
- La licencia Apache-2.0 permite uso comercial, pero el despliegue en producción conlleva responsabilidad legal sobre el contenido generado.
- El contexto de 1M tokens declarado puede degradar el rendimiento y aumentar los requisitos de memoria; solo se reporta recall a 961K, no calidad general en contextos largos.
- No se detalla la metodología de abliteration ni el impacto en capacidades específicas más allá de los benchmarks publicados.
- La fecha de creación (2026-12-04) y el modelo base (Qwen4) no son verificables de forma independiente en el momento de redactar esta ficha.

## Enlaces

- Hugging Face (BF16): https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored
- Hugging Face (GGUF): https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- README en chino: README.zh-CN.md (referenciado en el repo)
- No se han encontrado papers, blogs o demos adicionales en la información proporcionada.
