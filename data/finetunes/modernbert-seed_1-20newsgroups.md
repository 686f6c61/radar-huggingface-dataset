# finetunes/modernbert-seed_1-20newsgroups

## Resumen

modernbert-seed_1-20newsgroups es un ajuste fino (fine-tuning) de `answerdotai/ModernBERT-base` para clasificacion de texto en 20 clases, entrenado sobre la particion `train` del dataset `SetFit/20_newsgroups` y evaluado sobre `test`. Lo publica el usuario `finetunes` bajo licencia Apache 2.0, en formato safetensors y compatible con la libreria `transformers`.

Se trata de una de 20 ejecuciones del mismo experimento: mismo modelo base, mismos datos y mismos hiperparametros, variando unicamente la semilla de ajuste (en este caso, `seed-1`). Su proposito no es ofrecer el mejor clasificador posible, sino servir como pieza de un estudio controlado de la variabilidad entre semillas. Para ello publica, ademas de los pesos, los logits de evaluacion (`eval_logits.npy`) y las embeddings de entrada de la capa lineal final (`eval_embeddings.npy`, en float16) para todos los ejemplos de `test`.

El modelo tiene 149.620.244 parametros, un repo de 0,6 GB, usa ModernBERT con ventana de 512 tokens y esta pensado exclusivamente para ingles. Su relevancia practica es doble: por un lado, referencia reproducible del impacto de la semilla en una tarea de clasificacion multiclase; por otro, artefacto de diagnostico para analisis de ensamble, calibracion y estabilidad de decisiones en clasificacion de noticias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atencion rotaria, base) |
| Parametros totales | 149.620.244 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length usado en entrenamiento y evaluacion, con truncado) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones publicadas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` (commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`), un encoder tipo BERT modernizado, al que se añade una cabeza de clasificacion lineal para 20 clases. Se entrena sobre `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`), particion `train`, con evaluacion en `test`. La configuracion es: longitud maxima 512 con truncado, 4 epocas, batch 8 con 2 pasos de acumulacion, AdamW con learning rate 5e-05, weight decay 0.01, schedule lineal con 6% de warmup y precision bf16. No hay seleccion de modelo: se publica el checkpoint tras la ultima epoca.

El ajuste es completamente reproducible: la unica semilla que controla es `seed-1`, que afecta a la inicializacion de la cabeza clasificadora, al dropout y al orden de los datos. Se habilitaron algoritmos deterministas, por lo que la igualdad bit a bit solo se garantiza en la misma GPU y stack de software. El entrenamiento completo tardo 3,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, con Python 3.13.18, `transformers` 5.27.1, `torch` 2.16.0, `datasets` 5.2.0, `accelerate` 1.16.0, `scikit-learn` 1.10.0, `numpy` 2.5.5 y `huggingface-hub` 2.8.0. El codigo de entrenamiento, la configuracion y el `uv.lock` estan en el directorio `training/` del repositorio (commit del repo `a7a435d982a734732e9a7c268fb509f26012785d`). Nota tecnica: con `train_sampling_strategy: group_by_length`, `transformers` 5 agrupa tambien los lotes de evaluacion por longitud, de modo que `eval_logits.npy` se reordeno al orden del split de test invirtiendo el `LengthGroupedSampler` con semilla; su accuracy frente a las etiquetas coincide con `metrics.json`.

## Capacidades

- Clasificacion de texto multiclase en 20 categorias de noticias (dataset 20 newsgroups).
- Clasificacion de secuencias de hasta 512 tokens con truncado del resto.
- Inferencia directa con `pipeline("text-classification")` y soporte de `text-embeddings-inference` y endpoints compatibles.
- Extraccion de representaciones del penultimo nivel (entrada de la capa lineal final), documentada mediante `eval_embeddings.npy`.
- Salida de logits por ejemplo para analisis de calibracion, confianza y ensamblado entre semillas (`eval_logits.npy`).
- No incluye tool calling, function calling, modo de razonamiento explicito, vision, audio ni capacidades de generacion de texto libre.
- Multilingue: no, solo ingles.

## Casos de uso

