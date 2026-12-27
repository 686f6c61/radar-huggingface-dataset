# finetunes/modernbert-seed_14-20newsgroups

## Resumen

modernbert-seed_14-20newsgroups es un modelo de clasificacion de texto en ingles obtenido al afinar answerdotai/ModernBERT-base sobre el conjunto de datos SetFit/20_newsgroups, que contiene 20 categorias de grupos de noticias. Lo publica el usuario finetunes y forma parte de una serie de 20 ejecuciones identicas en datos, hiperparametros y modelo base que solo difieren en la semilla de afinamiento (en este caso, la semilla 14). Su proposito principal es estudiar la variacion entre semillas en tareas de clasificacion de texto.

El modelo tiene 149.620.244 parametros (ModernBERT-base, arquitectura transformer encoder con atencion rotatoria y atencion local/global alternada), una longitud maxima de entrada de 512 tokens y se distribuye en formato safetensors bajo licencia Apache 2.0. El repositorio ocupa 0.6 GB e incluye, ademas de los pesos, los logits de evaluacion (`eval_logits.npy`) y las embeddings de la ultima capa lineal (`eval_embeddings.npy`) para cada ejemplo del split de test, lo que facilita analisis posteriores de calibracion o variabilidad.

Su relevancia es metodologica: al publicar 20 semillas con el mismo pipeline, permite medir cuanto varia la precision y el F1 macro por efecto del azar en la inicializacion de la cabeza de clasificacion, el dropout y el orden de los datos. En la semilla 14 se obtiene una precision de 0.7294 y un F1 macro de 0.7203 en el split de test de 20newsgroups.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) |
| Parametros totales | 149.620.244 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento, con truncado) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion posterior via herramientas externas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de answerdotai/ModernBERT-base (commit 8949b909ec900327062f0ebf497f51aef5e6f0c8), un encoder transformer moderno que sustituye la atencion completa por una combinacion de atencion local y global con RoPE, y que incorpora mejoras de eficiencia respecto a BERT clasico. Sobre esa base se anade una cabeza de clasificacion lineal para 20 clases, entrenada sobre el split `train` de SetFit/20_newsgroups (commit f1b91292074e7cfb69be58b642d583ec262f30ed) y evaluada sobre el split `test`.

El afinamiento emplea max_length 512 con truncado, 4 epocas, batch efectivo de 16 (8 x 2 de acumulacion), AdamW con learning rate 5e-05, weight decay 0.01, scheduler lineal con 6% de warmup y precision bf16. No se realiza seleccion de modelo: se publica el modelo resultante de la ultima epoca. El entrenamiento completo tarda 3,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La semilla de afinamiento (inicializacion de la cabeza, dropout y orden de datos) es 14. Se activaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza en el mismo modelo de GPU y stack de software. El codigo, la configuracion y el `uv.lock` estan en la carpeta `training/` del repositorio.

## Capacidades

- Clasificacion de texto en ingles en 20 categorias de grupos de noticias (temas como deportes, politica, religion, tecnologia, automocion, etc., segun las clases de 20newsgroups).
- Salida de logits por clase, util para analisis de calibracion, incertidumbre y estudio de variabilidad entre semillas.
- Inferencia mediante la pipeline `text-classification` de transformers y compatible con Text Embeddings Inference y endpoints.
- Entrada de hasta 512 tokens; los textos mas largos se truncan.
- No dispone de generacion de texto, razonamiento multi-paso, tool calling, vision ni audio: es un encoder de clasificacion.
- Multilingue: no; solo ingles.

## Casos de uso

- Estudio de variabilidad entre semillas: comparar las metricas de esta ejecucion (semilla 14) con las otras 19 ejecuciones del mismo pipeline para estimar la desviacion tipica de la precision y del F1 macro atribuible al azar de inicializacion y orden de datos.
- Analisis de calibracion con logits: usar `eval_logits.npy` y `eval_embeddings.npy` para estudiar la separabilidad de clases en la ultima capa y el comportamiento de la temperatura o del umbral de confianza.
- Clasificacion de documentos tecnicos o hilos de foro en 20 tematicas: el modelo puede etiquetar mensajes de texto en ingles en las categorias de 20newsgroups, aunque su rendimiento (0.7294 de precision) es moderado y conviene validarlo en el dominio concreto.
- Linea base para experimentos de clasificacion: sirve como referencia reproducible para comparar tecnicas de afinamiento (learning rates, epocas, congelacion de capas) sobre el mismo dataset y modelo base.
- Etiquetado asistido de corpus para construir datasets: usar las predicciones como preetiquetas y revisar manualmente los casos de baja confianza, aprovechando los logits publicados.
- Investigacion de robustez ante truncado: evaluar como afecta el limite de 512 tokens a documentos largos, ya que el entrenamiento trunca las entradas mas largas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (split `test` de SetFit/20_newsgroups, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0.7294 |
| Macro F1 | 0.7203 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0.6 GB en fp32 (149.6M de parametros); unos 0.3 GB en fp16/bf16; en torno a 0.15-0.2 GB con cuantizacion de 8 bits o menor, sin contar el overhead de activaciones.
- GPU recomendadas: cualquier GPU consumer reciente es suficiente; el afinamiento se realizo en una NVIDIA GeForce RTX 5070 Ti. Para inferencia basta una GTX 1660, RTX 3060 o superior; tambien es viable en CPU.
- Cabe en GPU consumer: si, con amplio margen, en practicamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers (pipeline de text-classification), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles; tambien puede exportarse a ONNX o ejecutarse en llama.cpp si se convierte, aunque no se documenta en la informacion disponible.
- Latencia y throughput: no disponibles de forma explicita; el entrenamiento de 4 epocas con batch efectivo 16 completo en 3,7 minutos en una RTX 5070 Ti, lo que indica un coste computacional bajo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Accuracy (20newsgroups) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| modernbert-seed_14-20newsgroups | 149.6M | 512 | Clasificacion (20 clases) | 0.7294 | Apache 2.0 | Hugging Face (finetunes) |
| modernbert-seed_* (otras 19 semillas) | 149.6M | 512 | Clasificacion (20 clases) | no disponible (variacion por semilla) | Apache 2.0 | Mismo autor |
| answerdotai/ModernBERT-base | 149.6M | 8192 en el modelo base | Encoder preentrenado | no aplica (sin cabeza) | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de metricas de otros modelos afinados sobre 20newsgroups para una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo ingles: el modelo no esta entrenado ni evaluado para otros idiomas.
- Ventana de 512 tokens con truncado: los documentos mas largos pierden informacion.
- Precision moderada (0.7294) y sin seleccion de modelo: se publica la ultima epoca, lo que puede no ser el mejor checkpoint.
- Riesgo de sobreajuste a las 20 clases de 20newsgroups; no es un clasificador generico de temas y su transferencia a otros dominios no esta validada.
- Sesgos: no se documentan analisis de sesgo; los datos de 20newsgroups son antiguos y pueden reflejar sesgos de la epoca.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el dataset tienen sus propias condiciones (ModernBERT-base tambien es Apache 2.0; el dataset SetFit/20_newsgroups debe consultarse).
- Reproducibilidad: la igualdad bit a bit solo se garantiza en el mismo modelo de GPU y stack de software; el orden de `eval_logits.npy` fue reordenado al orden del split de test tras el entrenamiento.
- Uso previsto: es un artefacto de investigacion sobre variabilidad entre semillas; para produccion conviene evaluar y posiblemente reentrenar con seleccion de modelo.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/modernbert-seed_14-20newsgroups
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo
