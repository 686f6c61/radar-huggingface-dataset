# finetunes/dinov2_s-seed_2-waterbirds

## Resumen

`dinov2_s-seed_2-waterbirds` es un modelo de clasificacion de imagenes obtenido mediante fine-tuning completo de `facebook/dinov2-small` sobre el conjunto de datos `grodino/waterbirds`, una tarea binaria (2 clases) derivada del conocido benchmark Waterbirds. Lo publica el usuario `finetunes` y forma parte de una serie de 5 ejecuciones (seeds 0 a 4) con el mismo backbone, datos e hiperparametros, diferenciandose unicamente en la semilla de fine-tuning, con el objetivo de estudiar multiplicidad predictiva (predictive multiplicity).

El modelo es un ViT pequeno (DINOv2-small) con 22.058.114 parametros totales y una nueva cabeza de clasificacion, entrenado a 224 px durante 10 epocas en apenas 1,5 minutos sobre una RTX 5070 Ti. Su relevancia es metodologica mas que de produccion: sirve como pieza reproducible para analizar como varian las predicciones y las metricas de grupo (especialmente worst-group accuracy) entre semillas de entrenamiento en una tarea con correlaciones espurias conocidas.

La ficha se centra en el uso del modelo como clasificador de imagenes de aves acuaticas/terrestres y en su valor como artefacto de investigacion reproducible, con pesos en safetensors y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (DINOv2-small) con cabeza de clasificacion lineal nueva |
| Parametros totales | 22.058.114 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/bf16; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-small` (revision `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un Vision Transformer auto-supervisado de DINOv2, sobre el que se realiza un fine-tuning completo y se anade una cabeza de clasificacion nueva para 2 clases. La entrada es de 224 px; en entrenamiento se aplica `RandomResizedCrop` con escala [0.5, 1.0] y flip horizontal, y en evaluacion resize a 256 y center crop.

El entrenamiento usa el split `train` de `grodino/waterbirds` (revision `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`) y evalua en `test`. Hiperparametros: 10 epocas, batch 32, AdamW con lr 2e-05, weight decay 0.05 (no aplicado a biases ni normas), 10% de warmup seguido de cosine decay, gradient clipping 1.0 y autocast bf16. No hay seleccion de modelo: se publica el modelo tras la ultima epoca. El tiempo de entrenamiento fue de 1,5 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. La semilla de fine-tuning (inicializacion de cabeza, aumentacion, dropout y orden de datos) es `2`.

