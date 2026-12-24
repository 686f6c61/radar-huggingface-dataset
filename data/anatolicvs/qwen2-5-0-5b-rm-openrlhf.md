# anatolicvs/qwen2.5-0.5b-rm-openrlhf

## Resumen

`anatolicvs/qwen2.5-0.5b-rm-openrlhf` es un modelo de recompensa (reward model) de 494 millones de parametros, derivado de `Qwen/Qwen2.5-0.5B-Instruct` mediante ajuste con la perdida Bradley-Terry implementada en OpenRLHF. Su funcion es puntuar pares conversacionales formados por una pregunta del usuario y una respuesta del asistente: a mayor puntuacion, mejor valoracion implicita segun los pares de preferencia con los que fue entrenado. Estructura la salida mediante la clase `Qwen2ForSequenceClassification`, con una unica etiqueta escalar que se lee en el ultimo token de la secuencia.

El modelo fue entrenado sobre 30.000 pares de preferencia del conjunto `HuggingFaceH4/ultrafeedback_binarized` durante una epoca, en 234 pasos de 128 pares, con tasa de aprendizaje 9e-6 y respuestas de hasta 1.024 tokens. En los 1.621 pares de validacion retenidos alcanza una precision de pareja de 0,737 (intervalo bootstrap del 95 %: 0,716 a 0,758). Es relevante como pieza educativa y reproducible del flujo RLHF: forma parte de la leccion de OpenRLHF del repositorio `intelligentmachinevision` y es el modelo de recompensa que el autor usa en su variante de chat tras RLHF.

No es un modelo generativo: no responde preguntas ni produce texto, sino que asigna una puntuacion bruta a una conversacion ya existente. Se distribuye bajo licencia Apache-2.0, en pesos safetensors compatibles con la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 con cabeza de clasificacion de secuencia (`Qwen2ForSequenceClassification`, 1 etiqueta) |
| Parametros totales | 494.033.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con respuestas de hasta 1.024 tokens) |
| Tipos de cuantizacion | no disponible como cuantizaciones publicadas; los pesos safetensors pueden cargarse en float32, float16 o bfloat16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 1,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B-Instruct`, un transformer Qwen2 de 494 millones de parametros, y le sustituye la cabeza de generacion por una cabeza de clasificacion de una etiqueta. OpenRLHF guarda los pesos con `architectures: ["RewardModel"]` y nombres `model.*` y `score.weight`; el autor documento que la unica modificacion para exportar a `transformers` consistio en cambiar `architectures`, `id2label` y `label2id` en `config.json`, lo que equivale al esquema de `Qwen2ForSequenceClassification`. La verificacion consistio en puntuar 16 respuestas retenidas en float32 sobre CPU con ambas implementaciones; el archivo `openrlhf_record.json` recoge la mayor diferencia observada.

El entrenamiento se realizo con el framework OpenRLHF y su perdida Bradley-Terry: el modelo aprende a ordenar pares (respuesta preferida, respuesta rechazada) asignando una puntuacion mayor a la primera. Se uso el conjunto `HuggingFaceH4/ultrafeedback_binarized`, cuyas etiquetas de preferencia provienen de valoraciones de GPT-4 (Cui et al., 2023). Se realizo una epoca sobre 30.000 pares, en 234 pasos de 128 pares, con tasa de aprendizaje 9e-6, en 2 x NVIDIA L40S en 16,1 minutos (trabajo de Slurm 26185727).

## Capacidades

- Puntuacion de respuestas en formato chat: recibe una conversacion con plantilla Qwen y devuelve un logit escalar en el ultimo token.
- Modelo de recompensa para RLHF y DPO: la puntuacion sirve como objetivo de recompensa en entrenamiento con PPO, REINFORCE++ o como referencia.
- Clasificacion de pares de preferencia: puede usarse para elegir entre dos respuestas comparando sus logits.
- Entrada en ingles, segun la metadatos de idioma del modelo.
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles, segun las etiquetas del Hub.
- No genera texto, no tiene modo thinking, no soporta tool calling ni vision ni audio.

## Casos de uso

- Entrenamiento RLHF con OpenRLHF: el modelo actua como funcion de recompensa durante PPO sobre un modelo de chat, normalizando los logits con `mean` y `std` (1,40 y 1,32 respectivamente) cuando `--reward.normalize_enable` esta activo.
- Aprendizaje y ensenanza de RLHF: la cardinalidad reducida del modelo (0,5B) y el tiempo de entrenamiento (16 minutos en 2 L40S) lo hacen adecuado para demostraciones docentes y replicaciones en un notebook de Colab.
- Seleccion de respuestas (best-of-N): dado un prompt y varias candidatas del generador, se puntuan todas con el modelo y se elige la de mayor logit, siempre que la penalizacion por sobreoptimizacion sea aceptable.
- Evaluacion automatica de asistentes en ingles: se puede usar como metrica complementaria de calidad de respuesta en pipelines de desarrollo mas rapido que una evaluacion humana.
- Filtrado de datos sinteticos: puntuar pares generados y descartar los que caen por debajo de un umbral, con la advertencia de que la precision de pareja es de 0,737.
- Investigacion sobre fallos de reward models: el autor lo plantea explicitly como modelo para estudiar el comportamiento de un reward model, no como unico componente de recompensa de un sistema real.
- Base para experimentos de robustez y hacking de recompensas: al ser pequeno y de entrenamiento publico, reproduce rapidamente y permite comparar agresiones adversariales en un entorno controlado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision de pareja (pares retenidos) | 0,737 (IC 95 % bootstrap: 0,716-0,758; empate cuenta 0,5) |
| Pares retenidos | 1.621 pares de `test_prefs` cuyos prompts no aparecen en `train_prefs` |
| Media de puntuaciones en respuestas retenidas | 1,40 |
| Desviacion tipica de puntuaciones | 1,32 |
| Skywork-Reward-V2-Qwen3-1.7B en los mismos pares | 0,800 |
| OpenAssistant DeBERTa-v3-large-v2 en los mismos pares | 0,614 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar para este modelo en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB en float32 (494 M de parametros), aproximadamente 0,5 GB en float16 o bfloat16; el tamano del repo en el Hub es de 1,0 GB.
- GPU recomendadas: NVIDIA L40S fue la usada en entrenamiento; para inferencia es suficiente una GPU consumer.
- Cabe en cualquier GPU consumer actual (RTX 3060, RTX 4090, etc.) y en CPU en float32, como verifico el autor en la comprobacion de exportacion.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`, `text-embeddings-inference`, endpoints compatibles del Hub; OpenRLHF carga el formato nativo `RewardModel`.
- Latencia y throughput: no disponible como cifra publicada; el entrenamiento completo (230 pasos de 128 pares) se realizo en 16,1 minutos con 2 x L40S, dato que puede servir de referencia para estimar costo de inferencia por lote.
- Restriccion de uso: con lotes, hay que hacer padding a la derecha; la cabeza lee el ultimo token que no sea de padding.

