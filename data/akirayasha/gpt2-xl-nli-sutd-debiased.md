# Akirayasha/gpt2-xl-nli-sutd-debiased

## Resumen

GPT-2 XL NLI SUTD debiased es un modelo de clasificación de texto para inferencia de lenguaje natural (NLI) desarrollado por Akirayasha como proyecto final de la asignatura 50.040 NLP del SUTD (Fall 2026). Se trata de un GPT-2 XL (1.5B parámetros) de OpenAI, ajustado sobre MultiNLI para predecir la relación entre una premisa y una hipótesis (entailment, contradiction o neutral) mediante predicción del siguiente token. Su rasgo distintivo es el entrenamiento con reponderación de ejemplos (example reweighting, siguiendo a Clark et al. 2019 y Utama et al. 2020), que reduce la dependencia del atajo de solapamiento léxico presente en MultiNLI.

El problema que resuelve es la sobreconfianza de los modelos NLI en heurísticas superficiales: en MultiNLI, cuando la mayoría de las palabras de la hipótesis aparecen en la premisa, la etiqueta suele ser entailment (70 % de esos pares frente a solo 9 % de neutral), por lo que los modelos aprenden "mucho solapamiento implica entailment" y fallan en casos que mantienen las palabras pero cambian el agente, añaden verbos de creencia o alteran cuantificadores. El modelo alcanza un 87,31 % de accuracy en XNLI English test.

Es relevante como ejemplo reproducible de técnicas de debiasing aplicadas a modelos grandes, y porque los pesos se distribuyen como un `state_dict` de PyTorch plano (no un checkpoint de `transformers`), acompañados de una implementación propia de GPT-2, lo que resulta útil para fines didácticos y de investigación. La ventana de contexto hereda la de GPT-2 (1.024 tokens) y la licencia es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decodificador GPT-2 (implementación PyTorch propia, no la clase de Hugging Face) |
| Parametros totales | 1.500 millones (1,5 B) |
| Parametros activos | no disponible (no es MoE; todos los parámetros están activos) |
| Longitud de contexto | 1.024 tokens (heredada de GPT-2) |
| Tipos de cuantizacion | fp32 (pesos originales); fp16/bf16 aplicables en inferencia |
| Idiomas soportados | Inglés |
| Licencia | MIT |
| Formato de pesos | `state_dict` de PyTorch plano (`model.pt`, fp32); no es un checkpoint de `transformers` |

## Arquitectura y entrenamiento

La arquitectura base es GPT-2 XL: un transformer decodificador de 48 capas con tamaño oculto de 1.600, 25 cabezas de atención y tamaño intermedio de 6.400. Los pesos iniciales son los oficiales de `gpt2-xl` de OpenAI, cargados en una implementación propia de GPT-2 en PyTorch (`model.py`, `config.py`, `utils.py`), no en la clase de Hugging Face. La inferencia funciona como predicción del siguiente token: el formato de entrada es `Premise: {premise}\nHypothesis: {hypothesis}\nLabel:` y la predicción es uno de los tokens de etiqueta (`0` entailment, `1` contradiction, `2` neutral).

El entrenamiento usa únicamente los pares de MultiNLI (`multinli.train.en`): 1.800 pares de alto solapamiento (600 por etiqueta, con al menos el 80 % de las palabras de la hipótesis en la premisa) se reservan como conjunto de validación "hard", dejando 390.902 pares de entrenamiento. La técnica de debiasing es la reponderación de ejemplos: primero se ajusta una regresión logística solo con características de atajo (solapamiento de palabras, contención total de la hipótesis en la premisa, número de palabras nuevas, negación y longitudes; 53,5 % de accuracy por sí sola); a cada ejemplo se le asigna el peso `1 - p_bias(etiqueta gold)`, escalado a media 1, de modo que los pares entailment de alto solapamiento reciben un peso de unos 0,5 y los neutral de alto solapamiento unos 1,5. La pérdida es la entropía cruzada de siguiente token solo sobre el token de etiqueta (el prompt y el padding se enmascaran con -100), multiplicada por el peso del ejemplo.

