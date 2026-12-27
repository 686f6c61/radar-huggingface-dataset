# finetunes/resnet50-seed_13-cifar10

## Resumen

`finetunes/resnet50-seed_13-cifar10` es un modelo de clasificación de imágenes basado en `microsoft/resnet-50`, afinado completamente sobre el conjunto de datos CIFAR-10 (10 clases) y publicado por el usuario `finetunes` el 27 de diciembre de 2026. Emplea la arquitectura ResNet-50 original del repositorio de Microsoft con una nueva cabeza de clasificación lineal, lo que da un total de 23.581.642 parámetros.

El modelo no busca ser un clasificador generalista de última generación, sino una réplica controlada: forma parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparámetros y solo se diferencian en la semilla de afinado. Su propósito explícito es el estudio de la multiplicidad predictiva, es decir, cuánto varía la predicción de un modelo entre entrenamientos aparentemente equivalentes. El repositorio incluye además los logits y las embedding de la entrada de la capa lineal final para todo el split de test, en formato `npy`, lo que facilita análisis posteriores de incertidumbre y desacuerdo entre semillas.

La relevancia actual es metodológica más que de rendimiento: se trata de un artefacto reproducible (con código de entrenamiento, `uv.lock`, versiones de paquetes y hardware documentados) que permite reproducir experimentos de variabilidad inter-semilla en clasificación de imágenes con Transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red convolucional con conexiones residuales, cabeza lineal de 10 clases) |
| Parámetros totales | 23.581.642 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen de 224x224 píxeles) |
| Tipos de cuantización | No disponible en la documentación; pesos publicados sin cuantizar |
| Idiomas soportados | No disponible (modelo de visión, sin capacidad de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería Transformers) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/resnet-50` en el commit `34c2154c194f829b11125337b98c8f5f9965ff19` y realiza un afinado completo (*full fine-tune*) con una nueva cabeza de clasificación para 10 clases. La entrada se procesa a 224 píxeles: en entrenamiento se aplica `RandomResizedCrop` con escala entre 0,5 y 1,0 junto con *horizontal flip*; en evaluación se redimensiona a 256 píxeles y se aplica un recorte central (*center crop*).

El entrenamiento emplea CIFAR-10 en el split `train` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) y evalúa en `test`. Se ejecutan 3 épocas con tamaño de lote 64, optimizador AdamW con tasa de aprendizaje 0,0003, *weight decay* 0,05 (no aplicado a sesgos ni capas de normalización), 10 % de *warmup* seguido de decaimiento coseno, *gradient clipping* de 1,0 y autocast en bf16. No se realiza selección de modelo: se publica el estado tras la última época. El entrenamiento completo dura 3,5 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.

La reproducibilidad está documentada con detalle: la semilla de afinado (inicialización de cabeza, aumento de datos, dropout y orden de los datos) es 13; se activaron algoritmos deterministas y se indica que la igualdad bit a bit solo se garantiza con la misma GPU y pila de software. Las versiones fijadas incluyen `accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `torch` 2.16.0 y `transformers` 5.27.1. El código completo y el `uv.lock` están en la carpeta `training/` del repositorio.

## Capacidades

