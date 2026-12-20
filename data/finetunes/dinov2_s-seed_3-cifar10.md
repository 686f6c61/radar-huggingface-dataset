# finetunes/dinov2_s-seed_3-cifar10

## Resumen

`dinov2_s-seed_3-cifar10` es un modelo de clasificación de imágenes obtenido mediante fine-tuning completo del backbone `facebook/dinov2-small` sobre el conjunto de datos CIFAR-10 (10 clases, 32x32 píxeles reescalados a 224 px). Lo publica el usuario `finetunes` dentro de una serie de cinco ejecuciones (seeds 0 a 4) con el mismo backbone, datos e hiperparámetros, en las que solo varía la semilla de fine-tuning. El objetivo declarado no es tanto ofrecer un clasificador de producción como servir de material reproducible para estudiar multiplicidad predictiva: la variabilidad de las predicciones entre modelos entrenados con idéntica configuración y distinta semilla.

El modelo emplea una arquitectura ViT (Vision Transformer) con 22.064.266 parámetros totales y una cabeza de clasificación nueva de 10 clases. Se distribuye en formato `safetensors` dentro de la librería `transformers`, con licencia Apache 2.0 y un tamaño de repositorio de aproximadamente 0,1 GB. El autor reporta una precisión de 0,9859 y un macro F1 de 0,9859 en el split de test de CIFAR-10, además de incluir `eval_logits.npy` con los logits de cada ejemplo de test en el orden del dataset, lo que facilita análisis de calibración, acuerdo entre semillas y multiplicidad.

Su relevancia es metodológica: al publicar los cinco seeds junto con los logits de evaluación y el código de entrenamiento completo, permite reproducir experimentos de incertidumbre y desacuerdo entre modelos sobre un benchmark pequeño y bien conocido, con tiempos de entrenamiento de apenas 3,2 minutos en una GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) DINOv2 small, fine-tuning completo con nueva cabeza de clasificación |
| Parametros totales | 22.064.266 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin capacidades de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-small`, un Vision Transformer entrenado con el método de auto-supervisión DINOv2, fijado en el commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`. Sobre él se realiza un fine-tuning completo (todos los pesos del backbone se actualizan) y se añade una cabeza de clasificación nueva con 10 salidas, correspondientes a las clases de CIFAR-10. La entrada se procesa a 224 px: durante el entrenamiento se aplica `RandomResizedCrop` con escala [0.5, 1.0] y flip horizontal; en evaluación, redimensionado a 256 y center crop.

El entrenamiento usa el split `train` de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) y evalúa sobre `test`. La configuración es de 3 épocas, batch 64, optimizador AdamW con learning rate 2e-05, weight decay 0.05 (sin aplicar a biases ni normas), warmup del 10 % seguido de decaimiento coseno, gradient clipping 1.0 y autocast en bf16. No se realiza selección de modelo: se publica el estado tras la última época. El tiempo total de entrenamiento fue de 3,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.

