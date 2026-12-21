# naiss-se/nemochonk-flash-422b-culture-v02

## Resumen

NemoChonk-Flash-422B Culture-LoRA v0.2 es un checkpoint de post-entrenamiento desarrollado por naiss-se sobre el modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`. Su objetivo es reforzar el conocimiento cultural sueco mediante un ajuste quirurgico con LoRA en formato nativo Mistral 5 (MXFP4+BF16), congelando los 512 expertos enrutados MXFP4 y entrenando solo los modulos FFN densos y los shared experts en BF16.

El modelo es una variante MoE de 422B parametros totales con aproximadamente 24B activos (segun el nombre del modelo base), orientada a tareas de conocimiento cultural, hechos sobre Suecia y evaluaciones en sueco. Se distribuye en 13 shards safetensors que ocupan 258,3 GB en el repositorio.

Su relevancia radica en que demuestra una tecnica de post-entrenamiento de bajo coste (79,95M parametros entrenables, rank-32 LoRA) que mejora dominios especificos del conocimiento cultural sueco (Ekonomi, Litteratur, Uppfinningar con +20 pp cada uno) sin degradar significativamente el rendimiento general del modelo base. Es un modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mistral 5), 92 capas, 512 expertos enrutados MXFP4 congelados + 40 modulos FFN BF16 (36 shared_experts + 4 ffn.ffn densos) |
| Parametros totales | 422B (segun nombre del modelo base) |
| Parametros activos | ~24B (segun nombre A24B) / ~4B en los modulos FFN entrenados |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados) + BF16 (FFN y shared experts); formato nativo Mistral 5 |
| Idiomas soportados | sueco (sv) |
| Licencia | no disponible |
| Formato de pesos | safetensors (13 shards, 258,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/NemoChonk-Flash-422B-A24B-Preview`, una arquitectura MoE de Mistral 5 con 92 capas y 512 expertos enrutados en formato MXFP4. El post-entrenamiento aplica un LoRA de rango 32 en BF16 (alpha = 32,0, 79,95M parametros entrenables) sobre los 40 modulos FFN puros en BF16: 36 modulos `shared_experts` y 4 modulos `ffn.ffn` densos, distribuidos con tensor parallelism TP=4. Los 80 matrices de peso resultantes se fusionaron nativamente en los 13 shards safetensors. Los 512 expertos enrutados MXFP4 permanecen congelados.

La optimizacion empleo learning rate 8e-6 con schedule coseno, ancla KL a nivel de token (kl_beta = 0,10), grad_accum = 8, 200 pasos sobre 1.600 ejemplos, con `rel_dW = 0,00186` y restauracion del mejor checkpoint de validacion (exact_val_nll de 1,3131 a 1,2635; val_ppl de 3,718 a 3,538). Los datos provienen de `RenaissanceLabsEU/sv-foundry-culture-sft-v3` (Grade A 98,9/100), un SFT disjunto de `sv-kulturkanon` (SOU 2025:92, CC0-1.0, con 3x en dominios debiles) y un 50% de replay de proteccion en sueco on-policy. Se usaron los IDs de token exactos de Tekken para las etiquetas think y `</s>`.

## Capacidades

- Generacion de texto en sueco con enfasis en conocimiento cultural sueco.
- Razonamiento con modo de razonamiento bajo (Low reasoning) configurable via reasoning parser de Mistral.
- Conocimiento cultural: economia, literatura (incluida lyrik), inventos, prosa, ensayo, musica y legislacion suecos.
- Comprension lectora y QA en sueco (evaluado con MultiWikiQA-sv).
- Reconocimiento de entidades nombradas en sueco (SUC3 NER).
- Consulta de datos abiertos suecos (Kolada y SCB) mediante RLVR.
- Capacidades multilingues limitadas: el modelo esta orientado exclusivamente al sueco (sv).
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Atencion ciudadana en sueco: el modelo puede responder consultas sobre legislacion, economia publica y datos oficiales suecos (Kolada, SCB) con un 85% de acierto en el conjunto de evaluacion de 60 items, adecuado para asistentes de informacion institucional.
- Generacion de contenido educativo sobre cultura sueca: con mejoras de +20 pp en Ekonomi, Litteratur y Uppfinningar, es util para materiales didacticos sobre historia cultural, inventos y literatura suecos.
- Procesamiento de documentos administrativos: su rendimiento en NER (F1 82,63% en SUC3) permite extraer entidades de textos legales y administrativos suecos.
- Sistemas de QA sobre Wikipedia en sueco: el F1 de 71,91% en MultiWikiQA-sv lo hace apto para motores de busqueda semantica y respuesta sobre corpus enciclopedicos suecos.
- Analisis de datos publicos suecos: el 85% en el conjunto Kolada/SCB RLVR permite construir asistentes que consulten indicadores economicos y estadisticas oficiales.
- Investigacion en post-entrenamiento eficiente: el checkpoint sirve como referencia metodologica para aplicar LoRA selectivo sobre subconjuntos de modulos FFN en modelos MoE de gran escala sin tocar expertos enrutados.
- Evaluacion de sesgos culturales: util como caso de estudio sobre como el ajuste fino quirurgico mejora dominios especificos a costa de ligeras perdidas en otros (swedish-facts -3,13 pp, ScaLA -1,90 pp).

