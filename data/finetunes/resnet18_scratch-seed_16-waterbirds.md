# finetunes/resnet18_scratch-seed_16-waterbirds

## Resumen

`finetunes/resnet18_scratch-seed_16-waterbirds` es una red neuronal convolucional ResNet-18 entrenada desde cero (inicialización aleatoria, sin pesos preentrenados) sobre el conjunto de datos `grodino/waterbirds`, una tarea de clasificación binaria de imágenes de aves (2 clases). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones idénticas en arquitectura, datos e hiperparámetros que solo difieren en la semilla de entrenamiento (semillas 0–19), con el objetivo de estudiar la multiplicidad predictiva.

El modelo tiene 11.187.138 parámetros y una entrada de 128 px. Se entrenó durante 40 épocas con AdamW (lr 0,001, weight decay 0,05), precisión mixta bf16 y sin selección de modelo: se publica el estado tras la última época. En el split `test` obtiene una accuracy de 0,6681, un macro F1 de 0,5864 y una accuracy en el peor grupo de 0,1636.

Su relevancia es metodológica más que de producto: al liberar los logits (`eval_logits.npy`) y las embeddings de la última capa lineal (`eval_embeddings.npy`) de todos los ejemplos de test, permite reproducir experimentos de variabilidad entre ejecuciones, análisis de sesgo por grupos y estudios de calibración. No está pensado para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN convolucional, config de `microsoft/resnet-18` sin pesos preentrenados) |
| Parametros totales | 11.187.138 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen, entrada de 128x128 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

Se trata de una ResNet-18 estándar con inicialización aleatoria, construida a partir de la configuración de `microsoft/resnet-18` (commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`) pero sin cargar pesos preentrenados: el entrenamiento parte de cero sobre `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), usando el split `train` para ajuste y `test` para evaluación. La entrada es de 128 px; en entrenamiento se aplica `RandomResizedCrop` con escala [0,35, 1,0] y flip horizontal, y en evaluación redimensionado a 146 px seguido de recorte central.

El régimen de optimización es 40 épocas, batch 64, AdamW con lr 0,001, weight decay 0,05 (sin aplicar a sesgos ni normalizaciones), warmup del 10 % y decaimiento coseno posterior, recorte de gradiente a 1,0 y autocast bf16. No hay selección de modelo: se publica el estado de la última época. El entrenamiento completo duró 1,8 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801), con algoritmos deterministas activados; la igualdad bit a bit solo cabe esperar en el mismo modelo de GPU y stack de software. La semilla de entrenamiento (inicialización, aumentación, dropout y orden de datos) es 16, y el código, configuración y `uv.lock` completos están en el directorio `training/` del repositorio.

## Capacidades

- Clasificación de imágenes binaria (2 clases) en imágenes de aves del conjunto Waterbirds.
- Inferencia directa mediante `transformers.pipeline("image-classification")`.
- Exportación de logits y embeddings de la última capa lineal (ficheros `eval_logits.npy` y `eval_embeddings.npy`, estos últimos en float16) para todos los ejemplos de test en orden del dataset.
- Reproducibilidad determinista concebida para estudios de multiplicidad predictiva entre semillas.
- No incluye generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de visión abierta: la salida es la clasificación de 2 clases fijas.
- No dispone de modo de pensamiento, audio ni visión generalista más allá de la tarea entrenada.

## Casos de uso

- Análisis de multiplicidad predictiva: comparar los 20 modelos (semillas 0–19) sobre el mismo split de test usando `eval_logits.npy`, para medir la dispersión de predicciones y la inestabilidad de la confianza por ejemplo.
- Investigación de sesgo de correlación espuria: la accuracy por grupo (landbird/land 0,9698, landbird/water 0,4594, waterbird/land 0,1636, waterbird/water 0,8458) y la worst-group accuracy de 0,1636 sirven para documentar cómo un ResNet-18 entrenado desde cero depende del fondo y no aprende de forma equitativa las dos clases.
- Línea base para métodos de robustez: usar este modelo como referencia de "sin reweighting ni group-aware training" al evaluar técnicas como Group DRO o reescaneo de pérdidas.
- Estudio de calibración y detección de fallos: las embeddings de penúltima capa en float16 permiten entrenar clasificadores auxiliares o aplicar OOD detection sobre una representación ya fijada.
- Docencia y benchmarking de pipelines reproducibles: el repositorio incluye `training/` con código, configuración y `uv.lock`, lo que facilita reproducir el experimento completo (1,8 min en una RTX 5070 Ti) en otros entornos de investigación.
- Verificación de reproducibilidad entre entornos: servir como ejemplo canónico de qué nivel de determinismo se obtiene y de las diferencias esperadas al cambiar de GPU o de versiones de PyTorch, transformers o CUDA.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados por terceros):

