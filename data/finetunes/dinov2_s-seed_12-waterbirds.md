# finetunes/dinov2_s-seed_12-waterbirds

## Resumen

dinov2_s-seed_12-waterbirds es uno de los 20 ajustes finos de `facebook/dinov2-small` sobre el conjunto de datos Waterbirds (dos clases: ave terrestre y ave acuática) desarrollados por el usuario `finetunes`. El modelo se enmarca en un estudio de multiplicidad predictiva: las 20 ejecuciones comparten backbone, datos e hiperparámetros y solo varían en la semilla de ajuste (en este caso, la semilla 12), lo que permite medir cómo cambias las predicciones ante variaciones mínimas del proceso de entrenamiento.

El backbone es un ViT (vision transformer) de 22 millones de parámetros congelado en su configuración original de DINOv2 y una nueva cabeza de clasificación lineal, ajustado para clasificar imágenes de aves. Es relevante porque, además de los pesos, el repositorio publica `eval_logits.npy` y `eval_embeddings.npy` de todos los ejemplos de test, lo que facilita reproducir análisis de robustez y de spurious correlations (correlaciones espurias) en Waterbirds.

Se publica bajo licencia Apache-2.0, en formato safetensors y compatible con `transformers`, con un tamaño de repositorio de 0,1 GB, lo que lo hace ligero y fácilmente desplegable en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (DINOv2 small, ViT-S) |
| Parametros totales | 22.058.114 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada 224 px en entrenamiento) |
| Tipos de cuantizacion | no disponible (no publicados por el autor) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov2-small` (revision `ed25f3a31f01632728cabb09d1542f84ab7b0056`) y aplica un ajuste fino completo con una nueva cabeza de clasificación lineal. La entrada es de 224 píxeles: en entrenamiento se aplica RandomResizedCrop con escala [0.5, 1.0] y flip horizontal; en evaluación, resize a 256 y center crop.

El entrenamiento usó el split `train` de `grodino/waterbirds` (revision `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), con 10 épocas, batch 32, AdamW con learning rate 2e-5, weight decay 0.05 (sin aplicar a sesgos ni a normalizaciones), warmup del 10 % seguido de decaimiento coseno, gradient clipping 1.0 y autocast en bf16. No hubo selección de modelo: se publica el modelo de la última época. Todo el proceso tardó unos 1,5 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801).

El autor incide en la reproducibilidad: seed de ajuste 12 (para inicialización de cabeza, aumento de datos, dropout y orden de datos), commit del repositorio `a7a435d982a734732e9a7c268fb509f26012785d`, versiones de paquetes registradas y algoritmos deterministas activados. Se advierte de que la igualdad bit a bit solo es esperable en la misma GPU y stack de software. Además, `transformers` 5 sustituye la activación GELU por el kernel del Hub `kernels-community/activation` en la revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`; el forward coincide bit a bit con `torch.nn.functional.gelu`, pero el gradiente en float32 puede diferir hasta 1e-6, y con `USE_HUB_KERNELS=0` el resultado cambia ligeramente.

## Capacidades

- Clasificación de imágenes en dos clases (landbird y waterbird), con salida de logits y etiquetas vía `pipeline("image-classification")`.
- Extracción de representaciones: el modelo se puede usar para obtener embeddings de imagen (estado previo a la última capa lineal) para análisis o transferencia.
- Evaluación de multiplicidad predictiva: al disponer de 20 runs con la misma receta y distinta semilla, permite estudiar desacuerdo entre modelos y análisis de robustez.
- Inferencia determinista con el mismo stack GPU/software para evaluación de robustez ante correlaciones espurias (contexto vs. ave).
- Compatibilidad con la API de `transformers` (`pipeline`, `AutoModelForImageClassification`).
- No soporta tool calling, agentes, generación de texto ni capacidades multimodales más allá de la clasificación de imagen.

## Casos de uso

- Evaluación de robustez ante correlaciones espurias: el benchmark Waterbirds está diseñado para medir si un modelo depende del fondo (contexto) en lugar del animal; este modelo con worst-group accuracy de 0,8131 sirve para estudiar esa brecha frente a la accuracy global de 0,9360.
- Estudio de multiplicidad predictiva: al disponer de 20 runs con distinta semilla, se pueden comparar predicciones y cuantificar cuántos ejemplos cambian de etiqueta entre semillas usando `eval_logits.npy`.
- Línea base en investigación de fairness y distribución fuera de dominio: se puede usar como baseline de un ViT-S en tareas de imagen con sesgo de contexto, midiendo el gap entre accuracy global y worst-group.
- Extracción de embeddings de imágenes para clustering o clasificación posterior: `eval_embeddings.npy` (float16) y la salida del backbone permiten prototipar pipelines de recuperación o análisis de features sin reentrenar.
- Prototipado de clasificadores binarios de imagen: como receta de ajuste fino reproducible (10 épocas, 1,5 min en una GPU de consumo), resulta útil como plantilla para entrenar un clasificador de dos clases propio partiendo de DINOv2-small.
- Autopsia de fallos por subgrupo: el desglose por grupos (landbird/land 0,9982; landbird/water 0,9011; waterbird/land 0,8131; waterbird/water 0,9626) permite priorizar ejemplos de error típicos en los que el modelo confunde ave acuática sobre fondo terrestre.
- Benchmark interno de reproducibilidad: sirve para validar que el stack de entrenamiento de un equipo reproduce los resultados del autor antes de extrapolar conclusiones.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` y la model card (no verificados, `verified: false`), sobre el split `test` de `grodino/waterbirds`:

