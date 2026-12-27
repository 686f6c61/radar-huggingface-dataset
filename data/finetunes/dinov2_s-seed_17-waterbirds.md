# finetunes/dinov2_s-seed_17-waterbirds

## Resumen

`dinov2_s-seed_17-waterbirds` es un modelo de clasificación de imágenes basado en `facebook/dinov2-small` (ViT con 22.058.114 parámetros) afinado completamente sobre el conjunto de datos Waterbirds (`grodino/waterbirds`, dos clases: ave terrestre y ave acuática). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones idénticas en todo salvo la semilla de ajuste fino (semillas 0 a 19), diseñada para estudiar multiplicidad predictiva: cómo modelos con el mismo backbone, datos e hiperparámetros difieren en sus predicciones según la semilla.

El modelo no busca ser un clasificador de aves de propósito general, sino una pieza reproducible de un experimento metodológico. Por eso el repositorio incluye artefactos auxiliares: los logits de evaluación (`eval_logits.npy`) y las representaciones de entrada de la última capa lineal (`eval_embeddings.npy`, en float16) para cada ejemplo del conjunto de test, lo que permite analizar directamente la variabilidad entre semillas sin recalcular la inferencia.

Es relevante ahora porque Waterbirds es un banco de pruebas estándar de correlaciones espurias (fondo terrestre o acuático frente a la etiqueta) y este modelo ofrece métricas desglosadas por grupo, incluida la peor precisión de grupo, que cuantifica de forma directa hasta qué punto el clasificador depende del contexto de fondo. La licencia Apache 2.0 y el formato safetensors estándar facilitan su reutilización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) DINOv2, backbone `facebook/dinov2-small` con cabeza de clasificación lineal nueva |
| Parámetros totales | 22.058.114 |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (entrada de imagen de 224 px; evaluación con resize 256 y center crop) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; compatible con cuantización estándar de PyTorch/Transformers) |
| Idiomas soportados | no disponible (modelo de visión; las etiquetas son de dos clases) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 0,1 GB) |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-small`, un Vision Transformer entrenado por Meta con auto-supervisión (DINOv2) y 22 millones de parámetros. Sobre él se ha realizado un ajuste fino completo (no LoRA ni congelación del backbone) y se ha añadido una nueva cabeza de clasificación lineal para dos clases. La entrada es de 224 px; durante el entrenamiento se aplica `RandomResizedCrop` con escala [0,5, 1,0] y flip horizontal, y en evaluación resize a 256 y center crop.

El ajuste se hizo sobre el split `train` de `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`) y se evaluó sobre `test`, con backbone fijado en el commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`. Hiperparámetros: 10 épocas, batch 32, AdamW con lr 2e-05, weight decay 0,05 (no aplicado a sesgos ni normas), warmup del 10 % seguido de decaimiento coseno, gradient clipping de 1,0 y autocast bf16. No se aplicó selección de modelo: se publica el modelo tras la última época. El entrenamiento completo duró 1,5 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801) con Python 3.13.18, PyTorch 2.16.0 y Transformers 5.27.1.

