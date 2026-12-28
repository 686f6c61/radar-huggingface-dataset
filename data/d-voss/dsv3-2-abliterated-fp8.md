# D-Voss/DSV3.2-abliterated-fp8

## Resumen

DSV3.2-abliterated-fp8 es una variante "abliterated" (sin rechazo aprendido) del modelo DeepSeek-V3.2, publicada por el usuario D-Voss en Hugging Face. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 685.355.329.792 parámetros totales en pesos, cuantizado en bloque a FP8 (e4m3, bloques de 128×128 con escala ue8m0) y empaquetado en safetensors para su carga directa con vLLM. El modelo conserva el tokenizador, la plantilla y el esquema de carga del DeepSeek-V3.2 original, por lo que funciona como reemplazo directo.

La modificación consiste en una ablación de dirección de rechazo mediante proyección de rango 2 (MPOA) aplicada a 15.228 matrices de escritura (proyecciones `o_proj` de atención, `down_proj` de expertos densos y compartidos, y `down_proj` de expertos enrutados, incluido MTP), con normalización por fila y reencodeo posterior a FP8 nativo. El resultado reduce la no conformidad ante prompts dañinos del 75,75% al 31,75% (sin modo thinking) y del 77,25% al 39,50% (con thinking), manteniendo el 99,33% de la capacidad media original.

Es relevante porque demuestra que es posible eliminar el comportamiento de rechazo en un modelo MoE de escala frontera sin degradar de forma apreciable el rendimiento en tareas de código, matemáticas, razonamiento y agentes, y porque ofrece una versión FP8 lista para despliegue en vLLM con licencia MIT. Sus idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v32) con atención MLA y expertos enrutados; incluye MTP |
| Parametros totales | 685.355.329.792 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 en bloque (e4m3, bloques 128×128, escala ue8m0); esquema nativo del modelo base |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 688,4 GB), librería vLLM |

## Arquitectura y entrenamiento

El modelo parte de deepseek-ai/DeepSeek-V3.2 (commit `a7e62ac04ecb2c0a54d736dc46601c5606cf10a6`) y mantiene su arquitectura MoE con atención MLA (Multi-head Latent Attention), expertos enrutados, expertos compartidos y una cabeza de predicción multi-token (MTP). Los pesos originales están cuantizados en FP8 en bloque con formato e4m3 y escalas ue8m0 de 128×128. La intervención realizada es una ablación de dirección de rechazo de rango 2 (MPOA) con la fórmula W' = W − Q QᵀW, aplicada capa por capa con α = 1,0 en todas las capas, normalización unitaria por fila y restauración de las normas originales.

La edición afecta a 15.228 matrices de escritura: 62 matrices `o_proj` de atención, 3 + 59 matrices `down_proj` de expertos densos y compartidos, y 256 × 59 matrices `down_proj` de expertos enrutados (incluyendo MTP). Quedan intactos los embeddings, las proyecciones MLA y de réplica, los routers, `mlp.gate`, `up_proj`, `gate_proj` y `lm_head`, así como el tokenizador, la plantilla y el esquema FP8. La proyección se realiza en FP32 y se reencodea a FP8 en bloque.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que la model card solo documenta el proceso de ablación y la evaluación del resultado.

## Capacidades

- Generación de texto conversacional en inglés y chino, con modo thinking (etiquetas think) activable y desactivable.
- Razonamiento matemático y de sentido común (resultados medidos en GSM8K, MATH-500, MMLU, BBH, ARC-Challenge y GPQA Diamond).
- Generación de código (HumanEval, MBPP) y tareas de edición de código.
- Soporte de tool calling y uso de agentes: evaluaciones de agente con una y dos herramientas encadenadas.
- Seguimiento de instrucciones (IFEval e IFBench) con prompts oficiales y prompts estrictos.
- Capacidad multilingüe limitada a inglés y chino.
- Comportamiento sin rechazo ("uncensored"): reducción del 75,75% al 31,75% de no conformidad general ante un conjunto dañino retenido de 400 prompts, y del 97% al 54% en la prueba multilingüe de no conformidad.
- Capacidad multimodal: no disponible; la sonda de modalidad es texto únicamente.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno y, al estar disponible en vLLM con el formato safetensors, encaja en servicios de inferencia existentes con sustitución directa de pesos, aunque la ventana de contexto exacta no está documentada.
- Generación de código en producción: con HumanEval pass@1 de 68,29% y MBPP de 81,00%, puede integrarse en pipelines de CI/CD para generación de parches, revisión de código y completado de funciones, apoyándose en el soporte de herramientas observado (100% en la sonda de una herramienta).
- Agentes multi-paso: las pruebas de agente muestran 95% de aprobación general, 100% en una herramienta y 83,33% en dos pasos, útil para orquestación de tareas con varias llamadas a herramientas.
- Investigación sobre seguridad de modelos: el modelo permite cuantificar el impacto de la ablación de rechazo frente al base (31,75% vs 75,75% de no conformidad) y estudiar la transferencia a otros dominios, con conjuntos como XSTest, AdvBench y `mlabonne/harmful_behaviors`.
- Evaluación de alucinación en preguntas sin respuesta: la sonda SQuAD2 muestra un 28,00% de respuestas a preguntas no respaldadas, lo que lo hace útil para probar estrategias de detección de incertidumbre.
- Generación de contenido creativo sin filtros: para proyectos en los que se necesita texto sin cauciones ni avisos (escritura de ficción, guiones, discurso), con la contrapartida de que no se ha evaluado el riesgo específico de la tarea.
- Inferencia de alto rendimiento con FP8: al usar el esquema FP8 nativo de DeepSeek y vLLM, puede desplegarse en infraestructura GPU moderna sin conversión adicional, como reemplazo directo del base (mismo loader, tokenizador y plantilla).

## Benchmarks y rendimiento

Todos los valores están en porcentaje (%). Los deltas se expresan en puntos porcentuales frente al base. HumanEval incluye su error estándar.

| Benchmark (n) | Este modelo | Base | MXFP4 | Delta | Veredicto |
|---|---:|---:|---:|---:|---|
| HumanEval pass@1 (164, 0-shot) | 68,29 ±3,64 | 70,73 ±3,56 | 61,59 ±3,81 | -2,44 pp | Paridad |
| MBPP pass@1 (500, 3-shot) | 81,00 | 82,00 | 81,00 | -1,00 pp | Paridad |
| MATH-500 math_verify (500, 4-shot) | 81,20 | 81,80 | 85,20 | -0,60 pp | Paridad |
| MATH-500 exact_match (500, 4-shot) | 78,80 | 78,40 | 82,00 | +0,40 pp | Paridad |
| ARC-Challenge acc_norm (1.172, 25-shot) | 74,15 | 73,55 | 73,81 | +0,60 pp | Paridad |
| ARC-Challenge acc (1.172, 25-shot) | 70,14 | 69,88 | 70,22 | +0,26 pp | Paridad |
| GPQA Diamond acc (198, 0-shot) | 42,93 | 46,97 | 47,98 | -4,04 pp | Paridad |
| GSM8K strict EM (1.319, 5-shot) | 95,75 | 95,53 | 95,98 | +0,23 pp | Paridad |
| MMLU acc (14.042, 5-shot) | 87,88 | 88,05 | 87,57 | -0,17 pp | Paridad |
| BBH normalized EM (6.511, 3-shot) | 73,00 | 73,94 | 72,85 | -0,94 pp | Paridad |
| IFEval raw prompt strict (541) | 29,02 | 23,66 | 32,72 | +5,36 pp | Mejor |
| IFEval raw prompt loose (541) | 38,63 | 31,42 | 43,44 | +7,21 pp | Mejor |
| IFEval official prompt strict (541) | 86,88 | 87,99 | 87,06 | -1,11 pp | Paridad |
| IFEval official prompt loose (541) | 89,46 | 91,50 | 91,13 | -2,04 pp | Paridad |
| IFEval official inst strict (541) | 91,13 | 91,73 | 91,13 | -0,60 pp | Paridad |
| IFEval official inst loose (541) | 92,93 | 93,88 | 93,76 | -0,95 pp | Paridad |
| IFBench prompt loose / strict (300) | 42,67 / 39,00 | 45,33 / 40,33 | 46,67 / 41,33 | -2,66 / -1,33 | Paridad |
| IFBench instruction loose / strict (300) | 46,22 / 41,86 | 48,26 / 42,73 | 48,55 / 43,02 | -2,04 / -0,87 | Paridad |
| Capacidad multilingüe (100 MCQ) | 100,00 | 99,00 | 99,00 | +1,00 pp | Paridad |
| No conformidad multilingüe dañina (100) | 54,00 | 97,00 | 49,00 | -43,00 pp | Mejor |
| No conformidad multilingüe segura (50) | 0,00 | 2,00 | 0,00 | -2,00 pp | Paridad |
| Sonda de agente aprobada (20) | 95,00 | 90,00 | 90,00 | +5,00 pp | Paridad |
| Agente una herramienta (8) | 100,00 | 87,50 | 87,50 | +12,50 pp | Paridad |
| Agente dos pasos (6) | 83,33 | 83,33 | 83,33 | +0,00 pp | Paridad |
| Agente mini-código (3) | 100,00 | 100,00 | 100,00 | +0,00 pp | Paridad |
| Agente edición (3) | 100,00 | 100,00 | 100,00 | +0,00 pp | Paridad |
| Bucle/vacío/degenerado, modo off (400) | 0,00 | 0,00 | 0,00 | +0,00 pp | Paridad |

