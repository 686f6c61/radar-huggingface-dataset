# finetunes/vit_b16-seed_15-waterbirds

## Resumen

`vit_b16-seed_15-waterbirds` es un modelo de clasificación de imágenes basado en Vision Transformer (ViT-B/16) afinado sobre el conjunto de datos Waterbirds, desarrollado por el usuario `finetunes`. El punto de partida es el checkpoint `google/vit-base-patch16-224-in21k` de Google, al que se le ha sustituido la cabeza de clasificación por una nueva de dos clases (ave terrestre frente a ave acuática) y se ha realizado un ajuste fino completo con 85,8 millones de parámetros.

El modelo no busca ser una nueva arquitectura, sino un artefacto experimental para investigar la multiplicidad predictiva: forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, los mismos datos y los mismos hiperparámetros, en las que solo varía la semilla de entrenamiento. Por eso incluye ficheros auxiliares (`eval_logits.npy` y `eval_embeddings.npy`) que permiten reproducir y comparar predicciones entre semillas.

Es relevante ahora como pieza de reproducibilidad en IA abierta: el proceso está documentado hasta el commit exacto del repositorio, las versiones de librerías, el commit del modelo base y el del dataset, y el autor detalla incluso las diferencias de gradiente introducidas por el kernel GELU de `kernels-community`. Su licencia Apache 2.0 permite reutilización comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), patch size 16, resolución 224 px |
| Parametros totales | 85.800.194 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo es de visión; se indica como contexto visual de 224 px de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el campo de idiomas del Hub figura como no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer estándar de 12 capas y 86 millones de parámetros aproximados, basado en `google/vit-base-patch16-224-in21k`, un backbone preentrenado por Google sobre ImageNet-21k a resolución 224. El ajuste fino es completo (full fine-tune) y reemplaza la cabeza de clasificación original por una capa lineal nueva de dos salidas.