Los hiperparámetros son: AdamW (implementación propia) con learning rate 2e-5, 500 pasos de warmup y decay lineal, batch size 16, weight decay 0,01, gradient clipping 1,0, autocast bf16 con pesos en fp32, y una sola época (24.432 pasos), con pérdida media de entrenamiento de 0,48. Se evaluó un checkpoint cada 3.000 pasos usando la media entre la accuracy en XNLI dev y en el conjunto hard; el mejor fue el último paso (24.432). Los artefactos `training_progress.json` y `results.json` documentan la curva de pérdida y todas las evaluaciones.

## Capacidades

- Clasificación NLI de tres clases (entailment, contradiction, neutral) sobre pares premisa-hipótesis en inglés.
- Predicción mediante generación de un único token de etiqueta, reformulando la clasificación como modelado de lenguaje causal.
- Mayor robustez frente al atajo de solapamiento léxico de MultiNLI que un modelo entrenado sin debiasing, gracias a la reponderación de ejemplos.
- Compatibilidad con autocast bf16 y pesos en fp16 para inferencia en GPU.
- No soporta: generación de texto general, código, matemáticas, visión, audio, tool calling, agentes ni razonamiento multi-paso; es un clasificador NLI especializado.
- No hay soporte multilingüe declarado más allá del inglés, aunque los datos de evaluación provienen de XNLI (solo la partición en inglés se reporta).

## Casos de uso

- Evaluación de consistencia fáctica en pipelines de generación: dados un texto generado (premisa) y una afirmación a verificar (hipótesis), el modelo etiqueta si la afirmación es entailment, contradiction o neutral, útil para filtrar alucinaciones en resumidores o chatbots en inglés.
- Investigación en debiasing de NLI: al incluir la implementación propia de GPT-2 y los registros de entrenamiento, sirve como base reproducible para estudiar técnicas de reponderación de ejemplos y su efecto sobre los atajos de MultiNLI.
- Construcción de conjuntos de validación adversariales: el enfoque de reservar 1.800 pares de alto solapamiento como conjunto "hard" puede replicarse para auditar otros modelos NLI y detectar dependencia de atajos léxicos.
- Filtrado de pares pregunta-respuesta en sistemas de RAG: verificación de que los fragmentos recuperados implican (o contradicen) la respuesta candidata antes de presentarla al usuario.
- Anotación asistida de datasets NLI: preetiquetado de pares premisa-hipótesis en inglés para reducir el coste de anotación manual, con revisión humana posterior.
- Docencia y formación: ejemplo completo y de tamaño manejable para ilustrar fine-tuning de LLM como clasificadores, enmascaramiento de pérdida y técnicas de debiasing en cursos de PLN.

## Benchmarks y rendimiento

Resultados publicados en la model card (accuracy sobre XNLI en inglés):

| Split | Ejemplos | Accuracy |
|---|---|---|
| XNLI English dev | 2.490 | 87,67 % |
| XNLI English test | 5.010 | 87,31 % |

No se han publicado comparaciones directas con otros modelos en la información disponible. Como referencia contextual no verificada por el autor: BERT-large suele situarse en torno al 86 % en XNLI English y RoBERTa-large por encima del 90 %, por lo que el 87,31 % es competitivo para un GPT-2 XL entrenado una sola época con datos limitados a MultiNLI.

## Requisitos de hardware

