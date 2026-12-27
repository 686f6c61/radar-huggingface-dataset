# finetunes/multiberts-seed_6-20newsgroups

## Resumen

multiberts-seed_6-20newsgroups es un modelo de clasificacion de texto en ingles obtenido al ajustar (fine-tuning) el checkpoint `google/multiberts-seed_6`, un BERT-base preentrenado con la semilla 6 del proyecto MultiBERTs de Google, sobre el conjunto de datos `SetFit/20_newsgroups` (20 clases de grupos de noticias). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones, donde la ejecucion `k` usa la semilla de preentrenamiento `k` y la semilla de ajuste `k`, de modo que las diferencias entre ejecuciones provienen tanto del preentrenamiento como del procedimiento de ajuste.

El modelo tiene 109.497.620 parametros y una arquitectura transformer encoder de tipo BERT con 512 tokens de longitud maxima de entrada. Su proposito principal no es la produccion, sino el estudio de la variabilidad entre semillas (seed-to-seed variation): permite cuantificar cuanto cambian las metricas de una misma tarea segun la aleatoriedad del preentrenamiento y del ajuste. Es relevante ahora porque la comunidad investigadora necesita replicas controladas y artefactos verificables (logits y embeddings de evaluacion) para analizar la reproducibilidad de los modelos de lenguaje pequenos.

El repositorio incluye, ademas de los pesos, los ficheros `eval_logits.npy` (logits de todos los ejemplos de test en orden del dataset) y `eval_embeddings.npy` en float16 (entrada de la capa lineal final para esos mismos ejemplos), lo que facilita analisis posteriores sin necesidad de reejecutar la inferencia. La licencia es Apache 2.0. Su uso esta limitado al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (modelo base `google/multiberts-seed_6`) |
| Parametros totales | 109.497.620 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens (truncado, `max_length` 512) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, presumiblemente fp32/bf16 no especificado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer de tipo BERT (BERT-base con 12 capas y dimension oculta 768, segun corresponde a la familia MultiBERTs) sobre el que se anade una cabeza de clasificacion lineal para 20 clases. El preentrenamiento proviene de `google/multiberts-seed_6` (commit `fe06acd33aecd0a25facb1b397a64cfcaf74c9ea`), uno de los checkpoints de MultiBERTs, un conjunto de modelos BERT-base entrenados con distintas semillas para estudiar la estabilidad del preentrenamiento.

El ajuste se realizo sobre `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`), entrenando con la particion `train` y evaluando en `test`. Hiperparametros: `max_length` 512 con truncado, 4 epocas, batch de 8 con 2 pasos de acumulacion (batch efectivo 16), AdamW con learning rate 2e-5, weight decay 0.01, planificador lineal con 6% de warmup y precision bf16. No hubo seleccion de modelo: se publica el checkpoint tras la ultima epoca. El entrenamiento completo duro 2,5 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, bajo Python 3.13.18 y `transformers` 5.27.1.

Un detalle tecnico relevante: `transformers` 5 sustituye la activacion GELU del modelo por el kernel del Hub `kernels-community/activation` (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), que coincide bit a bit con `torch.nn.functional.gelu` en la pasada forward pero difiere en gradiente hasta ~1e-6 en float32. La reproducibilidad bit a bit exige el mismo kernel; con `USE_HUB_KERNELS=0` los resultados varian ligeramente. Asimismo, `eval_logits.npy` se reordeno al orden del split de test invirtiendo el `LengthGroupedSampler` sembrado, ya que el muestreo `group_by_length` agrupa tambien los lotes de evaluacion por longitud. La ejecucion usa la semilla 6 tanto en preentrenamiento como en ajuste (inicializacion de la cabeza, dropout y orden de datos) y se ejecuto con algoritmos deterministas activados; la igualdad bit a bit solo se espera con la misma GPU y pila de software.

## Capacidades

- Clasificacion de texto multietiqueta sobre 20 categorias de noticias (clasificacion single-label de una de las 20 clases de 20newsgroups).
- Generacion de logits y embeddings de la ultima capa oculta para analisis de representaciones.
- Inferencia directa mediante `transformers` `pipeline("text-classification")` y compatibilidad con Text Embeddings Inference (tag `text-embeddings-inference`).
- Endpoints compatibles con la API de Hugging Face (`endpoints_compatible`).
- Analisis de variabilidad entre semillas y reproducibilidad experimental (proposito declarado de la serie).
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento; es un encoder de clasificacion.
- No es multilingue: solo ingles.

## Casos de uso

