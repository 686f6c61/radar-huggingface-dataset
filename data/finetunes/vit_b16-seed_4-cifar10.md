# finetunes/vit_b16-seed_4-cifar10

## Resumen

`vit_b16-seed_4-cifar10` es un modelo de clasificación de imágenes basado en Vision Transformer (ViT-B/16) afinado sobre el conjunto de datos CIFAR-10 (10 clases). Lo publica el usuario `finetunes` y parte del checkpoint preentrenado `google/vit-base-patch16-224-in21k`, sobre el que se aplica un ajuste fino completo con una nueva cabeza de clasificación.

El modelo forma parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparámetros, que difieren únicamente en la semilla de ajuste fino. El propósito declarado es el estudio de la multiplicidad predictiva: comparar cómo varían las predicciones entre modelos entrenados de forma idéntica salvo por la semilla. El repositorio incluye además `eval_logits.npy` con los logits de cada ejemplo del split de test en el orden del dataset.

Con 85,8 millones de parámetros y un tamaño de repositorio de 0,3 GB, es un modelo pequeño y ligero, orientado a experimentación reproducible más que a despliegue en producción. Su relevancia actual es metodológica: sirve como referencia controlada para medir incertidumbre y variabilidad entre semillas en clasificación de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), transformer de visión con parches de 16x16 |
| Parametros totales | 85.806.346 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen de 224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer ViT-B/16: la imagen se divide en parches de 16x16 píxeles, se proyectan linealmente y se procesan con un encoder transformer estándar. El backbone es `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`), afinado de forma completa con una cabeza de clasificación nueva para las 10 clases de CIFAR-10.

El ajuste fino se realizó sobre el split `train` de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) y se evaluó en `test`. La entrada es de 224 px; en entrenamiento se aplica RandomResizedCrop con escala [0.5, 1.0] y flip horizontal, y en evaluación resize a 256 y center crop. Se entrenó durante 3 épocas con batch 64, AdamW con learning rate 3e-05, weight decay 0.05 (no aplicado a biases ni normas), warmup del 10 % seguido de decaimiento coseno, gradient clipping de 1.0 y autocast en bf16. No hubo selección de modelo: se publica el modelo tras la última época. El entrenamiento tardó 6,0 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801).

La reproducibilidad está documentada con la semilla de ajuste fino `4` (inicialización de la cabeza, aumentación, dropout y orden de datos), el commit del repo `8594a30ea4cc87990db51df1e7f11bb06cbf6ac5` y las versiones exactas de paquetes (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, numpy 2.5.5, scikit-learn 1.10.0, huggingface-hub 2.8.0). Se activaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza en la misma GPU y stack de software. El código, la configuración y el `uv.lock` completos están en el directorio `training/`.

## Capacidades

- Clasificación de imágenes en 10 clases de CIFAR-10 (avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco, camión).
- Inferencia directa mediante el pipeline `image-classification` de transformers.
- Salida de logits por clase, lo que permite análisis de incertidumbre y comparación entre semillas.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking) ni capacidades de audio o vídeo.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de este modelo (semilla 4) con los de las semillas 0 a 3 sobre el mismo split de test para medir cuánto varían las predicciones y la confianza entre ejecuciones idénticas salvo por la semilla.
- Análisis de incertidumbre y calibración: usar `eval_logits.npy` para calcular métricas de calibración, entropía predictiva o disagreement entre modelos sin necesidad de reentrenar.
- Docencia e investigación en visión por computador: ejemplo reproducible y de bajo coste (6 minutos de entrenamiento) para ilustrar el ajuste fino de ViT y el efecto de la semilla.
- Validación de pipelines de evaluación: servir como referencia con métricas conocidas (accuracy 0.9869) para comprobar que un entorno de evaluación reproduce los resultados declarados.
- Prototipado rápido de clasificadores de imágenes de baja resolución: punto de partida para transferencia a otros conjuntos de 10 clases con requisitos de cómputo mínimos.
- Benchmarking de infraestructura: medir throughput y latencia de inferencia de ViT-B/16 en distintas GPU y stacks de software con un modelo de tamaño fijo y conocido.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | uoft-cs/cifar10, test | 0.9869 |
| Macro F1 | uoft-cs/cifar10, test | 0.9869 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en fp32 (85,8 M de parámetros) más el overhead de activaciones; en bf16/fp16 alrededor de 0,2 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4060, RTX 4090, entre otras) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: pipeline de transformers, TorchScript/ONNX exportado, o servidores de inferencia compatibles con transformers (por ejemplo, TGI). No se han publicado variantes GGUF ni cuantizadas.
- Latencia y throughput estimados: no disponible en la información proporcionada; el tiempo de entrenamiento fue de 6,0 minutos para 3 épocas con batch 64 en RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_b16-seed_4-cifar10 | 85,8 M | imagen 224 px | accuracy 0.9869 en CIFAR-10 test | apache-2.0 | Hugging Face |
| google/vit-base-patch16-224-in21k | ~86 M | imagen 224 px | preentrenado en ImageNet-21k; sin métrica de CIFAR-10 publicada | apache-2.0 | Hugging Face |
| Otras semillas de la serie (0-3) | 85,8 M | imagen 224 px | no disponible en la información proporcionada | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento de modelos comparables alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre CIFAR-10, hereda la distribución y posibles sesgos del conjunto (imágenes de baja resolución de 32x32 reescaladas a 224 px).
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el modelo puede asignar alta confianza a clases incorrectas en imágenes fuera de distribución.
- Limitaciones de contexto o idioma: el modelo solo procesa imágenes de 224 px y clasifica en 10 clases fijas; no admite texto ni otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar las condiciones del dataset CIFAR-10 y del modelo base.
- Caveats para producción: no hubo selección de modelo (se publica el checkpoint de la última época), las métricas no están verificadas y la reproducibilidad bit a bit solo se garantiza en la misma GPU y stack de software. Está pensado para investigación sobre multiplicidad predictiva, no como clasificador generalista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_4-cifar10
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
