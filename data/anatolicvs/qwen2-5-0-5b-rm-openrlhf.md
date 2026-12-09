# anatolicvs/qwen2.5-0.5b-rm-openrlhf

## Resumen

`anatolicvs/qwen2.5-0.5b-rm-openrlhf` es un modelo de recompensa (reward model) construido por el autor anatolicvs a partir de `Qwen/Qwen2.5-0.5B-Instruct`. Su funcion es puntuar una conversacion formada por una pregunta de usuario y una respuesta del asistente: a mayor puntuacion, mejor se ajusta la respuesta a las preferencias aprendidas. Se emplea como pieza central en pipelines de RLHF, concretamente como la recompensa que guia el entrenamiento del modelo `anatolicvs/qwen2.5-0.5b-rlhf-openrlhf`.

Tecnicamente es un transformer decoder-only de Qwen2 con 494 millones de parametros, adaptado a clasificacion de secuencias mediante la clase `Qwen2ForSequenceClassification` con una unica etiqueta. Se ha entrenado con la perdida Bradley-Terry de OpenRLHF sobre 30.000 pares de preferencia del dataset UltraFeedback binarizado, en una sola epoca y con un coste computacional muy bajo (16,1 minutos en 2 x NVIDIA L40S).

Su relevancia es fundamentalmente didactica: forma parte de una leccion de RLHF del repositorio intelligentmachinevision. El propio autor advierte que su precision en pares retenidos es del 74 %, por debajo de alternativas mas grandes, y que debe usarse para comprender el comportamiento de los reward models, no como unica recompensa de un sistema real. La licencia Apache-2.0 y su tamano reducido lo hacen accesible para experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) adaptado a clasificacion de secuencias con una etiqueta |
| Parametros totales | 494.033.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (respuestas de entrenamiento de hasta 1.024 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor usa float32 en los ejemplos) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only de Qwen2 con 494 millones de parametros, y se reconfigura como cabecera de clasificacion de una sola salida mediante `Qwen2ForSequenceClassification`. La puntuacion se lee en el ultimo token de la secuencia, que corresponde al token `<|im_end|>` del template de chat de Qwen aplicado a la respuesta del asistente, sin el salto de linea final. Los pesos exportados conservan el layout `model.*` y `score.weight` de OpenRLHF; el autor solo modifico `architectures`, `id2label` y `label2id` en `config.json`.

El entrenamiento utiliza la perdida Bradley-Terry de OpenRLHF sobre 30.000 pares de preferencia del dataset `HuggingFaceH4/ultrafeedback_binarized`, cuyas etiquetas provienen de valoraciones de GPT-4 (Cui et al., 2023). Se realizo una sola epoca: 234 pasos de 128 pares, tasa de aprendizaje 9e-6 y respuestas de como maximo 1.024 tokens. El coste fue de 16,1 minutos en 2 x NVIDIA L40S (job de Slurm 26185727). El autor valido la exportacion comparando las puntuaciones de 16 respuestas retenidas en float32 sobre CPU entre la carpeta publicada con transformers estandar y el modelo original con la clase de OpenRLHF, registrando la mayor diferencia en `openrlhf_record.json`. La normalizacion de la puntuacion (media y desviacion tipica en `config.json`) se aplica en OpenRLHF cuando `--reward.normalize_enable` esta activo.

## Capacidades

- Puntuacion de respuestas: asigna una puntuacion escalar a un par pregunta-respuesta segun las preferencias aprendidas, con mayor valor para respuestas mejor valoradas.
- Clasificacion de secuencias: se carga con `AutoModelForSequenceClassification` y devuelve un unico logit por muestra.
- Integracion en RLHF: disenado para actuar como reward model en pipelines de OpenRLHF, incluida la normalizacion de recompensas.
- Procesamiento por lotes: admite batches con padding a la derecha, leyendo el ultimo token que no sea de padding.
- Idioma: entrenado y evaluado en ingles; no se documenta soporte multilingue.
- No soporta tool calling, agentes, vision ni audio: es exclusivamente un modelo de recompensa, no un modelo generativo de proposito general.

## Casos de uso

