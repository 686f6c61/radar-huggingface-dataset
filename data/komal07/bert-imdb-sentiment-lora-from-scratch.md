# KOMAL07/bert-imdb-sentiment-lora-from-scratch

## Resumen

`KOMAL07/bert-imdb-sentiment-lora-from-scratch` es un ajuste fino de `google-bert/bert-base-uncased` para clasificacion binaria de sentimiento (positivo/negativo) sobre resenas de peliculas del dataset IMDB. Lo relevante del artefacto no es el modelo en si, sino el metodo: el autor implementa LoRA y rsLoRA desde cero en PyTorch, sin utilizar la libreria PEFT, incluyendo la logica de escalado y de fusion (merge) del adaptador en los pesos base.

El modelo resultante es un `BertForSequenceClassification` estandar con dos etiquetas de salida. Se distribuyen dos checkpoints: uno con solo los pesos del adaptador LoRA y otro con el adaptador ya fusionado en los pesos base, de forma que puede cargarse con `transformers` sin codigo personalizado. El repositorio ocupa 0,4 GB y la licencia es MIT.

Con 110 millones de parametros y una ventana maxima de 512 tokens, es un modelo pequeno y especializado, pensado para tareas de clasificacion de texto en ingles, no para generacion. Alcanza un 93,30 % de accuracy en el split de test de IMDB, partiendo de un baseline congelado del 51,18 %, lo que confirma que el adaptador aprende la tarea de forma efectiva y que la fusion de pesos es correcta (los resultados del adaptador y del modelo fusionado coinciden exactamente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base), clasificacion con cabeza lineal de 2 clases |
| Parametros totales | 110 millones (bert-base-uncased) mas parametros del adaptador LoRA |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible en el repositorio principal; existe una variante QLoRA 4-bit (NF4) en un repo relacionado |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador y modelo fusionado) |

## Arquitectura y entrenamiento

La base es `bert-base-uncased`, un transformer encoder de 12 capas y 110 millones de parametros con tokenizador WordPiece en minusculas. Sobre el se aplica un adaptador LoRA con rango 8 y alpha 8, con escalado rsLoRA activado, dropout de 0,1 y sin adaptar los sesgos. Los modulos objetivo son query, key, value, dense y word_embeddings; el clasificador se entrena de forma completa. La implementacion de las capas LoRA, del factor de escalado rsLoRA y de la logica de merge es propia del autor, escrita en PyTorch sin PEFT.

El entrenamiento se realiza sobre `stanfordnlp/imdb` durante 3 epocas (4.689 pasos), con batch size 16, learning rate 3e-5 con schedule coseno y 100 pasos de warmup, weight decay 0,001, optimizador AdamW, longitud maxima de 512 tokens, precision mixta fp16, gradient checkpointing y clipping de gradiente a 1,0. La semilla es fija (42) para reproducibilidad. No se menciona uso de RLHF ni DPO, algo esperable en una tarea de clasificacion supervisada.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en resenas de texto en ingles.
- Salida de logits por clase, convertibles a probabilidades con softmax.
- Procesamiento de textos de hasta 512 tokens.
- Checkpoint fusionado cargable directamente con `AutoModelForSequenceClassification` de `transformers`, sin dependencias de LoRA.
- Checkpoint de adaptador separado para reutilizar o inspeccionar la implementacion LoRA.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.
- No dispone de capacidades multilingues mas alla del vocabulario de bert-base-uncased.

## Casos de uso

- Analisis de sentimiento de resenas de productos o peliculas en ingles: el modelo esta entrenado especificamente sobre IMDB y ofrece un 93,30 % de accuracy en ese dominio, por lo que es adecuado para clasificar opiniones de usuarios con dos polaridades.
- Moderacion de comentarios: puede etiquetar rapidamente comentarios como positivos o negativos para priorizar revision humana o activar flujos automaticos, con la ventaja de que el checkpoint fusionado se despliega como un BERT estandar.
- Enriquecimiento de datasets: clasificar grandes volumenes de resenas para construir etiquetas de sentimiento antes de un analisis posterior, aprovechando el bajo coste de inferencia de un modelo de 110 millones de parametros.
- Base para experimentos de LoRA: sirve como referencia reproducible (semilla fija, hiperparametros documentados) para comparar implementaciones propias de LoRA/rsLoRA frente a PEFT.
- Clasificacion en entornos con recursos limitados: al ser un modelo pequeno, puede ejecutarse en CPU o en GPUs de gama baja para tareas de batch.
- Estudio de fusion de adaptadores: el repositorio demuestra con datos que el merge de pesos reproduce exactamente el rendimiento del adaptador, util para validar pipelines de despliegue que fusionan LoRA en los pesos base.

## Benchmarks y rendimiento

Resultados publicados por el autor en el split de test de IMDB (25.000 resenas):

| Modelo | Accuracy | Loss |
|---|---|---|
| Baseline (BERT congelado, cabeza sin entrenar) | 51,18 % | 0,6915 |
| LoRA fine-tuned | 93,30 % | 0,2262 |
| Fusionado en pesos base (merged) | 93,30 % | 0,2262 |
| Variante QLoRA 4-bit (repo relacionado) | 92,72 % | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 para el modelo completo (110 M de parametros, aproximadamente 440 MB de pesos) mas el overhead del runtime; en fp16, alrededor de 220 MB.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GTX 1660 son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: `transformers` con PyTorch (via oficial documentada), ONNX Runtime, TorchScript, o servicios de inferencia como Hugging Face Inference Endpoints. No se documenta soporte de vLLM, llama.cpp ni Ollama, al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy IMDB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KOMAL07/bert-imdb-sentiment-lora-from-scratch | 110 M (+ LoRA) | 512 | 93,30 % | MIT | Hugging Face |
| KOMAL07/bert-imdb-sentiment-qlora-from-scratch | 110 M (+ QLoRA 4-bit) | 512 | 92,72 % | no disponible | Hugging Face |
| bert-base-uncased (sin ajustar) | 110 M | 512 | 51,18 % (baseline congelado) | Apache 2.0 | Hugging Face |
| Modelos de sentimiento basados en RoBERTa o DeBERTa | 125 M - 435 M | 512 | no disponible en esta busqueda | variable | Hugging Face |

La comparacion con alternativas de la misma categoria (clasificadores de sentimiento en ingles) no dispone de cifras verificadas en la informacion proporcionada; los modelos tipo RoBERTa o DeBERTa suelen superar a BERT-base en GLUE, pero no se aportan numeros concretos para IMDB en este contexto.

## Limitaciones y advertencias

- Entrenado exclusivamente con resenas de peliculas en ingles; puede degradarse en otros dominios (redes sociales, soporte tecnico, texto formal) o con jerga y errores ortograficos.
- Solo dos etiquetas (positivo/negativo); no hay clase neutral ni granularidad de intensidad.
- Evaluado unicamente en el split de test de IMDB; no hay validacion cruzada ni evaluacion out-of-domain publicada.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de sobreconfianza en textos ambiguos o sarcasticos.
- Sesgos heredados de bert-base-uncased y del corpus IMDB (predominio de resenas cinematograficas, posibles sesgos demograficos y de dominio).
- Licencia MIT permite uso comercial, pero el modelo base `bert-base-uncased` tiene su propia licencia (Apache 2.0) que conviene revisar al redistribuir.
- El checkpoint del adaptador requiere el codigo LoRA propio del autor para cargarse; solo el checkpoint fusionado es plug-and-play con `transformers`.
- Sin mantenimiento ni descargas registradas (0 descargas, 0 likes en el momento de la consulta); no hay garantia de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KOMAL07/bert-imdb-sentiment-lora-from-scratch
- Codigo de la implementacion LoRA: https://github.com/MUPPALLA2003/LoRA
- Variante QLoRA 4-bit: https://huggingface.co/KOMAL07/bert-imdb-sentiment-qlora-from-scratch
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Paper LoRA (Hu et al., 2021): https://arxiv.org/abs/2106.09685
- Paper rsLoRA (Kalajdzievski, 2023): https://arxiv.org/abs/2312.03732
