# finetunes/vit_b16-seed_13-waterbirds

## Resumen

`finetunes/vit_b16-seed_13-waterbirds` es un modelo de clasificación de imágenes basado en Vision Transformer (ViT-B/16) afinado sobre el dataset Waterbirds, con 2 clases (ave terrestre y ave acuática). Lo publica la organizacion `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparametros, variando unicamente la semilla de afinado, con el objetivo de estudiar multiplicidad predictiva.

El modelo parte de `google/vit-base-patch16-224-in21k` (preentrenado con ImageNet-21k) y se somete a un full fine-tune con una nueva cabeza de clasificacion lineal. Cuenta con 85.800.194 parametros, procesa imagenes de 224x224 px y se distribuye en formato safetensors con licencia Apache 2.0, por lo que es reutilizable comercialmente.

Su relevancia es metodologica mas que de producto: al publicar logits (`eval_logits.npy`) y embeddings de la penultima capa (`eval_embeddings.npy`) para todo el split de test, junto con trazabilidad de commit, versiones de librerias y hardware, permite reproducir y comparar el comportamiento entre semillas y analizar robustez por grupos (worst-group accuracy de 0,8380 frente a una accuracy global de 0,9453).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), patch 16, resolucion de entrada 224x224 |
| Parametros totales | 85.800.194 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 224x224 px) |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se declaran variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin salida textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`), tamano de repo 0,3 GB |

## Arquitectura y entrenamiento

Arquitectura transformer de vision estandar: ViT-B/16 con 12 capas, parches de 16x16 y una cabeza de clasificacion lineal de 2 salidas que se reinicializa al hacer el fine-tune. El backbone procede de `google/vit-base-patch16-224-in21k` en el commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`. El afinado es completo (todos los parametros del backbone, no LoRA ni congelado parcial).

Datos: `grodino/waterbirds` en el commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`, entrenando con el split `train` y evaluando en `test`. Preprocesado a 224 px con RandomResizedCrop de escala [0,5; 1,0] y flip horizontal en entrenamiento, y resize a 256 con center crop en evaluacion. Hiperparametros: 10 epocas, batch 32, AdamW con lr 3e-05, weight decay 0,05 (sin aplicar a sesgos ni normas), 10 % de warmup seguido de decaimiento coseno, gradient clipping 1,0 y autocast en bf16. No se aplica seleccion de modelo: se publica el checkpoint de la ultima epoca. El entrenamiento completo tardo 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti.

Trazabilidad: semilla de afinado 13 (inicializacion de la cabeza, aumentos, dropout y orden de datos), commit del repo `a7a435d982a734732e9a7c268fb509f26012785d`. Versiones fijadas: `torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, `accelerate` 1.16.0, `scikit-learn` 1.10.0, `numpy` 2.5.5, `huggingface-hub` 2.8.0. Innovacion destacable: la model card advierte que `transformers` 5 sustituye la activacion GELU del modelo por el kernel del Hub `kernels-community/activation` (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762` en esta ejecucion), que reproduce `torch.nn.functional.gelu` bit a bit en el forward pero difiere en gradiente hasta ~1e-6 en float32; con `USE_HUB_KERNELS=0` los resultados cambian ligeramente. Las ejecuciones de las primeras semillas usaron la revision `6064191d675bef0616c20c22cc66a24bf7a800f1`, cuya salida es identica bit a bit a la actual.

## Capacidades

- Clasificacion de imagenes en 2 categorias: ave terrestre (landbird) y ave acuática (waterbird).
- Inferencia directa con el pipeline `image-classification` de `transformers`.
- Entrada de imagen fija de 224x224 px con preprocesado ImageNet (resize 256 + center crop).
- Analisis de representaciones: se publican los logits de test (`eval_logits.npy`) y las embeddings de la entrada de la capa lineal final (`eval_embeddings.npy`, float16) en el orden del dataset.
- Evaluacion estratificada por grupos (posee metricas por combinacion de clase y fondo: landbird/land, landbird/water, waterbird/land, waterbird/water).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision generativa, audio ni capacidades multilingues.
- Sin modo de razonamiento ni etiquetas think: es un clasificador discriminativo.

## Casos de uso

