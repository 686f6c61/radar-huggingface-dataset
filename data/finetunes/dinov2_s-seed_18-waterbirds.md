# finetunes/dinov2_s-seed_18-waterbirds

## Resumen

`dinov2_s-seed_18-waterbirds` es un modelo de clasificación de imágenes obtenido mediante ajuste fino completo (full fine-tune) de `facebook/dinov2-small` sobre el conjunto de datos `grodino/waterbirds`, que contiene dos clases (landbird y waterbird). Lo publica la cuenta `finetunes` y forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparámetros, diferenciándose únicamente en la semilla de ajuste.

El modelo resuelve una tarea de clasificación binaria de aves y está diseñado para estudiar la multiplicidad predictiva: al mantener constante todo salvo la semilla, permite medir cómo varían las predicciones entre ejecuciones equivalentes. Incluye además los logits y las embeddings de la capa lineal final para cada ejemplo del split de test, lo que facilita análisis posteriores.

Es relevante porque documenta de forma reproducible todo el proceso (commit del repositorio, versiones exactas de paquetes, hardware y semilla) y publica métricas desglosadas por grupo, incluida la *worst-group accuracy*, una medida clave en problemas de sesgo de correlación espuria como Waterbirds.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) DINOv2-small con cabeza de clasificación lineal nueva |
| Parametros totales | 22.058.114 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de imagen 224 px) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov2-small` (commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`) y aplica un ajuste fino completo con una nueva cabeza de clasificación lineal para dos clases. La entrada es de 224 px; durante el entrenamiento se usa `RandomResizedCrop` con escala [0.5, 1.0] y volteo horizontal, y en evaluación redimensionado a 256 px con recorte central.

El entrenamiento se realizó sobre el split `train` de `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`) durante 10 épocas con batch 32, AdamW con lr 2e-05, weight decay 0.05 (sin aplicar a sesgos ni capas de normalización), 10 % de warmup seguido de decaimiento coseno, recorte de gradiente de 1.0 y autocast bf16. No hubo selección de modelo: se publica el modelo tras la última época. El tiempo de entrenamiento fue de 1,5 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801). La semilla de ajuste fue 18, que controla la inicialización de la cabeza, el aumento de datos, el dropout y el orden de los datos.

El autor advierte de un detalle de reproducibilidad: `transformers` 5 sustituye la activación GELU del modelo por el kernel del Hub `kernels-community/activation` (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuyo forward coincide bit a bit con `torch.nn.functional.gelu` pero cuyo gradiente en float32 difiere hasta aproximadamente 1e-6 del de PyTorch. Con `USE_HUB_KERNELS=0` el resultado varía ligeramente; la revisión `6064191d675bef0616c20c22cc66a24bf7a800f1` (usada en las primeras semillas) produce resultados idénticos bit a bit a la empleada aquí. El código de entrenamiento completo, la configuración y el `uv.lock` están en la carpeta `training/` del repositorio.

## Capacidades

- Clasificación de imágenes en dos clases (landbird y waterbird) mediante `pipeline("image-classification")`.
- Extracción de características: el repositorio incluye `eval_embeddings.npy` (float16) con la entrada de la capa lineal final para cada ejemplo de test.
- Evaluación reproducible: incluye `eval_logits.npy` con los logits de todos los ejemplos de test en el orden del dataset.
- Análisis de multiplicidad predictiva: al ser una de 20 semillas con idéntico procedimiento, permite comparar predicciones entre ejecuciones.
- Desglose por grupos: métricas específicas para landbird/land, landbird/water, waterbird/land y waterbird/water.
- No dispone de tool calling, capacidades de agente, generación de texto ni modo de razonamiento.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits y embeddings de esta semilla con los de las otras 19 ejecuciones para cuantificar cuántos ejemplos de test cambian de predicción entre modelos equivalentes.
- Investigación sobre sesgo de correlación espuria: la *worst-group accuracy* (0.7757) permite evaluar si un clasificador depende de pistas de fondo (agua o tierra) en lugar del objeto.
- Línea base reproducible para experimentos de robustez: al fijar commit, versiones de paquetes y semilla, sirve como referencia exacta frente a métodos de mitigación de sesgo.
- Integración rápida en prototipos con Transformers: el pipeline de clasificación de imágenes carga el modelo directamente y clasifica aves en dos grupos con un único comando.
- Extracción de embeddings para análisis posteriores: las embeddings publicadas de la capa lineal final permiten entrenar clasificadores lineales alternativos o analizar la separabilidad de grupos sin volver a inferir.
- Auditoría de reproducibilidad en entornos de CI: con `uv.lock` y las versiones documentadas se puede verificar que el reentrenamiento produce resultados bit a bit en la misma GPU y stack.
- Educación y divulgación sobre evaluación de modelos de visión: el desglose de precisión por grupo ilustra de forma concreta la diferencia entre precisión global (0.9263) y precisión del peor grupo (0.7757).

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `grodino/waterbirds` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0.9263 |
| Macro F1 | 0.8957 |
| Worst-group accuracy | 0.7757 |
| Accuracy, landbird/land | 0.9982 |
| Accuracy, landbird/water | 0.8874 |
| Accuracy, waterbird/land | 0.7757 |
| Accuracy, waterbird/water | 0.9611 |

No se han publicado resultados de benchmarks en la información disponible más allá de los anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 22 M parámetros en safetensors, la huella de pesos es de decenas de MB y el repositorio completo ocupa 0,1 GB.
- GPU de entrenamiento utilizada: NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801; el entrenamiento completo duró 1,5 minutos.
- Cabe en GPU de consumo: sí, dada la baja huella de memoria (0,1 GB de repo).
- Opciones de despliegue: `transformers` con `pipeline("image-classification")` es la vía documentada; el tag `endpoints_compatible` indica compatibilidad con los endpoints del Hub.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinov2_s-seed_18-waterbirds | 22.058.114 | Imagen 224 px | Accuracy 0.9263, macro F1 0.8957, worst-group 0.7757 | apache-2.0 | Hugging Face |
| facebook/dinov2-small | No disponible en la informacion | Imagen 224 px | No disponible en la informacion | No disponible en la informacion | Hugging Face |
| Otras semillas de la serie (0-19) | 22.058.114 | Imagen 224 px | No disponible en la informacion | apache-2.0 (por analogia de la serie) | Hugging Face |

No se conocen otros modelos comparables con datos suficientes en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de correlación espuria: la precisión en `waterbird/land` (0.7757) es mucho menor que en los otros grupos, lo que indica dependencia del fondo o del contexto.
- Ámbito muy restringido: solo dos clases y un único conjunto de datos (Waterbirds); no es un clasificador general de imágenes.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existen errores de clasificación en el grupo más difícil.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la utilidad del modelo fuera de su tarea de investigación es limitada.
- Reproducibilidad condicionada: la igualdad bit a bit solo se espera con la misma GPU y el mismo stack de software; el kernel GELU del Hub afecta al gradiente en float32.
- No hay selección de modelo: se publica el resultado de la última época, por lo que no se garantiza la mejor configuración de entrenamiento.
- Idiomas no aplicables (modelo de visión).
- Las métricas no están verificadas (`verified: false` en el model-index).

## Enlaces

- Repositorio del modelo: https://huggingface.co/finetunes/dinov2_s-seed_18-waterbirds
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Conjunto de datos: https://huggingface.co/datasets/grodino/waterbirds
- Kernel de activación: https://huggingface.co/kernels-community/activation
