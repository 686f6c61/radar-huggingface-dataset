# finetunes/dinov2_s-seed_11-cifar10

## Resumen
`finetunes/dinov2_s-seed_11-cifar10` es un ajuste fino completo de `facebook/dinov2-small` sobre el conjunto `uoft-cs/cifar10` para clasificación de imágenes en 10 clases. Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0–19) que comparten backbone, datos e hiperparámetros y solo varían en la semilla de ajuste fino, pensadas para estudiar multiplicidad predictiva (predictive multiplicity).

El modelo es un transformer de visión (ViT-small de DINOv2) con 22.064.266 parámetros y una nueva cabeza de clasificación lineal; alcanza una precisión de 0,9836 y un macro F1 de 0,9836 en el split `test` de CIFAR-10. Su relevancia es metodológica: la reproducibilidad bit a bit documentada (versiones de paquetes, commits, hardware) y los artefactos `eval_logits.npy` y `eval_embeddings.npy` permiten analizar la variabilidad entre semillas, en lugar de ofrecer un modelo de propósito general.

Está bajo licencia Apache 2.0, en formato safetensors y en el formato `transformers`, con el pipeline de clasificación de imágenes listo para usar.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2-small) con cabeza de clasificación lineal |
| Parámetros totales | 22.064.266 |
| Parámetros activos | No procede (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen de 224 px; parches de 14 px) |
| Tipos de cuantización | No disponible (pesos en safetensors; el repo ocupa 0,1 GB) |
| Idiomas soportados | No disponible (modelo de visión, sin texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato `transformers`) |