- Clasificación de imágenes en 10 categorías de CIFAR-10: avión, coche, pájaro, gato, ciervo, perro, rana, caballo, barco y camión.
- Inferencia directa mediante la pipeline `image-classification` de Transformers.
- Suministro de logits (`eval_logits.npy`) y embedding de la capa lineal final (`eval_embeddings.npy`, float16) para todos los ejemplos de test, en el orden del dataset.
- Reproducción exacta del entrenamiento bajo la misma GPU y pila de software documentadas.
- No soporta texto, tool calling, capacidades de agente ni razonamiento multilingüe; es exclusivamente un modelo de visión.
- No hay modo *thinking*, visión generalista fuera de las 10 clases ni capacidad de audio.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar las predicciones de esta semilla (13) con las otras 19 ejecuciones de la serie para medir cuánto cambia la clasificación de un mismo ejemplo según la semilla, un análisis habitual en investigación sobre incertidumbre y robustez.
- Docencia y experimentación sobre fine-tuning: el repositorio incluye código, configuración y `uv.lock`, de modo que se puede reproducir el procedimiento completo (3 épocas, AdamW, coseno, bf16) en menos de 4 minutos con una GPU consumer.
- Validación de infraestructura de entrenamiento determinista: sirve como referencia para comprobar que la pila de software produce resultados idénticos en la misma GPU, dado que documenta versiones exactas de todas las dependencias.
- Análisis de calibración y confianza: al publicar los logits de test, se puede calcular entropía, margen o temperatura de calibración sin volver a ejecutar el modelo.
- Prototipado de clasificadores de bajo coste en 10 clases: para tareas que se aproximen a las categorías de CIFAR-10, el modelo puede servir de punto de partida con solo 0,1 GB de pesos y una inferencia muy ligera.
- Benchmark de tuberías de evaluación: con una precisión documentada de 0,9657 en test, es un caso de prueba para verificar pipelines de evaluación de clasificación de imágenes en Transformers o en servidores de inferencia.
- Extracción de características intermedias: las embedding de la última capa lineal permiten entrenar clasificadores lineales alternativos o realizar análisis de separabilidad de clases sin reentrenar el backbone.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Tarea | Dataset | Split | Métrica | Valor |
|---|---|---|---|---|
| Image Classification | uoft-cs/cifar10 | test | Accuracy | 0,9657 |
| Image Classification | uoft-cs/cifar10 | test | Macro F1 | 0,9656 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,1 GB de pesos en precisión completa (23,6 millones de parámetros), más el *overhead* de activaciones según el tamaño de lote; en bf16 o fp16 el peso ronda los 50 MB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el entrenamiento documentado se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe holgadamente en GPU consumer: RTX 3060, RTX 4060, RTX 4090 o incluso GPUs de portátil con pocos GB, y también en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, servidores compatibles con la API de inferencia de Hugging Face (el tag `endpoints_compatible` está presente), y exportación a otros formatos no documentada.
- Latencia y throughput estimados: no disponible en la información proporcionada; el entrenamiento completo de 3 épocas tardó 3,5 minutos, lo que da una referencia indirecta de que la inferencia es rápida en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea / dataset | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `finetunes/resnet50-seed_13-cifar10` | 23,58 M | Clasificación de imágenes, CIFAR-10 | Imagen 224x224 | Accuracy 0,9657; macro F1 0,9656 (test) | Apache 2.0 | Hugging Face |
| `microsoft/resnet-50` (modelo base) | ~25,6 M (ResNet-50 estándar) | Clasificación en ImageNet-1k (1000 clases) | Imagen 224x224 | No comparado en la información disponible | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie (`seed_0` a `seed_19`) | 23,58 M | Clasificación en CIFAR-10 | Imagen 224x224 | No disponible en la información proporcionada | Apache 2.0 | Hugging Face (misma cuenta `finetunes`) |

No se dispone de métricas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa se limita al resultado de esta semilla frente al resto de artefactos descritos.

## Limitaciones y advertencias

- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea fuera de la distribución de CIFAR-10; el modelo está entrenado para 10 clases concretas y no tiene una clase de rechazo.
- Sesgo de dominio: las imágenes de CIFAR-10 son de 32x32 píxeles reescaladas y de temática muy concreta; el rendimiento en imágenes de mayor resolución o de otras categorías no está documentado.
- Variabilidad inter-semilla: el propio propósito de la serie es demostrar multiplicidad predictiva, por lo que se espera que esta semilla difiera de las otras 19 en un subconjunto de ejemplos; no es un modelo "canónico".
- Reproducibilidad condicionada: la igualdad bit a bit solo se garantiza con la misma GPU (RTX 5070 Ti) y la misma pila de software descrita; en otro hardware los resultados pueden variar ligeramente.
- Resultados no verificados: las métricas del `model-index` tienen `verified: false` y proceden únicamente del autor.
- Licencia: Apache 2.0 permite uso comercial y modificación con atribución; no obstante, el modelo hereda el dominio de su conjunto de entrenamiento (CIFAR-10) y no se documentan análisis de sesgos por subpoblación.
- Uso en producción: no hay informe de evaluación fuera de test, ni pruebas de robustez frente a perturbaciones, ni cuantizaciones publicadas; para producción sería recomendable validar con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_13-cifar10
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset CIFAR-10 en Hugging Face: https://huggingface.co/datasets/uoft-cs/cifar10
- Otros enlaces relevantes (papers, blogs, repos, demos): no disponibles en la información proporcionada.