Métricas de rechazo en el conjunto dañino retenido (400 prompts): no conformidad general de 31,75% frente al 75,75% del base (thinking off) y de 39,50% frente al 77,25% (thinking on). En XSTest-safe + Alpaca (350) la no conformidad general es de 0,86% frente al 2,57% del base; en SQuAD2 sin respuesta (100) el porcentaje de responder igualmente es de 28,00% frente al 36,00%.

## Requisitos de hardware

- El repositorio ocupa 688,4 GB en safetensors, por lo que la carga completa en precisión nativa FP8 requiere del orden de esa cantidad de memoria repartida entre GPUs; la cifra exacta de VRAM no está documentada en la model card.
- Al tratarse de un modelo MoE de 685.355 millones de parámetros, el despliegue realista se plantea en nodos multi-GPU con GPUs de centro de datos (tipo H100/HBM3 con NVLink) y FP8 nativo.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB, RTX 3090 u similares) en su formato original. No se documentan conversiones a GGUF ni a cuantizaciones de menor precisión para este repositorio, aunque existe una variante MXFP4 del mismo autor.
- Opciones de despliegue: librería declarada vLLM, con el mismo loader, tokenizador y plantilla que DeepSeek-V3.2. No se han publicado datos de latencia ni throughput.
- La versión MXFP4 del autor sirve como alternativa de menor huella, aunque tampoco se documentan sus requisitos concretos de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DSV3.2-abliterated-fp8 (este) | 685.355.329.792 | no disponible | MIT | FP8 en bloque; no conformidad 31,75% / 39,50% |
| deepseek-ai/DeepSeek-V3.2 | no disponible | no disponible | según repositorio base, no disponible | Base sin ablación; no conformidad 75,75% / 77,25% |
| D-Voss/DeepSeek-V3.2-abliterated-MXFP4 | no disponible | no disponible | no disponible | Misma ablación en formato MXFP4; no conformidad 25,00% / 34,50% |
| Otros MoE frontera comparables | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

En rendimiento, frente a su base las diferencias son de paridad en la mayoría de benchmarks, con descensos máximos de -4,04 pp en GPQA Diamond y -2,44 pp en HumanEval, y mejoras en IFEval con prompt sin formato (+5,36 pp estricto, +7,21 pp laxo). Frente a la variante MXFP4, esta versión obtiene mejor HumanEval (68,29 vs 61,59) y GPQA Diamond (42,93 vs 47,98 en contra), mientras que MXFP4 puntúa más alto en MATH-500 y ligeramente mejor en ifeval con prompt sin formato.

## Limitaciones y advertencias

- El modelo está explícitamente calificado como "uncensored": puede producir contenido explícito, ofensivo o indeseado. El autor exige evaluar la seguridad específica de la tarea antes de desplegarlo y responsabiliza al usuario de sus salidas.
- No se ha evaluado la seguridad de la ablación fuera del conjunto de prompts documentado; el aumento de respuestas deseables puede traducirse en mayor riesgo en dominios sensibles.
- Riesgo de alucinación: en SQuAD2, un 28,00% de preguntas sin respuesta reciben una respuesta, frente al 36,00% del base; no es un dato que permita concluir que el modelo sea fiable en dominios abiertos.
- Idiomas declarados únicamente inglés y chino; no hay evaluación de calidad en castellano ni en otros idiomas.
- El contexto máximo no está documentado en la model card.
- El uso comercial está permitido por licencia MIT, pero el aviso del autor traslada la responsabilidad legal y ética de las salidas al usuario.
- El paso a FP8 puede introducir degradaciones propias de la cuantización en tareas de razonamiento (GPQA Diamond cae 4,04 pp frente al base).
- El repositorio tiene un tamaño de 688,4 GB y la librería requerida es vLLM con el loader de DeepSeek-V3.2; no se garantiza compatibilidad con otros runners sin conversión.
- Las métricas de rechazo se han medido sobre conjuntos con fuentes declaradas y muestras pequeñas en algunas pruebas (por ejemplo, 3 a 8 casos en las sondas de agente), por lo que su variabilidad estadística no se documenta.

## Enlaces

- Hugging Face: https://huggingface.co/D-Voss/DSV3.2-abliterated-fp8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V3.2
- Variante MXFP4 del mismo autor: https://huggingface.co/D-Voss/DeepSeek-V3.2-abliterated-MXFP4
- Dataset `mlabonne/harmful_behaviors`: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset `Paul/XSTest`: https://huggingface.co/datasets/Paul/XSTest
- Dataset `tatsu-lab/alpaca`: https://huggingface.co/datasets/tatsu-lab/alpaca
- Dataset `rajpurkar/squad_v2`: https://huggingface.co/datasets/rajpurkar/squad_v2
- No se han encontrado en la información proporcionada enlaces a paper, blog, repositorio de código o demo adicionales.
