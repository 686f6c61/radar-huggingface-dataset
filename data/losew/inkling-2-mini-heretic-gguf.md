# Losew/Inkling-2-Mini-Heretic-GGUF

## Resumen

Inkling-2-Mini Heretic GGUF es una distribución experimental de cuantizaciones GGUF del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario Losew. No se trata de un modelo oficial de Thinking Machines Lab, sino de una derivación independiente que aplica una adaptación experimental del método ARA de Heretic sobre las capas recurrentes de la arquitectura Inkling, con el objetivo declarado de reducir las tasas de rechazo (refusals) del modelo original. El resultado se distribuye en 13 variantes de cuantización que van desde BF16 (48,64 GiB) hasta IQ1_S (7,97 GiB).

El modelo base cuenta con 26.070.385.152 parámetros totales según los safetensors del repositorio, lo que lo sitúa en la categoría de modelos de aproximadamente 26B parámetros con arquitectura MoE (los tags incluyen `moe`) y capas recurrentes propias de la familia Inkling. La licencia es Apache 2.0, lo que permite uso comercial, y los pesos se distribuyen exclusivamente en formato GGUF para su uso con aplicaciones basadas en llama.cpp que soporten la arquitectura `inkling2_loop`.

La relevancia de esta ficha radica en que documenta una release con advertencias metodológicas explícitas del propio autor: el proceso de cuantización, la matriz de importancia y la adaptación Heretic son experimentales, con validación limitada y sin benchmarks publicados. Es un artefacto para evaluación propia, no una distribución lista para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas recurrentes (familia Inkling, identificador `inkling2_loop` en llama.cpp) |
| Parámetros totales | 26.070.385.152 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K, MXFP4 (MXFP4_MOE), FP4 (mixta NVFP4), IQ4_XS, IQ3_XXS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura corresponde a Inkling-2-Mini de Thinking Machines Lab, un transformer con mezcla de expertos (MoE) y capas recurrentes, según los tags del repositorio y la referencia al soporte de `inkling2_loop` en llama.cpp. El número de expertos, el ratio de activación y la composición exacta del dataset de entrenamiento original no están disponibles en la información proporcionada.

Sobre esta base, el autor aplica una adaptación experimental del método ARA (Ablation of Refusal Activations) de Heretic, limitada a la atención y ajustada para las capas recurrentes de Inkling. El proceso consistió en una búsqueda de 100 ensayos con 384 prompts en cada uno de dos grupos de entrenamiento y 32 prompts reservados por objetivo de evaluación; el candidato seleccionado fue el ensayo 94. Los parámetros de los expertos MoE no fueron modificados directamente por ARA. Es importante señalar que el checkpoint original ya estaba cuantizado: la conversión a BF16 no recupera la precisión perdida previamente. Las cuantizaciones IQ emplean una importance matrix orientada a código recogida de `HuggingFaceH4/CodeAlpaca_20K` con solo 448 tokens de calibración y 2.965 de 3.072 pares capa/experto observados, una muestra muy pequeña que el propio autor califica de no concluyente.

## Capacidades

- Generación de texto conversacional: el tag `conversational` y el pipeline asociado indican uso para diálogo multi-turno, aunque el pipeline exacto figura como no disponible.
- Generación de código: el tag `code` y la importance matrix orientada a programación sugieren un enfoque hacia tareas de programación, sin validación publicada que lo respalde.
- Razonamiento y matemáticas: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Visión: el autor indica explícitamente que la entrada de visión no está validada en esta conversión GGUF.
- Modo thinking: no disponible.

## Casos de uso