El entrenamiento se realizó sobre el conjunto `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), usando el split `train` para entrenar y `test` para evaluar. El pipeline de datos aplica a las imágenes de entrenamiento un `RandomResizedCrop` con escala [0.5, 1.0] y volcado horizontal; en evaluación se redimensiona a 256 px y se aplica un recorte central de 224 px. La configuración de optimización es: 10 épocas, batch size 32, AdamW con learning rate 3e-05, weight decay 0.05 (sin aplicar a sesgos ni capas de normalización), calentamiento del 10% de pasos seguido de decaimiento coseno, recorte de gradiente de 1.0 y autocast en bf16. No se realiza selección de modelo: se publica el checkpoint de la última época. El tiempo total de entrenamiento fue de 2,7 minutos sobre una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

El proceso de reproducibilidad es un rasgo técnico destacable. El autor documenta las versiones exactas de `torch` (2.16.0), `transformers` (5.27.1), `accelerate` (1.16.0), `datasets` (5.2.0), `numpy` (2.5.5) y `scikit-learn` (1.10.0), habilitó algoritmos deterministas y advierte de que la igualdad bit a bit solo se espera con la misma GPU y pila de software. Además, señala que `transformers` 5 sustituye la activación GELU del modelo por el kernel del Hub `kernels-community/activation` (revisión `ac1456bb...`), cuyo pase hacia delante coincide con `torch.nn.functional.gelu` pero cuyo gradiente en float32 difiere hasta en 1e-6; con `USE_HUB_KERNELS=0` o con la revisión `6064191d...` los resultados cambian ligeramente. La semilla de ajuste fino utilizada es la 15, que controla inicialización de la cabeza, aumento de datos, dropout y orden de datos.

## Capacidades

- Clasificación de imágenes en dos clases: ave terrestre (*landbird*) y ave acuática (*waterbird*).
- Inferencia con la tubería `image-classification` de `transformers`.
- Extracción de representaciones: el repositorio proporciona `eval_embeddings.npy` (float16) correspondiente a la entrada de la última capa lineal para cada ejemplo de `test`.
- Análisis de multiplicidad predictiva: junto a `eval_logits.npy` permite comparar el comportamiento de las 20 semillas de la serie.
- Entrada a resolución fija de 224 px (con preprocesado de redimensionado a 256 y recorte central en evaluación).
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto; el campo de idiomas no está disponible.

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo sirve para analizar cuánto varían las predicciones de un mismo backbone con distintos seeds, usando los 20 checkpoints de la serie y los ficheros de logits y embeddings para medir desacuerdo entre ejecuciones.
- Investigación sobre sesgos de atajo en visión: Waterbirds está diseñado para medir la dependencia del contexto de fondo; el modelo permite reproducir experimentos sobre atributos espurios y evaluar accuracy por grupo (por ejemplo, *waterbird/land* frente a *waterbird/water*).
- Benchmark de reproducibilidad en pipelines de ML: el autor documenta versiones, commits y hardware, por lo que el artefacto sirve como referencia para validar que un entorno de entrenamiento produce resultados equivalentes bit a bit en la misma GPU.
- Validación de kernels y librerías: al registrar explícitamente el efecto del kernel GELU del Hub sobre los gradientes, permite comprobar el impacto de cambios de implementación en `transformers` 5 sobre modelos ViT.
- Docencia y divulgación de técnicas de ajuste fino: la configuración es corta (10 épocas, 2,7 minutos de entrenamiento) y completamente especificada, lo que facilita demostrar el flujo completo de un fine-tune reproducible con `accelerate` y `datasets`.
- Prototipado de clasificadores binarios de aves: como punto de partida interno para clasificar aves terrestres y acuáticas en imágenes de 224 px, siempre que la evalúe antes de un uso en producción.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card, sobre el split `test` de `grodino/waterbirds`, no verificados por terceros:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9411 |
| Macro F1 | 0,9166 |
| Worst-group accuracy | 0,8240 |
| Accuracy, landbird/land | 0,9987 |
| Accuracy, landbird/water | 0,9078 |
| Accuracy, waterbird/land | 0,8240 |
| Accuracy, waterbird/water | 0,9735 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, ImageNet u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada; con 85,8 millones de parámetros en precisión completa el peso ocupa aproximadamente 0,34 GB, por lo que la inferencia en fp32 cabe holgadamente en cualquier GPU con 2 GB o más de VRAM.
- GPU recomendadas: el entrenamiento se realizó sobre una NVIDIA GeForce RTX 5070 Ti; la inferencia no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna; el modelo puede ejecutarse también en CPU.
- Opciones de despliegue: tubería `image-classification` de `transformers` (librería y formato de pesos safetensors). El tag `endpoints_compatible` indica compatibilidad con los Inference Endpoints del Hub. El uso con vLLM, llama.cpp, Ollama o TGI no está documentado para este modelo.
- Latencia y throughput estimados: no disponibles. Como referencia del coste de entrenamiento, las 10 épocas sobre Waterbirds completaron en 2,7 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_15-waterbirds` | 85.800.194 | Imagen 224 px (ViT-B/16) | Accuracy 0,9411; macro F1 0,9166; worst-group 0,8240 en Waterbirds test | Apache 2.0 | Hugging Face (descargas 0, likes 0) |
| `google/vit-base-patch16-224-in21k` | 85,8 M aprox. (arquitectura idéntica) | Imagen 224 px (ViT-B/16) | Preentrenado en ImageNet-21k; no clasifica Waterbirds de forma nativa (cabeza de 21k clases) | Apache 2.0 | Hugging Face, amplia adopción |
| Otras semillas de la serie `finetunes/vit_b16-seed_*` | 85.800.194 | Imagen 224 px | No disponibles individualmente; solo se publica la métrica de la semilla 15 | Apache 2.0 | Hugging Face (serie de 20 ejecuciones descrita en la model card) |
| Otros fine-tunes de ViT-B/16 sobre Waterbirds | no disponible | Imagen 224 px | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo experimental de dos clases y dominio muy acotado (aves); no sirve como clasificador general de imágenes.
- Las métricas por grupo muestran una caída acusada en los grupos difíciles: *waterbird/land* cae a 0,8240 frente a 0,9987 en *landbird/land*, lo que refleja el sesgo de cor asociado al conjunto Waterbirds.
- No se realizó selección de modelo: se publica el checkpoint de la última época, no el mejor en validación.
- Las métricas del `model-index` están marcadas como no verificadas por terceros.
- La reproducción bit a bit solo es esperable con la misma GPU (RTX 5070 Ti) y la misma pila de software documentada; el cambio de kernel GELU en `transformers` 5 modifica ligeramente los gradientes en float32.
- El campo de idiomas no está disponible y el modelo no procesa texto.
- La licencia Apache 2.0 permite uso comercial, pero no se acompaña de garantías ni de evaluación en producción.
- Riesgo de alucinación no aplicable en el sentido habitual de modelos generativos; en clasificación, el riesgo corresponde a errores de predicción y a la dependencia de atributos espurios del fondo.
- El repositorio recoge 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha (27 de diciembre de 2026), por lo que no hay evidencia de adopción ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_15-waterbirds
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel de activación del Hub: https://huggingface.co/kernels-community/activation
