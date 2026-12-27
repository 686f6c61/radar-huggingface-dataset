# finetunes/dinov2_s-seed_16-waterbirds

## Resumen

`dinov2_s-seed_16-waterbirds` es un modelo de clasificación de imágenes obtenido mediante fine-tuning completo de `facebook/dinov2-small` sobre el conjunto de datos `grodino/waterbirds`, con dos clases (ave terrestre y ave acuática). Lo publica el usuario `finetunes` dentro de una serie reproducible de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparámetros y difieren únicamente en la semilla de entrenamiento. El propósito declarado es el estudio de la multiplicidad predictiva: medir cuánto varían las predicciones y las métricas por grupo entre modelos idénticos salvo por la inicialización y el orden de datos.

El backbone es DINOv2 small, un transformer de visión con 22.058.114 parámetros, entrenado con auto-supervisión por destilación y adaptado aquí a una tarea supervisada de dos clases mediante una nueva cabeza lineal. El repositorio pesa 0,1 GB e incluye, además de los pesos en safetensors, los logits (`eval_logits.npy`) y las representaciones de la última capa (`eval_embeddings.npy`, float16) para cada ejemplo del split de test, lo que facilita análisis de calibración, ensembles y detección de subgrupos.

Su interés práctico es doble: por un lado, ofrece una referencia reproducible y ligera para experimentos de robustez y sesgo de correlación espuria en Waterbirds (donde la métrica clave es la precisión del peor grupo, 0,7679); por otro, sirve como ejemplo de ficha bien documentada a nivel de trazabilidad, con commits exactos del backbone y del dataset, versiones de librerías y hardware de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2 small) con cabeza de clasificación lineal de 2 clases |
| Parametros totales | 22.058.114 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen de 224 px; resize 256 y center crop en evaluación) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se declaran variantes GGUF u otras) |
| Idiomas soportados | no disponible (modelo de visión, sin texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers); ficheros auxiliares eval_logits.npy y eval_embeddings.npy (float16) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov2-small` (commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`) y aplica un fine-tuning completo con una cabeza de clasificación nueva. DINOv2 es un transformer de visión que procesa la imagen en parches y produce representaciones densas; en esta variante se usa su salida para una clasificación binaria supervisada. El dataset es `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), entrenado sobre el split `train` y evaluado sobre `test`.

El entrenamiento fue deliberadamente corto y determinista: 10 épocas, batch 32, AdamW con learning rate 2e-5, weight decay 0,05 (excluido en sesgos y normalizaciones), 10 % de warmup seguido de decaimiento coseno, gradient clipping 1,0 y autocast en bf16. La entrada es de 224 px, con RandomResizedCrop de escala [0,5, 1,0] y volteo horizontal durante el entrenamiento, y resize 256 con center crop en evaluación. No hubo selección de modelo: se publica el estado tras la última época. El entrenamiento duró 1,5 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La semilla de fine-tuning (inicialización de la cabeza, aumento de datos, dropout y orden de datos) es 16.

Un detalle técnico relevante para la reproducibilidad exacta: `transformers` 5 sustituye la activación GELU del modelo por el kernel del Hub `kernels-community/activation` (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuyo forward coincide bit a bit con `torch.nn.functional.gelu` pero cuyo gradiente en float32 difiere hasta aproximadamente 1e-6. Con `USE_HUB_KERNELS=0` los resultados varían ligeramente. La igualdad bit a bit solo se espera en la misma GPU y el mismo stack de software; se habilitaron algoritmos deterministas.

## Capacidades

- Clasificación de imágenes en dos clases (ave terrestre frente a ave acuática) sobre el dominio de Waterbirds.
- Extracción de representaciones: el repositorio publica `eval_embeddings.npy` (float16) con la entrada de la capa lineal final para cada ejemplo de test, útil para reentrenar cabezas, clustering o análisis de vecinos.
- Análisis de logits por ejemplo mediante `eval_logits.npy`, en el orden del dataset.
- Integración directa con el pipeline `image-classification` de transformers.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de visión puro.
- No se declara ningún modo especial (thinking, visión adicional, audio) más allá de la clasificación de imagen.

## Casos de uso

- Estudio de multiplicidad predictiva: ejecutando los 20 modelos de la serie (semillas 0 a 19) sobre el mismo split de test y comparando sus logits con `eval_logits.npy`, se puede cuantificar el desacuerdo entre modelos equivalentes y construir métricas de incertidumbre por consenso.
- Análisis de sesgo de correlación espuria: Waterbirds está diseñado para detectar atajos de fondo (agua frente a tierra). La precisión del peor grupo (0,7679 en waterbird/land) permite medir hasta qué punto el modelo depende del contexto y no del objeto.
- Ensembles ligeros: con 22 millones de parámetros y 0,1 GB por repositorio, promediar logits de varias semillas es viable en CPU o en una GPU consumer, y suele mejorar la precisión del peor grupo respecto a un único modelo.
- Prototipado de pipelines de clasificación de fauna: sirve como punto de partida para clasificación binaria de aves en cámaras trampa o censos fotográficos, con fine-tuning adicional sobre datos propios.
- Benchmark de reproducibilidad en CI: el repositorio incluye código, configuración y `uv.lock` en `training/`, por lo que puede usarse como test de regresión para verificar que una actualización de transformers o de CUDA no altera los resultados más allá de la tolerancia esperada.
- Evaluación de calibración y detección de subgrupos: los logits y embeddings publicados permiten ajustar temperaturas, matrices de confusión por grupo y métodos de selección de umbral sin necesidad de volver a ejecutar la inferencia.
- Docencia y auditoría de model cards: es un ejemplo compacto de trazabilidad completa (commits de backbone y dataset, versiones de paquetes, hardware y semilla) para enseñar buenas prácticas de publicación de modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `grodino/waterbirds` (no verificados de forma independiente):

| Metrica (test) | Valor |
|---|---|
| Accuracy | 0,9284 |
| Macro F1 | 0,8983 |
| Worst-group accuracy | 0,7679 |
| Accuracy, landbird/land | 0,9987 |
| Accuracy, landbird/water | 0,8927 |
| Accuracy, waterbird/land | 0,7679 |
| Accuracy, waterbird/water | 0,9673 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 22 millones de parámetros más el overhead de activaciones a 224 px; en la práctica cabe holgadamente en cualquier GPU consumer y también en CPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento declarado se realizó en una NVIDIA GeForce RTX 5070 Ti (1,5 minutos para 10 épocas). Para inferencia bastan RTX 3060, RTX 4090, A100 o H100, aunque están sobredimensionadas.
- Cabe en GPU consumer: sí, en todas las gamas actuales, incluidas integradas con soporte CUDA o ROCm.
- Opciones de despliegue: pipeline `image-classification` de transformers; exportación a ONNX o TorchScript no está documentada en la información disponible. No se declaran pesos GGUF para llama.cpp ni configuración para vLLM o TGI, que no son el objetivo natural de un clasificador de visión de este tamaño.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinov2_s-seed_16-waterbirds | 22.058.114 | Imagen 224 px | Accuracy 0,9284; macro F1 0,8983; worst-group 0,7679 (test) | apache-2.0 | Hugging Face, 0 descargas, 0 likes en el momento de la consulta |
| facebook/dinov2-small | 22.058.114 | Imagen 224 px | No disponible (backbone auto-supervisado, sin cabeza de clasificación) | apache-2.0 | Hugging Face |
| Otras semillas de la serie finetunes/dinov2_s-seed_0 a seed_19 | 22.058.114 | Imagen 224 px | No disponible en la información proporcionada | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en Waterbirds con dos clases; fuera de ese dominio su precisión no está caracterizada y probablemente sea pobre.
- La precisión del peor grupo (0,7679 en waterbird/land) indica una brecha de más de 16 puntos respecto a la precisión global: el modelo depende en parte del fondo y falla de forma desproporcionada cuando el ave acuática aparece sobre tierra.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en clasificación; no se publican matrices de confusión ni curvas de calibración más allá de las métricas por grupo.
- El entrenamiento es muy corto (10 épocas, 1,5 minutos, sin selección de modelo); no es un modelo optimizado para máximo rendimiento, sino para reproducibilidad controlada.
- La reproducibilidad bit a bit solo se garantiza en la misma GPU y el mismo stack de software; con `USE_HUB_KERNELS=0` o revisiones distintas del kernel GELU los resultados difieren ligeramente.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y el dataset conservan sus propias condiciones; conviene revisar la licencia de `grodino/waterbirds` antes de desplegar en producción.
- El repositorio no declara idiomas ni cuantizaciones; no hay pesos GGUF ni versiones optimizadas para CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_16-waterbirds
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Código y configuración de entrenamiento: carpeta `training/` dentro del repositorio del modelo
