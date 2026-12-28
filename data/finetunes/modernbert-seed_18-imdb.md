# finetunes/modernbert-seed_18-imdb

## Resumen

`finetunes/modernbert-seed_18-imdb` es un modelo de clasificación de texto en inglés obtenido al afinar (fine-tuning) el encoder `answerdotai/ModernBERT-base` sobre el conjunto `stanfordnlp/imdb` (dos clases: crítica positiva y negativa). Lo publica el usuario `finetunes` como una de las 20 ejecuciones idénticas en datos, hiperparámetros y modelo base, que solo difieren en la semilla de afinado (en este caso, la semilla 18), con el objetivo de estudiar la variación entre semillas.

El modelo cuenta con 149.606.402 parámetros y un tamaño de repositorio de 0,6 GB, con pesos en `safetensors`. Alcanza una exactitud de 0,9577 y un macro F1 de 0,9577 en la partición `test` de IMDB, según los resultados declarados en su model-index (no verificados). Se publica bajo licencia Apache 2.0 y es relevante como referencia reproducible para analizar la estabilidad del ajuste fino en tareas de clasificación binaria de reseñas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atencion de contexto largo), segun el modelo base `answerdotai/ModernBERT-base` |
| Parametros totales | 149.606.402 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | Entrenamiento con `max_length` 512 (truncado); longitud nativa de contexto del modelo base: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos completos en `safetensors`) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo se basa en `answerdotai/ModernBERT-base` (commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`), un encoder transformer de la familia ModernBERT, y añade una cabeza de clasificacion lineal para dos clases. El ajuste fino se realizo sobre `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`), usando la particion `train` para entrenamiento y `test` para evaluacion, con truncado a 512 tokens.

Hiperparametros: 2 epocas, batch 8 con acumulacion de 2, optimizador AdamW con tasa de aprendizaje 5e-05, weight decay 0.01, planificador lineal con 6% de warmup y precision bf16. No se realizo seleccion de modelo por validacion: se publica el modelo tras la ultima epoca. El entrenamiento duro 5,3 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. La semilla de fine-tuning (inicializacion de la cabeza, dropout y orden de datos) fue 18. Se habilitaron algoritmos deterministas, con la advertencia de que la igualdad bit a bit solo es esperable en el mismo modelo de GPU y pila de software. El codigo de entrenamiento completo, la configuracion y `uv.lock` estan en la carpeta `training/` del repositorio.

## Capacidades

- Clasificacion binaria de texto en ingles (sentimiento positivo/negativo en resenas), mediante `pipeline("text-classification")` de `transformers`.
- Generacion de logits por ejemplo: el repositorio incluye `eval_logits.npy` con los logits de cada ejemplo de `test` en orden del dataset.
- Representaciones de la capa previa a la clasificacion: `eval_embeddings.npy` (float16) con la entrada de la capa lineal final para los mismos ejemplos.
- Compatibilidad con Text Embeddings Inference (`text-embeddings-inference`) y con endpoints compatibles, segun las etiquetas del repositorio.
- Reproducibilidad completa: semillas registradas, versiones exactas de paquetes (transformers 5.27.1, torch 2.16.0, accelerate 1.16.0, datasets 5.2.0, numpy 2.5.5, scikit-learn 1.10.0, huggingface-hub 2.8.0) y commit del repositorio (`a7a435d982a734732e9a7c268fb509f26012785d`).
- No dispone de generacion de texto libre, tool calling, agentes, vision ni otras modalidades.

## Casos de uso

- Analisis de sentimiento en resenas de productos: el modelo clasifica directamente resenas en ingles (truncadas a 512 tokens) con exactitud declarada de 0,9577 en IMDB, lo que lo hace idoneo para paneles de opinion o seguimiento de valoraciones.
- Estudio de variabilidad entre semillas: al ser una de 20 ejecuciones identicas salvo por la semilla, sirve como punto de comparacion en experimentos sobre reproducibilidad del ajuste fino.
- Control de calidad de revisiones automaticas: clasificar comentarios de usuarios en positivos y negativos para enrutar incidencias o priorizar revisiones manuales.
- Filtrado de corpus en ingles: etiquetar documentos como positivos o negativos segun un criterio aprendido de IMDB para construir subconjuntos tematicos o de polaridad.
- Extraccion de caracteristicas: usar `eval_embeddings.npy` o ejecutar el encoder para obtener representaciones de 149 M de parametros en tareas de similitud o clustering en ingles.
- Validacion de pipelines reproducibles: el repositorio incluye codigo de entrenamiento, config, versiones bloqueadas (`uv.lock`) y logits de evaluacion, lo que facilita auditar el proceso y detectar desviaciones con respecto al resultado de referencia.
- Docencia y experimentacion: con 149 M de parametros y un entrenamiento de 5,3 minutos en una GPU de consumo, es un ejemplo practico para ensenar ajuste fino deterministico y evaluacion con `scikit-learn`.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| stanfordnlp/imdb | test | accuracy | 0,9577 |
| stanfordnlp/imdb | test | macro F1 | 0,9577 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,6-1,2 GB en fp16/bf16 para 149,6 M de parametros, mas la memoria de activaciones segun la longitud de secuencia (hasta 512 tokens).
- GPU recomendadas para inferencia: cualquier GPU de consumo con al menos 4 GB de VRAM es suficiente; para entrenamiento se uso una NVIDIA GeForce RTX 5070 Ti (5,3 minutos para 2 epocas).
- Cabe en GPU de consumo: si, practicamente en cualquier GPU de consumo actual (RTX 3060, RTX 4060, RTX 4090, etc.) y tambien en CPU.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, Text Embeddings Inference (etiqueta `text-embeddings-inference` en el repo) y endpoints compatibles. No se indica soporte especifico de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metrica en IMDB (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/modernbert-seed_18-imdb | 149.606.402 | 512 (truncado en entrenamiento) | accuracy 0,9577; macro F1 0,9577 | apache-2.0 | Hugging Face (`finetunes/modernbert-seed_18-imdb`) |
| answerdotai/ModernBERT-base | modelo base (parametros no indicados en la informacion) | no disponible | sin cabeza de clasificacion; no disponible | no disponible en la informacion | Hugging Face (`answerdotai/ModernBERT-base`) |
| Otras semillas de la misma serie (`modernbert-seed_*-imdb`) | 149.606.402 (misma base) | 512 (truncado) | no disponible en la informacion | apache-2.0 (segun el patron del repo) | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse solo con resenas de cine en ingles de IMDB, el comportamiento fuera de ese dominio no esta garantizado.
- Riesgo de alucinacion: no aplica en sentido generativo (es un clasificador), pero las etiquetas pueden ser erroneas en textos ambiguos, sarcasticos o fuera de distribucion; la exactitud declarada es 0,9577, con aproximadamente un 4,2 % de errores en test.
- Limitaciones de contexto e idioma: solo ingles (`language: en`) y truncado a 512 tokens; las resenas mas largas se recortan y pueden perder la parte final del texto.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial con atribucion y conservacion del aviso de licencia; el modelo base `answerdotai/ModernBERT-base` tiene su propia licencia que debe consultarse.
- Caveat de produccion: los resultados del model-index estan marcados como `verified: false`; la igualdad bit a bit solo se espera con la misma GPU (RTX 5070 Ti) y pila de software exacta; no se realizo seleccion de modelo por validacion (se publica la ultima epoca); el archivo `eval_logits.npy` fue reordenado al orden del split `test` invirtiendo el `LengthGroupedSampler` sembrado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_18-imdb
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Codigo de entrenamiento: carpeta `training/` del repositorio del modelo (https://huggingface.co/finetunes/modernbert-seed_18-imdb/tree/main/training)
- Commit del repositorio: `a7a435d982a734732e9a7c268fb509f26012785d`
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la busqueda web.