- Memoria estimada: unos 6,5 GB en fp32 para el modelo completo (el repositorio ocupa 6,2 GB).
- En GPU es posible usar `model.half()` o autocast bf16, reduciendo la memoria a unos 3,2 GB aproximadamente.
- Cabe sin problemas en GPUs de consumo: cualquier tarjeta con 4 GB de VRAM o más (por ejemplo RTX 3050, RTX 3060 o superiores) puede ejecutarlo en fp16/bf16; en fp32 bastan 8 GB (RTX 3070/4070 o superiores).
- No se requieren GPUs de datacenter (A100/H100) para inferencia; para reentrenar con la configuración descrita (batch size 16, bf16, 1,5 B de parámetros) sí sería recomendable una GPU de 24-40 GB o acumulación de gradiente.
- Despliegue: no es un checkpoint de `transformers`, por lo que no funciona directamente con vLLM, TGI, llama.cpp u Ollama; hay que cargar `model.pt` con el código incluido en el repositorio (`model.py`, `config.py`, `utils.py`) usando PyTorch y `GPT2Tokenizer` de Hugging Face para la tokenización.
- No se dispone de mediciones de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Formato de pesos | Arquitectura | Contexto | XNLI English test | Licencia |
|---|---|---|---|---|---|---|
| Akirayasha/gpt2-xl-nli-sutd-debiased | 1,5 B | state_dict PyTorch (model.pt, fp32) | GPT-2 decodificador | 1.024 | 87,31 % | MIT |
| Akirayasha/gpt2-nli-sutd-baseline | 124 M (GPT-2 small) | state_dict PyTorch | GPT-2 decodificador | 1.024 | no disponible | MIT |
| roberta-large-mnli (Facebook) | 355 M | safetensors / pytorch (transformers) | RoBERTa codificador | 512 | ~90 % (no verificado en la model card) | MIT |
| microsoft/deberta-large-mnli | 400 M | transformers (pytorch) | DeBERTa codificador | 512 | ~90 % (no verificado en la model card) | MIT |

Diferencias clave: los modelos comparables son codificadores entrenados específicamente para clasificación de secuencias y suelen superar a este GPT-2 XL en XNLI, pero la ficha comparada destaca por sus técnicas de debiasing documentadas y su licencia MIT sin restricciones. Los números de RoBERTa y DeBERTa son referencias de la literatura, no datos publicados en la model card.

## Limitaciones y advertencias

- Clasificador especializado en NLI en inglés: no sirve para generación de texto abierta ni para otros idiomas sin reentrenamiento.
- Formato de pesos no estándar: al ser un `state_dict` plano con una implementación propia de GPT-2, no es compatible con `AutoModelForCausalLM`, vLLM, TGI, llama.cpp ni Ollama; la integración requiere usar el código del repositorio.
- Sesgos residuales: la reponderación mitiga, pero no elimina, el atajo de solapamiento léxico; el modelo puede seguir fallando en ejemplos adversariales que alteren agentes, verbos de creencia o cuantificadores.
- Riesgo de alucinación: no aplica en el sentido generativo, pero puede etiquetar erróneamente pares ambiguos; no debe usarse como verificador fáctico único sin supervisión humana.
- Contexto limitado a 1.024 tokens: premisas o hipótesis muy largas pueden desbordar la ventana; no hay datos publicados sobre su comportamiento con entradas truncadas.
- Solo se reportan resultados en XNLI English: el rendimiento en otros dominios (SNLI original, texto médico, legal) no está documentado.
- Licencia MIT sin restricciones de uso comercial, pero al ser un proyecto académico no hay garantías de mantenimiento, soporte ni auditoría de seguridad; cero descargas registradas en el momento de redactar la ficha.
- La etiqueta "contradictory" aparece con una errata en la model card ("contraidctory"); el token real de predicción es `1` (contradiction).

## Enlaces

- Model card: https://huggingface.co/Akirayasha/gpt2-xl-nli-sutd-debiased
- Modelo base: https://huggingface.co/openai-community/gpt2-xl
- Dataset MultiNLI: https://huggingface.co/datasets/nyu-mll/multi_nli
- Dataset XNLI: https://huggingface.co/datasets/facebook/xnli
- Modelo hermano (baseline, GPT-2 small): https://huggingface.co/Akirayasha/gpt2-nli-sutd-baseline
- Modelo hermano (lr 2e-5, GPT-2 small): https://huggingface.co/Akirayasha/gpt2-nli-sutd-lr2e-5
- Modelo hermano (bs16 lr 1e-4, GPT-2 small): https://huggingface.co/Akirayasha/gpt2-nli-sutd-bs16_lr1e-4
- Referencias metodológicas citadas en la model card: Clark et al. 2019 ("Don't Take the Easy Way Out") y Utama et al. 2020, no se proporcionan enlaces directos en la información disponible.
