# ForgeWorks/ForgePlex-M2.1-10M

## Resumen

ForgePlex-M2.1-10M es un modelo de lenguaje decoder-only de 9.991.938 parámetros desarrollado por ForgeWorks, entrenado sobre 40.000 millones de tokens. Se trata de una revisión incremental del modelo M2 de la misma familia: el autor lo clasifica como M2.1 y no como M3 porque los cambios son refinamientos —una capa feed-forward ligeramente más ancha (de 707 a 712 unidades intermedias), un tokenizador reentrenado y una tirada de entrenamiento más larga y mejor ajustada— en lugar de un salto arquitectónico real.

Arquitectura compacta de tipo transformer con 11 capas y 256 dimensiones ocultas, que combina GQA (8 cabezas de consulta y 2 de clave/valor, head_dim de 32), RoPE estilo NeoX, RMSNorm, SwiGLU y dos innovaciones destacadas: puertas de salida de atención (attention output gates) en todas las capas, al estilo Qwen3.5, y puertas de refresco (refresh gates) en las capas de inyección 5 y 10 con kernel de 9. El vocabulario es un BPE personalizado de 4.096 tokens y la ventana de contexto es de 1.024 tokens.

Su relevancia es acotada pero clara: se posiciona como un modelo de investigación para experimentación con arquitecturas pequeñas (sub-10M de parámetros), útil para estudiar técnicas como las puertas de atención o los refresh gates sin requerir hardware dedicado, y para tareas de generación de texto muy restringidas. No es un modelo de propósito general ni compite con LLMs de miles de millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GQA + NeoX RoPE + RMSNorm + SwiGLU, con attention output gates y refresh gates) |
| Parametros totales | 9.991.938 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo de uso emplea float32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (custom_code, requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 11 capas y 256 dimensiones ocultas, con embedding atado a la capa de salida (weight tying) y sin sesgos (bias) en las proyecciones. La atención es GQA con 8 cabezas de consulta y 2 de clave/valor de dimensión 32, e incorpora una puerta de salida de atención en cada capa siguiendo el diseño de Qwen3.5. Además, las capas de inyección 5 y 10 incorporan refresh gates de estilo GPT-S2 con kernel de 9. La codificación posicional es RoPE con theta de 5.000 en disposición NeoX par/impar, la normalización es RMSNorm con epsilon 1e-6 y el feed-forward es SwiGLU con dimensión intermedia de 712. La característica XSA está desactivada y los pesos conservan el layout de claves original, sin remapeo a Llama.

El entrenamiento se realizó sobre 40.000 millones de tokens, un ratio de aproximadamente 4.000 tokens por parámetro, inusualmente alto para un modelo de este tamaño y orientado a exprimir al máximo la capacidad de un modelo tan pequeño. La model card no detalla la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones, ni el procedimiento exacto de reentrenamiento del tokenizador. El vocabulario BPE personalizado de 4.096 tokens es deliberadamente reducido, coherente con un modelo de bolsillo.

## Capacidades

- Generación de texto autoregresiva en inglés, con muestreo greedy o por temperatura.
- Razonamiento básico y aritmética elemental, según refleja el benchmark ArithMark-3 (35,50%).
- Comprensión de sentido común limitada, medida por HellaSwag (29,09%), ARC (29,66%) y PIQA (59,14%).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: únicamente inglés declarado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Inferencia con `transformers` mediante `trust_remote_code=True` y pesos en safetensors.

## Casos de uso

- Investigación en arquitecturas de atención: el modelo sirve como banco de pruebas para estudiar el efecto de las attention output gates y los refresh gates en un transformer de 11 capas, permitiendo ablaciones con coste computacional mínimo.
- Generación de texto de relleno o completado de frases cortas: con 1.024 tokens de contexto y vocabulario de 4.096 tokens, es adecuado para completar prompts breves en inglés en demos y prototipos.
- Docencia y divulgación: su tamaño permite ejecutar el modelo completo en CPU en segundos, lo que lo hace útil para explicar el funcionamiento interno de un LLM paso a paso.
- Pruebas de pipelines de inferencia: sirve para validar integraciones con `transformers`, `device_map="auto"` o scripts de generación antes de escalar a modelos mayores, dado su reducido coste.
- Evaluación comparativa de tokenizadores: al incluir un BPE personalizado de 4.096 tokens, permite estudiar el impacto del vocabulario en tareas de generación y en la longitud efectiva del contexto.
- Experimentos de ajuste fino de bajo coste: con menos de 10M de parámetros, es viable hacer fine-tuning completo en una sola GPU consumer para tareas de clasificación o generación muy específicas en inglés.
- Benchmarking de herramientas de cuantización: su reducido tamaño permite probar flujos de cuantización y despliegue (por ejemplo, exportación a GGUF) sin requerir hardware dedicado.

## Benchmarks y rendimiento

| Benchmark | ForgePlex-M2.1-10M |
|---|---|
| Intelligence Index | 10,70 |
| HellaSwag | 29,09% |
| ARC (combined) | 29,66% |
| PIQA | 59,14% |
| ArithMark-3 | 35,50% |

La model card afirma que el modelo lidera los modelos actuales por debajo de 10M de parámetros en HellaSwag y PIQA, y se mantiene competitivo en ARC y ArithMark, aunque no se aportan los valores numéricos de los competidores en la información disponible. Tampoco se publican resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en float32 (los 9,99M de parámetros ocupan unos 40 MB, más overhead de activaciones y tokenizador); en la práctica cabe en cualquier GPU.
- GPU recomendadas: cualquier GPU, incluida una GTX 1050 o una iGPU; también funciona en CPU sin problema.
- Cabe en consumer GPU: sí, en todas las GPU consumer actuales y en la mayoría de sistemas embebidos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (método documentado por el autor); otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas en la información disponible.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo, la generación en CPU debería ser de decenas de tokens por segundo, pero no se aportan mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ForgePlex-M2.1-10M | 9,99M | 1.024 | Apache-2.0 | Hugging Face | HellaSwag 29,09%; PIQA 59,14% |
| ForgePlex-M2 (versión anterior) | no disponible | no disponible | Apache-2.0 (presumible) | Hugging Face | M2.1 mejora en HellaSwag, PIQA y ArithMark, y mantiene ARC |
| Líderes <10M (sin especificar) | <10M | no disponible | no disponible | no disponible | La model card los cita pero no aporta nombres ni cifras |

No se dispone de datos numéricos de los modelos competidores citados en la model card, por lo que la comparación cuantitativa no es posible con la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse solo con datos en inglés, es probable que herede sesgos del corpus, pero no se especifica.
- Riesgo de alucinación: alto en proporción a su capacidad; con 10M de parámetros y benchmarks de sentido común por debajo del 30% en HellaSwag y ARC, la fiabilidad factual es muy limitada.
- Limitaciones de contexto: ventana de 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Limitaciones de idioma: solo inglés declarado; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar ese código antes de usarlo en producción.
- Caveat para producción: no es adecuado para tareas de producción que requieran precisión factual, razonamiento complejo o soporte multilingüe; su uso realista es la investigación y la experimentación.
- El pipeline de generación con `transformers` está documentado, pero no se especifican formatos alternativos ni herramientas de cuantización compatibles.

## Enlaces

- Hugging Face: https://huggingface.co/ForgeWorks/ForgePlex-M2.1-10M
- Repositorio local de uso: `python usage.py` desde una copia del repo (según la model card)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