| Metrica | Valor |
|---|---|
| Accuracy (test) | 0,6681 |
| Macro F1 (test) | 0,5864 |
| Worst-group accuracy (test) | 0,1636 |
| Accuracy, landbird/land | 0,9698 |
| Accuracy, landbird/water | 0,4594 |
| Accuracy, waterbird/land | 0,1636 |
| Accuracy, waterbird/water | 0,8458 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB con pesos en float32 (11,19 M de parámetros, unos 45 MB de pesos) más los activaciones de una imagen de 128 px; el tamaño del repositorio figura como 0,0 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.
- Cabe en GPU de consumo: sí, en tarjetas desde GTX 1050 / RTX 3060 hasta RTX 4090, H100 o A100; también en CPU, dado el tamaño reducido del modelo.
- Opciones de despliegue: `transformers` (pipeline `image-classification`) y, por formato safetensors, exportación a ONNX o TorchScript; no hay indicativos de formato GGUF.
- Latencia y throughput estimados: no disponibles; el autor solo reporta un tiempo de entrenamiento de 1,8 minutos para 40 épocas en la RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Accuracy en Waterbirds (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/resnet18_scratch-seed_16-waterbirds | 11,19 M | 128x128 px | 0,6681 | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| michael/resnet-18 (microsoft/resnet-18) | 11,69 M | 224x224 px | no disponible | Apache-2.0 | Hugging Face |
| Otras semillas de la serie finetunes (seeds 0–19) | 11,19 M | 128x128 px | no disponible en la información | Apache-2.0 | Hugging Face |
| Alternativas de clasificación binaria en Waterbirds (Group DRO, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento bajo en el peor grupo: la worst-group accuracy de 0,1636 y la accuracy de waterbird/land de 0,1636 indican una fuerte dependencia de la correlación entre fondo y etiqueta, característica conocida de Waterbirds cuando no se aplican métodos de robustez.
- Sesgo de correlación espuria: la accuracy global de 0,6681 no refleja un desempeño equitativo entre grupos; no debe interpretarse como calidad real para uso de campo.
- Riesgo de alucinación no aplica (es un clasificador binario), pero sí hay riesgo de falsos positivos y de sobreconfianza en ejemplos fuera de distribución.
- Entrenado desde cero y sin selección de modelo: la última época no está validada como mejor punto; la generalización está limitada al tamaño del dataset y al régimen de 40 épocas.
- Ventana de entrada de 128 px: la resolución es menor que la convencional de los modelos preentrenados (224 px), lo que puede afectar a la precisión con imágenes de mayor detalle.
- Licencia Apache-2.0: permite uso comercial y modificaciones, pero no existe garantía ni soporte del autor; el dataset `grodino/waterbirds` debe verificarse por su propia licencia antes de cualquier uso.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de comunidad ni de reproducción independiente de los resultados declarados (marcados como `verified: false`).
- La semilla 16 es solo una de 20 ejecuciones; no debe considerarse representativa de la media de la familia sin calcularla.
- Reproducibilidad bit a bit condicionada al mismo modelo de GPU y stack de software (PyTorch 2.16.0, transformers 5.27.1, datasets 5.2.0, CUDA 13.2, cuDNN 92801).

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_16-waterbirds
- Arquitectura de referencia: https://huggingface.co/microsoft/resnet-18
- Conjunto de datos: https://huggingface.co/datasets/grodino/waterbirds
- Código de entrenamiento: directorio `training/` dentro del repositorio de Hugging Face (no se dispone de URL directa en la información proporcionada)
- Paper: no disponible
- Blog o demo: no disponible
