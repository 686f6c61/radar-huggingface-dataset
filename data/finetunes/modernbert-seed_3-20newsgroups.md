# finetunes/modernbert-seed_3-20newsgroups

## Resumen

`modernbert-seed_3-20newsgroups` es un modelo de clasificacion de texto en ingles obtenido al ajustar `answerdotai/ModernBERT-base` sobre el conjunto de datos `SetFit/20_newsgroups`, que contiene 20 categorias de grupos de noticias Usenet. Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones con la misma arquitectura, datos e hiperparametros que solo difieren en la semilla de ajuste fino (en este caso, la semilla 3). El proposito declarado no es ofrecer un clasificador de produccion, sino servir de material reproducible para estudiar la variacion entre semillas.

El modelo parte de ModernBERT-base, un transformer de tipo encoder con 149 620 244 parametros de pesos completos, licencia Apache 2.0 y ventana de 512 tokens aplicada durante el entrenamiento (con truncado). Sobre el split de test de 20 newsgroups alcanza una exactitud de 0,7272 y un F1 macro de 0,7185 segun los resultados declarados por el autor. Resulta relevante ahora porque ModernBERT es una de las bases encoder mas recientes para tareas de comprension y clasificacion, y esta ficha documenta una referencia concreta de ajuste reproducible con semilla fijada, logits y embeddings publicados por ejemplo.

El repositorio ocupa 0,6 GB e incluye los pesos en formato safetensors, la configuracion de entrenamiento, el codigo de ajuste, `metrics.json`, `eval_logits.npy` (logits de todos los ejemplos de test en orden del conjunto de datos) y `eval_embeddings.npy` en float16 (entrada de la capa lineal final para esos mismos ejemplos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base) con cabeza de clasificacion lineal |
| Parametros totales | 149 620 244 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens durante el ajuste (truncado); la longitud maxima nativa de la base no se indica en la informacion disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors en bf16/fp32 segun el estandar del Hub; no hay variantes GGUF ni cuantizadas documentadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT en su variante base, con una cabeza de clasificacion lineal para 20 clases. El ajuste fino se realizo con `max_length` de 512 con truncado, 4 epocas, tamano de lote 8 con 2 pasos de acumulacion (lote efectivo 16), optimizador AdamW con tasa de aprendizaje 5e-05, decaimiento de pesos 0,01, planificador lineal con 6 % de calentamiento y precision bf16. No se aplico seleccion de modelo: se publica el estado tras la ultima epoca. El tiempo de entrenamiento fue de 3,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2, lo que indica que el ajuste completo cabe holgadamente en una GPU de consumo.

La reproducibilidad es el eje del experimento. Se fija la semilla de ajuste fino en 3, que controla la inicializacion de la cabeza clasificadora, el dropout y el orden de los datos. El autor indica que se habilitaron algoritmos deterministas y que la igualdad bit a bit solo cabe esperar en la misma GPU y con el mismo stack de software; documenta versiones exactas de `accelerate` (1.16.0), `datasets` (5.2.0), `huggingface-hub` (2.8.0), `numpy` (2.5.5), `scikit-learn` (1.10.0), `torch` (2.16.0) y `transformers` (5.27.1), ademas de `uv.lock`. Con `train_sampling_strategy: group_by_length`, `transformers` 5 tambien agrupa los lotes de evaluacion por longitud, de modo que los logits de evaluacion se guardaron inicialmente en el orden del sampler; el archivo publicado se reordeno al orden del split de test invirtiendo el `LengthGroupedSampler` con semilla, y su exactitud coincide con la de `metrics.json`.

## Capacidades

- Clasificacion de texto en ingles en 20 categorias de grupos de noticias (por ejemplo, espacio, deportes, politica, informatica), mediante la tarea `text-classification`.
- Inferencia directa con `transformers.pipeline("text-classification")`, con salida de etiqueta y puntuacion.
- Extraccion de representaciones: los embeddings publicados permiten analisis de separabilidad y de margen de la cabeza lineal.
- Analisis de variacion entre semillas al compararse con las otras 19 ejecuciones de la serie.
- No se documenta soporte de tool calling, function calling, capacidades de agente, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: solo ingles; no hay informacion sobre rendimiento en otros idiomas.
- Compatible con Text Embeddings Inference y con endpoints (etiquetas `text-embeddings-inference` y `endpoints_compatible`).

## Casos de uso

- Estudio de reproducibilidad y varianza entre semillas: el modelo sirve como una de las 20 muestras de la serie; comparando los logits guardados en `eval_logits.npy` frente a los de las demas semillas se mide cuanto cambia la frontera de decision solo por el sorteo de inicializacion y orden de datos.
- Analisis de calibracion y error por clase: con una exactitud de 0,7272 y un F1 macro de 0,7185, el desfase entre ambas metricas indica clases con peor rendimiento; los logits por ejemplo permiten construir matrices de confusion, curvas de fiabilidad y estudio de umbrales sin volver a inferir.
- Linea base de clasificacion en proyectos de investigacion: para experimentos sobre tecnicas de ajuste (cambio de hiperparametros, regularizacion, perdida) se usa esta ejecucion como punto de partida fijado, con credito de tiempo inferior a 4 minutos en una GPU de consumo.
- Demostracion docente de flujos de Hugging Face: el repositorio incluye codigo, configuracion y `uv.lock`, por lo que sirve para ensenar como fijar commits de modelo base y de conjunto de datos, semillas y versiones de librerias.
- Clasificacion rapida de documentos cortos en ingles en entornos con recursos limitados: al ser un encoder de 149,6 M de parametros y 0,6 GB en disco, puede ejecutarse en CPU o en GPU de gama media para prototipos de enrutado de textos hacia categorias tematicas.
- Extraccion de embeddings para analisis exploratorio: `eval_embeddings.npy` (float16) permite estudiar la estructura del espacio de representaciones de la penultima capa y construir visualizaciones o agrupamientos sin coste de computo adicional.
- Referencia en pipelines de integracion continua de modelos: la reproducibilidad documentada (commit del repo, versiones exactas, hardware) permite incorporarlo como caso de prueba que verifica que un cambio en el entorno no altera las metricas esperadas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados por el Hub):

