# finetunes/vit_b16-seed_2-cifar10

## Resumen

`vit_b16-seed_2-cifar10` es un modelo de clasificación de imágenes basado en Vision Transformer (ViT-B/16) afinado sobre el conjunto de datos CIFAR-10 (10 clases) por el usuario `finetunes`. Se trata de un full fine-tune de `google/vit-base-patch16-224-in21k` con una nueva cabeza de clasificación de 10 salidas, entrenado durante 3 épocas sobre la partición `train` y evaluado sobre `test`.

El modelo forma parte de una serie de 5 ejecuciones (semillas 0 a 4) con la misma arquitectura, datos e hiperparámetros, diferenciándose únicamente en la semilla de afinado. Su propósito declarado es el estudio de multiplicidad predictiva (predictive multiplicity): analizar cómo varían las predicciones entre modelos entrenados con distinta semilla. El repositorio incluye además `eval_logits.npy` con los logits de todos los ejemplos de test en orden del dataset.

Con 85,8 millones de parámetros y una licencia Apache 2.0, es un modelo pequeño y ligero (repo de 0,3 GB) orientado a investigación y experimentación reproducible más que a despliegue en producción. Declara una precisión de 0,9869 en el split de test de CIFAR-10.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), patch size 16, resolución de entrada 224 px |
| Parametros totales | 85.806.346 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | no disponible (no aplica, tarea de visión) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ViT-B/16 estándar: transformer de visión con parches de 16x16 sobre imágenes de 224 px, inicializado desde `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`) y sometido a full fine-tune con una nueva cabeza de clasificación para las 10 clases de CIFAR-10. No emplea técnicas de mezcla de expertos ni arquitecturas híbridas; es un transformer puro de visión.

El entrenamiento se realizó sobre la partición `train` de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) con aumentación RandomResizedCrop (escala [0.5, 1.0]) y flip horizontal; en evaluación se aplica resize a 256 y center crop. Hiperparámetros: 3 épocas, batch 64, AdamW con learning rate 3e-05, weight decay 0.05 (excluido en biases y normas), 10 % de warmup seguido de decaimiento coseno, gradient clipping 1.0 y autocast en bf16. No se realizó selección de modelo: se publica el estado tras la última época. El tiempo de entrenamiento fue de 6,0 minutos sobre una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2). La semilla de afinado (inicialización de cabeza, aumentación, dropout y orden de datos) es 2. Se habilitaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza con el mismo modelo de GPU y stack de software.

## Capacidades

- Clasificación de imágenes en 10 clases (CIFAR-10: avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco, camión).
- Inferencia directa mediante `transformers.pipeline("image-classification", ...)`.
- Salida de logits por clase (el repositorio incluye `eval_logits.npy` con los logits del split de test).
- Reproducibilidad documentada: código, configuración y `uv.lock` en el directorio `training/` del repositorio.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente de visión).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Investigación sobre multiplicidad predictiva: al existir 5 ejecuciones con distinta semilla, permite medir la varianza de predicciones y la incertidumbre epistémica entre modelos idénticos en arquitectura y datos.
- Análisis de calibración y logits: `eval_logits.npy` facilita estudios de confianza, temperatura y curvas de calibración sin necesidad de reejecutar el modelo.
- Prototipado de pipelines de clasificación de imágenes de baja resolución: sirve como referencia rápida para validar flujos de `transformers` antes de escalar a datasets o modelos mayores.
- Benchmark de reproducibilidad en entornos de investigación: el repositorio documenta versiones exactas de librerías y hardware, útil para comprobar la reproducibilidad de experimentos en distintos stacks.
- Docencia y experimentación con Vision Transformers: el coste de entrenamiento (6 minutos en una GPU consumer) lo hace adecuado para demostraciones de fine-tuning completo de ViT.
- Evaluación comparativa de estrategias de aumentación o hiperparámetros: al partir de una configuración base documentada, sirve como línea base para comparar variantes de entrenamiento.
- Clasificación de imágenes de 32x32 reescaladas a 224 px en entornos de laboratorio con recursos limitados, dado el reducido tamaño del modelo (85,8 M de parámetros).

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | uoft-cs/cifar10, test | 0.9869 |
| Macro F1 | uoft-cs/cifar10, test | 0.9869 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 85,8 M de parámetros en fp32 el modelo ocupa aproximadamente 0,34 GB de pesos, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti; para inferencia basta con una GPU consumer de gama media o incluso CPU.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: `transformers` (pipeline de image-classification), y exportación a otros formatos no documentada por el autor.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada para realizar una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Rendimiento (CIFAR-10 test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_b16-seed_2-cifar10 | 85,8 M | no aplica | Accuracy 0,9869 (declarado) | Apache 2.0 | Hugging Face |
| google/vit-base-patch16-224-in21k | ~86 M | no aplica | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en las 10 clases de CIFAR-10; no generaliza a otras taxonomías sin reentrenamiento.
- La métrica de 0,9869 está declarada por el autor y marcada como no verificada (`verified: false`); conviene reproducirla antes de usarla como referencia.
- No se aplicó selección de modelo (se publica el estado tras la última época), lo que puede no ser óptimo frente a checkpoints intermedios.
- La reproducibilidad bit a bit solo está garantizada con el mismo modelo de GPU y stack de software (RTX 5070 Ti, CUDA 13.2, cuDNN 92801, torch 2.16.0, transformers 5.27.1).
- No hay información sobre sesgos, riesgo de alucinación (no aplica en clasificación) ni limitaciones idiomáticas documentadas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo está orientado a investigación y su rendimiento en producción no está validado.
- El modelo base se entrenó en ImageNet-21k; los posibles sesgos de ese corpus pueden heredarse en las representaciones aprendidas.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_2-cifar10
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
