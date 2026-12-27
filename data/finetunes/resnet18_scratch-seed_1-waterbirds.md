# finetunes/resnet18_scratch-seed_1-waterbirds

## Resumen
`resnet18_scratch-seed_1-waterbirds` es una red convolucional ResNet-18 de 11,2 millones de parámetros entrenada desde cero (inicialización aleatoria) sobre el conjunto de datos `grodino/waterbirds`, una tarea binaria de clasificación de aves terrestres y acuáticas. Lo publica el usuario `finetunes` dentro de una serie de 20 ejecuciones (semillas 0 a 19) que comparten arquitectura, datos e hiperparámetros y difieren únicamente en la semilla de entrenamiento.

El propósito del modelo no es la máxima precisión, sino servir como artefacto reproducible para estudiar multiplicidad predictiva: al disponer de logits y embeddings del conjunto de test para cada semilla, se pueden medir discrepancias entre modelos funcionalmente equivalentes en disensión de predicciones. Su relevancia actual es metodológica, orientada a investigación sobre robustez, sesgo y variabilidad de entrenamiento, y no a despliegue de producto.

Las métricas publicadas en test (exactitud 0,6747 y exactitud macro-F1 0,5867) junto con una exactitud en el peor grupo de solo 0,1417 evidencian que el modelo aprende correlaciones espurias de contexto (fondo) típicas de Waterbirds, lo que lo convierte en un ejemplo útil de evaluación de rendimiento por subgrupos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN con conexiones residuales; config de `microsoft/resnet-18` sin pesos preentrenados) |
| Parametros totales | 11.187.138 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión con entrada de 128 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de PyTorch/transformers, no documentada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Se emplea la configuración de `microsoft/resnet-18` (commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`) sin pesos preentrenados. La entrada es de 128 píxeles; durante entrenamiento se aplican `RandomResizedCrop` con escala [0,35; 1,0] y volteo horizontal, y en evaluación un redimensionado a 146 píxeles seguido de recorte central. El entrenamiento duró 40 épocas con tamaño de lote 64, AdamW con tasa de aprendizaje 1e-3, `weight_decay` 0,05 (excluido en sesgos y capas de normalización), 10 % de calentamiento seguido de decaimiento coseno, recorte de gradiente 1,0 y autocast en bf16.

No se aplicó selección de modelo: se publica el resultado tras la última época. No se documenta uso de RLHF ni DPO, ni preentrenamiento adicional. El conjunto de datos es el split `train` de `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`) y la evaluación se hace sobre `test`. El código, lanzador y `uv.lock` están en la carpeta `training/` del repositorio. La reproducibilidad exige el mismo hardware y pila de software (GPU NVIDIA GeForce RTX 5070 Ti, CUDA 13.2, PyTorch 2.16.0, transformers 5.27.1) y se habilitaron algoritmos deterministas; la igualdad bit a bit solo se espera en ese entorno.

## Capacidades
- Clasificación binaria de imágenes ( 2 clases ) de aves y fondos asociados sobre el dataset Waterbirds.
- Predicción por lotes mediante logits (`eval_logits.npy`) y extracción de embeddings de la penúltima capa (`eval_embeddings.npy`, float16) para análisis comparativo entre semillas.
- Análisis pedagógico de multiplicidad predictiva y evaluación por subgrupos (exactitudes por subgrupo publicadas).
- Integración directa con el pipeline `image-classification` de `transformers`.
- No dispone de capacidades de generación de texto, tool calling, agentes, visión-lenguaje ni multilingüismo.

## Casos de uso
- Investigación sobre multiplicidad predictiva: comparar logits y embeddings de este modelo con los de las otras 19 semillas para cuantificar disensión y calibrar incertidumbre.
- Evaluación de robustez a correlaciones espurias: usar las exactitudes por subgrupo (p. ej. 0,1417 en waterbird/land) como referencia en estudios de subgrupos.
- Docencia de aprendizaje profundo reproducible: ejecutar entrenamientos idénticos en la misma GPU y verificar la igualdad bit a bit con la semilla 1.
- Generación de líneas base mínimas en pipelines de clasificación de aves, como comparativa de coste frente a modelos preentrenados.
- Auditoría de sesgo por fondo: analizar cómo varía la precisión entre fondos acuáticos y terrestres para ilustrar atajos de aprendizaje.
- Detección de anomalías y pruebas unitarias de infraestructura de entrenamiento: verificar que una tubería reproduce los valores del repositorio.

## Benchmarks y rendimiento
Datos declarados en el model-index del autor (no verificados) sobre `grodino/waterbirds`, split `test`:

| Metrica | Valor |
|---|---|
| Accuracy | 0.6747 |
| Macro F1 | 0.5867 |
| Worst-group accuracy | 0.1417 |
| Accuracy, landbird/land | 0.9800 |
| Accuracy, landbird/water | 0.4794 |
| Accuracy, waterbird/land | 0.1417 |
| Accuracy, waterbird/water | 0.8209 |

No se han publicado resultados comparativos con modelos base en la información disponible.

## Requisitos de hardware
- Inferencia en fp32: aproximadamente 45 MB de pesos (11,2 M × 4 bytes) más activaciones mínimas para entradas de 128×128, lo que cabe en cualquier GPU consumer y en CPU.
- Entrenamiento observado en una GPU NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, con un tiempo de 1,8 minutos por 40 épocas.
- Compatible con GPU consumer como RTX 3060, RTX 4060, RTX 4090; también ejecutable en CPU mediante PyTorch.
- Despliegue mediante `transformers` (`pipeline` o `AutoModelForImageClassification`); vLLM y llama.cpp no son adecuados para una ResNet de clasificación. Servable en TGI si se adapta el pipeline.
- Latencia y rendimiento no publicados. Al tener 11,2 M de parámetros y entrada de 128 px, la latencia esperada en GPU es submilisegundo por imagen en lote, pero no hay cifras del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet18_scratch-seed_1-waterbirds | 11,2 M | 128 px | 0,6747 acc; 0,1417 worst-group | Apache 2.0 | Hugging Face |
| microsoft/resnet-18 (preentrenado) | 11,7 M | 224 px (ImageNet) | No comparable en Waterbirds sin ajuste | Apache 2.0 | Hugging Face |
| Otras semillas de la familia (0–19) | 11,2 M | 128 px | No publicadas aquí; sirven para multiplicidad predictiva | Apache 2.0 | Hugging Face |
| Modelos de dominio (p. ej. ResNet-50, ViT) | ≥25 M | 224 px | No disponible | Varias | Hugging Face |

La comparativa detallada con modelos de Waterbirds fuera de esta serie no está disponible en la información proporcionada.

## Limitaciones y advertencias
- Exactitud en el peor grupo muy baja (0,1417 en waterbird/land): el modelo depende fuertemente de la correlación del fondo con la etiqueta; no es fiable en escenarios con sesgo invertido.
- Macro F1 de 0,5867 frente a exactitud 0,6747 indica desequilibrio entre clases y falsos positivos/negativos concentrados en subgrupos.
- Reproducibilidad limitada al entorno exacto documentado; en otras GPUs o versiones de CUDA/PyTorch se pierde la igualdad bit a bit.
- No se aplicó selección de checkpoint: se publica el resultado de la última época, potencialmente subóptimo.
- Modelo de clasificación de una tarea y dos clases; inadecuado para aplicaciones generales de visión o de otro dominio.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está diseñado para producción y su rendimiento por subgrupos compromete la fiabilidad en aplicaciones críticas.
- Riesgo de sobreajuste a sesgos del dataset Waterbirds; no procede en flujos de clasificación que requieran equidad entre subgrupos sin reentrenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_1-waterbirds
- Arquitectura base: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Repositorio de entrenamiento (carpeta `training/`): referenciado dentro del propio repositorio de Hugging Face.
