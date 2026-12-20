# finetunes/vit_b16-seed_3-waterbirds

## Resumen

`vit_b16-seed_3-waterbirds` es un modelo de clasificación de imágenes basado en Vision Transformer (ViT-B/16) afinado por el usuario `finetunes` sobre el conjunto de datos Waterbirds. Se trata de un fine-tune completo de `google/vit-base-patch16-224-in21k` con una nueva cabeza de clasificación de dos clases (ave terrestre frente a ave acuática), entrenado sobre la partición `train` de `grodino/waterbirds` y evaluado sobre `test`.

El modelo forma parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparámetros que difieren únicamente en la semilla de fine-tuning. Su propósito declarado es el estudio de la multiplicidad predictiva: comparar cómo distintas inicializaciones producen predicciones divergentes sobre los mismos ejemplos. Incluye `eval_logits.npy` con los logits de todos los ejemplos de test en el orden del dataset, lo que facilita ese análisis.

Con 85,8 millones de parámetros y una entrada de 224 px, es un modelo pequeño y ligero (repo de 0,3 GB) que cabe en cualquier GPU consumer. Su relevancia radica en su valor metodológico para investigar robustez, sesgos de espurios y variabilidad entre semillas en clasificación de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16, patch 16, resolución 224) |
| Parametros totales | 85.800.194 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de imagen 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible (tarea de clasificación de imágenes) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ViT-B/16 de `google/vit-base-patch16-224-in21k`, con parches de 16x16 píxeles y entrada de 224 px. Se realizó un fine-tune completo del backbone y se añadió una nueva cabeza de clasificación para dos clases. El entrenamiento usó el dataset `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), entrenando sobre `train` y evaluando sobre `test`.

El pipeline de datos aplica `RandomResizedCrop` con escala [0.5, 1.0] y flip horizontal en entrenamiento, y resize a 256 con center crop en evaluación. Se entrenó durante 10 épocas con batch 32, optimizador AdamW con learning rate 3e-05, weight decay 0.05 (sin aplicar a biases ni normas), warmup del 10 % seguido de decaimiento coseno, gradient clipping 1.0 y autocast bf16. No hubo selección de modelo: se publica el modelo tras la última época. El entrenamiento completo tardó 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti. La semilla de fine-tuning fue 3 (inicialización de cabeza, aumentos, dropout y orden de datos), con algoritmos deterministas activados.

## Capacidades

- Clasificación de imágenes en dos clases (ave terrestre frente a ave acuática) sobre el dominio de Waterbirds.
- Inferencia mediante el pipeline `image-classification` de `transformers`.
- Evaluación reproducible: incluye logits de test (`eval_logits.npy`) para análisis de multiplicidad predictiva.
- Diseñado para comparación entre semillas (serie de 5 runs), útil para estudiar variabilidad de predicciones.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni capacidades de visión más allá de la clasificación.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de este run (semilla 3) con los de las semillas 0, 1, 2 y 4 para identificar ejemplos donde los modelos discrepan, cuantificando la incertidumbre epistémica del fine-tuning.
- Investigación de sesgos de espurios: Waterbirds está diseñado para exponer atajos de fondo (agua frente a tierra); este modelo permite medir la brecha entre precisión global y peor grupo (0,9299 frente a 0,7975).
- Benchmark de robustez de clasificadores: usar la worst-group accuracy como métrica de referencia al evaluar técnicas de mitigación de sesgos en visión.
- Docencia y experimentación reproducible: el repositorio incluye código, configuración y `uv.lock`, lo que permite replicar el entrenamiento en 2,7 minutos en una GPU consumer para prácticas de fine-tuning.
- Clasificación rápida de aves en imágenes de campo: con 85,8 M de parámetros y entrada de 224 px, puede desplegarse en entornos con recursos limitados para tareas de filtrado preliminar, aunque su dominio es estrecho.
- Análisis de calibración y confianza: los logits exportados permiten estudiar curvas de calibración y umbrales de decisión en clasificación binaria.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre la partición `test` de `grodino/waterbirds` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9299 |
| Macro F1 | 0,9014 |
| Worst-group accuracy | 0,7975 |
| Accuracy, landbird/land | 0,9982 |
| Accuracy, landbird/water | 0,8874 |
| Accuracy, waterbird/land | 0,7975 |
| Accuracy, waterbird/water | 0,9720 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en fp32 (85,8 M de parámetros) más overhead de activaciones; en bf16/fp16 alrededor de 0,2 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento documentado se realizó en una NVIDIA GeForce RTX 5070 Ti (2,7 minutos).
- Cabe en GPU consumer: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria.
- Opciones de despliegue: pipeline de `transformers`, exportación a ONNX o TorchScript; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador ViT).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vit_b16-seed_3-waterbirds` | 85,8 M | imagen 224x224 | accuracy 0,9299; worst-group 0,7975 (Waterbirds test) | apache-2.0 | Hugging Face |
| `google/vit-base-patch16-224-in21k` | 86 M aprox. | imagen 224x224 | no disponible (modelo base preentrenado, sin fine-tune en Waterbirds) | apache-2.0 | Hugging Face |
| Otros runs de la serie (semillas 0, 1, 2, 4) | 85,8 M | imagen 224x224 | no disponible en esta ficha | apache-2.0 | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo muestra una brecha notable entre grupos; la precisión en `waterbird/land` (0,7975) es mucho menor que en `landbird/land` (0,9982), indicando dependencia de correlaciones espurias del dataset.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en imágenes fuera de la distribución de Waterbirds.
- Limitaciones de dominio: entrenado exclusivamente para dos clases de aves; no generaliza a otras tareas de visión sin reentrenamiento.
- Limitaciones de contexto o idioma: no aplica (modelo de visión); la entrada se limita a imágenes de 224x224 px.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base y el dataset tienen sus propias condiciones que deben verificarse.
- Caveat para producción: los resultados de benchmarks están marcados como no verificados; la worst-group accuracy de 0,7975 puede ser insuficiente en aplicaciones sensibles a subgrupos. No hubo selección de modelo (se publica la última época), lo que puede no ser óptimo.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_3-waterbirds
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
