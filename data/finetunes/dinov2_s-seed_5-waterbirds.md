# finetunes/dinov2_s-seed_5-waterbirds

## Resumen

`dinov2_s-seed_5-waterbirds` es un modelo de clasificacion de imagenes obtenido mediante fine-tuning completo de `facebook/dinov2-small` sobre el conjunto de datos `grodino/waterbirds` (dos clases: ave terrestre y ave acuatica). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparametros y difieren unicamente en la semilla de fine-tuning, pensadas para estudiar multiplicidad predictiva (predictive multiplicity).

El modelo tiene 22.058.114 parametros, no es un modelo de lenguaje y no dispone de ventana de contexto: trabaja a 224 px sobre imagenes y devuelve logits de dos clases. Su relevancia reside en la reproducibilidad documentada (hash del modelo base, del dataset, del repositorio y de todas las dependencias) y en que publica artefactos auxiliares (`eval_logits.npy` y `eval_embeddings.npy`) que permiten analizar desacuerdos entre semillas o estudiar la geometria de la representacion final.

Incluye metricas por grupo (spurious correlation en Waterbirds) y resultados declarados como no verificados en el model-index. La licencia es Apache 2.0 y el repo ocupa 0.1 GB en formato safetensors para `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (DINOv2, `facebook/dinov2-small`) con cabeza de clasificacion lineal nueva de 2 clases |
| Parametros totales | 22.058.114 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada 224 px) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se declaran variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

Backbone Vision Transformer de DINOv2 en variante `small` (`facebook/dinov2-small`, revision `ed25f3a31f01632728cabb09d1542f84ab7b0056`) con fine-tuning completo y una nueva cabeza de clasificacion lineal para 2 clases. No emplea adaptadores ni congelacion de capas.

Entrenamiento sobre `grodino/waterbirds` (revision `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), adaptado a 224 px: en entrenamiento, `RandomResizedCrop` con escala [0.5, 1.0] y volteo horizontal; en evaluacion, redimensionado a 256 y recorte central. 10 epocas, batch 32, AdamW con lr 2e-05, weight decay 0.05 (no aplicado a sesgos ni capas de normalizacion), 10% de warmup y decaimiento coseno, grad clipping 1.0 y autocast bf16. Sin seleccion de modelo: se publica el estado tras la ultima epoca. Tiempo de entrenamiento declarado: 1.5 minutos en una RTX 5070 Ti.