- Estudio de variabilidad por semilla: comparar los logits de `seed-1` con los de las otras 19 ejecuciones del repositorio para cuantificar desviacion de predicciones, acuerdo inter-semilla y regiones de inestabilidad.
- Ensamblado de modelos baratos: promediar logits de las 20 semillas para medir si reduce la varianza y mejora la accuracy y el macro F1 respecto a un ajuste unico.
- Clasificacion de tickets o noticias internas en categorias fijas de 20 clases en ingles, siempre que el dominio se parezca a textos de newsgroups; con 149,6 M de parametros y 512 tokens de entrada, la inferencia es de bajo coste en CPU o GPU pequena.
- Banco de pruebas de pipelines de evaluacion: el modelo, sus metricas y sus artefactos (logits y embeddings) permiten validar herramientas de evaluacion y reordenado de lotes antes de usar modelos mayores.
- Calibracion y umbrales de confianza: al disponer de logits por ejemplo, se pueden ajustar температурное масштабирование o umbrales de rechazo y comprobar su transferencia entre semillas.
- Deteccion de duplicados y similitud semantica: usar las embeddings de la ultima capa como representacion para agrupar documentos con `scikit-learn` o FAISS, en tareas exploratorias sobre el corpus 20 newsgroups.
- Reproduccion cientifica y auditoria: reentrenar el modelo en 3,7 minutos sobre una GPU consumer y comparar bit a bit en el mismo stack de software para validar experimentos o control de versiones.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`), tarea `text-classification`, dataset `SetFit/20_newsgroups`, split `test`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,7278 |
| Macro F1 | 0,7181 |

No se han publicado en la informacion disponible resultados adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada en FP32: alrededor de 0,6 GB solo de pesos (149,6 M de parametros) mas activaciones; con bf16/fp16 la huella de pesos baja a unos 0,3 GB.
- Cabe holgadamente en cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 3060, GTX 1660 Super, RTX 4060, RTX 4090) y tambien en CPU para lotes pequenos.
- El autor lo entreno en una NVIDIA GeForce RTX 5070 Ti; en ese hardware el ajuste completo (4 epocas) tardo 3,7 minutos.
- GPUs de centro de datos (A100, H100, L4) son sobredimensionadas para este tamano y solo tienen sentido para evaluacion masiva en paralelo.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, `text-embeddings-inference` (etiqueta presente en el modelo), endpoints compatibles, y exportacion a ONNX o cuantizacion a int8 con herramientas estandar si se necesita CPU. No se documenta integracion con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (20news test) | Licencia | Notas |
|---|---|---|---|---|---|
| modernbert-seed_1-20newsgroups | 149,6 M | 512 | 0,7278 (macro F1 0,7181) | Apache 2.0 | Una de 20 semillas del mismo experimento |
| ModernBERT-base sin ajustar | ~149 M | 8192 en modelo base | no disponible | Apache 2.0 | Requiere fine-tuning para clasificacion; el ajuste usa 512 tokens |
| Otras semillas `modernbert-seed_*` del mismo autor | 149,6 M | 512 | no disponible en esta ficha | Apache 2.0 | Misma receta; comparables directamente por logits |

No se dispone de resultados de referencia de otros clasificadores (BERT-base, RoBERTa, DeBERTa) en la informacion proporcionada para esta misma particion y semilla, por lo que no se incluyen cifras comparativas.

## Limitaciones y advertencias

- Es un artefacto experimental de reproducibilidad: se publica el checkpoint de la ultima epoca sin seleccion por validacion, por lo que no es el mejor modelo posible de la tarea.
- Solo soporta ingles; cualquier texto en otro idioma degrada la precision.
- Longitud maxima efectiva de 512 tokens con truncado; documentos largos pierden informacion final.
- La salida esta restringida a las 20 clases del dataset 20 newsgroups; aplicado a otros dominios o taxonomias dara predicciones sin sentido.
- Riesgo de alucinacion no aplica en sentido generativo (no produce texto libre), pero si hay riesgo de clasificaciones erroneas con alta confianza; usar logits y calibracion.
- Sesgos heredados del modelo base y de la distribucion de 20 newsgroups (fragmentos de foros de los anos 90, tematicas de EE. UU.).
- Reproductibilidad condicionada: la igualdad bit a bit solo se garantiza con la misma GPU y stack de software documentado; cambios de version o hardware pueden variar los resultados.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo no esta respaldada por validacion externa; conviene evaluarlo en datos propios antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_1-20newsgroups
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
