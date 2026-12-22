# Lidor-Mashiach/NLI-DkNN-DeBERTa-large-SNLI

## Resumen

NLI-DkNN-DeBERTa-large-SNLI es un modelo de clasificacion de inferencia en lenguaje natural (NLI) en tres clases —entailment, neutral y contradiction— obtenido mediante fine-tuning de microsoft/deberta-large sobre el corpus SNLI. Lo publica Lidor Mashiach como parte del estudio *Opening the Black Box: Localizing Semantic Inconsistency in NLI Models with Deep k-Nearest Neighbors*, que analiza donde falla internamente un modelo de NLI cuando una parafrasis que conserva el significado invierte la prediccion.

El modelo tiene 406.215.683 parametros y se distribuye en formato safetensors con pesos en float32 (repo de 1,6 GB). Es una de las 21 celdas modelo-corpus del estudio y corresponde a la semilla 2134331396, la ultima de las cinco semillas evaluadas. Su relevancia es fundamentalmente metodologica: sirve para reproducir y extender las mediciones de robustez e interpretabilidad del trabajo, no como componente listo para produccion.

Es un modelo solo para ingles, entrenado exclusivamente con SNLI, con una ventana de 128 tokens usada en entrenamiento. La model card declara explicitamente que no esta validado para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-large (transformer encoder con attention disentangled), fine-tuning para clasificacion de secuencias |
| Parametros totales | 406.215.683 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max_seq_len usado en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos almacenados en float32) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT (la del modelo base); el corpus SNLI es CC BY-SA 4.0 |
| Formato de pesos | safetensors |
| Modelo base | microsoft/deberta-large |
| Dataset de entrenamiento | stanfordnlp/snli |
| Semilla | 2134331396 |
| Libreria | transformers 5.14.1 |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

El modelo parte de DeBERTa-large (He, Liu, Gao y Chen, 2021), un encoder de 400M de parametros con mecanismo de atencion disentangled que separa el contenido de las palabras de sus posiciones relativas. Sobre esa base se anade una cabeza de clasificacion de secuencias con tres etiquetas: 0 = entailment, 1 = neutral, 2 = contradiction.

El fine-tuning se realizo sobre el split completo de entrenamiento de SNLI. Los hiperparametros provienen de una busqueda con Optuna que maximizaba la accuracy de validacion sobre un subconjunto proxy de los splits de entrenamiento y validacion. La ejecucion final uso: 2 epocas, batch_size 16, gradient_accumulation_steps 4, learning_rate 9,789e-06, weight_decay 0,1, warmup_ratio 0,1533, label_smoothing_factor 0, adam_beta2 0,999, adam_epsilon 1e-08, max_grad_norm 1, max_seq_len 128, fp16 en modo auto y amp en fp32. Los pesos se almacenan en float32.

La innovacion del trabajo no esta en la arquitectura del modelo, sino en el metodo Deep k-Nearest Neighbors (DkNN) aplicado sobre el para localizar, capa a capa, donde se produce la inconsistencia semantica cuando una parafrasis fiel al significado original cambia la etiqueta predicha. El modelo es, por tanto, un artefacto de reproducibilidad de ese diagnostico.

## Capacidades

- Clasificacion de pares (premisa, hipotesis) en tres clases: entailment, neutral y contradiction.
- Inferencia en lenguaje natural en ingles, con entrada de hasta 128 tokens.
- Analisis de robustez frente a parafrasis: el modelo se usa como sujeto de las mediciones de consistencia semantica del estudio.
- Interpretabilidad mediante DkNN: permite extraer representaciones intermedias por capa para localizar donde diverge la prediccion ante una parafrasis.
- No soporta generacion de texto, tool calling, function calling, agentes, razonamiento multi-paso ni vision.
- No dispone de modo de razonamiento ni etiquetas think.
- Multilingue: no; solo ingles.

## Casos de uso

- Reproduccion del estudio: cargar el modelo con la semilla 2134331396 y ejecutar la evaluacion DkNN sobre SNLI para replicar las mediciones de localizacion de inconsistencias semanticas del paper.
- Extension del analisis de robustez: generar parafrasis controladas de premisas e hipotesis de SNLI y medir la tasa de cambio de etiqueta respecto al par original, usando este modelo como una de las celdas comparadas.
- Baseline de NLI en investigacion academica: obtener una referencia de accuracy en SNLI (92,97% en test) para contrastar con arquitecturas mas recientes o con modelos multilingues.
- Analisis de artefactos de anotacion: estudiar que pares de SNLI se resuelven por sesgos del corpus y no por comprension real, aprovechando que el modelo esta entrenado exclusivamente con SNLI.
- Docencia y experimentacion en interpretabilidad: usar las representaciones por capa de DeBERTa-large fine-tuneado como ejemplo practico de diagnostico interno de un clasificador.
- Comparacion entre semillas: combinar esta semilla con las otras cuatro del estudio para cuantificar la varianza de la accuracy y de las metricas de consistencia.
- No es adecuado para clasificacion de pares en produccion, moderacion de contenido, sistemas de preguntas y respuestas ni para datos fuera del dominio de SNLI.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por el Hub):