La reproducibilidad es un elemento central del proyecto: se habilitaron algoritmos deterministas, se documenta la semilla de ajuste fino (17), el commit del repositorio (`a7a435d982a734732e9a7c268fb509f26012785d`) y un `uv.lock`. Hay un caveat técnico importante: Transformers 5 sustituye la GELU del modelo por el kernel del Hub `kernels-community/activation` (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuya pasada hacia delante coincide bit a bit con `torch.nn.functional.gelu` pero cuya gradiente en float32 difiere hasta ~1e-6. La igualdad bit a bit del entrenamiento solo se espera en la misma GPU y pila de software; con `USE_HUB_KERNELS=0` los resultados cambian ligeramente. La revisión `6064191d675bef0616c20c22cc66a24bf7a800f1` produce resultados idénticos a la usada.

## Capacidades

- Clasificación de imágenes en dos clases (ave terrestre frente a ave acuática), mediante `pipeline("image-classification")` de Transformers.
- Extracción de representaciones: la salida de la última capa oculta antes de la cabeza lineal se publica como `eval_embeddings.npy` para el split de test, reutilizable como features.
- Evaluación desglosada por grupo (subconjuntos definidos por fondo terrestre o acuático), con métricas de precisión por grupo y peor grupo.
- Reproducibilidad determinista del procedimiento de ajuste fino, con semilla documentada y artefactos de trazabilidad.
- Artefactos de análisis de multiplicidad: logits (`eval_logits.npy`) y embeddings (`eval_embeddings.npy`) alineados con el orden del dataset de test, pensados para comparar predicciones entre las 20 semillas.
- No dispone de soporte de tool calling, capacidades de agente, generación de texto, razonamiento multi-paso ni procesamiento de lenguaje; es un clasificador de visión puro.
- No dispone de modo de razonamiento explícito ni de capacidades multimodales (audio, vídeo, texto).

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits y embeddings de las 20 ejecuciones de la serie para medir el desacuerdo entre semillas sobre el mismo conjunto de test; los artefactos `eval_logits.npy` y `eval_embeddings.npy` permiten hacerlo sin reejecutar la inferencia.
- Auditoría de correlaciones espurias en visión por computer: usar las métricas por grupo (0,9987 en ave terrestre/terrestre frente a 0,7617 en ave acuática/terrestre) para cuantificar la dependencia del fondo y diseñar estrategias de mitigación, como reweighting o contrafactuales.
- Línea base reproducible en experimentos de robustez: el procedimiento, las versiones exactas y la semilla están documentados, lo que facilita replicar y comparar métodos de entrenamiento robusto sobre Waterbirds bajo condiciones idénticas.
- Evaluación de kernels y bibliotecas de inferencia: la comparación bit a bit entre `USE_HUB_KERNELS=0` y el kernel del Hub `kernels-community/activation` sirve para validar la fidelidad numérica de pilas de aceleración (flash kernels, kernels del Hub) en modelos ViT pequeños.
- Docencia y formación sobre entrenamiento determinista: es un ejemplo completo y de bajo coste (1,5 minutos en una GPU de consumo) para enseñar control de semillas, autocast bf16, clipping y ausencia de selección de modelo, con todos los ficheros de configuración publicados.
- Benchmark rápido de tuberías de clasificación de imágenes: con 22 millones de parámetros y 0,1 GB de repositorio, es adecuado para probar el pipeline de Hugging Face, el empaquetado safetensors y el despliegue en servicios de inferencia, sin necesidad de GPU grande.
- Análisis de representaciones del backbone DINOv2: los embeddings de la penúltima capa permiten estudiar cómo se separan las dos clases y los grupos de fondo en el espacio de características, por ejemplo con técnicas de reducción de dimensionalidad o clustering.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card, sobre el split `test` de `grodino/waterbirds` (métricas no verificadas):

| Métrica (split test) | Valor |
|---|---|
| Accuracy | 0,9320 |
| Macro F1 | 0,9025 |
| Worst-group accuracy | 0,7617 |
| Accuracy, landbird/land | 0,9987 |
| Accuracy, landbird/water | 0,9051 |
| Accuracy, waterbird/land | 0,7617 |
| Accuracy, waterbird/water | 0,9626 |

No se han publicado resultados de benchmarks adicionales en la información disponible (no hay MMLU, HumanEval, GSM8K ni otros, por ser un modelo de clasificación de imágenes).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; por tamaño (22 millones de parámetros, ~0,09 GB en fp32 y ~0,045 GB en bf16/fp16) cabe con holgura en cualquier GPU de consumo. Se indica como cifra orientativa el tamaño del repositorio, 0,1 GB.
- GPU recomendadas: para el entrenamiento documentado se usó una NVIDIA GeForce RTX 5070 Ti (1,5 minutos para 10 épocas). Para inferencia, cualquier GPU con al menos unos pocos GB de VRAM es suficiente, además de ejecución en CPU.
- Cabe en GPU de consumo: sí; el tamaño del modelo hace inviable considerar solo GPUs de datacenter como requisito. No hay cifras concretas de VRAM mínima publicadas.
- Opciones de despliegue: `pipeline("image-classification")` de Transformers (ejemplo en la model card), `safetensors` como formato de pesos. La información no detalla compatibilidad explícita con vLLM, llama.cpp u Ollama, que están orientados a modelos generativos y no a clasificación de imágenes; no disponible para TGI.
- Latencia y throughput: no disponible. La única cifra temporal publicada es el tiempo total de entrenamiento (1,5 minutos en RTX 5070 Ti), que no equivale a latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dinov2_s-seed_17-waterbirds` | 22.058.114 | imagen 224 px; eval resize 256 + center crop | Acc. 0,9320; macro F1 0,9025; worst-group 0,7617 (declarado por el autor) | apache-2.0 | Hugging Face, repo 0,1 GB |
| `facebook/dinov2-small` | ~22 millones | imagen 224 px | no disponible (backbone sin cabeza de clasificación) | no disponible en la información | Hugging Face |
| Otras ejecuciones de la serie `finetunes/dinov2_s-seed_*-waterbirds` | 22.058.114 | imagen 224 px | no disponible en la información (se mencionan 20 semillas, 0 a 19, pero solo se dan números de la semilla 17) | apache-2.0 | Hugging Face |
| Clasificadores de Waterbirds de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgo hacia el fondo: la precisión en ave acuática/terrestre es 0,7617 frente a 0,9987 en ave terrestre/terrestre; el modelo se apoya fuertemente en la correlación entre fondo y etiqueta, típica de Waterbirds. No es apto como clasificador fiable de especies en entornos no controlados.
- Tarea extremadamente restringida: dos clases y un dominio visual acotado. Cualquier uso fuera de clasificación de aves en imágenes tipo Waterbirds requerirá reentrenamiento; no es un modelo de propósito general.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí hay riesgo de clasificaciones confiadas incorrectas cuando la correlación fondo-etiqueta se rompe.
- Limitaciones de contexto e idioma: no procede; no hay texto ni idiomas, y la entrada es una imagen de 224 px.
- Multiplicidad predictiva: al formar parte de una serie de 20 semillas, la semilla 17 es solo una muestra de la distribución de posibles clasificadores; las métricas de otras semillas pueden variar y no se han mostrado aquí.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y conservación del aviso de licencia; conviene revisar las condiciones del dataset `grodino/waterbirds` de forma independiente, ya que no constan en la información.
- Caveat de reproducibilidad: los resultados bit a bit requieren el mismo kernel de GELU (`kernels-community/activation`, revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), la misma GPU y la misma pila de software; con `USE_HUB_KERNELS=0` los resultados cambian ligeramente.
- Métricas no verificadas: el `model-index` marca `verified: false` en todas las métricas; los valores proceden del autor, no de un proceso independiente.
- Disponibilidad limitada: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado información sobre benchmarks externos ni comparaciones con terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_17-waterbirds
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel de activación usado (GELU): https://huggingface.co/kernels-community/activation
- Código de entrenamiento, configuración y `uv.lock`: carpeta `training/` dentro del repositorio del modelo (ruta relativa documentada en la model card; no se ha verificado una URL directa)