Un detalle tecnico relevante para la reproducibilidad: `transformers` 5 sustituye la activacion GELU del modelo por el kernel del Hub `kernels-community/activation` (revision usada `6064191d675bef0616c20c22cc66a24bf7a800f1`). Su forward coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 el gradiente difiere hasta ~1e-6 respecto a PyTorch; con `USE_HUB_KERNELS=0` el resultado varia ligeramente. La revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762` (publicada el 2026-12-21) da resultados identicos bit a bit a la usada. Se habilitaron algoritmos deterministas, pero la igualdad bit a bit solo se espera en la misma GPU y stack de software. El codigo, config y `uv.lock` completos estan en el directorio `training/` del repo.

## Capacidades

- Clasificacion de imagenes binaria (2 clases) sobre el dominio Waterbirds (aves terrestres vs. acuaticas, con contexto de fondo tierra/agua).
- Extraccion de logits por ejemplo: el repo incluye `eval_logits.npy` con los logits de cada ejemplo de `test` en orden del dataset.
- Integracion directa con `transformers` mediante `pipeline("image-classification", ...)`.
- Compatible con endpoints (`endpoints_compatible` en los tags).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador de vision puro.
- Valor para analisis de multiplicidad predictiva al disponer de 5 semillas comparables (seeds 0-4) con identico backbone, datos e hiperparametros.

## Casos de uso

- Estudio de multiplicidad predictiva: usar las 5 semillas (seeds 0-4) para medir la dispersion de predicciones y metricas entre ejecuciones identicas salvo semilla, comparando `eval_logits.npy` por ejemplo y cuantificando cuantas muestras cambian de etiqueta.
- Analisis de robustez ante correlaciones espurias: evaluar worst-group accuracy (0.7773) frente a accuracy global (0.9280) para estudiar el sesgo de fondo tierra/agua en clasificacion de aves.
- Clasificador de aves en pipelines de vision: integrar el modelo con `pipeline("image-classification")` para etiquetar imagenes de aves en dos clases en un flujo de preprocesado o etiquetado asistido.
- Baseline reproducible en investigacion: servir como punto de partida documentado (semilla, commits, versiones de paquetes y hardware) para comparar tecnicas de mitigacion de sesgo o regularizacion en fine-tuning.
- Docencia y validacion de metodologia: ejemplo minimo (1,5 min de entrenamiento, 22M parametros) para ensenar fine-tuning completo de ViT y control de reproducibilidad con kernels del Hub.
- Pruebas de regresion de software: usar los logits guardados y las metricas declaradas como referencia para verificar que una actualizacion de `transformers`, CUDA o del kernel GELU no altera el comportamiento del modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (split `test` de `grodino/waterbirds`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0.9280 |
| Macro F1 | 0.8980 |
| Worst-group accuracy | 0.7773 |
| Accuracy, landbird/land | 0.9991 |
| Accuracy, landbird/water | 0.8905 |
| Accuracy, waterbird/land | 0.7773 |
| Accuracy, waterbird/water | 0.9611 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; no aplican a un clasificador de vision.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 22M parametros (el repo ocupa 0,1 GB); en bf16 o fp16, aproximadamente la mitad.
- GPU recomendadas: cualquier GPU con al menos ~1-2 GB de VRAM; el entrenamiento documentado se realizo en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, endpoints de Hugging Face (tag `endpoints_compatible`); no se documentan exportaciones a ONNX, TensorRT ni formatos GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el entrenamiento completo (10 epocas) tardo 1,5 minutos en RTX 5070 Ti, lo que sugiere inferencia de milisegundos por imagen en GPU, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinov2_s-seed_2-waterbirds | 22.058.114 | 224x224 px | Accuracy 0.9280, worst-group 0.7773 (test) | apache-2.0 | Hugging Face (32 descargas) |
| dinov2_s-seed_0..4-waterbirds (misma serie) | 22.058.114 | 224x224 px | no disponible en esta ficha (5 semillas comparables) | apache-2.0 | Hugging Face |
| facebook/dinov2-small (base, sin fine-tuning) | ~22M | 224x224 px | no disponible (modelo auto-supervisado sin cabeza) | apache-2.0 | Hugging Face |
| Otros fine-tunes de DINOv2-small en Waterbirds | no disponible | 224x224 px | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de otros modelos en la informacion proporcionada; las alternativas mas directas son las otras semillas de la misma serie y el backbone base `facebook/dinov2-small`.

## Limitaciones y advertencias

- Sesgo de grupo: la worst-group accuracy (0.7773) es notablemente inferior a la accuracy global (0.9280); el grupo waterbird/land (0.7773) concentra los errores, indicando dependencia del contexto de fondo.
- Riesgo de sobreajuste al dominio: entrenado solo en `grodino/waterbirds` con 2 clases; no es un clasificador general de aves ni de imagenes.
- Sin seleccion de modelo: se publica el modelo de la ultima epoca, sin validacion intermedia ni early stopping.
- Reproducibilidad condicionada: la igualdad bit a bit solo se garantiza con la misma GPU (RTX 5070 Ti), CUDA 13.2, cuDNN 92801 y el kernel GELU del Hub en la revision indicada; con `USE_HUB_KERNELS=0` o distinto stack los resultados varian ligeramente.
- Licencia Apache 2.0: permite uso comercial con atribucion y avisos, pero el modelo hereda las limitaciones del dataset Waterbirds (posibles sesgos de anotacion y de composicion).
- Sin capacidades textuales ni multilingues: no debe emplearse en tareas de generacion, agentes o razonamiento.
- Metricas no verificadas: los valores del model-index estan marcados como `verified: false`; conviene reproducirlos antes de usarlos como referencia en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_2-waterbirds
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento: directorio `training/` dentro del repositorio del modelo
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