## Benchmarks y rendimiento

Resultados publicados en la model card (1 pasada determinista, T=0,0, max_tokens=2048, Low reasoning):

| Benchmark / Metrica | Base Flash-422B | Culture-LoRA v0.2 | Diferencia |
|---|---|---|---|
| sv-kulturkanon-bench-v1 Tier 1 (n=109) | 57,8% (63/109) | 59,6% (65/109) | +1,8 pp |
| ↳ Ekonomi | 20,0% (2/10) | 40,0% (4/10) | +20,0 pp |
| ↳ Litteratur (lyrik) | 40,0% (4/10) | 60,0% (6/10) | +20,0 pp |
| ↳ Uppfinningar | 50,0% (5/10) | 70,0% (7/10) | +20,0 pp |
| ↳ Prosa / Sakprosa / Musik / Lag & ratt | 100/80/70/30% | 100/80/70/30% | preservado |
| ↳ Offentlighet | 50,0% (5/10) | 40,0% (4/10) | -10,0 pp |
| EuroEval MultiWikiQA-sv F1 / EM (n=170) | 70,62% | 71,91% / 51,97% | +1,29 pp |
| EuroEval SUC3 NER F1 (no MISC) | 82,50% | 82,63% | +0,13 pp |
| sv-open-data (60 items Kolada & SCB RLVR) | 85,0% (51/60) | 85,0% (51/60) | 0,0 pp |
| Swedish Deterministic Checks (LIX_MAE / ADD / Collation) | 0,03 / 100% / 100% | 0,03 / 100% / 100% | preservado |
| EuroEval swedish-facts Accuracy (n=64) | 79,69% | 76,56% | -3,13 pp |
| EuroEval ScaLA-sv Macro F1 | 89,00% | 87,10% | -1,90 pp |

Nota del autor: las diferencias de +2/109 y -2/64 estan dentro de la varianza de una sola pasada; las evaluaciones multi-iteracion (3-5x) y AstridBeta/AstridCulture estan pendientes.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 258,3 GB en BF16/MXFP4; en precision nativa se requiere un nodo multi-GPU. Con cuantizacion adicional no documentada, la huella podria reducirse, pero no hay datos publicados.
- GPU recomendadas: la model card indica despliegue con 4x H200 usando vLLM con `--tensor-parallel-size 4`. Por el tamano (422B), se requiere hardware de datacenter multi-GPU.
- No cabe en GPU consumer (RTX 4090, 24 GB) en precision nativa.
- Opciones de despliegue: vLLM con backend Mistral (`--tokenizer-mode mistral --config-format mistral --load-format mistral --reasoning-parser mistral --trust-remote-code`). No se documentan soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B Culture-LoRA v0.2 | 422B totales / ~24B activos | no disponible | Kulturkanon 59,6%, MultiWikiQA-sv F1 71,91% | no disponible | Hugging Face (0 descargas) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422B totales / ~24B activos | no disponible | Kulturkanon 57,8%, MultiWikiQA-sv F1 70,62% | no disponible | Hugging Face |
| Otros modelos suecos de conocimiento cultural | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si permite uso comercial; es imprescindible consultar al autor antes de produccion.
- Evaluaciones de una sola pasada: las mejoras de +1,8 pp y las perdidas de -3,13 pp estan dentro de la varianza estadistica; el autor reconoce que faltan evaluaciones multi-iteracion.
- Regresiones en tareas generales: swedish-facts cae 3,13 pp y ScaLA-sv cae 1,90 pp respecto al base, lo que sugiere un compromiso entre conocimiento cultural especifico y capacidades linguisticas generales.
- Dominio Offentlighet empeora 10 pp (de 50% a 40%).
- Solo sueco: no hay soporte documentado para otros idiomas; el modelo no es adecuado para tareas multilingues.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de calibracion; el conocimiento cultural reforzado puede derivar en afirmaciones incorrectas sobre temas especificos.
- Modelo de investigacion con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion comunitaria.
- Requiere infraestructura de datacenter (4x H200) para inferencia en precision nativa, lo que limita su adopcion.
- El modelo base es un "Preview", lo que implica posible inestabilidad o cambios en la arquitectura subyacente.

## Enlaces

- Hugging Face: https://huggingface.co/naiss-se/nemochonk-flash-422b-culture-v02
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Dataset de entrenamiento: https://huggingface.co/datasets/RenaissanceLabsEU/sv-foundry-culture-sft-v3
- Benchmark Kulturkanon: https://huggingface.co/datasets/naiss-se/sv-kulturkanon-bench-v1