La semilla de fine-tuning (inicializacion de cabeza, aumento de datos, dropout y orden de datos) es 5. Se habilito determinismo y se espera igualdad bit a bit solo sobre la misma GPU y pila de software. Un detalle relevante para reproducir: `transformers` 5 sustituye la GELU del modelo por el kernel del Hub `kernels-community/activation` (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`); su `forward` coincide bit a bit con `torch.nn.functional.gelu` en float32, pero el gradiente difiere hasta ~1e-6, por lo que con `USE_HUB_KERNELS=0` el resultado varia ligeramente. La revision `6064191d675bef0616c20c22cc66a24bf7a800f1` proporciona resultados identicos bit a bit.

## Capacidades

- Clasificacion de imagenes en dos clases (ave terrestre / ave acuatica) sobre el dominio Waterbirds.
- Extraccion de caracteristicas de imagen a traves del backbone ViT: se publican los embeddings (entrada de la capa lineal final, float16) para todo el split `test`.
- Salida de logits por ejemplo en orden del dataset (`eval_logits.npy`), util para estudios de calibracion y desacuerdo entre semillas.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa ni audio.
- Sin tool calling, sin soporte de agentes y sin modo de razonamiento: es un clasificador puro.
- No se documentan capacidades multilingues (no aplicable).

## Casos de uso

- Estudio de multiplicidad predictiva: con las 20 semillas de la serie se puede medir la tasa de desacuerdo por ejemplo comparando `eval_logits.npy` entre ejecuciones, y analizar si la incertidumbre se concentra en los grupos minoritarios.
- Analisis de atajos y sesgo de correlacion espuria en Waterbirds: las metricas por grupo (landbird/water 0.8882 frente a waterbird/land 0.7913) permiten cuantificar el impacto del fondo acuatico o terrestre en la prediccion.
- Referencia reproducible para protocolos de evaluacion: al fijar commits de modelo, dataset y librerias, sirve como punto de control en comparativas de metodos de reentrenamiento o de regularizacion contra atajos.
- Extraccion de embeddings para analisis de representacion: `eval_embeddings.npy` permite entrenar sondas lineales, calcular distancias entre grupos o visualizar la separabilidad de clases con t-SNE/UMAP sin reejecutar el modelo.
- Prototipo de clasificacion binaria de aves en un pipeline de `transformers`: el snippet de la model card con `pipeline("image-classification")` permite integrarlo en unos pocos segundos en un script de inferencia.
- Docencia y validacion metodologica: por su coste de entrenamiento minimo (1.5 min en GPU consumer) y su documentacion exhaustiva, sirve para ejercicios de reproducibilidad y de evaluacion con metricas de peor grupo.
- Calibracion de modelos: los logits guardados permiten ajustar temperatura o comparar curvas de fiabilidad por grupo sin necesidad de GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (todos marcados como `verified: false`), evaluados sobre el split `test` de `grodino/waterbirds`:

| Metrica | Valor |
|---|---|
| Accuracy | 0.9296 |
| Macro F1 | 0.9006 |
| Worst-group accuracy | 0.7913 |
| Accuracy, landbird/land | 1.0000 |
| Accuracy, landbird/water | 0.8882 |
| Accuracy, waterbird/land | 0.7913 |
| Accuracy, waterbird/water | 0.9657 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de los anteriores. No hay datos de MMLU, HumanEval, GSM8K ni de otros conjuntos de vision ajenos a Waterbirds.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en fp32 (22 M de parametros, ~88 MB de pesos) mas activaciones; en bf16/fp16, aproximadamente 45 MB de pesos. La mayor parte del consumo proviene de las imagenes de 224 px y del tamano de lote.
- GPU recomendadas: cualquier GPU moderna sirve; el autor entreno en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801 en 1.5 minutos para 10 epocas. Una RTX 4090, A100 o H100 no aportan ventaja apreciable por el reducido tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2 GB de VRAM; incluso es viable en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` (pipeline `image-classification`, libreria declarada), `accelerate`; exportacion a ONNX o TorchScript no esta documentada en la informacion disponible; no se declaran pesos GGUF para llama.cpp/Ollama ni soporte de vLLM/TGI, que no estan orientados a clasificadores ViT.
- Latencia y throughput estimados: no disponibles. El unico dato temporal es el coste de entrenamiento (1.5 min en RTX 5070 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Tarea / dominio | Accuracy (test Waterbirds) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/dinov2_s-seed_5-waterbirds` | 22,1 M | Clasificacion binaria Waterbirds | 0.9296 (declarado, no verificado) | Apache 2.0 | Hugging Face, `transformers` |
| `facebook/dinov2-small` | 22,1 M | Backbone de vision auto-supervisado, sin cabeza de clasificacion | no disponible | Apache 2.0 | Hugging Face |
| Otras semillas de la serie `finetunes/dinov2_s-seed_*` | 22,1 M | Clasificacion binaria Waterbirds | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Otros clasificadores ResNet/ViT ajustados a Waterbirds | no disponible | Clasificacion binaria Waterbirds | no disponible | variable | no disponible |

No se dispone en la informacion proporcionada de resultados de modelos alternativos sobre el mismo split, por lo que la comparativa numerica con terceros queda como no disponible.

## Limitaciones y advertencias

- Dominio muy restringido: solo distingue dos clases de aves en imagenes de tipo Waterbirds; no es un clasificador generalista y fallara fuera de esa distribucion.
- Fuerte dependencia del fondo: la accuracy en waterbird/land (0.7913) cae mas de 20 puntos respecto a landbird/land (1.0000), indicativo de correlacion espuria entre clase y contexto.
- Sin seleccion de modelo: se publica la ultima epoca; no hay garantia de que sea el mejor checkpoint frente a sobreajuste, aunque el numero de epocas es bajo.
- Metricas no verificadas: los valores del model-index estan marcados como `verified: false`.
- Riesgo de sobreajuste del que se derivan alucinaciones en sentido clasico inexistente, pero si falsos positivos sistematicos en los grupos peores.
- Reproducibilidad condicionada: el resultado bit a bit solo es esperable en la misma GPU y pila de software; el cambio de kernel GELU de `transformers` 5 altera los gradientes y puede modificar ligeramente los valores.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y el reconocimiento; el dataset `grodino/waterbirds` tiene sus propias condiciones, no documentadas en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes y se creo el 2026-12-27; debe considerarse un artefacto de investigacion no contrastado por la comunidad.
- Ausencia de informacion sobre cuantizaciones y sobre exportacion a formatos de produccion: no hay soporte declarado para llama.cpp, GGUF, vLLM o TGI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_5-waterbirds
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel GELU usado: https://huggingface.co/kernels-community/activation
- Documentacion de DINOv2 (referencia del backbone): no disponible en la informacion proporcionada
- Paper de DINOv2: no disponible en la informacion proporcionada