La reproducibilidad está documentada de forma explícita: semilla de fine-tuning 3 (inicialización de la cabeza, aumentos de datos, dropout y orden de datos), commit del repositorio `8594a30ea4cc87990db51df1e7f11bb06cbf6ac5`, versiones exactas de paquetes (`accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `torch` 2.16.0, `transformers` 5.27.1) y código completo en el directorio `training/`. Se activaron algoritmos deterministas, si bien la igualdad bit a bit solo se garantiza con la misma GPU y pila de software.

## Capacidades

- Clasificación de imágenes en 10 clases (CIFAR-10: avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco y camión).
- Extracción de características visuales mediante el backbone DINOv2 small, reutilizable para otras tareas de visión si se descarta la cabeza.
- Inferencia directa con el pipeline `image-classification` de `transformers`.
- Salida de logits por ejemplo, almacenados en `eval_logits.npy` para el split de test, útil para análisis de confianza y acuerdo entre modelos.
- Participación en un estudio de multiplicidad predictiva: es una de cinco ejecuciones (seeds 0–4) comparables entre sí.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto, visión generativa, audio ni capacidades multilingües.

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo se usa junto a los otros cuatro seeds para medir el desacuerdo en las predicciones sobre el mismo conjunto de test, cuantificando cuántas muestras cambian de etiqueta según la semilla de inicialización.
- Análisis de calibración e incertidumbre: los logits de `eval_logits.npy` permiten calcular temperaturas, entropías y curvas de fiabilidad sin necesidad de volver a ejecutar la inferencia.
- Línea base reproducible en docencia e investigación: con un entrenamiento de 3,2 minutos y configuración fijada, sirve como ejemplo completo de fine-tuning de un ViT con `transformers` y `accelerate`.
- Prototipado rápido de clasificadores de bajo coste: para tareas de 10 clases con imágenes de resolución moderada, el modelo ofrece una precisión reportada de 0,9859 en CIFAR-10 con un backbone de 22 M de parámetros.
- Extracción de embeddings para clustering o recuperación visual: descartando la cabeza de clasificación, el backbone DINOv2 small produce representaciones útiles para agrupar imágenes o buscar vecinos cercanos.
- Validación de pipelines de evaluación: al incluir el orden exacto del split de test y los logits por ejemplo, se puede usar para comprobar la corrección de implementaciones de métricas (accuracy, macro F1) en otros proyectos.
- Detección de deriva o comparación entre checkpoints: los logits guardados permiten contrastar futuras variantes del modelo contra esta ejecución de referencia sin reentrenar.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | uoft-cs/cifar10, test | 0,9859 |
| Macro F1 | uoft-cs/cifar10, test | 0,9859 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, en otros datasets de visión) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 para los 22 M de parámetros, más el overhead de activaciones a 224 px; cómodamente por debajo de 2 GB en la práctica.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en una NVIDIA GeForce RTX 5070 Ti, pero el modelo cabe en GPUs de gama baja y en CPU.
- Cabe en GPU de consumo: sí, en cualquier RTX/GTX moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: pipeline `image-classification` de `transformers`, servidores de inferencia compatibles con `transformers` (por ejemplo TGI con soporte de visión), exportación a ONNX si se requiere; no se documentan variantes GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el entrenamiento completo de 3 épocas tardó 3,2 minutos en una RTX 5070 Ti, lo que da una idea del coste computacional reducido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinov2_s-seed_3-cifar10 | 22,06 M | Imagen 224x224 px | Accuracy 0,9859 (test, declarado) | Apache 2.0 | Hugging Face (repo `finetunes/dinov2_s-seed_3-cifar10`) |
| facebook/dinov2-small (backbone base) | 22,06 M | Imagen 224x224 px | No disponible como clasificador de CIFAR-10 sin fine-tuning | Apache 2.0 | Hugging Face |
| Otros seeds de la misma serie (seeds 0, 1, 2, 4) | 22,06 M | Imagen 224x224 px | No disponible en la información proporcionada | Apache 2.0 | Hugging Face (repos de la serie `finetunes`) |

No se dispone de datos de benchmarks de modelos comparables alternativos (por ejemplo, ResNet o ViT fine-tuned en CIFAR-10) en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho académico: su propósito declarado es el estudio de multiplicidad predictiva, no el despliegue en producción.
- Entrenado exclusivamente en CIFAR-10 (10 clases, imágenes de 32x32 reescaladas a 224 px); no generaliza a otras clases ni a imágenes de alta resolución sin reentrenamiento.
- Sin selección de modelo: se publica el estado tras la última época, por lo que no hay garantía de que sea el mejor checkpoint de la curva de entrenamiento.
- Métricas no verificadas (`verified: false` en el `model-index`); proceden del autor y no han sido auditadas de forma independiente.
- Reproducibilidad bit a bit limitada: solo se garantiza con la misma GPU (RTX 5070 Ti) y la misma pila de software documentada.
- Sesgos: no se documentan análisis de sesgo; al estar entrenado solo con CIFAR-10, hereda los sesgos y limitaciones de ese dataset (clases desbalanceadas, imágenes de baja resolución, dominios muy acotados).
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en imágenes fuera de distribución.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo base `facebook/dinov2-small` también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- No incluye tokenizador de texto ni capacidades lingüísticas; no debe usarse para tareas de NLP.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_3-cifar10
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
- Código de entrenamiento: directorio `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/dinov2_s-seed_3-cifar10/tree/main/training)
