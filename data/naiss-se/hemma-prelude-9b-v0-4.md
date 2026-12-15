# naiss-se/hemma-prelude-9b-v0.4

## Resumen

`naiss-se/hemma-prelude-9b-v0.4` es un modelo de generacion de texto de 9.093.567.488 parametros (~9B) desarrollado por NAISS y Renaissance Labs como parte de la serie Hemma de post-entrenamiento en sueco. Se construye sobre el modelo base `openeurollm/prelude-long` (pre-entrenado en LUMI) y se especializa en redaccion en sueco natural e idiomatico, estilo *klarspråk* (lenguaje claro administrativo) y resumen, con soporte secundario de ingles.

El modelo resuelve un problema concreto: la falta de modelos soberanos europeos de tamano medio con alta calidad de prosa en sueco y sin contaminacion de otros idiomas (CJK, ingles) en generacion abierta. Su tokenizador es el mas eficiente de la serie Hemma sobre prosa sueca (1,675 tokens/palabra), lo que permite inferencia rapida y con poca memoria en una sola GPU de 24 GB o en un Apple Silicon de 32 GB.

Es relevante ahora porque combina licencia Apache-2.0 sin restricciones, procedencia europea verificable (datos CC0/PSI y pre-entrenamiento en LUMI) y un pipeline de post-entrenamiento documentado con SFT, DPO, RLVR y GRPO, con mejoras medidas sobre el base en AstridEval (+1,60 pp) y StructProxy (+8,1 pp).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags del Hub) |
| Parametros totales | 9.093.567.488 (~9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors BF16; 18,2 GB) |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer de ~9B parametros de la familia Qwen3 (segun los tags del Hub), afinado sobre `openeurollm/prelude-long`, un modelo pre-entrenado en el superordenador LUMI. El post-entrenamiento se realizo en la serie Hemma con un pipeline escalonado que incluye SFT, DPO, RLVR y GRPO, segun los tags y la model card. Los datos de post-entrenamiento proceden exclusivamente de fuentes abiertamente licenciadas o de dominio publico sueco (CC0 / PSI).

La model card menciona un articulo tecnico titulado "Hemma: Direct Verifiable Reinforcement Learning and Sovereign Post-Training for Swedish Language Models" y un segundo documento "Kolla Snabbt" sobre evaluacion rapida. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni innovaciones de inferencia como decodificacion especulativa o atencion lineal. La evaluacion se realizo internamente en Berzelius en BF16 y no ha sido verificada de forma independiente en un leaderboard externo ni mediante evaluacion humana ciega.

## Capacidades

- Generacion de texto en sueco natural e idiomatico, con prosa abierta, ensayos y textos reflexivos.
- Redaccion *klarspråk*: reescritura de textos administrativos y burocraticos a lenguaje claro.
- Resumen, incluido resumen con restricciones exactas de longitud (por ejemplo, dos frases).
- Comunicacion ciudadana e informacion para pacientes.
- Generacion en ingles como idioma secundario.
- Sin contaminacion observable de CJK o ingles en generacion abierta en sueco (segun la model card).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Redaccion administrativa publica: reescritura de textos de organismos a *klarspråk* en dos o tres frases, como muestra el ejemplo de la model card con una carta de requerimiento de documentacion. Adecuado por su entrenamiento especifico en lenguaje claro sueco.
- Comunicacion con ciudadanos: generacion de cartas, avisos y respuestas a ciudadanos con tono calido y claro, aprovechando la prosa idiomatica del modelo.
- Informacion para pacientes: redaccion de folletos y explicaciones sanitarias en sueco comprensible, con control de longitud mediante prompts.
- Resumen de documentos: sintesis de informes o actas con restricciones de numero de frases, util en flujos de tramitacion.
- Generacion de contenido editorial en sueco: ensayos, reflexiones y articulos de 120-160 palabras con rango de longitud controlado, como demuestra el ejemplo de la model card.
- Asistente de escritura local: despliegue en una estacion de trabajo con GPU de 24 GB o Apple Silicon de 32 GB para asistencia de redaccion sin salida de datos a la nube, gracias a su eficiencia de tokenizador (1,675 tokens/palabra) y licencia Apache-2.0.
- Traduccion y adaptacion ingles-sueco: generacion en ambos idiomas soportados para borradores y adaptaciones, aunque sin garantias de calidad de traduccion documentadas.

