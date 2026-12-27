# finetunes/modernbert-seed_11-20newsgroups

## Resumen

modernbert-seed_11-20newsgroups es un ajuste fino de answerdotai/ModernBERT-base sobre el conjunto de datos SetFit/20_newsgroups, una tarea de clasificacion de texto en 20 categorias de grupos de noticias en ingles. Lo publica el usuario finetunes y forma parte de una serie de 20 entrenamientos identicos en datos, hiperparametros y modelo base que solo difieren en la semilla de ajuste fino (en este caso, la semilla 11), con el objetivo de estudiar la variabilidad entre semillas.

El modelo resuelve la clasificacion de documentos de noticias o publicaciones en foros en 20 clases distintas, con una precision del 73,01 % y un F1 macro del 72,06 % en el split de prueba. Su relevancia es fundamentalmente metodologica: al publicar los logits (`eval_logits.npy`) y las embeddings de la capa final (`eval_embeddings.npy`) de todo el conjunto de test, permite analizar la estabilidad del entrenamiento y la varianza de resultados entre semillas sin necesidad de reentrenar.

Arquitectura ModernBERT-base con 149.620.244 parametros, contexto de 512 tokens (truncado durante el entrenamiento) y licencia Apache 2.0. No es un modelo de proposito general, sino un artefacto de investigacion reproducible para experimentos de clasificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer con atencion rotatoria y alternancia de atencion local/global) |
| Parametros totales | 149.620.244 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en entrenamiento (contexto maximo nativo de ModernBERT-base: 8192, no aprovechado en este ajuste) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, sin variantes publicadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` (commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`), un transformer encoder con mejoras sobre BERT clasico: atencion rotatoria (RoPE), atencion alterna local/global y atencion lineal habilitada para secuencias largas. Sobre esa base se anade una cabeza de clasificacion lineal para 20 clases.

El ajuste fino se realizo sobre `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`), entrenando en el split `train` y evaluando en `test`. Hiperparametros: `max_length` 512 con truncado, 4 epocas, batch efectivo de 16 (8 x 2 de acumulacion), AdamW con learning rate 5e-05, weight decay 0,01, schedule lineal con 6 % de warmup y precision bf16. No hubo seleccion de modelo: se publica el modelo tras la ultima epoca. El entrenamiento completo duro 3,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La semilla de ajuste fino (inicializacion de la cabeza, dropout y orden de datos) fue 11; los algoritmos deterministas estaban activados, con igualdad bit a bit esperada solo en el mismo hardware y stack software. El codigo, config y `uv.lock` estan en `training/` del repositorio.

## Capacidades

- Clasificacion de texto en 20 categorias de grupos de noticias (temas como deportes, politica, religion, hardware, criptografia, etc.).
- Generacion de logits y embeddings de la capa final para cada ejemplo, publicados en `eval_logits.npy` y `eval_embeddings.npy` (float16) en el orden del split de test.
- Inferencia via `transformers` pipeline `text-classification` y compatible con text-embeddings-inference y endpoints.
- Analisis de variabilidad entre semillas al disponer de 20 modelos hermanos con hiperparametros identicos.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un encoder de clasificacion.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Estudio de reproducibilidad y varianza entre semillas: comparar los 20 modelos de la serie sobre el mismo test permite cuantificar cuanto cambia la precision por la inicializacion de la cabeza y el orden de datos, con los logits ya publicados.
- Clasificacion de temas en foros o noticias en ingles: el modelo etiqueta un documento en una de las 20 categorias de 20newsgroups; util como linea base rapida en pipelines de moderacion o enrutado de contenido.
- Investigacion sobre calibracion y analisis de errores: al disponer de logits para cada ejemplo de test, se pueden trazar curvas de confianza, matrices de confusion y estudios de incertidumbre sin reentrenar.
- Fine-tuning posterior o distillation: ModernBERT-base ajustado sobre un dominio concreto sirve de punto de partida para clasificadores mas especificos en ingles con coste de entrenamiento de minutos.
- Extraccion de embeddings para agrupacion o recuperacion: las embeddings de la capa final publicadas permiten entrenar clasificadores lineales o clústeres sobre el mismo espacio latente.
- Experimentos academicos de transferencia: comparar el efecto de la semilla en tareas de clasificacion de 20 clases frente a otras arquitecturas encoder (BERT, RoBERTa, DeBERTa) con el mismo protocolo.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados, `verified: false`):

| Metrica (split test, 20newsgroups) | Valor |
|---|---|
| Accuracy | 0,7301 |
| Macro F1 | 0,7206 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,2 GB en fp32 para los 149,6 M de parametros; ~0,6 GB en fp16/bf16; ~0,3-0,4 GB con cuantizacion int8 aproximada. El tamano del repo es de 0,6 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 2-3 GB de VRAM es suficiente; el autor entreno en una NVIDIA GeForce RTX 5070 Ti. En produccion de alto throughput, A10G, L4, A100 o H100.
- Cabe en GPU consumer: si, en cualquier GTX/RTX con 4 GB o mas; tambien en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` pipeline, text-embeddings-inference, endpoints de Hugging Face, vLLM (encoder), ONNX Runtime y llama.cpp (aunque para clasificacion conviene ONNX/TEI).
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento completo de 4 epocas duro 3,7 minutos en una RTX 5070 Ti, lo que da una idea del coste de ajuste, no de la latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en 20newsgroups | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-seed_11-20newsgroups | 149,6 M | 512 en entrenamiento (8192 nativo) | 0,7301 (test) | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-base (base sin ajustar) | 149,6 M | 8192 | no disponible | Apache 2.0 | Hugging Face |
| BERT-base-uncased fine-tuned en 20newsgroups | ~110 M | 512 | no disponible | Apache 2.0 | Hugging Face (varias variantes) |
| RoBERTa-base fine-tuned en 20newsgroups | ~125 M | 512 | no disponible | MIT/Apache 2.0 segun variante | Hugging Face |

No se dispone de resultados comparables publicados en la informacion proporcionada para los modelos alternativos; la comparativa se limita a tamano, contexto y licencia.

## Limitaciones y advertencias

- Es un artefacto de investigacion sobre semillas, no un modelo listo para produccion; no hubo seleccion de checkpoint y se publica el modelo de la ultima epoca.
- La truncacion a 512 tokens descarta la mayor parte del contexto nativo de 8192 de ModernBERT; documentos largos pierden informacion.
- Solo ingles y un dominio concreto (20newsgroups, textos de los anos 90); se espera degradacion fuera de ese dominio.
- Riesgo de alucinacion no aplicable al no generar texto, pero si de sobreconfianza y errores de clasificacion en clases minoritarias (macro F1 0,7206 frente a accuracy 0,7301 indica desequilibrio de rendimiento entre clases).
- La reproducibilidad bit a bit solo esta garantizada en el mismo GPU y stack software (torch 2.16.0, transformers 5.27.1, CUDA 13.2).
- Licencia Apache 2.0 permite uso comercial, pero al tratarse de un experimento reproducible conviene citar el repositorio y la semilla en cualquier uso derivado.
- El orden de las filas de `eval_logits.npy` se reconstruyo invirtiendo el `LengthGroupedSampler`; el autor advierte que versiones posteriores del codigo lo guardan directamente en orden de dataset.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/modernbert-seed_11-20newsgroups
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Codigo de entrenamiento en el repo: `training/` (ruta relativa al repositorio)
- Commit del repo: `a7a435d982a734732e9a7c268fb509f26012785d`
