# Lidor-Mashiach/NLI-DkNN-Mistral-7B-v0.3-MNLI

## Resumen

NLI-DkNN-Mistral-7B-v0.3-MNLI es un modelo de clasificacion de texto derivado de Mistral-7B-v0.3 (7.113.818.112 parametros) y ajustado sobre el corpus MNLI (MultiNLI) para inferencia de lenguaje natural (NLI) en tres clases: entailment, neutral y contradiction. Lo desarrolla Lidor-Mashiach como parte del estudio *Opening the Black Box: Localizing Semantic Inconsistency in NLI Models with Deep k-Nearest Neighbors*, y corresponde a una de las 21 celdas modelo-corpus publicadas para reproducir y extender las mediciones del estudio.

El modelo emplea la arquitectura decoder-only de Mistral-7B-v0.3 con una cabeza de clasificacion de secuencia (AutoModelForSequenceClassification) y se almacena en bfloat16. Su interes no es el rendimiento bruto en NLI, sino servir como sujeto de analisis de interpretabilidad: el estudio utiliza Deep k-Nearest Neighbors para localizar donde dentro del modelo una parafrasis que preserva el significado invierte la respuesta. Es, por tanto, un artefacto de investigacion, no un modelo validado para produccion.

La relevancia actual radica en que expone de forma reproducible un caso concreto de inconsistencia semantica en NLI (91,11% de accuracy en MNLI mismatched) y publica todos los artefactos (pesos, codigo y metadatos) bajo licencia Apache 2.0, lo que facilita la replicacion de estudios de robustez frente a parafrasis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-v0.3) con cabeza de clasificacion de secuencia |
| Parametros totales | 7.113.818.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el entrenamiento uso max_seq_len de 256 |
| Tipos de cuantizacion | no disponible (pesos almacenados en bfloat16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Mistral-7B-v0.3 (Apache 2.0), un transformer decoder-only de 7B parametros descrito en Jiang et al. (2023), y le anade una cabeza de clasificacion de secuencia para tres etiquetas: 0 = entailment, 1 = neutral, 2 = contradiction. El ajuste se realizo sobre nyu-mll/multi_nli con transformers 5.14.1, usando atencion SDPA, precision bfloat16 y el optimizador Adafactor. Los hiperparametros finales provienen de una busqueda Optuna que maximizo la accuracy de validacion sobre un proxy muestreado de los splits de entrenamiento y validacion; la ejecucion final uso el split de entrenamiento completo.

Los ajustes concretos fueron: 2 epocas, batch_size 4, gradient_accumulation_steps 4, learning_rate 1,922e-06, weight_decay 0,01, warmup_ratio 0,0518, label_smoothing_factor 0, adam_beta2 0,999, adam_epsilon 1e-08, max_grad_norm 1, max_seq_len 256, fp16 en modo auto y amp en bf16. La semilla de esta celda es 2134331396, la ultima de las cinco semillas del estudio. Como el decoder no tiene plantilla de pares, el estudio alimenta al modelo premisa, un salto de linea y hipotesis, sin tokens especiales. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Clasificacion de texto en tres clases para NLI: entailment, neutral y contradiction.
- Procesamiento de pares premisa-hipotesis en ingles, concatenados con un salto de linea y sin tokens especiales de plantilla.
- Inferencia por lotes con padding a la derecha (requiere token de pad configurado).
- Integracion con la libreria transformers mediante AutoTokenizer y AutoModelForSequenceClassification.
- Compatibilidad declarada con text-embeddings-inference y endpoints compatibles en el Hub.
- No dispone de generacion de texto libre, tool calling, function calling, capacidades de agente ni razonamiento multi-paso: es un modelo de clasificacion, no un chat model.
- No soporta vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles; no se declaran otros idiomas.

## Casos de uso

- Investigacion en robustez de NLI: el modelo sirve como sujeto experimental para medir como cambia la prediccion cuando se parafrasea la premisa o la hipotesis manteniendo el significado, gracias a que el estudio publica las cinco semillas y el codigo asociado.
- Interpretabilidad con Deep k-Nearest Neighbors: al ser una de las 21 celdas modelo-corpus del estudio, permite reproducir la localizacion de capas o representaciones donde se produce la inconsistencia semantica en una prediccion concreta.
- Replicacion de resultados academicos: con los pesos en bfloat16 y la configuracion de entrenamiento documentada, un investigador puede reentrenar o evaluar la misma celda para comparar con los 91,06% (matched) y 91,11% (mismatched) reportados.
- Analisis de artefactos de anotacion en MNLI: el modelo puede usarse para estudiar hasta que punto su accuracy en MNLI refleja comprension real frente a sesgos del corpus, tal como advierte la propia model card.
- Linea base en experimentos de clasificacion de pares: para tareas de inferencia textual en ingles dentro de un pipeline de investigacion, el modelo ofrece una alternativa de 7B parametros con licencia permisiva y formato safetensors estandar.
- Evaluacion comparativa de tecnicas de explicabilidad: al estar disponible junto a otros modelos del mismo estudio en la coleccion del autor, permite contrastar metodos de analisis sobre un conjunto homogeneo de celdas.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Tarea | Dataset / split | Metrica | Valor |
|---|---|---|---|
| Natural Language Inference (text-classification) | MNLI, validation_mismatched | Accuracy | 0,9111 |
| Natural Language Inference (text-classification) | MNLI, matched (development set) | Accuracy | 0,9106 |

El split mismatched corresponde al conjunto de desarrollo mismatched de MNLI (9.832 ejemplos), ya que MNLI no tiene test set etiquetado publico. El split matched corresponde al conjunto de desarrollo matched (9.815 ejemplos). La model card indica que estos resultados son de una sola semilla (2134331396) y que el estudio reporta resultados sobre las cinco semillas.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 14 GB solo para pesos (7,11B parametros x 2 bytes), mas overhead de activaciones y tokenizador; en la practica se recomienda al menos 16-18 GB para inferencia comoda.
- En cuantizacion de 8 bits: en torno a 7-8 GB de VRAM; en 4 bits: en torno a 4-5 GB (estimaciones basadas en el tamano del modelo; no se documentan cuantizaciones publicadas para esta celda).
- GPU recomendadas: A100, H100 o L40S para inferencia en bfloat16 sin cuantizar; RTX 4090 (24 GB) es suficiente para bfloat16 con batch pequeno.
- GPU de consumo: cabe en RTX 4090 y en GPUs de 16 GB o mas en bfloat16/fp16; en GPUs de 8-12 GB requerira cuantizacion.
- Opciones de despliegue: transformers (metodo documentado en la model card), text-embeddings-inference y endpoints compatibles segun los tags del Hub; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado en la informacion disponible datos comparativos frente a otros modelos de NLI. Como referencia estructural, la tabla siguiente recoge solo los datos confirmados de este modelo y las alternativas no tienen cifras verificadas en la informacion proporcionada:

| Modelo | Parametros | Contexto | Accuracy MNLI mismatched | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NLI-DkNN-Mistral-7B-v0.3-MNLI (este modelo) | 7,11B | no disponible (entrenado con max_seq_len 256) | 91,11% | Apache 2.0 | Hugging Face |
| mistralai/Mistral-7B-v0.3 (modelo base) | 7,11B | no disponible en esta ficha | no aplica (no es NLI) | Apache 2.0 | Hugging Face |
| Otras celdas del estudio (20 modelos adicionales) | no disponible | no disponible | no disponible | no disponible | Coleccion en Hugging Face del autor |

## Limitaciones y advertencias

- Solo lee ingles y se entreno exclusivamente con MNLI; no se declaran otros idiomas ni dominios.
- Los corpus de NLI contienen artefactos de anotacion, por lo que una accuracy alta en MNLI no demuestra comprension robusta; la propia model card lo advierte.
- Este es el modelo de una sola semilla (2134331396); las conclusiones del estudio se apoyan en las cinco semillas, no en esta celda aislada.
- No esta validado para uso en produccion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de predicciones inestables ante parafrasis que preservan el significado, que es precisamente el fenomeno que el estudio mide.
- La longitud de contexto efectiva no esta documentada; el entrenamiento se realizo con max_seq_len 256, por lo que entradas mas largas quedan truncadas.
- La licencia Apache 2.0 permite uso comercial, pero el autor solicita (sin que sean terminos de licencia) citar el paper, dar estrella al repositorio de GitHub y seguir su perfil de Hugging Face.
- El paper asociado aun no tiene conferencia o revista ni enlace de publicacion confirmados; la citacion debe hacerse como miscelanea (BibTeX proporcionado en la model card).
- El modelo no tiene plantilla de pares: usar plantillas de instruccion o tokens especiales puede degradar la clasificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lidor-Mashiach/NLI-DkNN-Mistral-7B-v0.3-MNLI
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Dataset MNLI: https://huggingface.co/datasets/nyu-mll/multi_nli
- Repositorio de codigo del estudio: https://github.com/Lidor-Mashiach/Opening-the-Black-Box-NLI
- Perfil del autor en Hugging Face: https://huggingface.co/Lidor-Mashiach
- Coleccion de todos los modelos del estudio: https://huggingface.co/collections/Lidor-Mashiach/opening-the-black-box-nli-models-6b2994274c9941072a5c4273
- Paper (enlace de publicacion pendiente): *Opening the Black Box: Localizing Semantic Inconsistency in NLI Models with Deep k-Nearest Neighbors*
