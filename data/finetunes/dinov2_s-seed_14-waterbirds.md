# finetunes/dinov2_s-seed_14-waterbirds

## Resumen

`dinov2_s-seed_14-waterbirds` es un modelo de clasificación de imágenes obtenido mediante ajuste fino completo (*full fine-tune*) del backbone `facebook/dinov2-small` sobre el conjunto de datos `grodino/waterbirds`, que plantea una tarea binaria de dos clases (aves terrestres frente a aves acuáticas). Lo publica el usuario `finetunes` y tiene una arquitectura ViT (Vision Transformer) con 22.058.114 parámetros totales y una nueva cabeza de clasificación lineal.

El modelo no busca ser un clasificador de producción genérico, sino una pieza dentro de un estudio de **multiplicidad predictiva**: forma parte de una serie de 20 ejecuciones con semillas 0–19, idénticas en backbone, datos e hiperparámetros y distintas únicamente en la semilla de entrenamiento. La semilla de esta versión es la 14. El repositorio incluye además artefactos auxiliares (`eval_logits.npy` y `eval_embeddings.npy` en float16) con las salidas del modelo sobre todo el split de test, en el orden del dataset, lo que facilita analizar la dispersión de predicciones entre semillas.

Es relevante porque cubre un caso escaso en el ecosistema: checkpoints reproducibles orientados a investigación de robustez y *spurious correlation* en Waterbirds, tarea clásica para medir sesgos de correlación espuria. El entrenamiento es muy ligero (1,5 minutos en una RTX 5070 Ti) y la licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2, `dinov2_s` / ViT-S) con cabeza de clasificación lineal de 2 clases |
| Parámetros totales | 22.058.114 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen de 224×224 px; no es modelo de texto) |
| Tipos de cuantización | no disponible (pesos en safetensors; admite cuantización genérica de ViT con herramientas externas, no declarada por el autor) |
| Idiomas soportados | no disponible (modelo de imagen, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`), repo de 0,1 GB |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov2-small` en el commit `ed25f3a31f01632728cabb09d1542f84ab7b0056` y aplica un *full fine-tune* con una cabeza de clasificación nueva de dos clases. El pipeline es `image-classification`. DINOv2-small es un Vision Transformer entrenado con auto-supervisión (aprendizaje de representaciones visuales con destilación y pérdida tipo DINO), por lo que aquí se reutiliza como extractor de características visuales ajustado de forma supervisada sobre Waterbirds.

El entrenamiento usa el dataset `grodino/waterbirds` en el commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`, entrenando sobre `train` y evaluando sobre `test`. Preprocesado: imágenes de 224 px; en entrenamiento `RandomResizedCrop` con escala [0.5, 1.0] y *horizontal flip*; en evaluación, redimensionado a 256 y *center crop*. Hiperparámetros: 10 épocas, batch 32, AdamW con lr 2e-05, *weight decay* 0.05 (no aplicado a sesgos ni normas), 10 % de *warmup* seguido de decaimiento coseno, *gradient clipping* 1.0 y autocast bf16. No hay selección de modelo: se publica el checkpoint tras la última época. El tiempo de entrenamiento fue de 1,5 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.

La reproducibilidad está documentada con semilla de ajuste fino 14 (inicialización de la cabeza, aumento de datos, *dropout* y orden de datos), commit del repo `a7a435d982a734732e9a7c268fb509f26012785d` e inventario completo de versiones (`torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, `accelerate` 1.16.0, entre otras). Se advierte de que `transformers` 5 puede cargar el kernel GELU del Hub (`kernels-community/activation`, revisión `ac1456bb…`), cuyo *forward* coincide bit a bit con `torch.nn.functional.gelu` pero cuyo gradiente en float32 difiere hasta ~1e-6; la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software.

## Capacidades

- Clasificación binaria de imágenes (dos clases: aves terrestres y aves acuáticas) sobre el dataset Waterbirds.
- Extracción de características visuales mediante el backbone DINOv2-small ajustado.
- Inferencia directa con el pipeline `image-classification` de `transformers` a partir de una imagen y devolución de probabilidades por clase.
- Artefactos de evaluación precomputados: `eval_logits.npy` (logits de cada ejemplo de `test` en orden del dataset) y `eval_embeddings.npy` en float16 (entrada de la última capa lineal), útiles para análisis de representaciones y estudio de multiplicidad predictiva.
- Reproducibilidad determinista documentada (semilla 14, versiones fijadas, `uv.lock` y código de entrenamiento en `training/`).
- No soporta tool calling, ni razonamiento multi-paso, ni capacidades de agente, ni generación de texto, ni visión general fuera de la tarea de clasificación.

## Casos de uso