## Benchmarks y rendimiento

Los datos disponibles son mediciones internas en Berzelius (BF16), no verificadas externamente:

| Metrica | Resultado |
|---|---|
| AstridEval (1.330 tareas) | +1,60 pp sobre `openeurollm/prelude-long` (jueces cross-family) |
| StructProxy | 41,3% -> 49,4% (+8,1 pp sobre el base) |
| Eficiencia de tokenizador (prosa sueca) | 1,675 tokens/palabra |

Comparacion de eficiencia de tokenizador citada en la model card:

| Modelo | Tokens/palabra (sueco) |
|---|---|
| hemma-prelude-9b-v0.4 | 1,675 |
| Inkling-2-Mini | 1,937 |
| Gemma-4-12B | 1,962 |
| Qwen4-35B-A3B | 2,005 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~18 GB en BF16 (repo de 18,2 GB); no se documentan pesos cuantizados en el repo, aunque al ser un transformer de ~9B cabria esperar ~5-6 GB en 4 bits y ~10 GB en 8 bits si se generan cuantizaciones (no confirmado en la informacion disponible).
- GPU recomendadas: una sola GPU de 24 GB (por ejemplo, RTX 4090 o A10G) en BF16, segun la model card; tambien H100/A100 para mayor throughput.
- Cabe en consumer GPU: si, en GPUs de 24 GB en BF16; en Apple Silicon de 32 GB.
- Opciones de despliegue: vLLM (usado en los ejemplos de la model card), transformers, text-generation-inference (tag en el Hub) y endpoints compatibles. No se menciona llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. La model card destaca inferencia rapida y bajo consumo de memoria derivados de la eficiencia del tokenizador, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hemma-prelude-9b-v0.4 | ~9B | no disponible | +1,60 pp AstridEval sobre base; 1,675 tok/palabra | Apache-2.0 | Hugging Face (268 descargas) |
| openeurollm/prelude-long (base) | no disponible | no disponible | referencia de comparacion | no disponible | Hugging Face |
| Inkling-2-Mini | no disponible | no disponible | 1,937 tok/palabra en sueco | no disponible | no disponible |
| Gemma-4-12B | ~12B | no disponible | 1,962 tok/palabra en sueco | no disponible | no disponible |
| Qwen4-35B-A3B | ~35B (MoE, 3B activos segun nombre) | no disponible | 2,005 tok/palabra en sueco | no disponible | no disponible |

La comparativa se limita a la eficiencia de tokenizador publicada en la model card; no hay datos de benchmarks comparativos con estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Evaluacion no independiente: todas las puntuaciones son internas en Berzelius (BF16) y no han pasado por leaderboard externo ni evaluacion humana ciega.
- Cobertura linguistica limitada a sueco e ingles; no se garantiza calidad en otros idiomas.
- Longitud de contexto no documentada; no se debe asumir una ventana concreta sin verificarla.
- Riesgo de alucinacion no cuantificado; como modelo de generacion abierta, puede producir afirmaciones incorrectas en tareas factuales.
- Sesgos no documentados en la informacion disponible.
- Sin soporte documentado de tool calling, agentes, vision ni modo de razonamiento; no es adecuado para tareas que requieran esas capacidades sin verificacion previa.
- Licencia Apache-2.0 sin restricciones para uso comercial, pero la procedencia de datos de post-entrenamiento (CC0/PSI) es una afirmacion del autor no verificada de forma independiente.
- El modelo esta orientado a redaccion y comunicacion en sueco; para derecho administrativo complejo o tool calling, la propia model card remite a modelos mayores de la familia Hemma.

## Enlaces

- Hugging Face: https://huggingface.co/naiss-se/hemma-prelude-9b-v0.4
- Modelo base: https://huggingface.co/openeurollm/prelude-long
- Articulo tecnico (PDF): ./paper/hemma_swedish_post_training.pdf (ruta relativa en el repo)
- Articulo de evaluacion rapida (PDF): ./paper/kolla_snabbt.pdf (ruta relativa en el repo)
- Seguimiento de entrenamiento: https://learn.renaissancelabs.eu/runs/prelude-long-9b-sv-hemma-v0.4-s3c-rl/
