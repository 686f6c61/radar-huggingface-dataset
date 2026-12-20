# finetunes/dinov2_s-seed_1-waterbirds

## Resumen

`dinov2_s-seed_1-waterbirds` es un modelo de clasificación de imágenes obtenido mediante ajuste fino completo (*full fine-tune*) de `facebook/dinov2-small` sobre el conjunto de datos `grodino/waterbirds`, con dos clases (landbird y waterbird). Lo publica el usuario `finetunes` como parte de una serie de cinco ejecuciones (semillas 0 a 4) idénticas en backbone, datos e hiperparámetros, que difieren únicamente en la semilla de ajuste fino, con el objetivo de estudiar multiplicidad predictiva (*predictive multiplicity*).

El modelo cuenta con 22.058.114 parámetros y un tamaño de repositorio de 0,1 GB en formato `safetensors`, listo para usar con la librería `transformers` mediante el pipeline `image-classification`. Su relevancia es metodológica más que de producto: sirve como artefacto reproducible para analizar cómo pequeñas variaciones en la inicialización y el orden de los datos afectan a las predicciones y a la robustez por subgrupos en tareas de visión con correlaciones espurias, como es el caso de Waterbirds.

La ficha se centra en un modelo de clasificación de imágenes, no en un modelo generativo: no hay ventana de contexto, ni capacidades de tool calling, ni soporte multilingüe en el sentido habitual de los LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) DINOv2, variante small (`facebook/dinov2-small`) con nueva cabeza de clasificación |
| Parametros totales | 22.058.114 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen 224 px en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-small` (commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un Vision Transformer entrenado con el método DINOv2 de auto-supervisión. Sobre él se aplica un ajuste fino completo con una cabeza de clasificación nueva para dos clases. La entrada es de 224 px; en entrenamiento se aplica `RandomResizedCrop` con escala [0.5, 1.0] y volteo horizontal, y en evaluación un redimensionado a 256 px seguido de recorte central.

El entrenamiento usa el split `train` de `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`) y evalúa sobre `test`. Hiperparámetros: 10 épocas, batch 32, AdamW con lr 2e-05, weight decay 0.05 (sin aplicar a biases ni normas), 10 % de warmup seguido de decaimiento coseno, gradient clipping 1.0 y autocast en bf16. No se realiza selección de modelo: se publica el estado tras la última época. El tiempo de entrenamiento fue de 1,5 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801). La semilla de ajuste fino (inicialización de cabeza, aumentación, dropout y orden de datos) es `1`. El repositorio incluye el código, la configuración y el `uv.lock` en `training/`, con algoritmos deterministas activados; la igualdad bit a bit solo se garantiza en la misma GPU y pila de software.

## Capacidades

- Clasificación de imágenes en dos clases (landbird / waterbird) sobre el dominio de Waterbirds.
- Extracción de logits por ejemplo: el repositorio incluye `eval_logits.npy` con los logits de cada ejemplo de `test` en el orden del dataset.
- Uso directo con el pipeline `image-classification` de `transformers`.
- Reproducibilidad determinista documentada (semilla, commits, versiones de paquetes y hardware).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Estudio de multiplicidad predictiva: ejecutar los cinco modelos de la serie (semillas 0–4) sobre el mismo conjunto de test y comparar sus predicciones y logits para cuantificar el desacuerdo entre modelos con idéntico backbone y datos. Es el propósito declarado de la serie.
- Análisis de robustez por subgrupos: usar las métricas por grupo (landbird/land, landbird/water, waterbird/land, waterbird/water) para evaluar el impacto de correlaciones espurias entre fondo y etiqueta, típicas de Waterbirds.
- Línea base en experimentos de visión: servir como referencia de ajuste fino completo de DINOv2-small con hiperparámetros fijos y reproducibles frente a variantes con otras estrategias (congelado, LoRA, etc.).
- Validación de pipelines de evaluación: comprobar que un entorno de evaluación reproduce exactamente las métricas publicadas (accuracy 0.9206, macro F1 0.8872) usando los logits incluidos.
- Docencia y formación: ejemplo mínimo y rápido (1,5 minutos de entrenamiento) para ilustrar ajuste fino de un ViT y el efecto de la semilla en la evaluación.
- Prototipado de clasificación binaria de aves en imágenes de 224 px: uso exploratorio para separar aves terrestres y acuáticas en un dominio similar a Waterbirds, con la cautela de la baja precisión en el subgrupo waterbird/land.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (split `test` de `grodino/waterbirds`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0.9206 |
| Macro F1 | 0.8872 |
| Worst-group accuracy | 0.7368 |
| Accuracy, landbird/land | 0.9987 |
| Accuracy, landbird/water | 0.8834 |
| Accuracy, waterbird/land | 0.7368 |
| Accuracy, waterbird/water | 0.9611 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 22 M de parámetros (el repositorio ocupa 0,1 GB); en bf16/fp16 aproximadamente la mitad.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento documentado se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: pipeline `image-classification` de `transformers`; exportación a ONNX no documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput: no disponibles; el único dato temporal es el entrenamiento de 1,5 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dinov2_s-seed_1-waterbirds` | 22.058.114 | Clasificación de imágenes (2 clases, Waterbirds) | Imagen 224 px | apache-2.0 | Hugging Face |
| `facebook/dinov2-small` | no disponible en la información | Backbone de visión auto-supervisado | Imagen 224 px | no disponible en la información | Hugging Face |
| Otras semillas de la serie (seed 0–4) | 22.058.114 | Clasificación de imágenes (2 clases, Waterbirds) | Imagen 224 px | apache-2.0 | Hugging Face (serie del mismo autor) |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no se incluye comparación numérica.

## Limitaciones y advertencias

- El modelo está especializado en el dominio de Waterbirds y en dos clases; no generaliza a otras tareas de clasificación sin reentrenamiento.
- La precisión en el subgrupo waterbird/land es de 0.7368, muy inferior a la accuracy global (0.9206): existe una brecha de robustez por grupo que refleja correlaciones espurias del dataset.
- No se realizó selección de modelo; se publica el estado tras la última época, lo que puede no ser óptimo.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el `model-index`.
- La reproducibilidad bit a bit solo está garantizada en la misma GPU y pila de software documentadas.
- Licencia apache-2.0: permite uso comercial, pero el modelo base `facebook/dinov2-small` tiene su propia licencia, no detallada en la información disponible; conviene verificarla antes de uso en producción.
- No hay información sobre sesgos, alucinación (no aplica a un clasificador) ni idiomas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un uso muy limitado y ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_1-waterbirds
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/dinov2_s-seed_1-waterbirds/tree/main/training)