| Split | Origen de la lectura | Ejemplos | Accuracy |
|---|---|---:|---:|
| Validacion | conjunto de desarrollo | 9.842 | 93,76% |
| Test | conjunto de test | 9.824 | 92,97% |

La metrica de test figura como `verified: false` en el model-index. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 1,6 GB solo para pesos, mas activaciones y overhead; en la practica, entre 2 y 3 GB para batches pequenos con secuencias de 128 tokens.
- En fp16/bf16: alrededor de 0,8 GB de pesos, con un pico total estimado de 1,5 a 2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; cabe en RTX 3060, RTX 4060, RTX 4090, A100 y H100. En consumer GPU de gama media y baja no hay problema de memoria.
- Despliegue: compatible con transformers (`AutoModelForSequenceClassification`), y por formato safetensors es convertible a ONNX o a GGUF para llama.cpp/Ollama si se necesita inferencia en CPU. Tambien es desplegable con TGI y vLLM, aunque el modelo es pequeno y no aprovecha las optimizaciones de serving de LLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Con 406M de parametros y secuencias de 128 tokens, se espera inferencia en decenas de milisegundos por ejemplo en GPU moderna, pero no hay mediciones publicadas.
- Consumo en disco: 1,6 GB para el repositorio completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SNLI test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NLI-DkNN-DeBERTa-large-SNLI | 406M | 128 tokens | 92,97% | MIT | Hugging Face, repo de 1,6 GB |
| microsoft/deberta-large (base) | ~400M | 512 tokens | no aplica (sin fine-tuning NLI) | MIT | Hugging Face |
| Modelos NLI tipo RoBERTa-large fine-tuneados en SNLI/MNLI | ~355M | 512 tokens | no disponible en la informacion proporcionada | MIT (RoBERTa) | Hugging Face |
| Modelos NLI de tipo encoder pequeno (p. ej. DistilBERT) | ~66M | 512 tokens | no disponible en la informacion proporcionada | Apache 2.0 (DistilBERT) | Hugging Face |

La comparativa se limita al modelo base y a categorias generales, porque la informacion proporcionada no incluye resultados de benchmarks de los modelos alternativos. La diferencia clave frente al base es el fine-tuning en SNLI y la ventana reducida a 128 tokens; frente a alternativas de la misma categoria, el valor diferencial es la integracion en un estudio de interpretabilidad con DkNN y la publicacion de las cinco semillas.

## Limitaciones y advertencias

- Solo ingles: no procesa otros idiomas.
- Entrenado exclusivamente con SNLI; no se ha validado en MNLI, XNLI ni otros corpus NLI.
- Ventana de contexto de 128 tokens, insuficiente para premisas o hipotesis largas.
- Los corpus NLI contienen artefactos de anotacion; una accuracy alta en SNLI no demuestra comprension robusta, y el propio estudio mide esa brecha.
- Corresponde a una sola semilla (2134331396); las conclusiones del estudio se apoyan en las cinco semillas, no en este modelo aislado.
- No validado para uso en produccion, segun la model card.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si el riesgo de predicciones sobreconfiadas en pares fuera de distribucion.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al heredar el corpus SNLI, arrastra los sesgos de anotacion de ese dataset.
- Licencia MIT para los pesos; el corpus SNLI es CC BY-SA 4.0, lo que puede afectar a la redistribucion de datos derivados.
- Las peticiones de citar el paper, dar estrella al repositorio y seguir al autor son solicitudes, no condiciones de licencia.
- El paper no tiene conferencia o revista ni enlace de publicacion asignados todavia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lidor-Mashiach/NLI-DkNN-DeBERTa-large-SNLI
- Repositorio de codigo, metodo y resultados: https://github.com/Lidor-Mashiach/Opening-the-Black-Box-NLI
- Perfil del autor en Hugging Face: https://huggingface.co/Lidor-Mashiach
- Coleccion con todos los modelos del estudio: https://huggingface.co/collections/Lidor-Mashiach/opening-the-black-box-nli-models-6b2994274c9941072a5c4273
- Modelo base: https://huggingface.co/microsoft/deberta-large
- Dataset SNLI: https://huggingface.co/datasets/stanfordnlp/snli
- Paper: *Opening the Black Box: Localizing Semantic Inconsistency in NLI Models with Deep k-Nearest Neighbors* (enlace de publicacion pendiente de actualizacion)