- Investigacion sobre multiplicidad predictiva: al existir 20 ejecuciones identicas salvo la semilla, se pueden comparar predicciones, margenes y desacuerdos entre modelos sobre el mismo split de test para medir la discrepancia entre soluciones igualmente validas.
- Analisis de robustez ante sesgo de contexto: Waterbirds esta disenado para detectar atajos de fondo (mismo ave con fondo de tierra o agua), y el modelo permite estudiar la brecha entre accuracy global (0,9453) y worst-group accuracy (0,8380) con las metricas por grupo ya calculadas.
- Aprendizaje automatico de grupos o peor caso: el worst-group accuracy por subpoblacion sirve como caso practico de evaluacion de modelos bajo distribuciones subrepresentadas, util en cursos y seminarios de fairness.
- Clasificacion de aves en escenarios controlados: como prototipo para tareas binarias ave terrestre/ave acuática en imagenes a 224 px, por ejemplo en un conjunto interno de fotografia de fauna antes de escalar a un clasificador de mas clases.
- Clasificacion de imagenes en el borde con poco presupuesto: 85,8 millones de parametros y 0,3 GB de repo permiten desplegar el modelo en una GPU consumer o incluso en CPU con latencias bajas en lotes, como tarea auxiliar dentro de un pipeline de filtrado de imagenes.
- Generacion de embeddings para busqueda o clustering: las embeddings de la capa penultima publicadas para test demuestran que el backbone produce representaciones reutilizables para indexar imagenes por similitud o entrenar clasificadores lineales nuevos.
- Verificacion de reproducibilidad de pipelines de fine-tune: la model card documenta commits, semilla, hardware y versiones exactas, lo que permite usar la ejecucion como referencia para comprobar si un entorno de entrenamiento reproduce los numeros bit a bit.
- Deteccion de regresiones por cambios de kernel o libreria: al documentar la diferencia entre `kernels-community/activation` y `USE_HUB_KERNELS=0`, sirve para ilustrar como cambios de implementacion de activaciones afectan a la reproducibilidad en `transformers` 5.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (split `test` de `grodino/waterbirds`, no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9453 |
| Macro F1 | 0,9223 |
| Worst-group accuracy | 0,8380 |
| Accuracy, landbird/land | 0,9987 |
| Accuracy, landbird/water | 0,9144 |
| Accuracy, waterbird/land | 0,8380 |
| Accuracy, waterbird/water | 0,9735 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks fuera del dataset Waterbirds. Tampoco se declara comparacion contra otros modelos o ejecuciones en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,35 GB de pesos en fp32 (85,8 M de parametros) mas activaciones; en fp16/bf16 aproximadamente 0,17 GB de pesos. El repo completo ocupa 0,3 GB, incluyendo logits y embeddings de test.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre; el modelo se entreno en una NVIDIA GeForce RTX 5070 Ti en 2,7 minutos, lo que indica que la carga de entrenamiento completo es muy ligera.
- Cabe en GPU consumer sin problema (RTX 3060, RTX 4060, RTX 4090, incluso GPUs de portatil) y es viable en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` con pipeline `image-classification` (ruta oficial documentada), servidores compatibles con el pipeline (el tag `endpoints_compatible` esta presente en el Hub). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, que en sentido estricto no son adecuados para un clasificador de vision.
- Latencia y throughput estimados: no disponible. La unica referencia temporal es el entrenamiento completo (10 epocas) en 2,7 minutos sobre RTX 5070 Ti.
- Hardware y software de referencia de la ejecucion: NVIDIA GeForce RTX 5070 Ti, CUDA 13.2, cuDNN 92801, Python 3.13.18, Linux-7.0.0-48-generic-x86_64.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Accuracy en Waterbirds (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_13-waterbirds` | 85.800.194 | Clasificacion binaria (landbird/waterbird) | 0,9453 (worst-group 0,8380) | Apache 2.0 | Hub de Hugging Face |
| `google/vit-base-patch16-224-in21k` | 85.800.000 aprox. (backbone base) | Embeddings / backbone preentrenado con ImageNet-21k | no disponible (no afinado en Waterbirds) | Apache 2.0 | Hub de Hugging Face |
| Resto de ejecuciones `finetunes/vit_b16-seed_*-waterbirds` (semillas 0-19) | 85.800.194 | Clasificacion binaria | no disponible en la informacion proporcionada (solo se documenta la semilla 13) | Apache 2.0 | Hub de Hugging Face |

No se dispone en la informacion proporcionada de otros modelos comparables afinados en Waterbirds (ResNet-50, otros ViT o metodos de debiasing) con metricas declaradas. No se inventan resultados.

## Limitaciones y advertencias

- Modelo de dos clases: no generaliza a taxonomicas de aves ni a otras categorias fuera de "landbird" y "waterbird".
- Sesgo de fondo documentado: la accuracy en landbird/land es 0,9987 mientras que en waterbird/land cae a 0,8380, una diferencia de mas de 16 puntos que evidencia la dependencia del contexto de fondo en la clase minoritaria o de peor desempeno.
- Sin seleccion de modelo: se publica el checkpoint de la ultima epoca, no el mejor por validacion, por lo que no hay garantia de que sea el optimo para otras distribuciones.
- Evaluacion no verificada: todas las metricas del model-index tienen `verified: false`; son autodeclaradas por el autor.
- Reproducibilidad condicionada al entorno: la igualdad bit a bit solo se espera con la misma GPU y stack de software; ademas, el uso del kernel del Hub `kernels-community/activation` frente a `USE_HUB_KERNELS=0` produce diferencias ligeras (hasta ~1e-6 en el gradiente de GELU en float32).
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de prediccion confiada y erronea en imagenes fuera de dominio; se recomienda calibrar o aplicar umbrales de confianza.
- Idiomas: no disponible; el modelo no procesa texto, solo imagenes.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion; no se documentan restricciones adicionales ni clausulas de uso aceptable en la model card.
- Para produccion: el modelo esta pensado como objeto de estudio de multiplicidad predictiva; no hay documentacion de despliegue escalable, monitorizacion, ni evaluacion en dominios distintos de Waterbirds.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_13-waterbirds
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel de activacion referenciado: https://huggingface.co/kernels-community/activation