- Estudio de reproducibilidad y variabilidad entre semillas: el modelo es una de 20 ejecuciones con semilla distinta (preentrenamiento y ajuste), ideal para medir la dispersion de accuracy y macro F1 imputable a la aleatoriedad. Se compararia el rendimiento de las 20 variantes sobre la misma particion `test`.
- Analisis de embeddings y logits sin reejecutar el modelo: al publicarse `eval_logits.npy` y `eval_embeddings.npy` (float16), los investigadores pueden entrenar clasificadores lineales, estudiar calibracion o aplicar tecnicas de interpretabilidad sobre representaciones ya extraidas.
- Clasificacion de documentos tematicos en ingles como linea base: util como baseline rapido (accuracy 0.71 en test) frente a modelos mayores o arquitecturas mas recientes en tareas de clasificacion de noticias y foros.
- Enrutamiento de contenido y etiquetado de corpus: en pipelines de gestion de documentacion en ingles (foros tecnicos, articulos) puede asignarse una categoria tematica aproximada antes de un filtrado o indizacion posteriores.
- Validacion de metodologias de evaluacion: el fichero de logits permite recalcular metricas, analizar errores por clase o comprobar el efecto de distintos umbrales sin volver a inferir.
- Referencia para ajuste fino de bajo coste: el ajuste completo tardo 2,5 minutos en una GPU de consumo (RTX 5070 Ti), lo que lo convierte en una receta practica de punto de partida para quien desee replicar el ajuste con otra semilla o dataset.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`) sobre el split `test` de `SetFit/20_newsgroups`:

| Tarea | Dataset (split) | Metrica | Valor |
|---|---|---|---|
| Text classification | 20newsgroups (`test`) | Accuracy | 0.7100 |
| Text classification | 20newsgroups (`test`) | Macro F1 | 0.6977 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,44 GB en fp32 (109,5 M de parametros), ~0,22 GB en fp16/bf16; el repositorio ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM; el entrenamiento documentado se ejecuto en una NVIDIA GeForce RTX 5070 Ti (compatible CUDA 13.2).
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4070, RTX 4090, e incluso integradas), y en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` (pipeline text-classification), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles de Hugging Face; llama.cpp/Ollama y vLLM no estan documentados para este modelo en la informacion disponible.
- Latencia y throughput: no disponibles de forma explicita; como referencia, el ajuste de 4 epocas con batch efectivo 16 tardo 2,5 minutos en una RTX 5070 Ti, pero no se publican mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en 20newsgroups | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multiberts-seed_6-20newsgroups | 109,5 M | 512 tokens | Accuracy 0,7100 / Macro F1 0,6977 | Apache 2.0 | Hugging Face |
| google/multiberts-seed_6 | 109,5 M aprox. | 512 tokens | No disponible (modelo base sin ajuste) | Apache 2.0 | Hugging Face |
| Otras 19 ejecuciones de la serie `finetunes` (semillas 1-20) | 109,5 M | 512 tokens | No disponible en esta informacion | Apache 2.0 | Hugging Face (presumiblemente) |
| BERT-base-uncased ajustado a 20newsgroups | 110 M aprox. | 512 tokens | No disponible en esta informacion | Apache 2.0 | Ampliamente disponible |

La comparativa con otros modelos ajustados a 20newsgroups no se puede completar con datos verificados en la informacion proporcionada; el punto de referencia mas directo es el propio modelo base sin ajuste y las demas semillas de la serie.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgo; hereda los sesgos del corpus de preentrenamiento de MultiBERTs y del dataset 20newsgroups, predominantemente textos en ingles de la decada de 1990.
- Riesgo de alucinacion: no aplica generacion libre, pero la salida es una distribucion sobre 20 clases fija; la asignacion puede ser incorrecta con confianza alta (accuracy 0,71 implica ~29% de errores).
- Limitaciones de idioma y contexto: solo ingles; entradas truncadas a 512 tokens, por lo que textos mas largos pierden informacion.
- Sin seleccion de modelo: se publica el checkpoint de la ultima epoca, no el mejor segun validacion, por lo que el rendimiento puede no ser optimo.
- Sensibilidad numerica: el uso del kernel GELU del Hub en `transformers` 5 introduce diferencias de gradiente (~1e-6 en float32) y la reproducibilidad bit a bit solo se garantiza con la misma GPU y pila de software; con `USE_HUB_KERNELS=0` los resultados varian.
- Uso comercial: la licencia Apache 2.0 lo permite sin restricciones de atribucion, pero el dataset de entrenamiento es un corpus de noticias de origen academico y la utilidad comercial del modelo es limitada al ser un encoder de clasificacion de 20 categorias especificas.
- Rendimiento modesto: accuracy 0,71 y macro F1 0,6977 no compensan la baja disponibilidad de descargas (0) ni la ausencia de verificacion independiente de los resultados; debe validarse antes de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_6-20newsgroups
- Modelo base `google/multiberts-seed_6`: https://huggingface.co/google/multiberts-seed_6
- Dataset `SetFit/20_newsgroups`: https://huggingface.co/datasets/SetFit/20_newsgroups
- Kernel GELU `kernels-community/activation`: https://huggingface.co/kernels-community/activation