- **Estudio de multiplicidad predictiva y robustez entre semillas:** comparar los 20 checkpoints (semillas 0–19) usando los logits guardados para medir cuánto cambia la predicción entre ejecuciones idénticas salvo por la semilla; el repo incluye los arrays necesarios sin tener que re-inferir.
- **Investigación de correlación espuria en Waterbirds:** la tarea está diseñada para detectar dependencia de atributos de fondo (agua frente a tierra); el modelo y sus métricas por grupo (por ejemplo, `waterbird/land` = 0,7928) sirven como línea base para probar métodos de des-sesgo.
- **Evaluación de clasificadores con métricas de peor grupo:** usar *worst-group accuracy* como métrica principal frente a exactitud global; este checkpoint permite reproducir el protocolo con el mismo entrenamiento y los mismos splits.
- **Punto de partida para *fine-tuning* de clasificación de aves:** reutilizar el backbone y la cabeza como inicialización en tareas de clasificación binaria de fauna en entornos controlados, con un coste de entrenamiento de minutos en una GPU de consumo.
- **Análisis de representaciones con `eval_embeddings.npy`:** estudiar la separabilidad de clases y la geometría del espacio latente antes de la capa lineal final, comparando embeddings entre semillas.
- **Validación de reproducibilidad de pipelines de entrenamiento:** servir como referencia bit a bit para verificar que un stack de software (`torch`, `transformers`, kernel GELU) reproduce los mismos resultados en el mismo hardware.
- **Pruebas de integración de `transformers`/endpoints:** el modelo está marcado como `endpoints_compatible` y puede desplegarse con el pipeline estándar para validar flujos de inferencia de imágenes.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (split `test` de `grodino/waterbirds`), no verificados de forma independiente (`verified: false`):

| Métrica (split test) | Valor |
|---|---|
| Accuracy | 0,9327 |
| Macro F1 | 0,9045 |
| Worst-group accuracy | 0,7928 |
| Accuracy, landbird/land | 0,9991 |
| Accuracy, landbird/water | 0,8971 |
| Accuracy, waterbird/land | 0,7928 |
| Accuracy, waterbird/water | 0,9642 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros), y estos no aplican a un modelo de clasificación de imágenes.

## Requisitos de hardware

- **VRAM estimada para inferencia:** el checkpoint pesa del orden de 0,1 GB en el Hub y tiene 22,06 M de parámetros; en fp32 ocupa aproximadamente 88 MB de pesos, y en fp16/bf16 alrededor de 44 MB, más el coste de activaciones para una imagen de 224×224 (muy reducido).
- **GPU recomendadas:** cualquier GPU con al menos 1–2 GB de VRAM es suficiente; el entrenamiento documentado se realizó en una NVIDIA GeForce RTX 5070 Ti en 1,5 minutos.
- **Cabe en GPU de consumo:** sí, en prácticamente cualquier GPU de consumo (RTX 3060, RTX 4090, RTX 5070 Ti, etc.) e incluso en CPU para inferencia puntual.
- **Opciones de despliegue:** pipeline `image-classification` de `transformers`, servidores de inferencia compatibles con Hugging Face Endpoints (`endpoints_compatible`), y exportación a ONNX o TorchScript mediante herramientas estándar no documentadas por el autor.
- **Latencia y throughput estimados:** no disponibles de forma explícita; el único dato temporal es el entrenamiento completo (10 épocas) en 1,5 minutos sobre RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto/entrada | Accuracy en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `dinov2_s-seed_14-waterbirds` (este) | 22,06 M | Clasificación binaria (Waterbirds) | Imagen 224×224 | 0,9327 (worst-group 0,7928) | Apache 2.0 | Hugging Face |
| `facebook/dinov2-small` | ~22 M | Representación visual auto-supervisada (backbone) | Imagen 224×224 | no aplica (no clasifica Waterbirds directamente) | Apache 2.0 (según repo base; no detallado aquí) | Hugging Face |
| Otras semillas de la misma serie (`seed 0–19`) | 22,06 M | Clasificación binaria (Waterbirds) | Imagen 224×224 | no disponible individualmente | Apache 2.0 | Hugging Face |

No se dispone en la información provided de resultados de otros clasificadores comparables (por ejemplo, ResNet-50 ajustado en Waterbirds) para establecer una comparativa cuantitativa; por tanto, esa parte se indica como no disponible.

## Limitaciones y advertencias

- **Sesgo de correlación espuria:** la exactitud global es alta (0,9327), pero la *worst-group accuracy* cae a 0,7928 en `waterbird/land`, lo que indica dependencia de atributos de fondo; no debe interpretarse como robustez real en dominios fuera de distribución.
- **Riesgo de alucinación fuera de la tarea:** es un clasificador de dos clases; sobre imágenes que no sean aves terrestres o acuáticas devolverá una de las dos etiquetas con probabilidades, sin mecanismo de rechazo.
- **Dominio muy restringido:** entrenado exclusivamente sobre `grodino/waterbirds`; no generaliza a clasificación de imagen abierta ni a otras taxonomías.
- **Sin selección de modelo:** se publica el checkpoint de la última época, sin validación intermedia que elija el mejor estado.
- **Reproducibilidad condicionada al hardware y al kernel GELU:** la igualdad bit a bit solo se garantiza con la misma GPU (RTX 5070 Ti) y el mismo stack; con `USE_HUB_KERNELS=0` los resultados varían ligeramente y el gradiente del kernel GELU difiere de PyTorch hasta ~1e-6 en float32.
- **Métricas no verificadas:** todos los valores de benchmark están marcados como `verified: false` y proceden del propio autor.
- **Licencia Apache 2.0:** permite uso comercial, pero conviene revisar las condiciones del modelo base `facebook/dinov2-small` y del dataset `grodino/waterbirds` antes de usarlo en producción.
- **Sin idiomas ni capacidades de texto:** no aplica a casos de uso conversacionales ni de generación.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/finetunes/dinov2_s-seed_14-waterbirds)
- [Modelo base facebook/dinov2-small](https://huggingface.co/facebook/dinov2-small)
- [Dataset grodino/waterbirds](https://huggingface.co/datasets/grodino/waterbirds)
- [Kernel GELU kernels-community/activation](https://huggingface.co/kernels-community/activation)
