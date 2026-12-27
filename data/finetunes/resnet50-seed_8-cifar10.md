# finetunes/resnet50-seed_8-cifar10

## Resumen

`resnet50-seed_8-cifar10` es un modelo de clasificación de imágenes basado en la arquitectura ResNet-50 de Microsoft (`microsoft/resnet-50`), afinado sobre el conjunto de datos CIFAR-10 con 10 clases. Lo publica el usuario `finetunes` con licencia Apache 2.0 y un enfoque explícito de reproducibilidad: es una de las 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparámetros y difieren únicamente en la semilla de ajuste fino.

El modelo resuelve la tarea de clasificación de imágenes en 10 categorías con 23,58 millones de parámetros totales y alcanza una precisión de 0,9671 en el split de test. Su singularidad no es el rendimiento máximo, sino su propósito metodológico: estudiar la multiplicidad predictiva (predictive multiplicity), es decir, cómo pequeñas variaciones en la inicialización y el orden de los datos producen modelos con el mismo rendimiento agregado pero decisiones divergentes en ejemplos concretos. Para ello el autor publica además los logits (`eval_logits.npy`) y las embeddings de la capa final (`eval_embeddings.npy`) de cada ejemplo de test.

Es relevante ahora por su valor como material de investigación reproducible: incluye código de entrenamiento, configuración, `uv.lock`, commits exactos del modelo base y del dataset, y versiones bloqueadas de todas las librerías, lo que permite auditar y replicar el experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional), fine-tune completo con nueva cabeza de clasificación |
| Parametros totales | 23.581.642 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, entrada de imagen 224 px) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión completa; admite cuantizaciones estándar de PyTorch/transformers no documentadas por el autor) |
| Idiomas soportados | No disponible (tarea de imagen, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,1 GB) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 estándar de `microsoft/resnet-50` en el commit `34c2154c194f829b11125337b98c8f5f9965ff19`, con ajuste fino completo y una cabeza de clasificación nueva para 10 clases. La entrada se procesa a 224 píxeles: en entrenamiento se aplica `RandomResizedCrop` con escala [0,5, 1,0] y volteo horizontal; en evaluación, redimensionado a 256 y recorte central.

El entrenamiento usa el split `train` de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) y evalúa sobre `test`. Hiperparámetros: 3 épocas, batch 64, AdamW con lr 0,0003, weight decay 0,05 (no aplicado a sesgos ni normas), 10 % de warmup seguido de decaimiento coseno, gradient clipping 1,0 y autocast bf16. No hubo selección de modelo: se publica el modelo tras la última época. El tiempo de entrenamiento fue de 3,5 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801). No se aplicaron técnicas de RLHF/DPO (no procede en clasificación de imágenes). La semilla de ajuste fino (inicialización de cabeza, augmentation, dropout y orden de datos) es 8. El autor indica que se habilitaron algoritmos deterministas, aunque la igualdad bit a bit solo se espera en la misma GPU y stack de software.

## Capacidades

- Clasificación de imágenes en 10 categorías de CIFAR-10 (avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco, camión).
- Inferencia mediante el pipeline `image-classification` de transformers.
- Análisis comparativo de predicciones entre semillas gracias a la publicación de logits y embeddings de test.
- Extracción de características (embeddings de la capa final) para tareas aguas abajo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües ni generación de texto.
- No dispone de modo thinking, visión generalista ni audio.

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo es una de 20 ejecuciones con la misma receta; comparar sus logits (`eval_logits.npy`) con los de las otras semillas permite identificar ejemplos de test donde los modelos discrepan pese a tener precisión similar.
- Auditoría de robustez de un pipeline de clasificación: usar el conjunto de 20 semillas como referencia para medir la varianza de la confianza del modelo en ejemplos concretos antes de desplegar en producción.
- Educación e investigación en aprendizaje profundo: reproducir el experimento completo (3,5 minutos en una RTX 5070 Ti) para validar metodologías de evaluación reproducibles.
- Clasificación de imágenes de bajo coste en prototipos: con 23,58 millones de parámetros y 0,1 GB de repo, puede ejecutarse en CPU o GPU de gama consumer para demos de clasificación de 10 categorías.
- Extracción de embeddings para agrupamiento o recuperación de imágenes: usar `eval_embeddings.npy` o la salida de la capa final como representación fija en tareas de similitud visual sobre CIFAR-10.
- Evaluación de técnicas de calibración de incertidumbre: los logits por ejemplo permiten comparar métodos de calibración entre semillas con métricas como macro F1 y accuracy.
- Benchmark de referencia para fine-tuning en CIFAR-10: línea base reproducible (97 % de precisión) contra la que comparar nuevas recetas de entrenamiento.

## Benchmarks y rendimiento

| Metrica | Conjunto | Valor | Verificado |
|---|---|---|---|
| Accuracy | cifar10 (test) | 0,9671 | No |
| Macro F1 | cifar10 (test) | 0,9670 | No |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 23,58 millones de parámetros (aproximadamente 94 MB en fp32); en fp32 requiere menos de 1 GB de VRAM, y con batch pequeño cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU de gama alta; funciona en CPU (la inferencia es rápida dado el tamaño) y en cualquier GPU (RTX 3050, RTX 4090, A100, H100). El autor entrenó en una RTX 5070 Ti.
- Cabe en consumer GPU: sí, en cualquier modelo con al menos aproximadamente 1 GB de VRAM disponible.
- Opciones de despliegue: pipeline `image-classification` de transformers; exportación a TorchScript o ONNX no documentada por el autor; cuantización estándar de PyTorch no documentada.
- Latencia y throughput: no disponibles. El entrenamiento de 3 épocas sobre CIFAR-10 tardó 3,5 minutos en RTX 5070 Ti, pero no se reportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fill: resnet50-seed_8-cifar10 | 23,58 M | 224 px | 96,71 % accuracy (test) | Apache 2.0 | Hugging Face |
| fill: microsoft/resnet-50 (base, no afinado en CIFAR-10) | 25,56 M | 224 px | No disponible en esta información | Apache 2.0 (modelo base) | Hugging Face |
| fill: otras 19 semillas (seeds 0-19) del mismo experimento | 23,58 M | 224 px | No reportadas en esta ficha | Apache 2.0 | Hugging Face (repositorios del mismo autor) |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en las 10 clases de CIFAR-10; no es un clasificador de imágenes generalista y fallará en categorías fuera de ese conjunto.
- Los resultados de benchmark declarados no están verificados (`verified: false`); proceden del model-index del autor.
- Individualmente representa una sola semilla de un experimento de 20; sus predicciones concretas pueden diferir de las de otras semillas por multiplicidad predictiva.
- Riesgo de alucinación en el sentido de confianza mal calibrada: no se documentan estudios de calibración ni curvas de fiabilidad.
- Sesgos del dataset CIFAR-10 (imágenes de baja resolución, 32×32 escaladas a 224) se heredan por el fine-tune; el modelo puede degradarse en imágenes de alta resolución del mundo real.
- Licencia Apache 2.0: permite uso comercial con las condiciones de atribución y avisos estándar de la licencia; no se documentan restricciones adicionales.
- La reproducibilidad bit a bit solo se garantiza en la misma GPU y stack de software; en otros entornos los resultados pueden variar.
- No se documenta la composición exacta de los datos de entrenamiento ni posibles duplicados con el split de test más allá de la referencia al dataset oficial.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/resnet50-seed_8-cifar10
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Código de entrenamiento: directorio `training/` dentro del repositorio de Hugging Face