| Conjunto de datos | Split | Metrica | Valor |
|---|---|---|---|
| SetFit/20_newsgroups | test | Accuracy | 0,7272 |
| SetFit/20_newsgroups | test | Macro F1 | 0,7185 |

No se han publicado otros resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni comparaciones oficiales con otros modelos).

## Requisitos de hardware

- VRAM estimada para inferencia: para un encoder de 149,6 M de parametros, aproximadamente 0,6 GB en fp32, unos 0,3 GB en bf16/fp16 y menos de 0,2 GB en cuantizacion de 8 bits, mas la memoria activacion para secuencias de hasta 512 tokens (dependiente del tamano de lote). No se ha publicado una medicion de VRAM en la informacion disponible.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el autor ajusto fino el modelo en una NVIDIA GeForce RTX 5070 Ti en 3,7 minutos, por lo que tarjetas como RTX 4090, A100 o H100 lo ejecutan con margen amplio.
- Cabe en GPU de consumo: si; el ajuste completo se realizo en una RTX 5070 Ti y la inferencia es viable en GPU de gama media-baja (por ejemplo, series RTX 3060/4060) o incluso en CPU.
- Opciones de despliegue: `transformers` (libreria declarada), pipeline de `text-classification`, Text Embeddings Inference (etiqueta `text-embeddings-inference`) y endpoints compatibles. No se documentan variantes GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles; no se publican medidas de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento en 20 newsgroups (test) | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-seed_3-20newsgroups | 149 620 244 | 512 tokens (truncado en ajuste) | Apache 2.0 | Accuracy 0,7272; macro F1 0,7185 | Hugging Face (finetunes) |
| ModernBERT-base sin ajustar | 149 620 244 | No disponible en esta ficha | Apache 2.0 (segun la base citada) | No disponible | Hugging Face (answerdotai) |
| Otras ejecuciones de la serie `finetunes` (semillas distintas) | 149 620 244 | 512 tokens (truncado en ajuste) | Apache 2.0 | No disponible en esta informacion | Hugging Face |
| Clasificadores clasicos sobre 20 newsgroups (SVM, Naive Bayes) | No aplica | No aplica | Variable | No disponible en esta informacion | Librerias de aprendizaje automatico |

No se dispone de datos comparativos de rendimiento con alternativas encoder de la misma categoria en la informacion proporcionada; las filas sin numeros deben interpretarse como referencia estructural, no como comparacion medida.

## Limitaciones y advertencias

- Variabilidad entre semillas: este modelo es una de 20 ejecuciones que solo difieren en la semilla de ajuste; su rendimiento no debe tomarse como el del mejor ajuste posible ni como un valor estable, ya que las metricas pueden oscilar entre semillas.
- Sin seleccion de modelo: se publica el estado tras la ultima epoca, sin validacion ni criterio de parada temprana, lo que puede dejar el ajuste en un punto no optimo.
- Contexto limitado a 512 tokens con truncado: los documentos mas largos pierden informacion; no se documenta si la base soporta ventanas mayores.
- Idioma: solo ingles; no hay evaluacion en otros idiomas y su uso fuera del ingles no esta respaldado.
- Clases y dominio acotados: las 20 clases de 20 newsgroups son de Usenet, por lo que la transferencia directa a otros dominios (correo, soporte, noticias actuales) no esta validada.
- Riesgo de alucinacion bajo en clasificacion, pero riesgo de errores de etiquetado relevantes: alrededor del 27 % de los ejemplos de test se clasifican mal segun los datos publicados.
- Sesgos: no se documenta analisis de sesgos; el conjunto 20 newsgroups contiene textos historicos de Usenet con sesgos tematicos y de estilo.
- Licencia Apache 2.0: permite uso comercial y modificacion siempre que se preserve el aviso de licencia y las atribuciones; no se indican restricciones adicionales en la model card.
- Reproducibilidad condicionada: la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software documentado; en otros entornos las metricas pueden variar ligeramente.
- Uso previsto: el autor lo plantea para estudiar variacion entre semillas, no como modelo de produccion; no hay evaluacion en tareas fuera de 20 newsgroups.
- Advertencia sobre archivos auxiliares: `eval_logits.npy` esta en orden del split de test tras reordenar; si se usan versiones posteriores del codigo de entrenamiento, el orden puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_3-20newsgroups
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Conjunto de datos: https://huggingface.co/datasets/SetFit/20_newsgroups
- Codigo y configuracion de entrenamiento: carpeta `training/` dentro del repositorio del modelo
- Paper de ModernBERT: no disponible en la informacion proporcionada
- Blog o demo: no disponible en la informacion proporcionada