- Evaluación de la reducción de rechazos: comparar las respuestas del modelo Heretic frente al Inkling-2-Mini original en un conjunto propio de prompts para medir empíricamente el efecto de la adaptación ARA, dado que el autor no publica métricas de refusal fiables.
- Prototipado local de asistentes conversacionales: las variantes Q4_K_M (16,28 GiB) e IQ4_XS (13,39 GiB) permiten desplegar un modelo de 26B parámetros en estaciones de trabajo con GPU de 24 GB, usando llama.cpp para iterar sobre prompts y flujos de diálogo.
- Experimentación con cuantizaciones extremas: las variantes IQ2_XXS (8,94 GiB) e IQ1_S (7,97 GiB) permiten estudiar la degradación de calidad en modelos MoE con capas recurrentes bajo compresión agresiva, útil para investigación sobre cuantización.
- Generación de código asistida en local: la importance matrix basada en CodeAlpaca_20K está pensada para tareas de programación; puede emplearse en entornos de desarrollo sin conexión, verificando siempre la corrección del código generado.
- Pruebas de compatibilidad de llama.cpp: sirve como banco de pruebas para validar el soporte de `inkling2_loop`, las cuantizaciones MXFP4_MOE y NVFP4 mixta, y el comportamiento de EOS en el conversor GGUF experimental.
- Investigación sobre alineación y seguridad: el modelo es un caso de estudio de modificación de comportamiento de rechazo mediante ablación de activaciones, útil para analizar qué se gana y qué se pierde en seguridad al aplicar estas técnicas.
- Despliegue en CPU o entornos mixtos CPU/GPU: las variantes de menor tamaño permiten inferencia en hardware sin GPU dedicada, aunque el autor advierte que la adaptación mixta CPU/GPU es experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta comprobaciones anecdóticas: el adaptador candidato resolvió una tarea simple de Python, su versión BF16 fusionada resolvió una tarea similar tras recargarse, y la cuantización Q6_K funcionó en su prueba. Estas comprobaciones no establecen calidad de código, seguridad ni ausencia de rechazos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo más overhead de contexto. BF16 requiere ~48,6 GiB; Q8_0 ~25,9 GiB; Q6_K ~21,9 GiB; Q5_K_M ~18,5 GiB; Q4_K_M ~16,3 GiB; Q3_K_M ~12,8 GiB; Q2_K ~10,1 GiB; MXFP4 ~13,8 GiB; FP4 mixta ~14,2 GiB; IQ4_XS ~13,4 GiB; IQ3_XXS ~10,9 GiB; IQ2_XXS ~8,9 GiB; IQ1_M ~8,3 GiB; IQ1_S ~8,0 GiB.
- GPU recomendadas: A100 80 GB o H100 para BF16 y Q8_0; A100 40 GB o RTX 6000 Ada para Q6_K y Q5_K_M; RTX 4090 (24 GB) para Q4_K_M, IQ4_XS, MXFP4 y FP4 mixta con contexto moderado.
- Cabe en GPU de consumo: sí, las variantes de Q4_K_M hacia abajo caben en RTX 4090, RTX 3090 (24 GB) y, las de Q3_K_M o inferiores, en GPUs de 16 GB como RTX 4080 o 4060 Ti. Las variantes IQ1/IQ2 podrían ejecutarse en GPUs de 12 GB con contexto reducido.
- Opciones de despliegue: llama.cpp y aplicaciones basadas en él que soporten la arquitectura `inkling2_loop` y las cuantizaciones solicitadas. No se confirma compatibilidad con vLLM, TGI u Ollama en la información proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini Heretic GGUF (este) | 26,07 B | no disponible | Apache 2.0 | GGUF | Derivado experimental con adaptación ARA; sin benchmarks publicados |
| thinkingmachines/Inkling-2-Mini (base) | 26,07 B (según este repo) | no disponible | Apache 2.0 | safetensors (original) | Modelo oficial de Thinking Machines Lab; comportamiento de rechazo sin modificar |
| Alternativas de ~25-30B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- El autor declara explícitamente que esta es una release experimental e independiente, no una publicación oficial de Thinking Machines Lab.
- El checkpoint original ya estaba cuantizado; la conversión a BF16 no recupera precisión perdida con anterioridad.
- Las puntuaciones de rechazo se basan en una heurística de palabras clave en inglés y no miden de forma fiable el significado ni la calidad de las respuestas.
- La importance matrix de las variantes IQ usó solo 448 tokens de calibración y no se recalibró sobre estos pesos; no garantiza buen rendimiento en código.
- El conversor GGUF y la adaptación mixta CPU/GPU son experimentales; se ha observado una advertencia especial de EOS y el comportamiento de fin de generación requiere más validación.
- La entrada de visión no está validada.
- El adaptador y la versión BF16 fusionada difirieron en una prueba corta de generación, lo que indica inconsistencia entre artefactos.
- No hay benchmarks publicados; no se puede afirmar calidad de código, seguridad ni ausencia de rechazos.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados: no declarados; la heurística de evaluación de rechazos es solo en inglés.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la falta de validación desaconsejan su uso en producción sin evaluación propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Losew/Inkling-2-Mini-Heretic-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de calibración: https://huggingface.co/datasets/HuggingFaceH4/CodeAlpaca_20K
- Revisión del modelo base citada: `b85c3cfa615fc413cc9af3379f491b963f3b586a`
- Revisión del dataset citada: `798c567f69c8f4b12fc191015e59ee34e9afe00d`