## Arquitectura y entrenamiento
La base es `facebook/dinov2-small` (commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un Vision Transformer pequeño de DINOv2, ajustado por completo y con una nueva cabeza de clasificación de 10 clases. Las imágenes se procesan a 224 px; en entrenamiento se aplican `RandomResizedCrop` con escala [0,5; 1,0] y volteo horizontal, y en evaluación un redimensionado a 256 px con recorte central.

El ajuste se realizó durante 3 épocas con lote de 64, AdamW con lr 2e-05, weight decay 0,05 (sin aplicar a sesgos ni normas), calentamiento del 10 % seguido de decaimiento coseno, recorte de gradiente de 1,0 y autocast en bf16. No hubo selección de modelo: se publica el estado tras la última época. El entrenamiento completo duró 3,2 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2). La semilla de ajuste fino es 11 (inicialización de la cabeza, aumento de datos, dropout y orden de datos); el conjunto de datos es `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`). Se detalla también el kernel GELU de `transformers` 5 (`kernels-community/activation`, revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuya pasada hacia delante coincide con `torch.nn.functional.gelu` pero cuya gradiente en float32 difiere hasta 1e-6, lo que condiciona la reproducción bit a bit.

## Capacidades
- Clasificación de imágenes en 10 categorías de CIFAR-10 (avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco y camión).
- Extracción de características mediante el backbone DINOv2 y acceso a las representaciones de la última capa lineal (`eval_embeddings.npy`).
- Análisis de incertidumbre y multiplicidad predictiva a partir de los logits guardados para todo el split `test` en orden de conjunto de datos.
- Inferencia directa con `transformers` mediante `pipeline("image-classification", ...)`.
- No soporta tool calling, agentes, capacidades multilingües ni generación de texto: es un clasificador cerrado.

## Casos de uso
- Estudio de multiplicidad predictiva: comparar las predicciones y logits de esta semilla con las otras 19 ejecuciones para cuantificar cuántas muestras de test cambian de etiqueta y cómo afecta a la calibración; es el propósito explícito del modelo.
- Auditoría de reproducibilidad de pipelines de entrenamiento: la receta y el `uv.lock` completos permiten verificar que un ajuste sobre CIFAR-10 reproduce el 0,9836 de precisión en la misma GPU y pila de software.
- Enseñanza y validación de técnicas de ajuste fino: el coste (3,2 minutos en una GPU de consumo) lo hace útil como referencia rápida para comparar hiperparámetros de transfer learning.
- Investigación en ensembles y estimación de incertidumbre: los logits y embeddings por ejemplo sirven de entrada para métodos de detección de fuera de dominio o selección de muestras con desacuerdo entre semillas.
- Prototipado de extracción de características: el backbone DINOv2-small con más de 22 M de parámetros puede reutilizarse, congelado, para crear embeddings de imágenes pequeñas en proyectos con recursos limitados.
- Pruebas de integración de `transformers`: la latencia mínima y el tamaño de 0,1 GB permiten usarlo como modelo de humo en pruebas de CI que validan cargas de safetensors y pipelines de visión.
- Línea base de clasificación en conjuntos con etiquetas limpias: con casi 98,4 % de precisión en CIFAR-10, sirve para estimar cuánto margen queda antes de invertir en arquitecturas mayores.

## Benchmarks y rendimiento
| Tarea | Conjunto | Split | Métrica | Valor | Verificado |
|---|---|---|---|---|---|
| Clasificación de imágenes | cifar10 | test | Accuracy | 0,9836 | No |
| Clasificación de imágenes | cifar10 | test | Macro F1 | 0,9836 | No |

Los valores provienen del `model-index` declarado por el autor; no están verificados de forma independiente.

## Requisitos de hardware
- Inferencia muy ligera: 22 M de parámetros y un repositorio de 0,1 GB; en bf16 el peso ronda los 44 MB y, con cuantización a 8 bits, unos 25–30 MB aproximados.
- Cabe sin problema en cualquier GPU de consumo (desde una RTX 3060 o GTX 16xx) e incluso puede ejecutarse en CPU con latencias moderadas; no se publican medidas de latencia ni throughput.
- El entrenamiento documentado ocupó una RTX 5070 Ti durante 3,2 minutos, lo que sugiere que un ajuste equivalente es viable en GPUs de gama media con 8 GB o más.
- Opciones de despliegue: `transformers` (formato nativo safetensors), `vLLM` no aplica al ser un clasificador de visión; puede exportarse a ONNX o TorchScript, aunque no hay configuraciones publicadas. No se proporcionan archivos GGUF.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto / entrada | Rendimiento en CIFAR-10 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/dinov2_s-seed_11-cifar10` | 22,06 M | Imagen 224 px | 0,9836 accuracy, 0,9836 macro F1 | Apache 2.0 | Hugging Face |
| `facebook/dinov2-small` (backbone original) | 22,06 M | Imagen 224 px | No disponible (modelo de representación, sin cabeza CIFAR-10) | Apache 2.0 (según fuente original) | Hugging Face |
| `finetunes/dinov2_s-seed_*-cifar10` (otras 19 semillas) | 22,06 M | Imagen 224 px | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| Otras arquitecturas de clasificación CIFAR-10 | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Clasificador cerrado a 10 clases de CIFAR-10: cualquier imagen fuera de esa taxonomía se forzará a una de las diez etiquetas con una confianza potencialmente alta.
- Riesgo de alucinación semántica en sentido amplio: puede etiquetar con seguridad imágenes de dominio o resolución atípica; no hay mecanismo de rechazo ni coeficiente de abstención publicado.
- Rendimiento medido en CIFAR-10 (imágenes de 32×32 reescaladas a 224 px); no hay datos fuera de ese dominio, por lo que la generalización a fotografías reales de mayor resolución es desconocida.
- Los resultados del `model-index` están marcados como no verificados; se basan en una única evaluación sobre el split de test, sin validación cruzada ni intervalos de confianza.
- No se publican datos de sesgo ni evaluación estratificada por clase; el macro F1 idéntico a la accuracy sugiere un equilibrio por clase en CIFAR-10, pero no se reporta la matriz de confusión.
- Reproducción bit a bit condicionada: requiere la misma GPU (RTX 5070 Ti), las mismas versiones de paquetes y la revisión concreta del kernel GELU; con `USE_HUB_KERNELS=0` los resultados divergen ligeramente.
- Uso en producción limitado a entornos cerrados y bien definidos; no está pensado para tareas abiertas de visión ni para datos que cambien de distribución.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_11-cifar10
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Conjunto de datos: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel de activación: https://huggingface.co/kernels-community/activation