## Comparativa con modelos similares

| Modelo | Parametros | Precision de pareja (pares retenidos del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `anatolicvs/qwen2.5-0.5b-rm-openrlhf` | 494 M | 0,737 | Apache-2.0 | Hugging Face Hub y Kaggle |
| Skywork-Reward-V2-Qwen3-1.7B | no disponible | 0,800 | no disponible | Hugging Face Hub |
| OpenAssistant DeBERTa-v3-large-v2 | no disponible | 0,614 | no disponible | Hugging Face Hub |

No hay datos de contexto maximo ni de parametros totales para las dos alternativas en la informacion proporcionada; la comparativa se limita a la metrica reportada por el autor en los mismos 1.621 pares.

## Limitaciones y advertencias

- Precisión media: el modelo coincide con las etiquetas de preferencia retenidas solo en el 73,7 % de los pares, ocho puntos por debajo de Skywork-Reward-V2-Qwen3-1.7B; el autor lo desaconseja como unica recompensa de un sistema real.
- Riesgo de sobreoptimizacion: la puntuacion es un logit bruto; usada directamente como recompensa sin normalizacion ni penalizacion puede incentivar patrones que explotan el modelo.
- Sesgo heredado de los datos: las etiquetas provienen de valoraciones de GPT-4 sobre UltraFeedback, lo que introduce los sesgos de ese anotador.
- Idioma: solo se ha entrenado y anotado para ingles; no hay garantia de calidad en castellano u otros idiomas.
- Eso no es un modelo generativo: no responde preguntas; su uso requiere pegarlo a un generador entrenado contra el.
- Entrada restringida: hay que alimentarlo con el formato exacto de plantilla Qwen, incluyendo el token de fin de turno del asistente y sin el ultimo salto de linea, tal y como se uso en entrenamiento; desviarse de este formato degrada la puntuacion.
- Licencia comercial: Apache-2.0 permite uso comercial; el conjunto de datos subyacente tambien es MIT, pero las evaluaciones subsiguientes del modelo generado tras RLHF no han sido validadas por el autor mas alla del entorno de laboratorio.
- Contexto: se entreno con respuestas de hasta 1.024 tokens; el comportamiento con secuencias mas largas no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anatolicvs/qwen2.5-0.5b-rm-openrlhf
- Mismos archivos en Kaggle: https://www.kaggle.com/models/aytacozkan/qwen2-5-0-5b-rm-openrlhf
- Leccion y codigo: https://github.com/anatolicvs/intelligentmachinevision/tree/main/reinforcement_learning/openrlhf
- Notebook de Colab: https://colab.research.google.com/github/anatolicvs/intelligentmachinevision/blob/main/reinforcement_learning/openrlhf/kaggle/qwen_rlhf_openrlhf.ipynb
- Modelo de chat tras RLHF que lo usa: https://huggingface.co/anatolicvs/qwen2.5-0.5b-rlhf-openrlhf
- Comparativa de DPO, PPO y REINFORCE++: https://huggingface.co/anatolicvs/qwen2.5-0.5b-openrlhf-policies
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Conjunto de datos: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- OpenRLHF (arXiv 2405.11143): https://arxiv.org/abs/2405.11143
- InstructGPT (arXiv 2203.02155): https://arxiv.org/abs/2203.02155
- UltraFeedback (arXiv 2310.01377): https://arxiv.org/abs/2310.01377
