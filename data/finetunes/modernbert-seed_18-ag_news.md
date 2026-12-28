# finetunes/modernbert-seed_18-ag_news

## Resumen

ModernBERT-seed_18-ag_news es un ajuste fino de `answerdotai/ModernBERT-base` sobre el conjunto de datos `fancyzhx/ag_news` para clasificacion de texto en cuatro categorias (noticias de mundo, deportes, negocios y ciencia/tecnologia). Lo desarrolla el usuario `finetunes` y forma parte de una serie de 20 ejecuciones identicas en datos, hiperparametros y modelo base que solo difieren en la semilla de ajuste fino, con el objetivo explicito de estudiar la variacion entre semillas.

El modelo cuenta con 149.607.940 parametros, arquitectura ModernBERT (encoder transformer con atencion de contexto largo y RoPE), y se distribuye bajo licencia Apache 2.0 en formato safetensors. Es relevante como artefacto de investigacion reproducible: incluye los logits de evaluacion (`eval_logits.npy`) y las embeddings de la capa final (`eval_embeddings.npy`) para todos los ejemplos del split de test, lo que permite analizar la sensibilidad del ajuste fino a la semilla en una tarea de clasificacion estandar.

La tarea resuelta es la clasificacion de noticias en ingless; no es un modelo generativo ni conversacional, sino un clasificador discriminativo de 4 clases con una ventana de contexto de hasta 128 tokens en el procedimiento de entrenamiento documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 149.607.940 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento trunca a max_length 128 |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior via librerias estandar) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `answerdotai/ModernBERT-base` (commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`) con una cabeza de clasificacion lineal para 4 clases sobre el dataset `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`), entrenado en el split `train` y evaluado en `test`. ModernBERT es un encoder transformer con mejoras respecto a BERT clasico, como RoPE y atencion de contexto largo, aunque en este ajuste concreto la longitud maxima se trunca a 128 tokens.

El entrenamiento uso 2 epocas, batch de 32 con acumulacion 1, optimizador AdamW con learning rate 5e-05, weight decay 0.01, scheduler lineal con 6% de warmup y precision bf16. No se realizo seleccion de modelo: se publica el resultado tras la ultima epoca. La semilla de ajuste fino (inicializacion de la cabeza, dropout y orden de datos) es 18. El entrenamiento duro 5,4 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. Se habilitaron algoritmos deterministas; la igualdad bit a bit solo se garantiza en el mismo modelo de GPU y stack de software. El codigo de entrenamiento, config y `uv.lock` estan en la carpeta `training/` del repositorio.

## Capacidades

- Clasificacion de texto en ingles en 4 categorias de noticias (mundo, deportes, negocios, ciencia/tecnologia) mediante la pipeline `text-classification` de transformers.
- Inferencia directa con `pipeline("text-classification", model=...)` y compatibilidad con Text Embeddings Inference y endpoints compatibles.
- No es un modelo generativo: no produce texto libre, no soporta tool calling, ni agentes, ni razonamiento multi-paso.
- No tiene capacidades multilingues (solo `en`).
- No incluye modo thinking, vision ni audio.
- Artefacto de reproducibilidad: incluye logits de evaluacion y embeddings de la capa lineal final para cada ejemplo del split de test, en orden del dataset.

## Casos de uso

- Estudio de variabilidad por semilla: ejecutar los 20 runs de la serie y comparar logits/embeddings para medir la dispersion en accuracy y F1 debida unicamente a la semilla de ajuste fino.
- Linea base en investigacion de clasificacion de noticias: usar el modelo como referencia de accuracy (0,9518) en `ag_news` antes de probar arquitecturas o tecnicas de regularizacion.
- Validacion de pipelines de evaluacion: los ficheros `eval_logits.npy` y `eval_embeddings.npy` permiten comprobar que una implementacion propia reproduce las metricas declaradas (accuracy 0,9518, macro F1 0,9518).
- Clasificacion de titulares y resumenes de noticias en produccion ligera: con 149,6M de parametros y truncado a 128 tokens, es adecuado para enrutar articulos por seccion en un agregador o un sistema de alertas.
- Analisis de incertidumbre mediante logits: al disponer de logits por ejemplo, se puede calibrar temperatura o aplicar tecnicas de deteccion de out-of-distribution sin reentrenar.
- Ensamblado por semillas: combinar las predicciones de los 20 modelos de la serie (ensembling) para reducir varianza en la tarea de 4 clases.
- Pruebas de regresion en CI: fijar este modelo y sus metricas como test de integracion de una libreria de ajuste fino determinista.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Modelo | Dataset / split | Accuracy | Macro F1 |
|---|---|---|---|
| modernbert-seed_18-ag_news | ag_news / test | 0,9518 | 0,9518 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB solo de pesos (149,6M x 4 bytes), mas overhead de activaciones; en bf16/fp16 baja a unos 0,3 GB.
- Entrenamiento documentado en NVIDIA GeForce RTX 5070 Ti (bf16, 5,4 minutos para 2 epocas).
- Cabe holgadamente en GPU consumer de gama media y baja (por ejemplo, RTX 3060, RTX 4060, RTX 5070 Ti) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (pipeline `text-classification`), Text Embeddings Inference, y endpoints compatibles indicados en los tags; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-seed_18-ag_news | 149,6M | no disponible (entrenado a 128 tokens) | Clasificacion 4 clases (ag_news) | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| answerdotai/ModernBERT-base | no disponible en la informacion | no disponible en la informacion | Modelo base (encoder) | no disponible en la informacion | Hugging Face |
| Otros runs de la serie de 20 semillas | 149,6M | no disponible | Clasificacion 4 clases (ag_news) | apache-2.0 | Mismo autor, repo `finetunes` |

No se dispone de datos comparativos de rendimiento con otros clasificadores de `ag_news` en la informacion proporcionada. Las alternativas citadas son el modelo base y los demas runs de la misma serie, no modelos externos comparables.

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); cualquier texto en otro idioma se procesara fuera de distribucion.
- Entrenado y evaluado con truncado a 128 tokens: textos mas largos pierden informacion y pueden degradar la precision.
- Clasificador restringido a 4 clases de `ag_news`; no generaliza a taxonomias distintas sin reajuste.
- Riesgo de alucinacion no aplica como modelo generativo, pero si hay riesgo de sobreconfianza en logits para entradas fuera de dominio; se recomienda calibracion.
- Sesgos: no se documentan analisis de sesgo en la model card; el modelo hereda los sesgos del corpus `ag_news` y de `ModernBERT-base`.
- Licencia Apache 2.0 permite uso comercial, pero la model card no incluye clausulas adicionales ni garantias.
- Metricas declaradas por el autor con `verified: false`; no han sido verificadas por un tercero.
- Reproducibilidad bit a bit solo garantizada en el mismo modelo de GPU (RTX 5070 Ti) y stack de software documentado (Python 3.13.18, torch 2.16.0, transformers 5.27.1, CUDA 13.2).
- El orden de filas de `eval_logits.npy` fue reordenado al orden del split de test tras el entrenamiento; versiones posteriores del codigo de entrenamiento ya guardan en orden de dataset. Tener en cuenta al reproducir.
- Repositorio con 0 descargas y 0 likes; sin evidencia de uso en produccion ni mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_18-ag_news
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