| Metrica (split test) | Valor |
|---|---|
| Accuracy | 0,9360 |
| Macro F1 | 0,9093 |
| Worst-group accuracy | 0,8131 |
| Accuracy, landbird/land | 0,9982 |
| Accuracy, landbird/water | 0,9011 |
| Accuracy, waterbird/land | 0,8131 |
| Accuracy, waterbird/water | 0,9626 |

No se han publicado en la informacion disponible resultados de benchmarks con modelos comparables (MMLU, HumanEval u otros no aplican a un modelo de clasificacion de imagen).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato publicado; con 22 millones de parámetros en float32 los pesos ocupan unos 88 MB, y en float16/bf16 unos 44 MB, por lo que la huella de memoria es muy reducida (el repositorio completo ocupa 0,1 GB).
- Entrenamiento declarado: NVIDIA GeForce RTX 5070 Ti, 1,5 minutos por ejecución (10 épocas, batch 32, bf16).
- GPU recomendadas: cualquiera con al menos unos pocos GB de VRAM; cabe con holgura en tarjetas de consumo (RTX 3060, RTX 4090, RTX 5070 Ti). GPU de datacenter como A100 u H100 no son necesarias para este tamaño.
- Opciones de despliegue: `transformers` (pipeline de image-classification), exportación a ONNX u otros formatos no documentados por el autor; llama.cpp/Ollama no aplican (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Restriccion de reproducibilidad: la igualdad bit a bit solo se espera en la misma GPU y stack (CUDA 13.2, cuDNN 92801, torch 2.16.0, transformers 5.27.1).

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Accuracy Waterbirds | Contexto/Tamano entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| dinov2_s-seed_12-waterbirds (este) | 22.058.114 | Clasificacion binaria de imagen | 0,9360 (test) | 224 px | apache-2.0 | Hugging Face |
| facebook/dinov2-small | no disponible en la informacion proporcionada | Backbone de vision (autosupervisado) | no disponible | 224 px (configuracion habitual) | no disponible en la info proporcionada | Hugging Face |
| Otros runs del mismo autor (`finetunes/dinov2_s-seed_*`) | 22.058.114 | Clasificacion binaria de imagen | no disponible (dependiente de la semilla) | 224 px | apache-2.0 | Hugging Face |

No se dispone de datos comparativos de otros modelos de clasificación entrenados en Waterbirds en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo de contexto: la worst-group accuracy (0,8131) es notablemente inferior a la accuracy global (0,9360); el subgrupo waterbird/land concentra el peor rendimiento, lo que indica dependencia parcial del fondo.
- Dataset pequeno y especifico: es un modelo de dos clases entrenado exclusivamente en Waterbirds; no es un clasificador generalizable a otras categorias sin reentrenar.
- Alucinacion: no aplica en sentido generativo, pero si la clasificacion errónea; la salida es una distribucion sobre dos etiquetas, no texto libre.
- Licencia Apache-2.0: permite uso comercial sin restricciones particulares, siempre que se conserve el aviso de licencia; no obstante, el autor no proporciona garantias de rendimiento fuera del dominio de Waterbirds.
- Reproducibilidad dependiente de hardware: los resultados solo se reproducen bit a bit en el mismo GPU y stack; con `USE_HUB_KERNELS=0` o cambios de versiones hay pequeñas diferencias.
- Benchmarks no verificados: las metricas declaradas tienen `verified: false`; conviene reevaluarlas antes de usarlas como referencia en producción.
- Modelo publicado sin selección: es el estado final tras la última época, sin early stopping ni validación de hyperparametros, lo que limita su optimalidad.
- Idiomas: no aplica; el modelo procesa imagen, no texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_12-waterbirds
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: carpeta `training/` del repositorio (https://huggingface.co/finetunes/dinov2_s-seed_12-waterbirds/tree/main/training)