- Aprendizaje de RLHF: sirve como reward model en un pipeline de OpenRLHF para entrenar un modelo de politica, como en el caso de `qwen2.5-0.5b-rlhf-openrlhf`; su tamano permite iterar rapidamente en experimentos.
- Docencia y formacion: permite estudiar el comportamiento de un reward model Bradley-Terry, la normalizacion de recompensas y el efecto de la precision en pares retenidos sin coste elevado.
- Filtrado de respuestas sinteticas: puntuar grandes lotes de respuestas generadas y descartar las de menor puntuacion antes de usarlas en fine-tuning supervisado.
- Evaluacion comparativa de candidatos: dado un prompt y varias respuestas, ordenarlas por puntuacion para seleccionar la mejor en tareas de generacion controlada.
- Prototipado de pipelines de alineamiento: validar la infraestructura de recompensas (formato de chat, padding, normalizacion) antes de sustituir el modelo por uno mayor.
- Experimentos academicos reproducibles: su entrenamiento corto y su licencia permisiva facilitan replicar resultados y comparar variantes de perdida o de datos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision en pares retenidos (1.621 pares de `test_prefs` sin solapamiento de prompts con `train_prefs`) | 0,737 (intervalo bootstrap del 95 %: 0,716 a 0,758; los empates cuentan 0,5) |
| Comparacion: Skywork-Reward-V2-Qwen3-1.7B | 0,800 |
| Comparacion: OpenAssistant DeBERTa-v3-large-v2 | 0,614 |
| Media de puntuaciones en respuestas retenidas | 1,40 |
| Desviacion tipica de puntuaciones en respuestas retenidas | 1,32 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, lo cual es coherente con la naturaleza del modelo: es un reward model, no un modelo generativo evaluable con esas pruebas.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32, aproximadamente 2 GB para los pesos (494 M de parametros); en float16 o bfloat16, alrededor de 1 GB. El autor ejecuta los ejemplos en float32 sobre CPU.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el entrenamiento se realizo en 2 x NVIDIA L40S.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: transformers estandar (`AutoModelForSequenceClassification`), OpenRLHF para integracion en pipelines de RLHF y text-embeddings-inference segun los tags del repositorio. No se documenta soporte para vLLM, llama.cpp ni Ollama, al no ser un modelo generativo.
- Latencia y throughput: no disponible; el unico dato de rendimiento es el tiempo de entrenamiento (16,1 minutos en 2 x L40S).

## Comparativa con modelos similares

| Modelo | Parametros | Precision en pares retenidos | Licencia | Disponibilidad |
|---|---|---|---|---|
| `anatolicvs/qwen2.5-0.5b-rm-openrlhf` | 494 M | 0,737 | Apache-2.0 | Hugging Face |
| Skywork-Reward-V2-Qwen3-1.7B | 1,7 B (aproximado) | 0,800 | no disponible en la informacion | Hugging Face |
| OpenAssistant DeBERTa-v3-large-v2 | no disponible en la informacion | 0,614 | no disponible en la informacion | Hugging Face |

La comparacion se limita a la metrica de precision en pares retenidos reportada por el autor; no se dispone de datos de contexto, cuantizacion ni rendimiento generativo para las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Precision limitada: solo acierta el 74 % de las etiquetas de preferencia retenidas, por debajo de reward models mas grandes; el autor recomienda explicitamente no usarlo como unica recompensa de un sistema real.
- Sesgo de los datos: las etiquetas provienen de valoraciones de GPT-4 sobre UltraFeedback, por lo que hereda los sesgos y preferencias del anotador automatico.
- Idioma: solo se documenta ingles; su comportamiento en castellano u otros idiomas no esta validado.
- Formato estricto de entrada: requiere el template de chat de Qwen con el token `<|im_end|>` final sin salto de linea; desviarse de ese formato puede alterar la puntuacion.
- Puntuacion sin normalizar: el valor es crudo y debe normalizarse con `mean` y `std` de `config.json` para usarse en RLHF con OpenRLHF.
- Naturaleza no generativa: no produce texto; no debe emplearse como modelo de chat ni de generacion de codigo.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base y los datos tienen sus propias condiciones (base Apache-2.0, datos MIT); conviene revisarlas antes de un despliegue en produccion.
- Madurez: el repositorio registra cero descargas y cero likes en el momento de la consulta, por lo que carece de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anatolicvs/qwen2.5-0.5b-rm-openrlhf
- Modelo de politica entrenado con esta recompensa: https://huggingface.co/anatolicvs/qwen2.5-0.5b-rlhf-openrlhf
- Leccion de RLHF en el repositorio intelligentmachinevision: https://github.com/anatolicvs/intelligentmachinevision/blob/main/reinforcement_learning/openrlhf/README.md
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- OpenRLHF (paper): https://arxiv.org/abs/2405.11143
- InstructGPT (paper): https://arxiv.org/abs/2203.02155
- UltraFeedback (paper): https://arxiv.org/abs/2310.01377
